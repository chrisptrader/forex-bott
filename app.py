1 of 223
Token
Inbox
Summarize this email

Christian Pena
6:24 PM (1 hour ago)
221b67dcdc884bdfc0e1ff8f004bd6f2-10d7b027a220a8691f050e8ebb5ece4f
3

Christian Pena
6:54 PM (30 minutes ago)
python3 -c "import flask; print(flask.__version__)"python3 -c "import oandapyV20; print(oandapyV20.__version__)"

Christian Pena <chriscapitalmarkettrend@gmail.com>
7:24 PM (0 minutes ago)
to me

from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    
    signal = data.get("signal")
    pair = data.get("pair")
    price = float(f"{float(data.get('price')):.5f}")
    atr = float(f"{float(data.get('atr')):.5f}")

    print(f"ALERT RECEIVED: {signal} {pair} Price: {price} ATR: {atr}")
    
    return {"status": "received"}, 200
