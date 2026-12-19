from pathlib import Path
from datetime import datetime


def send_sms_notification(submission_data):

    # Project database directory
    database_folder = Path(__file__).resolve().parent.parent / "database"

    database_folder.mkdir(exist_ok=True)

    # SMS log file
    sms_file = database_folder / "sms_notifications.txt"

    # Generate SMS content
    sms_message = f"""
========================================
       NEW WEBSITE ENQUIRY
========================================

Date: {datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")}

Name: {submission_data["full_name"]}
Email: {submission_data["email"]}
Organisation: {submission_data["organisation"] or "Not provided"}
Contact: {submission_data["contact_number"] or "Not provided"}
Purpose: {submission_data["purpose"]}

Message:
{submission_data["message"]}

========================================
"""

    # Save notification
    with open(sms_file, "a", encoding="utf-8") as file:
        file.write(sms_message)

    return True