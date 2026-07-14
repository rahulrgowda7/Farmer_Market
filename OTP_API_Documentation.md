# OTP API - Twilio SMS Integration

## Quick Answer for Viva

**API Used for OTP:** **Twilio SMS API**

---

## 📱 What is Twilio?

**Definition:** Twilio is a cloud communications platform that provides APIs for SMS, voice calls, video, and messaging.

**Why We Used It:**
- Industry-leading SMS API
- Reliable message delivery
- Global coverage (works in India)
- Easy Python integration
- Pay-as-you-go pricing
- Excellent documentation
- High delivery rates

---

## 🔧 How We Implemented OTP

### 1. **Installation**
```bash
pip install twilio
```

### 2. **Configuration** (.env file)
```
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_FROM_NUMBER=+1234567890
```

### 3. **OTP Service** (`services/otp_service.py`)

**Key Functions:**

#### a) Generate OTP
```python
def generate_otp(length: int = 6) -> str:
    """Generate a 6-digit numeric OTP"""
    start = 10 ** (length - 1)  # 100000
    end = (10 ** length) - 1     # 999999
    return str(random.randint(start, end))
```

#### b) Send SMS via Twilio
```python
def send_sms_otp(phone_number: str, otp_code: str) -> None:
    """Send OTP via Twilio SMS"""
    # Get Twilio credentials
    account_sid = current_app.config.get("TWILIO_ACCOUNT_SID")
    auth_token = current_app.config.get("TWILIO_AUTH_TOKEN")
    from_number = current_app.config.get("TWILIO_FROM_NUMBER")
    
    # Create Twilio client
    client = Client(account_sid, auth_token)
    
    # Send SMS
    message = client.messages.create(
        body=f"Your FarmerMarket verification code is {otp_code}. Valid for 10 minutes.",
        from_=from_number,
        to=phone_number
    )
```

#### c) Create and Store OTP
```python
def create_sms_otp_for_user(user_id: int, validity_minutes: int = 10) -> None:
    """Generate OTP, store in database, and send via SMS"""
    # Generate 6-digit OTP
    otp_code = generate_otp()
    
    # Set expiry time (10 minutes)
    expires_at = datetime.utcnow() + timedelta(minutes=validity_minutes)
    
    # Store in database
    otp_log = OtpLog(
        user_id=user.id,
        channel="SMS",
        otp_code=otp_code,
        is_used=False,
        expires_at=expires_at
    )
    db.session.add(otp_log)
    db.session.commit()
    
    # Send SMS via Twilio
    send_sms_otp(user.phone, otp_code)
```

---

## 📊 Database Model for OTP

**OtpLog Model** (`models/otp_log.py`):

```python
class OtpLog(db.Model):
    __tablename__ = "otp_logs"
    
    id = db.Column(db.BigInteger, primary_key=True)
    user_id = db.Column(db.BigInteger, db.ForeignKey("users.id"))
    channel = db.Column(db.Enum("SMS", "EMAIL"), default="EMAIL")
    otp_code = db.Column(db.String(10), nullable=False)
    is_used = db.Column(db.Boolean, default=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

**Fields:**
- `user_id` - Which user the OTP is for
- `channel` - SMS or EMAIL
- `otp_code` - The 6-digit code
- `is_used` - Whether OTP has been verified
- `expires_at` - When OTP expires (10 minutes)
- `created_at` - When OTP was generated

---

## 🔄 Complete OTP Flow

### Step-by-Step Process:

**1. User Requests OTP**
```
User enters phone number → Backend receives request
```

**2. Generate OTP**
```
System generates random 6-digit code (e.g., 123456)
```

**3. Store in Database**
```
Save OTP to otp_logs table with:
- user_id
- otp_code
- channel = "SMS"
- is_used = False
- expires_at = current_time + 10 minutes
```

**4. Send via Twilio**
```
Twilio API sends SMS to user's phone:
"Your FarmerMarket verification code is 123456. Valid for 10 minutes."
```

**5. User Receives SMS**
```
User gets SMS on their phone
```

**6. User Enters OTP**
```
User types 123456 in verification form
```

**7. Backend Verifies**
```
Check database:
- OTP code matches?
- Not expired? (within 10 minutes)
- Not already used?

If all valid:
- Mark is_used = True
- Allow user to proceed
```

---

## 🔐 Security Features

### 1. **Expiry Time**
- OTP valid for only 10 minutes
- Prevents old OTPs from being reused

### 2. **One-Time Use**
- `is_used` flag prevents reuse
- Once verified, OTP cannot be used again

### 3. **Phone Number Normalization**
```python
def normalize_phone(phone_number: str) -> str:
    """Convert to E.164 format (+91XXXXXXXXXX)"""
    # 10-digit Indian mobile -> +91XXXXXXXXXX
    if len(phone_number) == 10 and phone_number.isdigit():
        return "+91" + phone_number
