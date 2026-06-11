import sqlite3

DB_PATH = "Database/danas_database.db"

def add_course(name, code):
    conn = sqlite3.connect(DB_PATH)

    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM courses WHERE course_name = ?", (name,))
        
        name_exists = cursor.fetchone()

        cursor.execute(
            "SELECT * FROM courses WHERE course_code = ?", (code,)) 
        
        code_exists = cursor.fetchone()

        if name_exists and code_exists:
            raise Exception(
                "Course name and code already exist.")
        
        if name_exists:
            raise Exception(
                "Course name already exists.")
        
        if code_exists:
            raise Exception(
                "Course code already exists.")
        
        cursor.execute(
            "INSERT INTO courses (course_name, course_code) VALUES (?, ?)", (name, code))
        
        conn.commit()
             
    finally:
        conn.close()

def get_courses():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM courses")

    courses = cursor.fetchall()
    conn.close()
    return courses

def update_course(course_id, name, code):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("UPDATE courses SET course_name = ?, course_code = ? WHERE course_id = ?", (name, code, course_id))
    conn.commit()
    conn.close()

def delete_course(course_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM courses WHERE course_id = ?", (course_id,))
    
    conn.commit()
    conn.close()

def get_course_count():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM courses")

    count = cursor.fetchone()[0]

    conn.close()
    return count