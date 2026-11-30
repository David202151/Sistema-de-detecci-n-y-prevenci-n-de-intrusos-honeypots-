from datetime import datetime

class BruteForcePreventionService:
    def __init__(self):
        self.attempts = []

    def record_attempt(self, username, ip, status):
        self.attempts.append({
            'username': username,
            'ip': ip,
            'timestamp': datetime.now().isoformat(),
            'status': status
        })

    def get_brute_force_attempts(self):
        return self.attempts