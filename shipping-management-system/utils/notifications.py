from flask_mail import Message
from threading import Thread
from twilio.rest import Client
import os

def send_async_email(app, msg):
    with app.app_context():
        mail.send(msg)

def send_tracking_notification(app, mail, recipient_email, tracking_code, tracking_url):
    """Send tracking code via email"""
    msg = Message(
        subject="Your Package Tracking Information",
        sender=app.config['MAIL_USERNAME'],
        recipients=[recipient_email]
    )
    msg.body = f"""
    Your package has been created with tracking code: {tracking_code}
    
    Track your package here: {tracking_url}
    
    You will receive updates as your package moves through our system.
    
    Thank you for choosing our shipping service!
    """
    
    Thread(target=send_async_email, args=(app, msg)).start()

def send_status_update(app, mail, recipient_email, tracking_code, status, location):
    """Send status update notification"""
    msg = Message(
        subject=f"Package Status Update: {tracking_code}",
        sender=app.config['MAIL_USERNAME'],
        recipients=[recipient_email]
    )
    msg.body = f"""
    Your package ({tracking_code}) status has been updated.
    
    Current Status: {status}
    Current Location: {location}
    
    Track your package: {app.config['BASE_URL']}/track/{tracking_code}
    """
    
    Thread(target=send_async_email, args=(app, msg)).start()

def send_hold_notification(app, mail, recipient_email, tracking_code, reason):
    """Send notification when package is on hold"""
    msg = Message(
        subject=f"Package On Hold: {tracking_code}",
        sender=app.config['MAIL_USERNAME'],
        recipients=[recipient_email]
    )
    msg.body = f"""
    Your package ({tracking_code}) is currently on hold.
    
    Reason: {reason}
    
    We will notify you once the package resumes movement.
    
    Track your package: {app.config['BASE_URL']}/track/{tracking_code}
    """
    
    Thread(target=send_async_email, args=(app, msg)).start()

# SMS notifications (optional - requires Twilio)
def send_sms_notification(phone_number, message):
    """Send SMS notification"""
    account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
    auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
    
    if account_sid and auth_token:
        client = Client(account_sid, auth_token)
        
        message = client.messages.create(
            body=message,
            from_=os.environ.get('TWILIO_PHONE_NUMBER'),
            to=phone_number
        )
        return message.sid
    return None