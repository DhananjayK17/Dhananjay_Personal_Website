from services.sms_service import send_sms_notification

# Sample visitor information
test_data = {
    "full_name": "Rahul Sharma",
    "email": "rahul@example.com",
    "organisation": "ABC Technologies",
    "contact_number": "0000000000",
    "purpose": "Professional Networking",
    "message": "I would like to connect with you regarding a technology project."
}

# Send simulated SMS
result = send_sms_notification(test_data)

if result:
    print("SMS notification generated successfully!")
    print("Check database/sms_notifications.txt")