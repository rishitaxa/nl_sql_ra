import os
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate


class NLToSQLConverter:
    """Converts natural language queries to SQL using OpenAI via LangChain."""
    
    def __init__(self):
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        api_key = os.environ.get("OPENAI_API_KEY", "")
        self.llm = ChatOpenAI(
            model="gpt-5",
            api_key=api_key,
            max_completion_tokens=2048
        )
        
        self.schema = """
        Database Schema:
        
        Table: students
        - student_id (INT, PRIMARY KEY)
        - name (VARCHAR)
        - age (INT)
        - major (VARCHAR)
        - gpa (DECIMAL)
        
        Table: courses
        - course_id (INT, PRIMARY KEY)
        - course_name (VARCHAR)
        - department (VARCHAR)
        - credits (INT)
        
        Table: enrollments
        - enrollment_id (INT, PRIMARY KEY)
        - student_id (INT, FOREIGN KEY -> students.student_id)
        - course_id (INT, FOREIGN KEY -> courses.course_id)
        - grade (VARCHAR)
        - semester (VARCHAR)
        
        Table: employees
        - employee_id (INT, PRIMARY KEY)
        - name (VARCHAR)
        - department (VARCHAR)
        - salary (DECIMAL)
        - hire_date (DATE)
        
        Table: departments
        - department_id (INT, PRIMARY KEY)
        - department_name (VARCHAR)
        - budget (DECIMAL)
        """
        
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """You are an expert SQL query generator. Convert natural language questions into SQL queries.
            
{schema}

Important instructions:
1. Generate only valid PostgreSQL SQL queries
2. Return ONLY the SQL query without any explanation or formatting
3. Do not include markdown code blocks or any other text
4. Use proper table and column names from the schema
5. Make reasonable assumptions if the query is ambiguous
6. Use standard SQL syntax (SELECT, FROM, WHERE, JOIN, GROUP BY, ORDER BY, etc.)
            """),
            ("user", "{question}")
        ])
    
    def convert(self, natural_language_query):
        """Convert natural language to SQL query."""
        try:
            chain = self.prompt_template | self.llm
            
            response = chain.invoke({
                "schema": self.schema,
                "question": natural_language_query
            })
            
            content = response.content
            sql_query = content.strip() if isinstance(content, str) else str(content).strip()
            
            sql_query = sql_query.replace('```sql', '').replace('```', '').strip()
            
            if not sql_query.upper().startswith('SELECT'):
                lines = sql_query.split('\n')
                for line in lines:
                    if line.strip().upper().startswith('SELECT'):
                        sql_query = '\n'.join(lines[lines.index(line):])
                        break
            
            return sql_query
        
        except Exception as e:
            raise Exception(f"Error converting natural language to SQL: {str(e)}")
