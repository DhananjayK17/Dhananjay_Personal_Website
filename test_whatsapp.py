from services.whatsapp_service import send_whatsapp_notification

try:

    response = send_whatsapp_notification(
        "Hello from Dhananjay's Personal Website!"
    )

    print("\nWHATSAPP API RESPONSE:")
    print(response)

    print("\nWhatsApp message request successful!")

except Exception as error:

    print("\nWHATSAPP NOTIFICATION FAILED:")
    print(error)