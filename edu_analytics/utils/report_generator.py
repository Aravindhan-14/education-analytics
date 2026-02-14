from utils.db import get_db

def get_total_students():
    db = get_db()
    result = db.execute("SELECT COUNT(*) as total FROM students").fetchone()
    return result["total"]

def get_average_marks():
    db = get_db()
    result = db.execute("SELECT AVG(marks) as avg FROM students").fetchone()
    return result["avg"]
