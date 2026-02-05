from flask import Blueprint, request, jsonify
from models import db, User, Student, Attendance, Assignment
from datetime import datetime
from utils.email_alerts import send_email_alert

ingest_bp = Blueprint("ingest_bp", __name__)
RISK_THRESHOLD = 0.5
ALERT_EMAIL = "hackathon20262029@gmail.com" 


def calculate_risk(student):
    attendance_records = Attendance.query.filter_by(student_id=student.id).all()
    total_days = len(attendance_records) if attendance_records else 1
    present_days = sum(1 for a in attendance_records if a.status == "Present")
    attendance_score = present_days / total_days

    assignment_records = Assignment.query.filter_by(student_id=student.id).all()
    total_assignments = len(assignment_records) if assignment_records else 1
    avg_marks = sum(a.marks for a in assignment_records) / total_assignments

    risk_score = 1 - ((attendance_score + (avg_marks / 100)) / 2)
    return round(risk_score, 2)


@ingest_bp.route("/add_student", methods=["POST"])
def add_student():
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already exists"}), 400

    user = User(name=name, email=email, password=password, role="student")
    db.session.add(user)
    db.session.commit()

    student = Student(user_id=user.id, name=name, email=email)
    db.session.add(student)
    db.session.commit()

    return jsonify({"message": "Student added successfully"})


@ingest_bp.route("/students", methods=["GET"])
def get_students():
    students = Student.query.all()
    return jsonify([{"id": s.id, "name": s.name, "email": s.email} for s in students])


@ingest_bp.route("/student/<int:student_id>", methods=["GET"])
def student_details(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({"error": "Student not found"}), 404

    attendance_records = Attendance.query.filter_by(student_id=student.id).all()
    assignment_records = Assignment.query.filter_by(student_id=student.id).all()
    risk_score = calculate_risk(student)


    if risk_score > RISK_THRESHOLD:
        send_email_alert(ALERT_EMAIL, student.name, student.email, risk_score)

    return jsonify({
        "id": student.id,
        "name": student.name,
        "email": student.email,
        "attendance": [{"date": a.date.strftime("%Y-%m-%d"), "status": a.status} for a in attendance_records],
        "assignments": [{"title": a.title, "marks": a.marks} for a in assignment_records],
        "risk_score": risk_score
    })

@ingest_bp.route("/attendance", methods=["POST"])
def mark_attendance():
    data = request.get_json()
    student_id = data.get("student_id")
    date_obj = datetime.strptime(data.get("date"), "%Y-%m-%d").date()
    status = data.get("status")

    att = Attendance.query.filter_by(student_id=student_id, date=date_obj).first()
    if att:
        att.status = status
    else:
        att = Attendance(student_id=student_id, date=date_obj, status=status)
        db.session.add(att)
    db.session.commit()


    student = Student.query.get(student_id)
    risk_score = calculate_risk(student)
    if risk_score > RISK_THRESHOLD:
        send_email_alert(ALERT_EMAIL, student.name, student.email, risk_score)

    return jsonify({"message": "Attendance saved"})


@ingest_bp.route("/assignment", methods=["POST"])
def add_assignment():
    data = request.get_json()
    student_id = data.get("student_id")
    title = data.get("title")
    marks = float(data.get("marks"))

    assignment = Assignment(student_id=student_id, title=title, marks=marks)
    db.session.add(assignment)
    db.session.commit()

    student = Student.query.get(student_id)
    risk_score = calculate_risk(student)
    if risk_score > RISK_THRESHOLD:
        send_email_alert(ALERT_EMAIL, student.name, student.email, risk_score)

    return jsonify({"message": "Assignment added"})
