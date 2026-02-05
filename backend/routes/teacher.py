from flask import Blueprint, request, jsonify
from models import db, Student, Attendance, Assignment, User
from datetime import datetime

teacher_bp = Blueprint("teacher_bp", __name__)

# Get all students
@teacher_bp.route("/students", methods=["GET"])
def get_students():
    students = Student.query.all()
    result = [{"id": s.id, "name": s.name, "email": s.email} for s in students]
    return jsonify(result)

# Mark attendance for a student
@teacher_bp.route("/attendance", methods=["POST"])
def mark_attendance():
    data = request.json
    student_id = data.get("student_id")
    date_str = data.get("date")  # "YYYY-MM-DD"
    status = data.get("status")  # Present or Absent
    
    date = datetime.strptime(date_str, "%Y-%m-%d").date()
    
    # Check if already exists
    existing = Attendance.query.filter_by(student_id=student_id, date=date).first()
    if existing:
        existing.status = status
    else:
        new_att = Attendance(student_id=student_id, date=date, status=status)
        db.session.add(new_att)
    db.session.commit()
    return jsonify({"message": "Attendance saved"})

# Add assignment marks
@teacher_bp.route("/assignment", methods=["POST"])
def add_assignment():
    data = request.json
    student_id = data.get("student_id")
    title = data.get("title")
    marks = float(data.get("marks"))
    
    assignment = Assignment(student_id=student_id, title=title, marks=marks)
    db.session.add(assignment)
    db.session.commit()
    return jsonify({"message": "Assignment saved"})

# Get student details with attendance and assignments
@teacher_bp.route("/student/<int:student_id>", methods=["GET"])
def get_student_details(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    
    # Attendance summary
    attendance_records = Attendance.query.filter_by(student_id=student_id).all()
    attendance_list = [{"date": a.date.strftime("%Y-%m-%d"), "status": a.status} for a in attendance_records]
    
    # Assignment summary
    assignment_records = Assignment.query.filter_by(student_id=student_id).all()
    assignment_list = [{"title": a.title, "marks": a.marks} for a in assignment_records]
    
    # Risk factor calculation (simplest example)
    total_days = len(attendance_list) if attendance_list else 1
    present_days = sum(1 for a in attendance_list if a["status"]=="Present")
    attendance_score = present_days / total_days
    
    total_assignments = len(assignment_list) if assignment_list else 1
    avg_marks = sum(a["marks"] for a in assignment_list) / total_assignments
    
    # Simple risk calculation: low attendance or low marks = high risk
    risk_score = 1 - ((attendance_score + (avg_marks/100))/2)  # 0 = low risk, 1 = high risk
    
    return jsonify({
        "id": student.id,
        "name": student.name,
        "email": student.email,
        "attendance": attendance_list,
        "assignments": assignment_list,
        "risk_score": round(risk_score, 2)
    })
