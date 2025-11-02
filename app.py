from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect('canteen.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS menu (id INTEGER PRIMARY KEY, item TEXT, price INTEGER)')
    c.execute('CREATE TABLE IF NOT EXISTS bookings (id INTEGER PRIMARY KEY, name TEXT, order_text TEXT, total INTEGER, time TEXT)')
    c.execute('SELECT COUNT(*) FROM menu')
    if c.fetchone()[0] == 0:
        items = [('Idli', 25), ('Dosa', 40), ('Coffee', 15), ('Tea', 10)]
        c.executemany('INSERT INTO menu (item, price) VALUES (?, ?)', items)
    conn.commit()
    conn.close()

init_db()

def get_menu():
    conn = sqlite3.connect('canteen.db')
    c = conn.cursor()
    c.execute('SELECT item, price FROM menu')
    menu = c.fetchall()
    conn.close()
    return menu

def chatbot_logic(message):
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    menu = get_menu()
    menu_dict = {item.lower(): price for item, price in menu}
    msg = message.lower().strip()

    if msg in greetings:
        return "Hello! Please type 'menu' to see available items or place your order (e.g., '2 dosa and 1 coffee')."
    elif "menu" in msg:
        menu_str = "\n".join([f"{item} - ₹{price}" for item, price in menu])
        return f"Today's Menu:\n{menu_str}\nTo order: e.g., '2 dosa and 1 coffee'"
    elif any(item in msg for item in menu_dict):
        import re
        orders = re.findall(r'(\d+)\s*([a-zA-Z]+)', msg)
        total = 0
        order_list = []
        for qty, item in orders:
            item = item.strip()
            if item in menu_dict:
                subtotal = int(qty) * menu_dict[item]
                order_list.append(f"{qty} {item.title()} (₹{subtotal})")
                total += subtotal
        if total > 0:
            return f"Order summary:\n" + "\n".join(order_list) + f"\nTotal: ₹{total}\nPlease enter your name to confirm booking."
        else:
            return "No valid menu items detected. Try: '2 dosa and 1 coffee'"
    elif msg.isalpha() and len(msg.split()) == 1:
        if msg in greetings or msg in menu_dict:
            return "Please enter your real name to confirm booking (not a greeting or menu item)."
        else:
            return f"Thank you, {message.title()}! Your order is confirmed. [Booking ID will be generated on real order]."
    else:
        return "Type 'menu' to see available items or specify your order (e.g., '2 dosa'). To confirm, enter your name."

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    userText = request.form["msg"]
    response = chatbot_logic(userText)
    return jsonify({"reply": response})

# --- WhatsApp Twilio integration code ---
from twilio.twiml.messaging_response import MessagingResponse
@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    message = request.form.get('Body', '').strip()
    resp = MessagingResponse()
    reply = chatbot_logic(message)
    resp.message(reply)
    return str(resp)

if __name__ == "__main__":
    app.run(debug=True)
