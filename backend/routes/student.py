from flask import Blueprint, request, jsonify
from models import db, User

student_bp = Blueprint('student_bp', __name__)

@student_bp.route("/add_student", methods=["POST"])
def add_student():
    data = request.json
    email = data.get("email")
    password = data.get("password")
    
    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    # Check if user exists
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "User already exists"}), 400

    new_student = User(email=email, password=password, role="student")
    db.session.add(new_student)
    db.session.commit()

    return jsonify({"message": "Student added successfully!"})
