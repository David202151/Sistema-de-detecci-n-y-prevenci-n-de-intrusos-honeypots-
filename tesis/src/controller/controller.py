from flask import Blueprint, jsonify, request
import logging
from services.phishing_detection_service import PhishingDetectionService
import re

logging.basicConfig(level=logging.DEBUG)

class Controller:
    def __init__(self):
        self.blueprint = Blueprint("controller", __name__)
        self.phishing_detection_service = PhishingDetectionService()
        self.blueprint.add_url_rule("/predict", "predict", self.predict, methods=["POST"])
        self.blueprint.add_url_rule("/honeypot", "honeypot", self.get_honeypot, methods=["GET"])

    def predict(self):
        try:
            client_ip = request.remote_addr
            if self.phishing_detection_service.is_ip_blocked(client_ip):
                return jsonify({"error": "Too many attempts. Please try again later."}), 429

            if not self.phishing_detection_service.check_brute_force(client_ip):
                return jsonify({"error": "Too many attempts. Please try again later."}), 429

            datos = request.get_json()
            if not datos:
                logging.error("No se recibieron datos JSON")
                return jsonify({"error": "Invalid input, expected JSON"}), 415

            data = {
                "ip": datos.get("sender_ip", ""),
                "urls": self.extract_urls(datos.get("body", "")),
                "domain": datos.get("sender_domain", ""),
                "body": datos.get("body", ""),
                "subject": datos.get("subject", ""),
                "sender_email": datos.get("sender_email", ""),
                "recipient_email": datos.get("recipient_email", "")
            }

            result = self.phishing_detection_service.detect_phishing(data)
            logging.info(f"Resultado: {result}")
            return jsonify(result)
        except Exception as e:
            logging.error(f"Error en predict: {str(e)}", exc_info=True)
            return jsonify({"error": str(e)}), 500

    def get_honeypot(self):
        try:
            honeypot_emails = self.phishing_detection_service.honeypot_service.get_honeypot_emails()
            return jsonify({"honeypot_emails": honeypot_emails})
        except Exception as e:
            logging.error(f"Error en get_honeypot: {str(e)}", exc_info=True)
            return jsonify({"error": str(e)}), 500

    def extract_urls(self, body):
        url_pattern = re.compile(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+')
        return url_pattern.findall(body)