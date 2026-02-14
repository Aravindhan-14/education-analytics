from flask import Blueprint, render_template
from models.report_model import get_report

report_bp = Blueprint("report", __name__)

@report_bp.route("/reports")
def reports():

    data = get_report()

    return render_template("reports.html", report=data)
