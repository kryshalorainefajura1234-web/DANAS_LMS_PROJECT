import sqlite3

conn = sqlite3.connect("Database/danas_database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL,
    course_code TEXT UNIQUE NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS materials(
    material_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER,
    material_name TEXT,
    pdf_name TEXT,
    pdf_path TEXT,
    upload_date TEXT
)
""")

conn.commit()
conn.close()

print("Database Ready!")
