from email_alerts import send_email_alert


to_email = "hackathon20262029@gmail.com"  
student_name = "Test Student"
risk_score = 0.75


send_email_alert(to_email, student_name, risk_score)
