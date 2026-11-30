import joblib
import pandas as pd
from indicators.body.features.text_preprocessing import TextProcessor
from indicators.body.utils.constants import MODEL_PATH, BODY_PROCESS_DATASET_PATH, VECTORIZER_PATH, SELECTER_PATH, ESCALADOR_PATH

class BodyPredictionService:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.selector = None
        self.scaler = None
        self.processed_dataset_path = BODY_PROCESS_DATASET_PATH
        self.load_model_vectorizer_selector_and_scaler()

    def load_model_vectorizer_selector_and_scaler(self):
        try:
            self.model = joblib.load(MODEL_PATH)
            self.vectorizer = joblib.load(VECTORIZER_PATH)
            self.selector = joblib.load(SELECTER_PATH)
            self.scaler = joblib.load(ESCALADOR_PATH)
            print("Model, vectorizer, selector, and scaler loaded successfully.")
        except FileNotFoundError:
            print("Model, vectorizer, selector, or scaler file not found. Please train the model first.")
        except Exception as e:
            print(f"An error occurred while loading the model, vectorizer, selector, or scaler: {e}")

    def predict(self, email_body):
        try:
            tp = TextProcessor()
            tokens = tp.preprocess_text(email_body)
            
            # Transformar tokens en características numéricas usando el vectorizador ajustado
            X = self.vectorizer.transform([" ".join(tokens)])
            
            # Seleccionar las mismas características que se usaron durante el entrenamiento
            X_new = self.selector.transform(X)
            
            # Aplicar el escalado usando el scaler cargado
            features = self.scaler.transform(X_new.toarray())
            
            # Realizar la predicción
            prediction = self.model.predict(features)[0]
            print(f"Prediction: {prediction}")
            return prediction
        except Exception as e:
            print(f"An error occurred while predicting the email body: {e}")
            return -1
