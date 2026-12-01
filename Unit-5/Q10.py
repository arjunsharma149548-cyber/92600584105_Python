# Q10. Retrieve database records using fetchone(), fetchmany() and fetchall()
# Uses SQLite, included with Python.

import sqlite3

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

cursor.execute("CREATE TABLE students (id INTEGER, name TEXT, marks INTEGER)")
cursor.executemany(
    "INSERT INTO students VALUES (?, ?, ?)",
    [(1, "Aman", 85), (2, "Riya", 92), (3, "Karan", 78),
     (4, "Neha", 88), (5, "Dev", 81)]
)
connection.commit()

cursor.execute("SELECT * FROM students ORDER BY id")

print("fetchone():")
print(cursor.fetchone())

print("\\nfetchmany(2):")
print(cursor.fetchmany(2))

print("\\nfetchall():")
print(cursor.fetchall())

connection.close()
