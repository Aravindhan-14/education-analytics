from flask import Flask, render_template
from routes.student_routes import student_bp
from routes.course_routes import course_bp
from routes.report_routes import report_bp

app = Flask(__name__)

app.register_blueprint(student_bp)
app.register_blueprint(course_bp)
app.register_blueprint(report_bp)

@app.route('/')
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)
