from flask import Blueprint, jsonify
from models import Student, Attendance, Assignment

alerts_bp = Blueprint("alerts_bp", __name__)

@alerts_bp.route("/alerts", methods=["GET"])
def get_alerts():
    students = Student.query.all()
    alerts = []

    for student in students:
        attendance_records = Attendance.query.filter_by(student_id=student.id).all()
        total_days = len(attendance_records) if attendance_records else 1
        present_days = sum(1 for a in attendance_records if a.status == "Present")
        attendance_score = present_days / total_days


        assignment_records = Assignment.query.filter_by(student_id=student.id).all()
        total_assignments = len(assignment_records) if assignment_records else 1
        avg_marks = sum(a.marks for a in assignment_records) / total_assignments if total_assignments > 0 else 0

       
        risk_score = 1 - ((attendance_score + (avg_marks / 100)) / 2)
        if risk_score > 0.5:  
            alerts.append({
                "student_id": student.id,
                "name": student.name,
                "email": student.email,
                "risk_score": round(risk_score, 2)
            })

    return jsonify(alerts)
