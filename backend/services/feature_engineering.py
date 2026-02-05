from models import Attendance, Assignment

def compute_features(student_id):
    attendance = Attendance.query.filter_by(student_id=student_id).all()
    assignments = Assignment.query.filter_by(student_id=student_id).all()

    attendance_rate = sum(a.attended for a in attendance) / max(len(attendance), 1)
    grade_avg = sum(a.grade / a.max_grade for a in assignments) / max(len(assignments), 1)

    return attendance_rate, grade_avg
