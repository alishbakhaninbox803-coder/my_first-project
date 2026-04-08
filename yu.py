from dotenv import load_dotenv
from pathlib import Path
from twilio.rest import Client
from datetime import datetime
import os
import time
import sys

# LOAD .env

env_path = Path(__file__).resolve().parent / ".env"

if not env_path.exists():

    print(" .env file not found")
    sys.exit(1)

load_dotenv(dotenv_path=env_path)

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

if not account_sid or not auth_token:
    print(" Twilio credentials not loaded")
    sys.exit(1)

client = Client(account_sid, auth_token)


# SEND WHATSAPP MESSAGE FUNCTION

def send_whatsapp_message(to_number, message_body):
    try:
        message = client.messages.create(
            from_="whatsapp:+14155238886",  # Twilio Sandbox number
            to=f"whatsapp:{to_number}",
            body=message_body
        )
        print(f"✅ Message sent successfully! SID: {message.sid}")
    except Exception as e:
        print(" Failed to send message")
        print(e)

# ------------------------------------------------------------------
# USER INPUT
# ------------------------------------------------------------------
name = input("What is your name? ")
receiver = input("Enter receiver WhatsApp number (e.g. +923XXXXXXXXX): ")
message_body = input(f"What message do you want to send to {name}? ")

date_str = input("Enter date (YYYY-MM-DD): ")
time_str = input("Enter time (HH:MM in 24-hour format): ")

# ------------------------------------------------------------------
# DATE & TIME VALIDATION
# ------------------------------------------------------------------
try:
    scheduled_datetime = datetime.strptime(
        f"{date_str} {time_str}", "%Y-%m-%d %H:%M"
    )
except ValueError:
    print("Invalid date or time format")
    sys.exit(1)

current_time = datetime.now()
delay_seconds = (scheduled_datetime - current_time).total_seconds()

if delay_seconds <= 0:
    print(" Please enter a future time")
    sys.exit(1)

print(f"Message scheduled for {scheduled_datetime}")

# ------------------------------------------------------------------
# WAIT & SEND
# ------------------------------------------------------------------
time.sleep(delay_seconds)
send_whatsapp_message(receiver, message_body)
