# Python Database - Exercises


# Exercise:
#   - write a CRUD(create, read, update and delete) app to manage student data(sid, name, mark) in a SQLite DB 
#   - add search options to the app to allow user to search by sid, name, or mark range 

import sqlite3
from dataclasses import dataclass

@dataclass
class Student:
  name: str = 'N/A'
  mark: float = 0.0
  sid: int = 0

students = [
  Student('Alice', 88.5),
  Student('Bob', 72.0),
  Student('Cendy', 95.0)
]

conn = sqlite3.connect('students.db')
cur = conn.cursor()

# 1. Create table & insert sample data (Create)
cur.execute('''
CREATE TABLE IF NOT EXISTS students (
  sid INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  mark REAL NOT NULL
)
''')
cur.execute('DELETE FROM students')

for s in students:
  cur.execute('INSERT INTO students (name, mark) VALUES (?, ?)', (s.name, s.mark))
conn.commit()

# 2. Read all
cur.execute('SELECT * FROM students')
rows = cur.fetchall()
students_db = [Student(r[1], r[2], r[0]) for r in rows]
print('All:', students_db)

# 3. Search by SID, Name, and Mark Range
cur.execute('SELECT * FROM students WHERE sid = ?', (rows[0][0], ))
print('Search SID:', cur.fetchone())

cur.execute('SELECT * FROM students WHERE name LIKE ?', ('%Bo%', ))
print('Search Name:', cur.fetchall())

cur.execute('SELECT * FROM students WHERE mark >= ? AND mark <= ?', (80, 100))
print('Search Mark Range:', cur.fetchall())

# 4. Update & Delete
cur.execute('UPDATE students SET mark = ? WHERE sid = ?', (91.0, rows[0][0]))
cur.execute('DELETE FROM students WHERE sid = ?', (rows[2][0], ))
conn.commit()
print('Deleted rows:', cur.rowcount)

conn.close()