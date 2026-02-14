from utils.report_generator import get_total_students, get_average_marks

def get_report():
    return {
        "total": get_total_students(),
        "average": get_average_marks()
    }
