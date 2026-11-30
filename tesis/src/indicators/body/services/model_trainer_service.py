import logging
import os
from src.indicators.body.features.preprocessing import process_emails
from src.indicators.body.trainning.body_trainning import BodyModelTrainer
from src.indicators.body.utils.constants import BODY_PROCESS_DATASET_PATH, MODEL_PATH, VECTORIZER_PATH, SELECTER_PATH, CSV_PATH, ESCALADOR_PATH

class BodyModelTrainerService:
    def __init__(self):
        self.body_trainer = BodyModelTrainer(BODY_PROCESS_DATASET_PATH, MODEL_PATH, VECTORIZER_PATH, SELECTER_PATH, ESCALADOR_PATH)

    def train_model(self):
        try:
            self.body_trainer.load_dataset()
            self.body_trainer.load_vectorizer_and_selector()
            self.body_trainer.split_dataset()
            self.body_trainer.train_model()
            self.body_trainer.evaluate_model()
            self.body_trainer.save_model()
            return "Body model trained successfully"
        except Exception as e:
            logging.error("Error training Body model: %s", str(e))
            raise
if __name__ == "__main__":
    trainer = BodyModelTrainerService()
    trainer.train_model()