```

### 4. **Database Logging**
- All OTP attempts logged
- Audit trail for security
- Can detect abuse patterns

---

## 🎯 Why Twilio for OTP?

### Advantages:

1. **Reliability**
   - 99.95% uptime SLA
   - High delivery rates
   - Redundant infrastructure

2. **Global Coverage**
   - Works in 180+ countries
   - Supports Indian phone numbers
   - Multiple carrier connections

3. **Easy Integration**
   - Simple Python SDK
   - Well-documented API
   - Quick setup

4. **Scalability**
   - Handles millions of messages
   - Auto-scaling infrastructure
   - No server maintenance

5. **Features**
   - Delivery reports
   - Error handling
   - Message tracking
   - Analytics dashboard

6. **Cost-Effective**
   - Pay-per-message pricing
   - No monthly fees
   - Affordable for startups

---

## 💰 Pricing (Approximate)

- **SMS to India:** ~$0.0065 per message (₹0.50)
- **No setup fees**
- **No monthly charges**
- **Pay only for messages sent**

---

## 🔧 Twilio Setup Process

### 1. **Create Twilio Account**
- Sign up at twilio.com
- Verify email and phone

### 2. **Get Credentials**
- Account SID (starts with AC...)
- Auth Token (secret key)

### 3. **Get Phone Number**
- Buy a Twilio phone number
- Or use trial number for testing

### 4. **Add to .env**
```
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_token
TWILIO_FROM_NUMBER=+1234567890
```

### 5. **Install SDK**
```bash
pip install twilio
```

---

## 📝 Code Example - Complete Flow

```python
# 1. User requests OTP (in auth_routes.py)
@app.route('/send-otp', methods=['POST'])
def send_otp():
    phone = request.form.get('phone')
    user = User.query.filter_by(phone=phone).first()
    
    if user:
        create_sms_otp_for_user(user.id)
        return {"message": "OTP sent successfully"}
    
    return {"error": "User not found"}, 404

# 2. User verifies OTP
@app.route('/verify-otp', methods=['POST'])
def verify_otp():
    phone = request.form.get('phone')
    otp_code = request.form.get('otp')
    
    user = User.query.filter_by(phone=phone).first()
    
    # Find valid OTP
    otp_log = OtpLog.query.filter_by(
        user_id=user.id,
        otp_code=otp_code,
        is_used=False
    ).filter(
        OtpLog.expires_at > datetime.utcnow()
    ).first()
    
    if otp_log:
        # Mark as used
        otp_log.is_used = True
        db.session.commit()
        
        # Log user in
        login_user(user)
        return {"message": "OTP verified successfully"}
    
    return {"error": "Invalid or expired OTP"}, 400
```

---

## 🎤 Viva Questions & Answers

### Q1: Which API did you use for OTP?
**A:** We used **Twilio SMS API** for sending OTP messages to users' mobile phones.

### Q2: Why Twilio?
**A:** Twilio is industry-leading, reliable, supports Indian phone numbers, has easy Python integration, and offers pay-as-you-go pricing. It has 99.95% uptime and high delivery rates.

### Q3: How does OTP work in your system?
**A:** 
1. User requests OTP
2. System generates 6-digit random code
3. Stored in database with 10-minute expiry
4. Sent via Twilio SMS API
5. User enters code
6. Backend verifies against database
7. If valid and not expired, user is authenticated

### Q4: How do you ensure OTP security?
**A:** 
- 10-minute expiry time
- One-time use (is_used flag)
- Stored in database for verification
- Phone number normalization
- Audit logging

### Q5: What if Twilio is down?
**A:** We have error handling that logs the issue and shows debug message. In production, we could implement fallback to email OTP or use multiple SMS providers.

### Q6: How much does it cost?
**A:** Approximately ₹0.50 per SMS in India. No monthly fees, pay-per-message only.

### Q7: Can you send OTP via email too?
**A:** Yes, our system supports both SMS and EMAIL channels (see `channel` field in OtpLog model). We can extend to use SMTP or email services like SendGrid.

### Q8: How do you prevent OTP spam?
**A:** We can implement:
- Rate limiting (max 3 OTPs per hour)
- CAPTCHA before OTP request
- IP-based throttling
- Database logging to detect abuse

---

## 🔑 Key Points to Remember

1. **API Name:** Twilio SMS API
2. **Purpose:** Send OTP via SMS
3. **OTP Length:** 6 digits
4. **Validity:** 10 minutes
5. **Storage:** PostgreSQL (otp_logs table)
6. **Channels:** SMS and EMAIL supported
7. **Security:** Expiry + One-time use + Logging
8. **Cost:** ~₹0.50 per SMS

---

## 📚 Alternative OTP APIs (Good to Know)

If asked about alternatives:

1. **MSG91** - Indian SMS provider
2. **Nexmo (Vonage)** - Similar to Twilio
3. **AWS SNS** - Amazon's SMS service
4. **Firebase Phone Auth** - Google's solution
5. **SendGrid** - For email OTP

**Why we chose Twilio:** Most popular, reliable, well-documented, easy integration.

---

## ✅ Summary for Viva

**"We use Twilio SMS API for OTP functionality. When a user requests OTP, we generate a 6-digit random code, store it in our PostgreSQL database with a 10-minute expiry, and send it via Twilio's SMS API. The user receives the code on their phone, enters it, and our backend verifies it against the database. We ensure security through expiry times, one-time use flags, and audit logging. Twilio was chosen for its reliability, global coverage, easy Python integration, and cost-effectiveness."**

---

**Good Luck! 🚀**
