from flask import Blueprint, render_template, request, redirect
from models.student_model import get_all_students, insert_student

student_bp = Blueprint("student", __name__)

@student_bp.route("/students")
def students():
    data = get_all_students()
    return render_template("students.html", students=data)

@student_bp.route("/add_student", methods=["GET","POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        course = request.form["course"]
        marks = request.form["marks"]

        insert_student(name, age, course, marks)

        return redirect("/students")

    return render_template("add_student.html")
