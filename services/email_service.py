import os
import ssl
import smtplib

from dotenv import load_dotenv
from email.message import EmailMessage


# Load environment variables
load_dotenv()


def send_contact_notification(submission_data):

    sender_email = os.getenv("SENDER_EMAIL")
    receiver_email = os.getenv("RECEIVER_EMAIL")
    app_password = os.getenv("GMAIL_APP_PASSWORD")

    # Check credentials
    if not sender_email or not receiver_email or not app_password:
        raise ValueError("Email configuration is incomplete. Check your .env file.")

    # Create email
    message = EmailMessage()

    message["Subject"] = "New Website Contact Form Submission"
    message["From"] = sender_email
    message["To"] = receiver_email

    message.set_content(
        f"""
Hello Dhananjay,

You have received a new contact form submission from your personal website.

VISITOR DETAILS
----------------------------

Full Name: {submission_data.get("full_name", "")}

Email: {submission_data.get("email", "")}

Organisation: {submission_data.get("organisation", "")}

Contact Number: {submission_data.get("contact_number", "")}

Purpose: {submission_data.get("purpose", "")}

Message:
{submission_data.get("message", "")}

----------------------------

This is an automated notification from your personal website.

Regards,
Dhananjay Personal Website
"""
    )

    # Establish secure Gmail SMTP connection
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=context
    ) as server:

        server.login(sender_email, app_password)

        server.send_message(message)

    return True