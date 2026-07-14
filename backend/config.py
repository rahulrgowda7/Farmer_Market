import os

class Config:
    # Flask Secret Key
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-prod")

    # ===============================
    #   DATABASE CONFIGURATION
    # ===============================
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql+pymysql://root:Rahul%402003@localhost/farmer_market_db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ===============================
    #   RAZORPAY CONFIG
    # ===============================
    RAZORPAY_KEY_ID = os.environ.get("RAZORPAY_KEY_ID", "rzp_test_Ri3WTM7cSeuiNW")
    RAZORPAY_KEY_SECRET = os.environ.get("RAZORPAY_KEY_SECRET", "Jg2WJf4KR2200mZbwgZXaFpA")

    # ===============================
    #   GOOGLE MAPS CONFIG
    # ===============================
    GOOGLE_MAPS_API_KEY = os.environ.get("GOOGLE_MAPS_API_KEY", "your_google_maps_api_key")

    # ===============================
    #   BLOCKCHAIN CONFIG
    # ===============================
    WEB3_PROVIDER_URI = os.environ.get("WEB3_PROVIDER_URI", "http://127.0.0.1:8545")
    SMART_CONTRACT_ADDRESS = os.environ.get("SMART_CONTRACT_ADDRESS", "0xYourContractAddress")

    # ABI file path
    SMART_CONTRACT_ABI_PATH = os.environ.get(
        "SMART_CONTRACT_ABI_PATH",
        os.path.join(os.path.dirname(__file__), "contracts", "OrderEscrow.json")
    )
    
    # System Wallet for blockchain transactions
    SYSTEM_WALLET_ADDRESS = os.environ.get("SYSTEM_WALLET_ADDRESS")
    SYSTEM_WALLET_PRIVATE_KEY = os.environ.get("SYSTEM_WALLET_PRIVATE_KEY")

    # ===============================
    #   EMAIL (Gmail SMTP) CONFIG
    # ===============================
    EMAIL_HOST = "smtp.gmail.com"
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True

    # Set these as environment variables in real deployment
    EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "yourgmail@gmail.com")
    EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "your_app_password_here")

    # ===============================
    #   SMS (Twilio) CONFIG
    # ===============================
    # IMPORTANT:
    # - First argument to os.environ.get is the ENV VAR NAME, not the SID itself
    # - Second argument is the default value (you can hardcode your SID/token here in dev)
    TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "AC621a0b7ce7f27a18b9fdd7cf0873e1a9")
    TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "e8b4517299001b52ca6577ebe9d1d0be")
    TWILIO_FROM_NUMBER = os.environ.get("TWILIO_FROM_NUMBER", "+12696717190")


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
