# 🍽️ Food Companion — WhatsApp Canteen Chatbot

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)](https://flask.palletsprojects.com)
[![Twilio](https://img.shields.io/badge/Twilio-WhatsApp%20API-red?logo=twilio)](https://twilio.com)
[![ngrok](https://img.shields.io/badge/ngrok-Tunneling-blueviolet)](https://ngrok.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

> A smart WhatsApp-integrated canteen chatbot that helps users browse menus, place food orders, and locate nearby hotels — all through a simple chat interface. Built with Python, Flask, Twilio API, and Google Maps integration.

---

## 📌 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Architecture](#-architecture)
- [Getting Started](#-getting-started)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [Analytics & Insights](#-analytics--insights)
- [Author](#-author)

---

## 🧠 About the Project

**Food Companion** is an end-to-end WhatsApp chatbot designed for college canteens and small food businesses. Users can interact via WhatsApp to:

- Browse available menu items
- Get hotel/canteen location via Google Maps
- Place and track orders through a conversational interface
- Receive instant responses powered by a Flask webhook backend

This project demonstrates full-stack integration of **conversational AI, REST APIs, backend development, and database management** — built entirely from scratch.

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| 🤖 WhatsApp Bot | Real-time chat interface via Twilio WhatsApp API |
| 🍕 Menu Browsing | Users can view available food items and prices |
| 📍 Location Service | Fetches and shares hotel location via Google Maps API |
| 💬 Natural Conversation | Keyword-based intelligent response flow |
| 🌐 Web Interface | Clean HTML/CSS frontend for admin/demo view |
| 📊 User Analytics | Tracks user interaction patterns and order flow |
| 🔁 Webhook Integration | Flask-based webhook handles all incoming messages |

---

## 🛠️ Tech Stack

**Backend:**
- Python 3.x
- Flask (Web Framework & Webhook Server)
- SQLite (Database)
- REST APIs

**Integrations:**
- Twilio API (WhatsApp Messaging)
- Google Maps API (Location Services)
- ngrok (Local Tunnel for Webhook)

**Frontend:**
- HTML5
- CSS3

**Deployment:**
- Procfile (Heroku-ready)
- ngrok (Development tunneling)

---

## 🏗️ Architecture

```
User (WhatsApp)
      │
      ▼
Twilio WhatsApp API
      │
      ▼
ngrok Tunnel (Development) / Heroku (Production)
      │
      ▼
Flask Webhook Server (app.py)
      │
   ┌──┴──────────────┐
   │                 │
SQLite DB      Google Maps API
(Menu/Orders)  (Location Data)
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have the following installed:
- Python 3.x
- VS Code (recommended)
- ngrok account
- Twilio account (free trial works)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/Padmapv28/canteen-chatbot.git
cd canteen-chatbot
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up Twilio**
- Create a free account at [twilio.com](https://twilio.com)
- Enable WhatsApp Sandbox
- Note your `Account SID` and `Auth Token`

**4. Configure environment variables**
```bash
# Create a .env file
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

**5. Start the Flask server**
```bash
python app.py
```

**6. Start ngrok tunnel**
```bash
ngrok http 5000
```

**7. Set Webhook URL in Twilio**
- Copy the ngrok HTTPS URL
- Paste in Twilio Console → WhatsApp Sandbox → Webhook URL
- Format: `https://your-ngrok-url.ngrok.io/webhook`

**8. Test on WhatsApp**
- Send `join <sandbox-keyword>` to the Twilio WhatsApp number
- Start chatting! 🎉

---

## 💬 How It Works

```
User: "Hi"
Bot:  "Welcome to Food Companion! 🍽️
       1. View Menu
       2. Find Location
       3. Place Order"

User: "1"
Bot:  "Today's Menu:
       🍛 Veg Thali - ₹60
       🍜 Noodles   - ₹45
       ☕ Tea        - ₹10"

User: "2"
Bot:  "Here's our location 📍
       [Google Maps Link]"
```

---

## 📁 Project Structure

```
canteen-chatbot/
│
├── app.py              # Main Flask application & webhook handler
├── index.html          # Web frontend (admin/demo view)
├── style.css           # Frontend styling
├── requirements.txt    # Python dependencies
├── Procfile            # Heroku deployment config
├── launch.json         # VS Code debug config
└── README.md           # Project documentation
```

---

## 📊 Analytics & Insights

The chatbot tracks and logs:
- Total user interactions per session
- Most requested menu items
- Order conversion funnel (view menu → place order)
- Peak usage times

These insights help optimize menu offerings and improve the ordering experience.

---

## 🔮 Future Improvements

- [ ] Add payment gateway integration (Razorpay/UPI)
- [ ] ML-based food recommendation engine
- [ ] Admin dashboard with Power BI analytics
- [ ] Multi-language support (Kannada, Hindi)
- [ ] Order history & loyalty points system

---

## 👩‍💻 Author

**Padma P V**
- 🎓 B.Tech AI & Data Science | SJC Institute of Technology
- 💼 [LinkedIn](https://linkedin.com/in/padmapv28)
- 🐱 [GitHub](https://github.com/Padmapv28)
- 📧 padmavenugopal28@gmail.com

---

> ⭐ If you found this project useful, please give it a star! It motivates me to build more. 🙏
