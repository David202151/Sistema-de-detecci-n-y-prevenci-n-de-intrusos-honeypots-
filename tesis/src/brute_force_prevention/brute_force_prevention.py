from collections import defaultdict
from datetime import datetime, timedelta

class BruteForcePreventionSystem:
    def __init__(self, max_attempts=5, block_time_minutes=15):
        self.max_attempts = max_attempts
        self.block_time = timedelta(minutes=block_time_minutes)
        self.attempts = defaultdict(list)

    def record_failed_attempt(self, ip):
        current_time = datetime.now()
        self.attempts[ip].append(current_time)
        self.clean_old_attempts(ip)

    def is_ip_blocked(self, ip):
        self.clean_old_attempts(ip)
        return len(self.attempts[ip]) >= self.max_attempts

    def clean_old_attempts(self, ip):
        current_time = datetime.now()
        self.attempts[ip] = [attempt for attempt in self.attempts[ip] 
                            if current_time - attempt < self.block_time]

    def reset_attempts(self, ip):
        self.attempts[ip] = []