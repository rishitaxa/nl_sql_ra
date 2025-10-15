import re


class OfflineNLToSQLConverter:
    """Rule-based natural language to SQL converter (no API required)."""
    
    def __init__(self):
        self.schema = {
            'students': ['student_id', 'name', 'age', 'major', 'gpa'],
            'courses': ['course_id', 'course_name', 'department', 'credits'],
            'enrollments': ['enrollment_id', 'student_id', 'course_id', 'grade', 'semester'],
            'employees': ['employee_id', 'name', 'department', 'salary', 'hire_date'],
            'departments': ['department_id', 'department_name', 'budget']
        }
        
        self.table_keywords = {
            'students': ['student', 'students', 'pupil', 'learner'],
            'courses': ['course', 'courses', 'class', 'classes', 'subject'],
            'enrollments': ['enrollment', 'enrollments', 'enrolled', 'enroll', 'taking'],
            'employees': ['employee', 'employees', 'worker', 'staff', 'personnel'],
            'departments': ['department', 'departments', 'dept']
        }
        
        self.column_keywords = {
            'name': ['name', 'names', 'named', 'called'],
            'age': ['age', 'ages', 'old', 'years old'],
            'major': ['major', 'majors', 'studying', 'study'],
            'gpa': ['gpa', 'grade point', 'average'],
            'course_name': ['course name', 'course', 'class name'],
            'department': ['department', 'dept'],
            'credits': ['credit', 'credits', 'credit hours'],
            'salary': ['salary', 'salaries', 'pay', 'wage', 'earning'],
            'budget': ['budget', 'budgets', 'funding'],
            'grade': ['grade', 'grades', 'score'],
            'semester': ['semester', 'term']
        }
    
    def convert(self, natural_language_query):
        """Convert natural language to SQL using pattern matching."""
        try:
            query = natural_language_query.lower().strip()
            
            # Determine the main table
            table = self._identify_table(query)
            if not table:
                return "SELECT * FROM students LIMIT 10;"
            
            # Determine columns to select
            columns = self._identify_columns(query, table)
            
            # Determine conditions (WHERE clause)
            where_clause = self._identify_conditions(query, table)
            
            # Check for GROUP BY
            group_by = self._identify_group_by(query, table)
            
            # Check for ORDER BY
            order_by = self._identify_order_by(query, table)
            
            # Build SQL query
            sql = self._build_sql(table, columns, where_clause, group_by, order_by)
            
            return sql
            
        except Exception as e:
            return f"SELECT * FROM students LIMIT 10;"
    
    def _identify_table(self, query):
        """Identify which table the query is about."""
        scores = {}
        for table, keywords in self.table_keywords.items():
            score = sum(1 for kw in keywords if kw in query)
            if score > 0:
                scores[table] = score
        
        if not scores:
            return 'students'
        
        return max(scores.items(), key=lambda x: x[1])[0]
    
    def _identify_columns(self, query, table):
        """Identify which columns to select."""
        # Check for "all" or "*"
        if any(word in query for word in ['all', 'everything', 'show all', 'get all', 'list all']):
            return ['*']
        
        columns = []
        schema_columns = self.schema[table]
        
        # Check for specific column mentions
        for col in schema_columns:
            col_lower = col.lower()
            if col_lower in query:
                columns.append(col)
        
        # Check using keywords
        for col, keywords in self.column_keywords.items():
            if col in schema_columns:
                if any(kw in query for kw in keywords):
                    if col not in columns:
                        columns.append(col)
        
        return columns if columns else ['*']
    
    def _identify_conditions(self, query, table):
        """Identify WHERE conditions."""
        conditions = []
        
        # Greater than patterns
        gt_pattern = r'(salary|age|gpa|credits|budget)\s*(greater|more|above|over|higher)\s*than\s*(\d+(?:\.\d+)?)'
        matches = re.finditer(gt_pattern, query)
        for match in matches:
            col, _, val = match.groups()
            conditions.append(f"{col} > {val}")
        
        # Less than patterns
        lt_pattern = r'(salary|age|gpa|credits|budget)\s*(less|below|under|lower)\s*than\s*(\d+(?:\.\d+)?)'
        matches = re.finditer(lt_pattern, query)
        for match in matches:
            col, _, val = match.groups()
            conditions.append(f"{col} < {val}")
        
        # Equal patterns
        eq_pattern = r'(salary|age|gpa|credits)\s*(equal|equals|is)\s*(\d+(?:\.\d+)?)'
        matches = re.finditer(eq_pattern, query)
        for match in matches:
            col, _, val = match.groups()
            conditions.append(f"{col} = {val}")
        
        # String matching for major, department, etc.
        if 'computer science' in query:
            conditions.append("major = 'Computer Science'")
        elif 'mathematics' in query or 'math' in query:
            if table == 'students':
                conditions.append("major = 'Mathematics'")
            else:
                conditions.append("department = 'Mathematics'")
        elif 'physics' in query:
            conditions.append("major = 'Physics'")
        
        if 'engineering' in query and table == 'employees':
            conditions.append("department = 'Engineering'")
        elif 'marketing' in query and table == 'employees':
            conditions.append("department = 'Marketing'")
        elif 'hr' in query and table == 'employees':
            conditions.append("department = 'HR'")
        
        # GPA conditions
        gpa_above_pattern = r'gpa\s*(above|greater|more|over|higher)\s*(\d+(?:\.\d+)?)'
        match = re.search(gpa_above_pattern, query)
        if match:
            val = match.group(2)
            conditions.append(f"gpa > {val}")
        
        gpa_below_pattern = r'gpa\s*(below|less|under|lower)\s*(\d+(?:\.\d+)?)'
        match = re.search(gpa_below_pattern, query)
        if match:
            val = match.group(2)
            conditions.append(f"gpa < {val}")
        
        return ' AND '.join(conditions) if conditions else None
    
    def _identify_group_by(self, query, table):
        """Identify GROUP BY clause."""
        if 'group by' in query or 'grouped by' in query:
            for col in self.schema[table]:
                if col.lower() in query:
                    return col
        
        if 'count' in query or 'how many' in query:
            if 'major' in query and 'major' in self.schema[table]:
                return 'major'
            elif 'department' in query and 'department' in self.schema[table]:
                return 'department'
        
        return None
    
    def _identify_order_by(self, query, table):
        """Identify ORDER BY clause."""
        order_col = None
        order_dir = 'ASC'
        
        if 'order by' in query or 'sort by' in query or 'sorted by' in query:
            for col in self.schema[table]:
                if col.lower() in query:
                    order_col = col
                    break
        
        if 'highest' in query or 'descending' in query or 'desc' in query:
            order_dir = 'DESC'
            if not order_col:
                if 'salary' in self.schema[table]:
                    order_col = 'salary'
                elif 'gpa' in self.schema[table]:
                    order_col = 'gpa'
        
        return (order_col, order_dir) if order_col else None
    
    def _build_sql(self, table, columns, where_clause, group_by, order_by):
        """Build the final SQL query."""
        cols_str = ', '.join(columns)
        sql = f"SELECT {cols_str} FROM {table}"
        
        if where_clause:
            sql += f" WHERE {where_clause}"
        
        if group_by:
            sql += f" GROUP BY {group_by}"
        
        if order_by:
            col, direction = order_by
            sql += f" ORDER BY {col} {direction}"
        
        sql += ";"
        return sql
