# Q9. Connect Python with a database and execute SQL queries
# Uses SQLite, which is included with Python. No extra installation needed.

import sqlite3

connection = sqlite3.connect("college.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    marks INTEGER
)
""")

# Clear sample rows so the program gives the same output each time.
cursor.execute("DELETE FROM students")

cursor.executemany(
    "INSERT INTO students (id, name, marks) VALUES (?, ?, ?)",
    [(1, "Aman", 85), (2, "Riya", 92), (3, "Karan", 78)]
)
connection.commit()

print("All student records:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

print("\\nStudents with marks above 80:")
cursor.execute("SELECT name, marks FROM students WHERE marks > ?", (80,))
for row in cursor.fetchall():
    print(row)

connection.close()
