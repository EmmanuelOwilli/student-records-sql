# Student Records Management System
## Overview
This project is a Student Records Management System built using Python and SQLite.  
The program demonstrates how Python can interact with a relational SQL database using SQL commands.
The software allows users to manage student records and courses through a menu-driven terminal application.
This project was created to fulfill the requirements of the SQL Relational Databases module.
# Development Environment
## Tools Used
- Visual Studio Code
- GitHub
- Git
- Python 3.13
- SQLite
## Programming Language
- Python
## Libraries
- sqlite3
# Useful Websites
- [Python Documentation](https://docs.python.org/3/?utm_source=chatgpt.com)
- [SQLite Documentation](https://www.sqlite.org/docs.html?utm_source=chatgpt.com)
- [Python sqlite3 Library Documentation](https://docs.python.org/3/library/sqlite3.html?utm_source=chatgpt.com)
- [W3Schools SQL Tutorial](https://www.w3schools.com/sql/?utm_source=chatgpt.com)
- [SQLite Tutorial](https://www.sqlitetutorial.net/?utm_source=chatgpt.com)
# Features
The program includes the following features:
- Create and use a relational database
- Create database tables
- Add courses
- Add students
- View student records
- Update student information
- Delete student records
- Perform JOIN queries between students and courses
- Menu-driven user interface
- Error handling for invalid numeric input
# Database Structure

## Courses Table
| Column Name | Data Type |
|---|---|
| course_id | INTEGER |
| course_name | TEXT |

## Students Table

| Column Name | Data Type |
|---|---|
| student_id | INTEGER |
| name | TEXT |
| age | INTEGER |
| course_id | INTEGER |
# SQL Concepts Demonstrated

This project demonstrates the following SQL concepts:

- CREATE TABLE
- INSERT INTO
- SELECT
- UPDATE
- DELETE
- JOIN
- PRIMARY KEY
- FOREIGN KEY
# How to Run the Program
1. Clone the repository:
```bash
git clone https://github.com/EmmanuelOwilli/student-records-sql
2. Open the project folder in Visual Studio Code
3. Open the terminal
4. Run the program:
```bash
py main.py
# Example Program Flow
1. Add a course
2. Add a student
3. View student records
4. Update student information
5. Delete student information
6. View students with their courses using JOIN queries
# Future Work
Possible future improvements include:
- Add a graphical user interface (GUI)
- Add student grades
- Add search functionality
- Add aggregate SQL functions
- Export data to files
- Convert the project into a web application using Flask
# Video Demonstration
Add your video link here after recording your presentation.
Example:
``` text
https://www.loom.com/share/3c201d527b5f467f8d7ad5b506875961
# Author
Emmanuel Owilli
# Reflection

This project helped me learn how relational databases work and how Python can interact with SQLite databases using SQL commands.
I learned how to:
- Create and manage relational database tables
- Use SQL queries inside Python
- Perform CRUD operations
- Create relationships between tables using foreign keys
- Perform JOIN queries between related tables
- Build a menu-driven database application

One challenge I faced was understanding how foreign keys and course IDs work together. I also learned the importance of error handling and proper code organization.

Overall, this project improved my understanding of SQL relational databases and database programming with Python.