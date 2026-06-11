import sqlite3
from datetime import datetime

DB_PATH = "Database/danas_database.db"

def add_material(course_id, material_name, pdf_name, pdf_path):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    upload_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO materials (
            course_id, 
            material_name, 
            pdf_name, 
            pdf_path, 
            upload_date
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        course_id, 
        material_name, 
        pdf_name, 
        pdf_path, 
        upload_date
    ))

    conn.commit()
    conn.close()

def get_materials():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM materials")

    materials = cursor.fetchall()

    conn.close()
    return materials

def get_materials_by_id(material_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM materials WHERE material_id = ?", (material_id,))

    material = cursor.fetchone()

    conn.close()
    return material

def get_materials_by_course(course_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM materials WHERE course_id = ?", (course_id,))

    materials = cursor.fetchall()

    conn.close()
    return materials

def delete_material(material_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM materials WHERE material_id = ?", (material_id,))
    
    conn.commit()
    conn.close()

def get_material_count():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM materials")

    count = cursor.fetchone()[0]

    conn.close()
    return count

def get_latest_materials():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT pdf_name
        FROM materials
        ORDER BY material_id DESC
        LIMIT 1
    """)

    result = cursor.fetchall()

    conn.close()
    return result[0] if result else "No uploads found"
