import sqlite3
import os

# Create database folder if not exists
if not os.path.exists("database"):
    os.makedirs("database")

# Connect to database
conn = sqlite3.connect("database/student.db")
cursor = conn.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    phone TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Database and table created successfully.")