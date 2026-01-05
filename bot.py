import os
import requests
from telethon import TelegramClient, events

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
BOT_ID = int(os.environ["BOT_ID"])

WA_TOKEN = os.environ["WA_TOKEN"]
PHONE_ID = os.environ["PHONE_ID"]
TARGET_PHONE = os.environ["TARGET_PHONE"]

client = TelegramClient("session", API_ID, API_HASH)

def send_whatsapp(text):
    url = f"https://graph.facebook.com/v19.0/{PHONE_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WA_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": TARGET_PHONE,
        "type": "text",
        "text": {"body": text}
    }
    requests.post(url, headers=headers, json=data, timeout=10)

@client.on(events.NewMessage(from_users=BOT_ID))
async def handler(event):
    text = event.raw_text.strip()
    if text:
        send_whatsapp(text)

client.start()
client.run_until_disconnected()
