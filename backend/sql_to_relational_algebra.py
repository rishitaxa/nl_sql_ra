import sqlparse
from sqlparse.sql import IdentifierList, Identifier, Where, Comparison, Parenthesis
from sqlparse.tokens import Keyword, DML


class SQLToRelationalAlgebra:
    """Converts SQL queries to Relational Algebra expressions."""
    
    def __init__(self):
        self.algebra_expression = ""
    
    def convert(self, sql_query):
        """Main conversion method."""
        try:
            parsed = sqlparse.parse(sql_query)[0]
            tokens = [token for token in parsed.tokens if not token.is_whitespace]
            
            return self._process_select_statement(tokens)
        except Exception as e:
            return f"Error converting to Relational Algebra: {str(e)}"
    
    def _process_select_statement(self, tokens):
        """Process SELECT statement and build relational algebra."""
        select_cols = []
        from_tables = []
        where_condition = None
        join_conditions = []
        group_by_cols = []
        order_by_cols = []
        
        i = 0
        while i < len(tokens):
            token = tokens[i]
            
            if token.ttype is DML and token.value.upper() == 'SELECT':
                select_cols = self._extract_columns(tokens[i + 1])
                i += 2
            elif token.ttype is Keyword and token.value.upper() == 'FROM':
                from_tables, join_conditions = self._extract_from_clause(tokens[i + 1:])
                i += 2
            elif isinstance(token, Where):
                where_condition = self._extract_where_condition(token)
                i += 1
            elif token.ttype is Keyword and token.value.upper() == 'WHERE':
                if i + 1 < len(tokens):
                    where_condition = self._extract_where_from_tokens(tokens[i + 1])
                i += 2
            elif token.ttype is Keyword and token.value.upper() in ['GROUP', 'ORDER']:
                if token.value.upper() == 'GROUP':
                    group_by_cols = self._extract_group_by(tokens[i:])
                elif token.value.upper() == 'ORDER':
                    order_by_cols = self._extract_order_by(tokens[i:])
                i += 1
            else:
                i += 1
        
        return self._build_algebra_expression(
            select_cols, from_tables, where_condition, 
            join_conditions, group_by_cols, order_by_cols
        )
    
    def _extract_columns(self, token):
        """Extract column names from SELECT clause."""
        columns = []
        if isinstance(token, IdentifierList):
            for identifier in token.get_identifiers():
                columns.append(identifier.value)
        elif isinstance(token, Identifier):
            columns.append(token.value)
        else:
            col_str = str(token).strip()
            if ',' in col_str:
                columns = [c.strip() for c in col_str.split(',')]
            else:
                columns = [col_str]
        
        cleaned_columns = [self._sanitize_identifier(c) for c in columns if c and c.upper() != 'FROM']
        return [c for c in cleaned_columns if c]
    
    def _sanitize_identifier(self, identifier):
        """Remove trailing punctuation and clean up identifiers."""
        identifier = identifier.strip()
        identifier = identifier.rstrip(';').rstrip(',').strip()
        return identifier
    
    def _extract_from_clause(self, tokens):
        """Extract table names and JOIN conditions."""
        tables = []
        join_conditions = []
        
        from_str = ""
        for token in tokens:
            if token.ttype is Keyword and token.value.upper() in ['WHERE', 'GROUP', 'ORDER', 'LIMIT']:
                break
            from_str += " " + str(token)
        
        from_str = from_str.strip()
        from_str = from_str.rstrip(';').strip()
        
        # Additional cleanup: remove WHERE and everything after it
        for keyword in ['WHERE', 'GROUP BY', 'ORDER BY', 'LIMIT', 'HAVING']:
            if keyword in from_str.upper():
                idx = from_str.upper().find(keyword)
                from_str = from_str[:idx].strip()
                break
        
        if 'JOIN' in from_str.upper():
            parts = from_str.split()
            for i, part in enumerate(parts):
                if part.upper() not in ['INNER', 'LEFT', 'RIGHT', 'FULL', 'OUTER', 'JOIN', 'ON']:
                    if i == 0 or parts[i-1].upper() in ['JOIN']:
                        clean_part = self._sanitize_identifier(part.replace(',', ''))
                        if clean_part:
                            tables.append(clean_part)
                elif part.upper() == 'ON' and i + 1 < len(parts):
                    condition = ' '.join(parts[i+1:])
                    condition = condition.split('WHERE')[0].split('GROUP')[0].split('ORDER')[0].strip()
                    condition = self._sanitize_identifier(condition)
                    if condition:
                        join_conditions.append(condition)
                    break
        else:
            table_list = from_str.split(',')
            tables = [self._sanitize_identifier(t) for t in table_list if self._sanitize_identifier(t)]
        
        return tables, join_conditions
    
    def _extract_where_condition(self, where_token):
        """Extract WHERE condition."""
        condition = str(where_token).replace('WHERE', '').strip()
        condition = self._sanitize_identifier(condition)
        return condition if condition else None
    
    def _extract_where_from_tokens(self, token):
        """Extract WHERE condition from token."""
        condition = str(token).strip()
        for kw in ['GROUP', 'ORDER', 'LIMIT', 'HAVING']:
            if kw in condition.upper():
                condition = condition.split(kw)[0].strip()
        condition = self._sanitize_identifier(condition)
        return condition if condition else None
    
    def _extract_group_by(self, tokens):
        """Extract GROUP BY columns."""
        group_str = ""
        capture = False
        for token in tokens:
            if token.value.upper() == 'BY':
                capture = True
                continue
            if capture:
                if token.ttype is Keyword and token.value.upper() in ['ORDER', 'HAVING', 'LIMIT']:
                    break
                group_str += str(token)
        
        if group_str:
            columns = [c.strip() for c in group_str.split(',') if c.strip()]
            return [self._sanitize_identifier(c) for c in columns if self._sanitize_identifier(c)]
        return []
    
    def _extract_order_by(self, tokens):
        """Extract ORDER BY columns."""
        order_str = ""
        capture = False
        for token in tokens:
            if token.value.upper() == 'BY':
                capture = True
                continue
            if capture:
                if token.ttype is Keyword and token.value.upper() in ['LIMIT']:
                    break
                order_str += str(token)
        
        if order_str:
            columns = [c.strip() for c in order_str.split(',') if c.strip()]
            return [self._sanitize_identifier(c) for c in columns if self._sanitize_identifier(c)]
        return []
    
    def _build_algebra_expression(self, select_cols, from_tables, where_condition, 
                                   join_conditions, group_by_cols, order_by_cols):
        """Build the final relational algebra expression."""
        if not from_tables:
            return "Invalid SQL: No tables specified"
        
        base_expr = from_tables[0]
        
        if len(from_tables) > 1:
            if join_conditions:
                for i in range(1, len(from_tables)):
                    condition = join_conditions[i-1] if i-1 < len(join_conditions) else f"{from_tables[0]}.id = {from_tables[i]}.id"
                    base_expr = f"{base_expr} ⨝_{{{condition}}} {from_tables[i]}"
            else:
                for i in range(1, len(from_tables)):
                    base_expr = f"{base_expr} × {from_tables[i]}"
        
        if where_condition:
            base_expr = f"σ_{{{where_condition}}}({base_expr})"
        
        if group_by_cols:
            group_cols_str = ', '.join(group_by_cols)
            base_expr = f"γ_{{{group_cols_str}}}({base_expr})"
        
        if select_cols and select_cols != ['*']:
            cols_str = ', '.join(select_cols)
            base_expr = f"π_{{{cols_str}}}({base_expr})"
        
        if order_by_cols:
            order_cols_str = ', '.join(order_by_cols)
            base_expr = f"τ_{{{order_cols_str}}}({base_expr})"
        
        return base_expr
