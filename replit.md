# Natural Language to SQL and Relational Algebra Converter

## Project Overview

This is a web application that converts natural language queries into SQL queries and then translates them into Relational Algebra expressions. The application uses a rule-based pattern matching system for natural language understanding (works completely offline without API dependencies) and a custom parser for SQL-to-Relational Algebra conversion.

**Created:** October 15, 2025
**Status:** MVP Complete

## Purpose and Goals

- Allow users to convert everyday questions into SQL queries without knowing SQL syntax
- Automatically translate SQL queries into Relational Algebra notation for educational purposes
- Provide a clean, simple interface with minimal design
- Support common SQL operations: SELECT, WHERE, JOIN, GROUP BY, ORDER BY

## Current State

The application is fully functional with:
- Backend API endpoint for query conversion
- Frontend with home page and conversion interface
- Sample PostgreSQL database with test data
- Working natural language to SQL conversion using rule-based pattern matching (offline)
- Working SQL to Relational Algebra conversion

## Recent Changes

**October 15, 2025:**
- Initial project setup with Python 3.11 and Flask
- Created backend API with `/convert` endpoint
- Implemented offline NLP-to-SQL converter using rule-based pattern matching (no API dependencies)
- Built rule-based SQL-to-Relational Algebra converter
- Set up PostgreSQL database with sample tables (students, courses, enrollments, employees, departments)
- Created two-page frontend (home and conversion interface) using vanilla HTML/CSS/JS
- Configured Flask workflow to run on port 5000
- Added comprehensive README with setup and usage instructions
- Removed OpenAI/LangChain dependencies to enable completely offline operation

## Project Architecture

### Backend (`/backend`)

**app.py** - Flask application
- Serves static frontend files
- Provides `/convert` POST endpoint
- Integrates NLP and algebra converters

**nl_to_sql_offline.py** - Natural Language to SQL Converter
- Uses rule-based pattern matching (no API required)
- Contains database schema and keyword mappings
- Converts natural language to PostgreSQL queries offline

**sql_to_relational_algebra.py** - SQL to Relational Algebra Converter
- Uses sqlparse for SQL parsing
- Rule-based conversion logic
- Supports: SELECT (π), WHERE (σ), JOIN (⨝), GROUP BY (γ), ORDER BY (τ)

**setup_database.py** - Database initialization
- Creates sample tables
- Inserts test data
- Can be run to reset database

### Frontend (`/frontend`)

**index.html** - Home page
- Project description
- Example queries
- Database schema information
- "Start Converting" button

**convert.html** - Conversion interface
- Query input textarea
- Convert button
- Dual output sections for SQL and Relational Algebra
- Copy buttons
- Symbol reference guide

**style.css** - Styling
- Clean, minimal design
- Gradient header
- Responsive grid layouts
- No animations as requested

**script.js** - Frontend logic
- Fetch API for backend communication
- Error handling
- Copy to clipboard functionality

### Database Schema

PostgreSQL database with 5 tables:
1. **students** - student_id, name, age, major, gpa
2. **courses** - course_id, course_name, department, credits
3. **enrollments** - enrollment_id, student_id, course_id, grade, semester
4. **employees** - employee_id, name, department, salary, hire_date
5. **departments** - department_id, department_name, budget

## Dependencies

### Backend
- Flask - Web framework
- Flask-CORS - Cross-origin resource sharing
- Rule-based pattern matching - Offline NLP system
- SQLParse - SQL parsing library
- psycopg2-binary - PostgreSQL adapter

### Frontend
- Vanilla HTML5, CSS3, JavaScript (no frameworks)

## Environment Variables

- `DATABASE_URL` - PostgreSQL connection string
- `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE` - Database credentials

## User Preferences

None specified yet.

## Technical Decisions

1. **Python 3.11** - Latest stable Python version with good performance
2. **Flask** - Lightweight framework, perfect for simple API
3. **Rule-based Pattern Matching** - Offline NLP system, no API dependencies
4. **Rule-based Algebra Conversion** - Reliable parser for mathematical notation
5. **Vanilla JavaScript** - No frameworks as per requirements, keeps it simple
6. **PostgreSQL** - Replit-integrated database, easy to set up
7. **Port 5000** - Standard development port, required for Replit
8. **Offline-first design** - Can run completely locally in VSCode or any environment

## Known Issues

None identified yet.

## Future Enhancements (Not in MVP)

- Support for complex SQL operations (subqueries, UNION, nested joins)
- Query validation against actual database schema
- Query history feature
- Downloadable output formats
- Fine-tuning for domain-specific queries
