from utils.db import get_db

def get_courses():
    db = get_db()
    return db.execute("SELECT * FROM courses").fetchall()

def insert_course(course, faculty):
    db = get_db()
    db.execute(
        "INSERT INTO courses(course_name,faculty) VALUES(?,?)",
        (course, faculty)
    )
    db.commit()
