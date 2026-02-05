from flask import Flask, render_template
from flask_cors import CORS
from config import Config
from models import db
from routes.auth import auth_bp
from routes.ingest import ingest_bp
from routes.analytics import analytics_bp

app = Flask(__name__)
CORS(app)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(auth_bp)
app.register_blueprint(ingest_bp)
app.register_blueprint(analytics_bp)

with app.app_context():
    db.create_all()

@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/student")
def student_page():
    return render_template("student.html")

@app.route("/teacher")
def teacher_page():
    return render_template("teacher.html")

@app.route("/advisor")
def advisor_page():
    return render_template("advisor.html")

if __name__ == "__main__":
    app.run(debug=True)
