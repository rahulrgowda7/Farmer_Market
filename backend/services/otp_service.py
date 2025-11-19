import random
import smtplib
import ssl
from email.message import EmailMessage
from datetime import datetime, timedelta  # ✅ needed for expiry

from flask import current_app
from extensions import db
from models.otp_log import OtpLog


def generate_otp(length: int = 6) -> str:
    """Generate a numeric OTP of given length."""
    start = 10 ** (length - 1)
    end = (10 ** length) - 1
    return str(random.randint(start, end))


# ========== EMAIL OTP ==========

def send_email_otp(recipient_email: str, otp_code: str) -> None:
    """
    Send OTP to user's email using Gmail SMTP.
    If SMTP fails (e.g., bad credentials), log error and DO NOT crash.
    """
    smtp_server = current_app.config.get("EMAIL_HOST", "smtp.gmail.com")
    port = current_app.config.get("EMAIL_PORT", 587)
    use_tls = current_app.config.get("EMAIL_USE_TLS", True)

    sender_email = current_app.config.get("EMAIL_HOST_USER")
    password = current_app.config.get("EMAIL_HOST_PASSWORD")

    if not sender_email or not password:
        print("[WARN] EMAIL_HOST_USER or EMAIL_HOST_PASSWORD not set. Skipping real email send.")
        print(f"[DEBUG] Would send OTP {otp_code} to {recipient_email}")
        return

    msg = EmailMessage()
    msg["Subject"] = "Your FarmerMarket OTP Code"
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg.set_content(
        f"Your FarmerMarket verification code is {otp_code}.\n"
        f"This code is valid for 10 minutes.\n\n"
        f"If you did not request this, please ignore this email."
    )

    context = ssl.create_default_context()

    try:
        with smtplib.SMTP(smtp_server, port) as server:
            if use_tls:
                server.starttls(context=context)
            server.login(sender_email, password)
            server.send_message(msg)
            print(f"[INFO] OTP email sent to {recipient_email}")
    except Exception as e:
        # 🔴 Don’t crash if Gmail is misconfigured
        print("[ERROR] Failed to send OTP email:", e)
        print(f"[DEBUG] OTP was {otp_code} for {recipient_email}")


# ========== SMS OTP (PHONE) ==========

def send_sms_otp(phone_number: str, otp_code: str) -> None:
    """
    Send OTP via SMS to the given phone number.

    For real SMS, plug in Twilio / Msg91 / other provider.
    Currently:
      - If twilio is not installed/configured → just prints OTP.
    """
    try:
        from twilio.rest import Client  # type: ignore
    except ImportError:
        print("[WARN] twilio not installed. Skipping real SMS send.")
        print(f"[DEBUG] Would send SMS OTP {otp_code} to {phone_number}")
        return

    account_sid = current_app.config.get("TWILIO_ACCOUNT_SID")
    auth_token = current_app.config.get("TWILIO_AUTH_TOKEN")
    from_number = current_app.config.get("TWILIO_FROM_NUMBER")

    if not all([account_sid, auth_token, from_number]):
        print("[WARN] Twilio config not set. Skipping real SMS send.")
        print(f"[DEBUG] Would send SMS OTP {otp_code} to {phone_number}")
        return

    client = Client(account_sid, auth_token)
    body = f"Your FarmerMarket verification code is {otp_code}. It is valid for 10 minutes."

    message = client.messages.create(
        body=body,
        from_=from_number,
        to=phone_number
    )
    print(f"[INFO] OTP SMS sent to {phone_number}, Twilio SID: {message.sid}")


# ========== CREATE OTP FOR BOTH EMAIL + SMS ==========

def create_otp_for_user_all_channels(user_id: int, validity_minutes: int = 10) -> None:
    """
    Generate ONE OTP code, store it twice (EMAIL and SMS) and send via both channels.
    """
    from models.user import User  # local import to avoid circular import

    otp_code = generate_otp()
    expires_at = datetime.utcnow() + timedelta(minutes=validity_minutes)

    user = User.query.get(user_id)
    if not user:
        return

    # EMAIL OTP LOG
    email_log = OtpLog(
        user_id=user.id,
        channel="EMAIL",
        otp_code=otp_code,
        is_used=False,
        expires_at=expires_at,
    )
    db.session.add(email_log)

    # SMS OTP LOG
    sms_log = OtpLog(
        user_id=user.id,
        channel="SMS",
        otp_code=otp_code,
        is_used=False,
        expires_at=expires_at,
    )
    db.session.add(sms_log)

    db.session.commit()

    # Send over both channels
    if user.email:
        send_email_otp(user.email, otp_code)
    if user.phone:
        send_sms_otp(user.phone, otp_code)
