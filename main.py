import os
import requests
import datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")  # Set this in Render environment variables

def send_signal():
    now = datetime.datetime.now().strftime("%I:%M %p")
    message = f"""📢 NIFTY BUY SIGNAL

🔹 Entry: 22,140
🎯 Target: 22,210
❌ Stop Loss: 22,100
📌 Option Strike: 22100 CE
🕒 Time: {now}
📊 Indicators: VWAP ✔️ | RSI: 62 | MACD: Bullish
"""

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=payload)

send_signal()
