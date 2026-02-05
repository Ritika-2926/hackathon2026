from app import app, db
from models import User, Student

# Make sure you are in app context
with app.app_context():
    # Delete all old users (optional)
    # db.drop_all()
    # db.create_all()

    # Create test users
    test_users = [
        {"name": "Alice Student", "email": "alice@student.com", "password": "alice123", "role": "student"},
        {"name": "Bob Teacher", "email": "bob@teacher.com", "password": "bob123", "role": "teacher"},
        {"name": "Carol Advisor", "email": "carol@advisor.com", "password": "carol123", "role": "advisor"},
    ]

    for u in test_users:
        if not User.query.filter_by(email=u['email']).first():
            user = User(name=u['name'], email=u['email'], password=u['password'], role=u['role'])
            db.session.add(user)
            db.session.commit()

            # If student, create Student record too
            if u['role'] == "student":
                student = Student(user_id=user.id, name=user.name, email=user.email, advisor_email="carol@advisor.com")
                db.session.add(student)
                db.session.commit()

    print("Test users created")
