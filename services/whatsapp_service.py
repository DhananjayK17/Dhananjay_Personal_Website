import os
import requests
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()


def send_whatsapp_notification(message_text):

    access_token = os.getenv("WHATSAPP_ACCESS_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    recipient_number = os.getenv("WHATSAPP_RECIPIENT_NUMBER")
    api_version = os.getenv("WHATSAPP_API_VERSION")

    # Validate configuration
    if not all([
        access_token,
        phone_number_id,
        recipient_number,
        api_version
    ]):
        raise ValueError(
            "WhatsApp configuration is incomplete. Check your .env file."
        )

    # Meta WhatsApp Cloud API endpoint
    url = (
        f"https://graph.facebook.com/"
        f"{api_version}/{phone_number_id}/messages"
    )

    # API authentication
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    # Send approved Hello World template
    payload = {
        "messaging_product": "whatsapp",
        "to": recipient_number,
        "type": "template",
        "template": {
            "name": "hello_world",
            "language": {
                "code": "en_US"
            }
        }
    }

    # Send API request
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=30
    )

    # Handle API errors
    if not response.ok:
        raise Exception(
            f"WhatsApp API Error: {response.text}"
        )

    return response.json()