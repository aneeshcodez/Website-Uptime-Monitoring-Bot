
import os
import smtplib
from dotenv import load_dotenv
from email.message import EmailMessage

load_dotenv()

sender_email = os.getenv("EMAIL_ADDRESS")
sender_password = os.getenv("EMAIL_PASSWORD")


def connect_to_email_server():
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)

        return server

    except Exception as e:
        print(f"Email connection failed: {e}")
        return None


def make_alert(msg_text, receiver_email):
    server = connect_to_email_server()

    if server is None:
        return

    try:
        email = EmailMessage()

        email["From"] = sender_email
        email["To"] = receiver_email
        email["Subject"] = "Website Monitoring Alert"

        email.set_content(msg_text)

        server.send_message(email)

        print(f"Email successfully sent to {receiver_email}")

    except Exception as e:
        print(f"Email sending failed: {e}")

    finally:
        server.quit()


