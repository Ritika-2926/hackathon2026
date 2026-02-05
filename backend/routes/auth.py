from flask import Blueprint, request, jsonify
from models import User

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    user = User.query.filter_by(email=email, password=password).first()
    if not user:
        return jsonify({"error": "Incorrect credentials"}), 401

    return jsonify({"message": "Login successful", "role": user.role, "name": user.name})
