import logging
import json
from datetime import datetime
from collections import Counter
import os

HONEYPOT_FILE = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data', 'honeypot.json')

class AdaptiveHoneypotService:
    def __init__(self):
        self.honeypot_emails = self.load_honeypot_data()
        self.attack_patterns = Counter()
        self.last_analysis_time = datetime.now()
        self.update_attack_patterns_from_existing_data()

    def load_honeypot_data(self):
        if os.path.exists(HONEYPOT_FILE):
            with open(HONEYPOT_FILE, 'r') as f:
                return json.load(f)
        return []

    def update_attack_patterns_from_existing_data(self):
        for email in self.honeypot_emails:
            self.attack_patterns[email.get('predictor', 'Unknown')] += 1

    def add_to_honeypot(self, email_data):
        self.honeypot_emails.append(email_data)
        self.update_attack_patterns(email_data)
        self.save_honeypot_data()
        logging.info(f"Email added to honeypot: {email_data['subject']}")
        self.analyze_and_adapt()

    def update_attack_patterns(self, email_data):
        self.attack_patterns[email_data.get('predictor', 'Unknown')] += 1

    def save_honeypot_data(self):
        with open(HONEYPOT_FILE, 'w') as f:
            json.dump(self.honeypot_emails, f)

    def analyze_and_adapt(self):
        current_time = datetime.now()
        if (current_time - self.last_analysis_time).total_seconds() > 3600:  # Analizar cada hora
            self.last_analysis_time = current_time
            self.adjust_detection_rules()

    def adjust_detection_rules(self):
        most_common_predictor = self.attack_patterns.most_common(1)[0][0]
        logging.info(f"Adjusting detection rules. Most common attack vector: {most_common_predictor}")
        # Aquí implementarías la lógica para ajustar las reglas de detección
        # Por ejemplo, podrías aumentar la sensibilidad del predictor más común

    def get_honeypot_emails(self):
        return self.honeypot_emails

    def get_attack_patterns(self):
        return dict(self.attack_patterns)