import logging

class HoneypotService:
    def __init__(self):
        self.honeypot_emails = []

    def add_to_honeypot(self, email_data):
        self.honeypot_emails.append(email_data)
        logging.info(f"Email added to honeypot: {email_data['subject']}")

    def get_honeypot_emails(self):
        return self.honeypot_emails