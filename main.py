"""
Author: Emmanuel Owilli
Project: Student Records Management System
Purpose:
This program demonstrates how Python interacts with a relational
SQLite database using SQL commands.
The software allows users to:
- Add courses
- Add students
- View student records
- Update student information
- Delete student records
- Perform JOIN queries between students and courses
Technologies Used:
- Python
- SQLite
- sqlite3 library
"""
# Import SQLite library
import sqlite3
# Connect to SQLite database
# The database file will be created automatically if it does not exist
conn = sqlite3.connect("database.db")
# Create a cursor object to execute SQL commands
cursor = conn.cursor()
# CREATE DATABASE TABLES
# Create the Courses table
cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
               
    course_name TEXT NOT NULL
)
""")
# Create the Students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course_id INTEGER,
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
)
""")
# Save changes to database
conn.commit()
# FUNCTION: ADD COURSE
def add_course(name):
    """
    Add a new course to the courses table.
    """
    cursor.execute(
        "INSERT INTO courses (course_name) VALUES (?)",
        (name,)
    )
    conn.commit()
    print("Course added successfully!")
# FUNCTION: ADD STUDENT
def add_student(name, age, course_id):
    """
    Add a new student to the students table.
    """
    cursor.execute(
        "INSERT INTO students (name, age, course_id) VALUES (?, ?, ?)",
        (name, age, course_id)
    )
    conn.commit()
    print("Student added successfully!")
# FUNCTION: VIEW STUDENTS
def view_students():
    """
    Retrieve and display all students from the database.
    """
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    print("\n--- Students ---")
    # Display each student record
    for row in rows:
        print(row)
# FUNCTION: UPDATE STUDENT
def update_student(student_id, new_name):
    """
    Update a student's name using their student ID.
    """
    cursor.execute(
        "UPDATE students SET name = ? WHERE student_id = ?",
        (new_name, student_id)
    )
    conn.commit()
    print("Student updated successfully!")
# FUNCTION: DELETE STUDENT
def delete_student(student_id):
    """
    Delete a student record from the database.
    """
    cursor.execute(
        "DELETE FROM students WHERE student_id = ?",
        (student_id,)
    )
    conn.commit()
    print("Student deleted successfully!")
# FUNCTION: DISPLAY STUDENTS WITH COURSES
def show_students_with_courses():
    """
    Perform a JOIN query between students and courses tables.
    """
    cursor.execute("""
    SELECT students.name, students.age, courses.course_name
    FROM students
    JOIN courses
    ON students.course_id = courses.course_id
    """)
    rows = cursor.fetchall()
    print("\n--- Students with Courses ---")
    # Display joined results
    for row in rows:
        print(f"Name: {row[0]}, Age: {row[1]}, Course: {row[2]}")
# FUNCTION: MENU SYSTEM
def menu():
    """
    Display the main menu and handle user choices.
    """
    while True:
        print("\n--- Student Records System ---")
        print("1. Add Course")
        print("2. Add Student")
        print("3. View Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. View Students with Courses")
        print("7. Exit")
        choice = input("Enter choice: ")
        # Add a new course
        if choice == "1":
            name = input("Enter course name: ")
            add_course(name)
        # Add a new student
        elif choice == "2":
            try:
                name = input("Enter student name: ")
                age = int(input("Enter age: "))
                print("Course IDs are numeric (example: 1 or 2)")
                course_id = int(input("Enter course ID: "))
                add_student(name, age, course_id)
            except ValueError:
                print("Invalid input. Please enter numbers where required.")
        # View all students
        elif choice == "3":
            view_students()
        # Update student information
        elif choice == "4":
            try:
                student_id = int(input("Enter student ID: "))
                new_name = input("Enter new name: ")
                update_student(student_id, new_name)
            except ValueError:
                print("Invalid student ID.")
        # Delete student
        elif choice == "5":
            try:
                student_id = int(input("Enter student ID to delete: "))
                delete_student(student_id)
            except ValueError:
                print("Invalid student ID.")
        # Show JOIN query results
        elif choice == "6":
            show_students_with_courses()
        # Exit the program
        elif choice == "7":
            print("Goodbye!")
            break
        # Invalid menu option
        else:
            print("Invalid choice. Try again.")
# MAIN PROGRAM
# Run the menu system
menu()
# Close database connection
conn.close()
