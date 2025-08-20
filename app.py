from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os
import smtplib
from email.message import EmailMessage
from flask_cors import CORS  # ✅ added

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # ✅ moved below app initialization

# Load environment variables
load_dotenv()
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')
TARGET_EMAIL = 'armel@speechinnovationnc.org'


# Helper: Format the message
def format_message(data):
    name = data.get('name')
    message = data.get('message')
    timestamp = data.get('timestamp')
    return f"New message from {name} at {timestamp}:\n\n{message}"

# Helper: Send the email
def send_email(subject, body, to):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = to
    msg.set_content(body)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)

# Route: Receive message and send email
@app.route('/send-message', methods=['POST'])
def send_message():
    data = request.get_json()

    # Validate required fields
    if not all(key in data for key in ('name', 'message', 'timestamp')):
        return jsonify({'error': 'Missing required fields'}), 400

    try:
        formatted = format_message(data)
        send_email(subject='New Client Message', body=formatted, to=TARGET_EMAIL)
        return jsonify({'status': 'Message sent successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Optional: Health check route
@app.route('/', methods=['GET'])
def index():
    return 'Speech Innovation Backend is running.'
