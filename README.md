# 🌾 Farmer2Market

> A blockchain-powered direct farm-to-consumer marketplace that eliminates middlemen, ensures transparent payments through Ethereum smart contract escrow, and empowers both farmers and buyers.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.x-black?logo=flask)](https://flask.palletsprojects.com)
[![Ethereum](https://img.shields.io/badge/Ethereum-Blockchain-purple?logo=ethereum)](https://ethereum.org)
[![Razorpay](https://img.shields.io/badge/Razorpay-Payment-blue?logo=razorpay)](https://razorpay.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📖 Table of Contents

- [About the Project](#-about-the-project)
- [Key Features](#-key-features)
- [Technology Stack](#-technology-stack)
- [System Architecture](#-system-architecture)
- [User Roles](#-user-roles)
- [Order Lifecycle](#-order-lifecycle)
- [Smart Contract](#-smart-contract)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Environment Variables](#-environment-variables)
- [Running the Application](#-running-the-application)
- [Testing](#-testing)
- [Impact](#-impact)

---

## 🌟 About the Project

**Farmer2Market** solves a critical problem in India's agricultural supply chain: middlemen take **30–50% of farmer profits**, and farmers face **delayed or uncertain payments**. Our platform connects farmers directly with consumers using:

- 🔗 **Blockchain Escrow** — Buyer payments are locked in an Ethereum smart contract and released only after delivery is confirmed
- 💳 **Razorpay Integration** — Supports UPI, cards, net banking, and wallets
- 📦 **Multi-Role Platform** — Buyers, Farmers, Delivery Partners, and Admin each have dedicated dashboards
- 🔒 **Secure by Design** — RBAC, OTP verification, HMAC payment signatures, and password hashing

### Impact

| Metric | Value |
|--------|-------|
| Farmer profit increase | 30–50% |
| Consumer savings | 15–25% |
| Target market | 146M farmers, 1.4B consumers (India) |
| Platform transaction fee | 2–5% |

---

## ✨ Key Features

- **Direct Marketplace** — Farmers list products; buyers shop and checkout directly
- **Blockchain Escrow** — Smart contract (Solidity) holds funds until delivery is confirmed
- **Razorpay Payments** — Full payment lifecycle: initiation, verification, refund
- **OTP Verification** — Twilio-powered SMS OTP for secure registration/login
- **Role-Based Access Control** — 4 distinct roles with scoped permissions
- **Delivery Management** — Dedicated delivery partner workflow with proof submission
- **Dispute Resolution** — Admin-managed dispute handling with smart contract refund
- **Audit Logs** — Full audit trail for all critical operations
- **Admin Dashboard** — Complete platform oversight and management
- **Notification System** — In-app notifications for all order events

---

## 🛠️ Technology Stack

### Backend
| Technology | Purpose |
|-----------|---------|
| Python 3.10+ | Core language |
| Flask | Web framework |
| Flask-SQLAlchemy | ORM & database management |
| Flask-Login | Session & authentication |
| PyMySQL / PostgreSQL | Relational database |
| Werkzeug | Password hashing (PBKDF2-SHA256) |

### Blockchain
| Technology | Purpose |
|-----------|---------|
| Ethereum | Blockchain platform |
| Solidity ^0.8.0 | Smart contract language |
| Web3.py | Python ↔ Blockchain bridge |
| Ganache | Local blockchain for development |

### Payments & Communication
| Technology | Purpose |
|-----------|---------|
| Razorpay | Payment gateway (UPI, cards, wallets) |
| HMAC-SHA256 | Payment signature verification |
| Twilio | OTP SMS delivery |

### Frontend
| Technology | Purpose |
|-----------|---------|
| HTML5 / CSS3 | Structure & styling |
| JavaScript | Dynamic UI, Razorpay checkout |
| Jinja2 | Server-side templating |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────┐
│                  Browser                    │
│            (HTML / CSS / JS)                │
└──────────────────┬──────────────────────────┘
                   │ HTTP
                   ▼
┌─────────────────────────────────────────────┐
│            Flask Application                │
│  ┌───────────────┐  ┌──────────────────────┐│
│  │    Routes     │  │      Services        ││
│  │  auth         │  │  - BlockchainService ││
│  │  buyer        │  │  - PaymentService    ││
│  │  farmer       │  │  - OTPService        ││
│  │  delivery     │  └──────────────────────┘│
│  │  admin        │                          │
│  │  payment      │                          │
│  └───────────────┘                          │
└──────┬────────────────────────┬─────────────┘
       │                        │
       ▼                        ▼
┌─────────────┐        ┌──────────────────┐
│  PostgreSQL │        │   Ethereum Node  │
│ (13 tables) │        │  (Ganache/RPC)   │
│             │        │ OrderEscrow.sol  │
└─────────────┘        └──────────────────┘
       │
       ▼
┌─────────────┐
│  Razorpay   │
│   Gateway   │
└─────────────┘
```

---

## 👥 User Roles

| Role | Permissions |
|------|-------------|
| **Buyer** | Browse products, add to cart, checkout, pay, track orders, raise disputes |
| **Farmer** | List products, manage inventory, confirm orders, view payments |
| **Delivery Partner** | Accept delivery assignments, submit delivery proof |
| **Admin** | Manage all users, verify deliveries, handle disputes, release/refund funds |

---

## 🔄 Order Lifecycle

```
PENDING_PAYMENT → PAID → FARMER_CONFIRMED → ASSIGNED_DELIVERY
      → OUT_FOR_DELIVERY → DELIVERED → COMPLETED
                                     ↘ DISPUTED → REFUNDED
```

Each state change is reflected in both the **PostgreSQL database** and the **Ethereum smart contract**.

---

## 📜 Smart Contract

The `OrderEscrow.sol` smart contract manages the complete payment escrow lifecycle:

| Function | Description |
|----------|-------------|
| `createOrder(orderId, buyer, farmer)` | Locks buyer payment in escrow |
| `markFarmerConfirmed(orderId)` | Farmer acknowledges the order |
| `markOutForDelivery(orderId)` | Delivery partner starts delivery |
| `submitDeliveryProof(orderId, proofHash)` | Stores delivery evidence hash on-chain |
| `releaseFunds(orderId)` | Admin triggers fund release to farmer |
| `refundBuyer(orderId)` | Admin triggers refund on dispute |

**Security features:** Admin-only access control, re-entrancy protection, state validation at every step.

---

## 📁 Project Structure

```
Farmer_Market/
├── backend/
│   ├── app.py                 # Flask app factory
│   ├── config.py              # Configuration classes
│   ├── extensions.py          # Flask extensions (db)
│   ├── requirements.txt       # Python dependencies
│   ├── contracts/             # Compiled contract artifacts
│   ├── models/                # SQLAlchemy models (13 models)
│   │   ├── user.py
│   │   ├── order.py
│   │   ├── product.py
│   │   ├── payment.py
│   │   ├── delivery.py
│   │   ├── blockchain_order.py
│   │   └── ...
│   ├── routes/                # Flask blueprints
│   │   ├── auth_routes.py
│   │   ├── buyer_routes.py
│   │   ├── farmer_routes.py
│   │   ├── delivery_routes.py
│   │   ├── admin_routes.py
│   │   └── payment_routes.py
│   ├── services/              # Business logic
│   │   ├── blockchain_service.py
│   │   ├── payment_service.py
│   │   └── otp_service.py
│   ├── templates/             # Jinja2 HTML templates (30+)
│   ├── static/                # CSS, JS, uploads
│   └── utils/                 # Utilities (security, helpers)
├── contracts/                 # Solidity source files
│   └── OrderEscrow.sol
├── scripts/                   # Deployment & testing scripts
│   ├── compile_contract.py
│   ├── deploy_contract.py
│   ├── start_ganache.ps1
│   └── test_blockchain_connection.py
├── .env                       # Environment variables (not committed)
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js (for Ganache)
- MySQL or PostgreSQL
- Razorpay account (test credentials)
- Twilio account (for OTP)

### 1. Clone the Repository

```bash
git clone https://github.com/rahulrgowda7/Farmer_Market.git
cd Farmer_Market
```

### 2. Create & Activate Virtual Environment

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
pip install py-solc-x
```

### 4. Install Ganache (Local Blockchain)

```bash
npm install -g ganache
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root with the following:

```env
# Flask
SECRET_KEY=your_secret_key_here
FLASK_ENV=development

# Database
DATABASE_URL=mysql+pymysql://username:password@localhost/farmer_market

# Razorpay
RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_razorpay_secret

# Blockchain
GANACHE_URL=http://127.0.0.1:8545
SYSTEM_WALLET_PRIVATE_KEY=0x...
SMART_CONTRACT_ADDRESS=0x...

# Twilio (OTP)
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1xxxxxxxxxx
```

> ⚠️ **Never commit your `.env` file to version control.**

---

## ▶️ Running the Application

### Step 1: Start Ganache (Local Blockchain)

```bash
ganache --port 8545 --deterministic
```

Keep this terminal open. Copy the first private key displayed — you'll need it in `.env`.

### Step 2: Deploy Smart Contract

```bash
# Compile
python scripts/compile_contract.py

# Deploy
python scripts/deploy_contract.py
```

Copy the deployed contract address into `.env` as `SMART_CONTRACT_ADDRESS`.

### Step 3: Start Flask Backend

```bash
cd backend
python app.py
```

Visit: [http://localhost:5000](http://localhost:5000)

---

## 🧪 Testing

```bash
# Test blockchain connection
python scripts/test_blockchain_connection.py

# Test contract interaction
python scripts/test_contract_interaction.py

# Run all application tests
python test_complete_flow.py
python test_auth_flow.py
python test_payment_integration.py
python test_delivery_flow.py
python test_blockchain_integration.py
```

**Test Coverage:**
- ✅ Authentication flow
- ✅ Product listing & cart
- ✅ Payment integration (Razorpay)
- ✅ Blockchain escrow interaction
- ✅ Delivery workflow
- ✅ End-to-end order flow

---

## 📊 Project Statistics

| Metric | Count |
|--------|-------|
| Python source files | 15+ |
| Database models | 13 |
| API route modules | 8 |
| Smart contract (Solidity) | ~281 lines |
| HTML templates | 30+ |
| Test suites | 7 |
| User roles | 4 |
| Order lifecycle states | 9 |
| Blockchain escrow states | 8 |
| Core technologies | 18 |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Rahul R Gowda**
- GitHub: [@rahulrgowda7](https://github.com/rahulrgowda7)

---

> *"Bridging the gap between farmers and consumers through blockchain-powered trust."*
