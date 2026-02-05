import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SENDER_EMAIL = "hackathon20262029@gmail.com"
SENDER_PASSWORD = "tdkp lpmc feim rijy"  # use app password if 2FA enabled

def send_email_alert(to_email, student_name, student_email, risk_score):
    if not all([to_email, student_name, student_email]):
        print("Missing info for email, skipping")
        return

    subject = f"Student at Risk: {student_name}"
    body = f"""
Dear Advisor,

Student {student_name} ({student_email}) has a risk score of {risk_score}.
Please take necessary action.

Regards,
Student Monitoring System
"""

    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        print(f"Email sent to {to_email} for student {student_name}")
    except Exception as e:
        print("Failed to send email:", e)
