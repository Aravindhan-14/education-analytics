from utils.db import get_db

def get_all_students():
    db = get_db()
    return db.execute("SELECT * FROM students").fetchall()

def insert_student(name, age, course, marks):
    db = get_db()
    db.execute(
        "INSERT INTO students(name,age,course,marks) VALUES(?,?,?,?)",
        (name, age, course, marks)
    )
    db.commit()
