from flask import Blueprint, jsonify
from threading import Thread
from indicators.body.services.model_trainer_service import BodyModelTrainerService
from indicators.body.services.prediction_service import BodyPredictionService
from flask import request
import multiprocessing
from concurrent.futures import ThreadPoolExecutor, as_completed
class BodyController:
    def __init__(self):
        self.blueprint = Blueprint("body_controller", __name__)
        self.blueprint.add_url_rule("/train", "train", self.train, methods=["GET"])
        self.blueprint.add_url_rule("/predict", "predict", self.predict, methods=["POST"])
        self.blueprint.add_url_rule("/predict/multiple", "predict_multiple", self.predict_multiple, methods=["POST"])

    def train(self):
        try:
            Thread(target=self.train_body_model).start()
            return jsonify({"message": "Model training started in the background"}), 202
        except Exception as e:
            return jsonify({"message": str(e)}), 500

    def train_body_model(self):
        model_trainer = BodyModelTrainerService()
        model_trainer.train_model()

    
    def predict(self):
        return jsonify({"message": "Predicting body"})
    
    def predict_email(self, emaill_data):
        prediction_service = BodyPredictionService()
        email = emaill_data.get("email", "")
        expected = emaill_data.get("expected", 0)
        prediction = prediction_service.predict(email)
        return {
            "body": email,
            "expected": int(expected),
            "predicted": int(prediction)
        }

    def predict_multiple(self):
        datos = request.get_json()
        emails_data = datos.get("emails", [])
        results = []

        # Inicializar los contadores de la matriz de confusión
        TP = 0
        FP = 0
        FN = 0
        TN = 0

        # Usando ThreadPoolExecutor para paralelizar las predicciones
        with ThreadPoolExecutor(max_workers=multiprocessing.cpu_count()) as executor:
            future_to_email = {executor.submit(self.predict_email, email_data): email_data for email_data in emails_data}

            for future in as_completed(future_to_email):
                result = future.result()
                results.append(result)

                predicted = result["predicted"]
                expected = result["expected"]
                

                if(expected == 1 and predicted == 1):
                    TP += 1
                elif(expected == 0 and predicted == 1):
                    FP += 1
                elif(expected == 1 and predicted == 0):
                    FN += 1
                elif(expected == 0 and predicted == 0):
                    TN += 1
        
        print(f"Matriz de Confusión:\n")
        print(f"           Predicción")
        print(f"          Positivo  Negativo")
        print(f"Actual")
        print(f"Positivo    {TP}       {FP}")
        print(f"Negativo    {FN}       {TN}\n")

        summary = {
            "correct_predictions": TP + TN,
            "incorrect_predictions": FP + FN,
            "total": len(emails_data),
            "true_positive": TP,
            "false_positive": FP,
            "false_negative": FN,
            "true_negative": TN
        }

        return jsonify({"results": results, "summary": summary})
