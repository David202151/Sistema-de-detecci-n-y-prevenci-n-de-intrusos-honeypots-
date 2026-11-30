import pandas as pd
from indicators.domain.features.check_report import DomainChecker
from indicators.domain.utils.constants import DOMAIN_DATASET_PATH
import logging

class DomainPredictionService:
    def __init__(self):
        self.processed_dataset_path = DOMAIN_DATASET_PATH

    def predict(self, domain=None):
        try:
            domain_checker = DomainChecker(DOMAIN_DATASET_PATH)
            if domain is None:
                result, domain = domain_checker.check_user_input_domain()
            else:
                result = domain_checker.is_domain_in_list(domain)
            
            if result == 1:
                print(f"El dominio '{domain}' está en la lista de dominios maliciosos.")
                return 1
            else:
                print(f"El dominio '{domain}' no está en la lista de dominios maliciosos.")
                return 0
        except Exception as e:
            logging.error("Error predicting Domain: %s", str(e))
            return 1

if __name__ == "__main__":
    service = DomainPredictionService()
    service.predict()