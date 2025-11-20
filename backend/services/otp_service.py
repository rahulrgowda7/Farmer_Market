import random
from datetime import datetime, timedelta

from flask import current_app
from twilio.rest import Client  # make sure twilio is installed
from extensions import db
from models.otp_log import OtpLog


def generate_otp(length: int = 6) -> str:
    """Generate a numeric OTP of given length."""
    start = 10 ** (length - 1)
    end = (10 ** length) - 1
    return str(random.randint(start, end))


def normalize_phone(phone_number: str) -> str:
    """
    Normalise phone number to E.164 format.
    - If already starts with '+', return as is.
    - If starts with '91' and length 12 -> '+91xxxxxxxxxx'
    - If 10-digit Indian mobile -> '+91xxxxxxxxxx'
    """
    phone_number = phone_number.strip()

    # Already E.164
    if phone_number.startswith("+"):
        return phone_number

    # 91XXXXXXXXXX
    if phone_number.startswith("91") and len(phone_number) == 12:
        return "+" + phone_number

    # 10-digit Indian mobile
    if len(phone_number) == 10 and phone_number.isdigit():
        return "+91" + phone_number

    # Fallback: just prefix '+'
    return "+" + phone_number


def send_sms_otp(phone_number: str, otp_code: str) -> None:
    """
    Send OTP via SMS using Twilio.
    If Twilio is not configured correctly, log the error and DO NOT crash.
    """
    account_sid = current_app.config.get("TWILIO_ACCOUNT_SID")
    auth_token = current_app.config.get("TWILIO_AUTH_TOKEN")
    from_number = current_app.config.get("TWILIO_FROM_NUMBER")

    if not all([account_sid, auth_token, from_number]):
        print("[WARN] Twilio config not set. Skipping real SMS send.")
        print(f"[DEBUG] Would send SMS OTP {otp_code} to {phone_number}")
        return

    to_number = normalize_phone(phone_number)
    print("[DEBUG] Using Twilio SID:", account_sid)
    print("[DEBUG] Sending SMS from", from_number, "to", to_number)

    try:
        client = Client(account_sid, auth_token)
        body = f"Your FarmerMarket verification code is {otp_code}. It is valid for 10 minutes."
        message = client.messages.create(
            body=body,
            from_=from_number,
            to=to_number
        )
        print(f"[INFO] OTP SMS sent to {to_number}, Twilio SID: {message.sid}")
    except Exception as e:
        print("[ERROR] Failed to send SMS OTP:", e)
        print(f"[DEBUG] OTP was {otp_code} for {to_number}")


def create_sms_otp_for_user(user_id: int, validity_minutes: int = 10) -> None:
    """
    Generate ONE OTP code, store it for SMS channel and send via SMS.
    """
    from models.user import User  # local import to avoid circular import

    user = User.query.get(user_id)
    if not user or not user.phone:
        print("[WARN] Cannot create SMS OTP: user or phone missing.")
        return

    otp_code = generate_otp()
    expires_at = datetime.utcnow() + timedelta(minutes=validity_minutes)

    otp_log = OtpLog(
        user_id=user.id,
        channel="SMS",
        otp_code=otp_code,
        is_used=False,
        expires_at=expires_at,
    )
    db.session.add(otp_log)
    db.session.commit()

    # send SMS
    send_sms_otp(user.phone, otp_code)
