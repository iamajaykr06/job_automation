import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_TO = os.getenv("EMAIL_TO")


def send_email(new_jobs):
    if not new_jobs:
        return

    msg = EmailMessage()
    msg["Subject"] = f"{len(new_jobs)} New Python Jobs Found"
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = EMAIL_TO

    body = "New job listings:\n\n"
    for job in new_jobs:
        body += f"- {job['title']} ({job['company']})\n"
        body += f"  {job['link']}\n\n"

    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(msg)
