import json
import os
from indicators.url.services.prediction_service import UrlPredictionService
from indicators.ip.services.prediction_service import IpPredictionService
from indicators.domain.services.prediction_service import DomainPredictionService
from indicators.body.services.prediction_service import BodyPredictionService
from utils.priority import priority_predict
from utils.brute_force_protection import BruteForceProtection
from indicators.url.services.prediction_service import UrlPredictionService
from indicators.ip.services.prediction_service import IpPredictionService
from indicators.domain.services.prediction_service import DomainPredictionService
from indicators.body.services.prediction_service import BodyPredictionService
from honeypot.services.adaptive_honeypot_service import AdaptiveHoneypotService
from utils.priority import priority_predict

class PhishingDetectionService:
    def __init__(self):
        self.url_prediction_service = UrlPredictionService()
        self.ip_prediction_service = IpPredictionService()
        self.domain_prediction_service = DomainPredictionService()
        self.body_prediction_service = BodyPredictionService()
        self.honeypot_service = AdaptiveHoneypotService()

    def detect_phishing(self, data):
        ordered_predictors = sorted(priority_predict.items(), key=lambda item: item[1])

        for predictor, _ in ordered_predictors:
            if predictor == "IP" and "ip" in data:
                ip_result = self.ip_prediction_service.predict(data["ip"])
                if ip_result == 1:
                    data['predictor'] = 'IP'
                    self.honeypot_service.add_to_honeypot(data)
                    return {"result": 1, "message": "Phishing detected", "predictor": "IP"}

            if predictor == "URL" and "urls" in data:
                for url in data["urls"]:
                    url_result = self.url_prediction_service.predict(url)
                    if url_result == 1:
                        data['predictor'] = 'URL'
                        self.honeypot_service.add_to_honeypot(data)
                        return {"result": 1, "message": "Phishing detected", "predictor": "URL"}

            if predictor == "Domain" and "domain" in data:
                domain_result = self.domain_prediction_service.predict(data["domain"])
                if domain_result == 1:
                    data['predictor'] = 'Domain'
                    self.honeypot_service.add_to_honeypot(data)
                    return {"result": 1, "message": "Phishing detected", "predictor": "Domain"}

            if predictor == "Body" and "body" in data:
                body_result = self.body_prediction_service.predict(data["body"])
                if body_result == 1:
                    data['predictor'] = 'Body'
                    self.honeypot_service.add_to_honeypot(data)
                    return {"result": 1, "message": "Phishing detected", "predictor": "Body"}

        return {"result": 0, "message": "Phishing not detected"}
    
    def check_brute_force(self, ip):
        return self.brute_force_protection.check_attempts(ip)

    def is_ip_blocked(self, ip):
        return self.brute_force_protection.is_blocked(ip)