import os

class Config:
    # Flask Secret Key
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-prod")

    # ===============================
    #   DATABASE CONFIGURATION
    # ===============================
    #
    # Your MySQL password is: Rahul@2003
    # We must URL-encode '@' as '%40'
    # Final password becomes: Rahul%402003
    #
    # So your full MySQL URI becomes:
    # mysql+pymysql://root:Rahul%402003@localhost/farmer_market_db
    #
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql+pymysql://root:Rahul%402003@localhost/farmer_market_db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ===============================
    #   RAZORPAY CONFIG
    # ===============================
    RAZORPAY_KEY_ID = os.environ.get("RAZORPAY_KEY_ID", "your_razorpay_key_id")
    RAZORPAY_KEY_SECRET = os.environ.get("RAZORPAY_KEY_SECRET", "your_razorpay_secret")

    # ===============================
    #   BLOCKCHAIN CONFIG
    # ===============================
    WEB3_PROVIDER_URI = os.environ.get("WEB3_PROVIDER_URI", "http://127.0.0.1:7545")
    SMART_CONTRACT_ADDRESS = os.environ.get("SMART_CONTRACT_ADDRESS", "0xYourContractAddress")

    # ABI file path (you will place contract ABI here later)
    SMART_CONTRACT_ABI_PATH = os.environ.get("SMART_CONTRACT_ABI_PATH", "backend/contracts/OrderEscrow.json")


    # ===============================
    #   EMAIL (Gmail SMTP) CONFIG
    # ===============================
    EMAIL_HOST = "smtp.gmail.com"
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True

    # Use environment variables in real project
    # Set these in your system or .env:
    #   EMAIL_HOST_USER = your Gmail
    #   EMAIL_HOST_PASSWORD = your Gmail APP password
    EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "yourgmail@gmail.com")
    EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "your_app_password_here")




    # ===============================
    #   SMS (Twilio) CONFIG - OPTIONAL
    # ===============================
    TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
    TWILIO_FROM_NUMBER = os.environ.get("TWILIO_FROM_NUMBER")

class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
