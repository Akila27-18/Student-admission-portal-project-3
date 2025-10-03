from flask_mail import Mail, Message
import requests
import urllib.parse

# ---------------- Email Config ----------------
EMAIL_CONFIG = {
    'MAIL_SERVER': 'smtp.gmail.com',
    'MAIL_PORT': 587,
    'MAIL_USE_TLS': True,
    'MAIL_USERNAME': 'akila271819@gmail.com',       # Replace with your Gmail
    'MAIL_PASSWORD': 'jqkb jgvi iobd hwrb'          # Gmail App Password
}

mail = Mail()

def send_email(app, recipient, subject, body):
    """
    Send email using Flask-Mail
    """
    mail.init_app(app)
    msg = Message(subject, sender=EMAIL_CONFIG['MAIL_USERNAME'], recipients=[recipient])
    msg.body = body
    try:
        mail.send(msg)
        print(f"Email sent to {recipient}")
    except Exception as e:
        print(f"Error sending email: {e}")

# ---------------- SMS Config (2Factor.in Free API) ----------------
SMS_API_KEY = "526842a0-a080-11f0-b922-0200cd936042"

def send_sms(phone, message):
    """
    Send SMS using 2Factor.in free API
    """
    if not phone.startswith("+"):
        phone = "+91" + phone  # Add India country code

    encoded_msg = urllib.parse.quote(message)
    url = f"https://2factor.in/API/V1/{SMS_API_KEY}/SMS/{phone}/{encoded_msg}"

    try:
        response = requests.get(url)
        resp_json = response.json()
        print("2Factor Response:", resp_json)  # <-- Debug log

        status = resp_json.get("Status")
        if status == "Success":
            print(f"SMS sent successfully to {phone}. Details: {resp_json.get('Details')}")
        else:
            print(f"Failed to send SMS to {phone}. Response: {resp_json}")
    except Exception as e:
        print(f"Error sending SMS to {phone}: {e}")