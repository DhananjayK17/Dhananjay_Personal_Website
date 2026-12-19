from services.email_service import send_contact_notification


# Sample visitor information
test_submission = {
    "full_name": "Rahul Sharma",
    "email": "rahul@example.com",
    "organisation": "ABC Technologies",
    "contact_number": "0000000000",
    "purpose": "Professional Networking",
    "message": "I would like to connect with you regarding a professional opportunity."
}


# Send test email
try:
    result = send_contact_notification(test_submission)

    if result:
        print("SUCCESS: Email notification sent!")

except Exception as error:
    print("ERROR: Email notification failed.")
    print("Reason:", error)