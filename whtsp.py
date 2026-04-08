from twilio.rest import Client
from datetime import datetime
import time
import os

# ================== LOAD CREDENTIALS ==================
# OPTION 1: Direct credentials (simplest for testing)
account_sid = "ACXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
auth_token = "your_auth_token_here"

# OPTION 2 (optional): Environment variables
# account_sid = os.getenv("TWILIO_ACCOUNT_SID")
# auth_token = os.getenv("TWILIO_AUTH_TOKEN")

if not account_sid or not auth_token:
    print("ERROR: Twilio credentials not found.")
    exit()

client = Client(account_sid, auth_token)

# ================== FUNCTION ==================
def send_whatsapp_message(recipient_number, message_body):
    try:
        message = client.messages.create(
            from_="whatsapp:+14155238886",  # Twilio WhatsApp Sandbox number
            body=message_body,
            to=f"whatsapp:{recipient_number}"
        )
        print(f"Message sent successfully! SID: {message.sid}")

    except Exception as e:
        print("Something went wrong:")
        print(e)

# ================== USER INPUT ==================
name = input("What is your name? ")
receiver = input("Enter receiver WhatsApp number (e.g. +923XXXXXXXXX): ")
message_body = input(f"What message do you want to send to {name}? ")

date_str = input("Enter date (YYYY-MM-DD): ")
time_str = input("Enter time (HH:MM in 24-hour format): ")

# ================== DATE PARSING ==================
try:
    schedule_datetime = datetime.strptime(
        f"{date_str} {time_str}", "%Y-%m-%d %H:%M"
    )
except ValueError:
    print("Invalid date or time format! Use YYYY-MM-DD and HH:MM.")
    exit()

current_datetime = datetime.now()
delay_seconds = (schedule_datetime - current_datetime).total_seconds()

if delay_seconds <= 0:
    print("Deadline passed. Please enter a future time.")
    exit()

print(f"Message scheduled for {schedule_datetime}")

# ================== WAIT & SEND ==================
time.sleep(delay_seconds)
send_whatsapp_message(receiver, message_body)