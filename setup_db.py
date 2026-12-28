import sqlite3

conn = sqlite3.connect("student.db")
conn.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)")
conn.commit()
conn.close()