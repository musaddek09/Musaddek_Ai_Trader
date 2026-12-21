import requests
import random
import time
import os

TOKEN = os.getenv(8627137307
CHAT_ID = os.getenv(6431510968

pairs = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "EUR/JPY"]

while True:
    pair = random.choice(pairs)
    signal = random.choice(["CALL 🟢", "PUT 🔴"])

    message = f"""
🤖 MUSADDEK AI TRADER
💱 Pair: {pair}
📊 Signal: {signal}
⏳ Expiry: 1 Minute
⚠️ RANDOM DEMO SIGNAL
"""

    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": message}
    )

    time.sleep(60)
