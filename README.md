# Natural Language to SQL and Relational Algebra Converter

A web application that converts natural language queries into SQL queries and then translates them into Relational Algebra expressions using a rule-based pattern matching system. Works completely offline without any API dependencies.

## Features

- Convert natural language questions into valid SQL queries
- Automatically translate SQL queries into Relational Algebra notation
- Clean, simple web interface with two pages:
  - Home page with examples and database schema information
  - Conversion interface with dual output displays
- Sample PostgreSQL database with test data
- Support for common SQL operations: SELECT, WHERE, JOIN, GROUP BY, ORDER BY

## Project Structure

```
.
├── backend/
│   ├── app.py                        # Flask application with /convert API
│   ├── nl_to_sql_offline.py          # Offline natural language to SQL converter (rule-based)
│   ├── sql_to_relational_algebra.py  # SQL to Relational Algebra converter
│   └── setup_database.py             # Database initialization script
├── frontend/
│   ├── index.html                    # Home page
│   ├── convert.html                  # Conversion interface
│   ├── style.css                     # Styling
│   └── script.js                     # Frontend logic
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.11+
- PostgreSQL database (automatically configured in Replit)

### Installation

1. **Install Dependencies**

   All dependencies are already installed via the project configuration:
   - Flask
   - Flask-CORS
   - SQLParse
   - psycopg2-binary

2. **Initialize the Database**

   The sample database has been created with the following tables:
   - `students` (student_id, name, age, major, gpa)
   - `courses` (course_id, course_name, department, credits)
   - `enrollments` (enrollment_id, student_id, course_id, grade, semester)
   - `employees` (employee_id, name, department, salary, hire_date)
   - `departments` (department_id, department_name, budget)

   To recreate the database if needed:
   ```bash
   cd backend
   python setup_database.py
   ```

## Running the Application

1. **Start the Flask Server**

   ```bash
   cd backend
   python app.py
   ```

   The server will run on `http://0.0.0.0:5000`

2. **Access the Application**

   Open your browser and navigate to the application URL. You'll see:
   - Home page with project information and examples
   - Click "Start Converting" to go to the conversion interface

## Usage

1. Go to the conversion interface
2. Type a natural language query in the input box, for example:
   - "Show me all students studying Computer Science"
   - "Find employees with salary greater than 70000"
   - "Get all students who have a GPA above 3.5"
3. Click the "Convert" button
4. View the generated SQL query and Relational Algebra expression
5. Use the copy buttons to copy the results to clipboard

## API Endpoint

### POST /convert

Converts a natural language query to SQL and Relational Algebra.

**Request Body:**
```json
{
  "query": "Show me all students studying Computer Science"
}
```

**Response:**
```json
{
  "success": true,
  "sql": "SELECT * FROM students WHERE major = 'Computer Science';",
  "relational_algebra": "σ_{major = 'Computer Science'}(students)"
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "Error message"
}
```

## Relational Algebra Symbols

- **π** (Pi) - Projection (SELECT columns)
- **σ** (Sigma) - Selection (WHERE condition)
- **⨝** (Bowtie) - Join
- **×** (Times) - Cartesian Product
- **γ** (Gamma) - Grouping (GROUP BY)
- **τ** (Tau) - Ordering (ORDER BY)

## Technologies Used

### Backend
- Python 3.11
- Flask (web framework)
- Rule-based pattern matching (for NLP to SQL conversion)
- SQLParse (SQL parsing)
- PostgreSQL (database)
- psycopg2 (PostgreSQL adapter)

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript
- Fetch API

## Notes

- The application uses a **rule-based pattern matching system** for natural language to SQL conversion
- Works **completely offline** - no API calls or external dependencies required
- SQL queries are generated based on keyword detection and pattern matching
- Supports common query patterns like "greater than", "less than", "students studying X", etc.
- The Relational Algebra converter supports common SQL operations (SELECT, WHERE, JOIN, GROUP BY, ORDER BY)
- The UI is intentionally simple and minimal as per requirements
- Perfect for running locally in VSCode or any Python environment
