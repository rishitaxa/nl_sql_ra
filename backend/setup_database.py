import os
import psycopg2


def setup_sample_database():
    """Create sample tables and insert test data."""
    try:
        conn = psycopg2.connect(os.environ.get("DATABASE_URL"))
        cursor = conn.cursor()
        
        cursor.execute("DROP TABLE IF EXISTS enrollments CASCADE;")
        cursor.execute("DROP TABLE IF EXISTS students CASCADE;")
        cursor.execute("DROP TABLE IF EXISTS courses CASCADE;")
        cursor.execute("DROP TABLE IF EXISTS employees CASCADE;")
        cursor.execute("DROP TABLE IF EXISTS departments CASCADE;")
        
        cursor.execute("""
            CREATE TABLE students (
                student_id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                age INT,
                major VARCHAR(50),
                gpa DECIMAL(3, 2)
            );
        """)
        
        cursor.execute("""
            CREATE TABLE courses (
                course_id SERIAL PRIMARY KEY,
                course_name VARCHAR(100),
                department VARCHAR(50),
                credits INT
            );
        """)
        
        cursor.execute("""
            CREATE TABLE enrollments (
                enrollment_id SERIAL PRIMARY KEY,
                student_id INT REFERENCES students(student_id),
                course_id INT REFERENCES courses(course_id),
                grade VARCHAR(2),
                semester VARCHAR(20)
            );
        """)
        
        cursor.execute("""
            CREATE TABLE employees (
                employee_id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                department VARCHAR(50),
                salary DECIMAL(10, 2),
                hire_date DATE
            );
        """)
        
        cursor.execute("""
            CREATE TABLE departments (
                department_id SERIAL PRIMARY KEY,
                department_name VARCHAR(100),
                budget DECIMAL(12, 2)
            );
        """)
        
        cursor.execute("""
            INSERT INTO students (name, age, major, gpa) VALUES
            ('Alice Johnson', 20, 'Computer Science', 3.8),
            ('Bob Smith', 22, 'Mathematics', 3.5),
            ('Carol Davis', 21, 'Physics', 3.9),
            ('David Brown', 23, 'Computer Science', 3.2),
            ('Emma Wilson', 20, 'Mathematics', 3.7);
        """)
        
        cursor.execute("""
            INSERT INTO courses (course_name, department, credits) VALUES
            ('Database Systems', 'Computer Science', 3),
            ('Calculus I', 'Mathematics', 4),
            ('Quantum Physics', 'Physics', 4),
            ('Data Structures', 'Computer Science', 3),
            ('Linear Algebra', 'Mathematics', 3);
        """)
        
        cursor.execute("""
            INSERT INTO enrollments (student_id, course_id, grade, semester) VALUES
            (1, 1, 'A', 'Fall 2024'),
            (1, 4, 'A', 'Fall 2024'),
            (2, 2, 'B', 'Fall 2024'),
            (2, 5, 'A', 'Fall 2024'),
            (3, 3, 'A', 'Fall 2024'),
            (4, 1, 'C', 'Fall 2024'),
            (5, 2, 'B', 'Fall 2024');
        """)
        
        cursor.execute("""
            INSERT INTO employees (name, department, salary, hire_date) VALUES
            ('John Anderson', 'Engineering', 75000, '2020-01-15'),
            ('Sarah Martinez', 'Marketing', 65000, '2021-03-20'),
            ('Michael Lee', 'Engineering', 85000, '2019-06-10'),
            ('Jennifer Taylor', 'HR', 60000, '2022-02-01'),
            ('Robert Garcia', 'Engineering', 90000, '2018-11-05');
        """)
        
        cursor.execute("""
            INSERT INTO departments (department_name, budget) VALUES
            ('Engineering', 500000),
            ('Marketing', 250000),
            ('HR', 150000),
            ('Sales', 300000);
        """)
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("Sample database created successfully!")
        
    except Exception as e:
        print(f"Error setting up database: {e}")


if __name__ == "__main__":
    setup_sample_database()
