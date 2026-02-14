from flask import Blueprint, render_template, request, redirect
from models.course_model import get_courses, insert_course

course_bp = Blueprint("course", __name__)

@course_bp.route("/courses")
def courses():
    data = get_courses()
    return render_template("courses.html", courses=data)

@course_bp.route("/add_course", methods=["GET","POST"])
def add_course():

    if request.method == "POST":

        course = request.form["course"]
        faculty = request.form["faculty"]

        insert_course(course, faculty)

        return redirect("/courses")

    return render_template("add_course.html")
