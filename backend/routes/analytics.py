from flask import Blueprint, jsonify
from models import Student, Attendance, Assignment
from routes.ingest import calculate_risk, RISK_THRESHOLD

analytics_bp = Blueprint("analytics_bp", __name__)

@analytics_bp.route("/advisor/at_risk_students", methods=["GET"])
def get_risk_students():
    students = Student.query.all()
    risk_students = []

    for student in students:
        risk_score = calculate_risk(student)
        if risk_score > RISK_THRESHOLD:
            risk_students.append({
                "id": student.id,
                "name": student.name,
                "email": student.email,
                "risk_score": risk_score
            })

    return jsonify(risk_students)
