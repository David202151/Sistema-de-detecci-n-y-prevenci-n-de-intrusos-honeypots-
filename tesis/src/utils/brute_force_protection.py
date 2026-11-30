import time
from collections import defaultdict

class BruteForceProtection:
    def __init__(self, max_attempts=5, block_time=300):
        self.max_attempts = max_attempts
        self.block_time = block_time
        self.attempts = defaultdict(list)

    def check_attempts(self, ip):
        current_time = time.time()
        self.attempts[ip] = [t for t in self.attempts[ip] if current_time - t < self.block_time]
        
        if len(self.attempts[ip]) >= self.max_attempts:
            return False
        
        self.attempts[ip].append(current_time)
        return True

    def is_blocked(self, ip):
        current_time = time.time()
        self.attempts[ip] = [t for t in self.attempts[ip] if current_time - t < self.block_time]
        return len(self.attempts[ip]) >= self.max_attempts