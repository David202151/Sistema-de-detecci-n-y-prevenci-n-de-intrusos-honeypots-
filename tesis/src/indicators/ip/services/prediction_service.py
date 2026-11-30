import pandas as pd
from indicators.ip.features.check_report import IPChecker
from indicators.ip.utils.constants import IP_DATASET_PATH
import logging

class IpPredictionService:
    def __init__(self):
        self.processed_dataset_path = IP_DATASET_PATH

    def predict(self, ip=None):
        try:
            ip_checker = IPChecker(IP_DATASET_PATH)
            if ip is None:
                result, ip = ip_checker.check_user_input_ip()
            else:
                result = ip_checker.is_ip_in_list(ip)
            
            if result == 1:
                print(f"La IP '{ip}' está en la lista de IPs maliciosas.")
                return 1
            else:
                print(f"La IP '{ip}' está en la lista de IPs maliciosas.")
                return 0
        except Exception as e:
            logging.error("Error predicting IP: %s", str(e))
            return 1

if __name__ == "__main__":
    service = IpPredictionService()
    service.predict()