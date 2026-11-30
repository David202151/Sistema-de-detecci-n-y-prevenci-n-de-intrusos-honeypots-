import random

class DecoyGenerator:
    def __init__(self):
        self.subjects = [
            "Urgent: Your account has been locked",
            "Payment confirmation required",
            "Security alert: Unusual activity detected",
            "Update your information now",
            "Important: Action required on your account"
        ]
        self.bodies = [
            "We've detected unusual activity on your account. Please click the link below to verify your identity.",
            "Your recent payment could not be processed. Please update your payment information by following this link.",
            "For security reasons, we need you to confirm your account details. Click here to proceed.",
            "Your account will be suspended unless you update your information immediately. Use this link to update.",
            "We've made important changes to our security policy. Review and accept the changes here to continue using our services."
        ]

    def generate_decoy_email(self, attack_patterns):
        subject = self.generate_subject(attack_patterns)
        body = self.generate_body(attack_patterns)
        return {"subject": subject, "body": body}

    def generate_subject(self, attack_patterns):
        # En una implementación más avanzada, podrías usar attack_patterns para personalizar el asunto
        return random.choice(self.subjects)

    def generate_body(self, attack_patterns):
        # En una implementación más avanzada, podrías usar attack_patterns para personalizar el cuerpo
        return random.choice(self.bodies)

    def generate_decoy_url(self):
        domains = ["secure-login.com", "account-verify.net", "safety-check.org"]
        paths = ["login", "verify", "secure", "update"]
        return f"https://www.{random.choice(domains)}/{random.choice(paths)}"