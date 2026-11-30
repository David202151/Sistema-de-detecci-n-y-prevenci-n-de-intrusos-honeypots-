from flask import Blueprint, jsonify
from threading import Thread
from indicators.url.services.model_trainer_service import UrlModelTrainerService
from indicators.url.services.prediction_service import UrlPredictionService
from flask import request
from concurrent.futures import ThreadPoolExecutor, as_completed
import multiprocessing
class UrlController:
    def __init__(self):
        self.blueprint = Blueprint("url_controller", __name__)
        self.blueprint.add_url_rule("/train", "train", self.train, methods=["GET"])
        self.blueprint.add_url_rule("/predict", "predict", self.predict, methods=["POST"])
        self.blueprint.add_url_rule("/predict/multiple", "predict_multiple", self.predict_multiple, methods=["POST"])
    def train(self):
        try:
            Thread(target=self.train_url_model).start()
            return jsonify({"message": "Model training started in the background"}), 202
        except Exception as e:
            return jsonify({"message": str(e)}), 500
        
    def predict(self):
        datos = request.get_json()
        prediction_service = UrlPredictionService()
        url = datos.get("url", "")
        prediction = prediction_service.predict(url)
        return jsonify({"prediction": prediction})
    
    def predict_url(self, url_data):
        prediction_service = UrlPredictionService()
        url = url_data.get("url", "")
        expected = url_data.get("expected", 0)
        prediction = prediction_service.predict(url)
        return {
            "url": url,
            "expected": expected,
            "predicted": prediction
        }

    def predict_multiple(self):
        datos = request.get_json()
        urls_data = datos.get("urls", [])
        
        results = []
        correct_predictions = 0
        incorrect_predictions = 0

        # Inicializar los contadores de la matriz de confusión
        TP = 0  # Verdadero Positivo
        FP = 0  # Falso Positivo
        FN = 0  # Falso Negativo
        TN = 0  # Verdadero Negativo

        # Usando ThreadPoolExecutor para paralelizar las predicciones
        with ThreadPoolExecutor(max_workers=10) as executor:
            future_to_url = {executor.submit(self.predict_url, url_data): url_data for url_data in urls_data}

            for future in as_completed(future_to_url):
                result = future.result()
                results.append(result)

                predicted = result["predicted"]
                expected = result["expected"]

                # Actualizar la matriz de confusión
                if predicted == 1 and expected == 1:
                    TP += 1
                elif predicted == 1 and expected == 0:
                    FP += 1
                elif predicted == 0 and expected == 1:
                    FN += 1
                elif predicted == 0 and expected == 0:
                    TN += 1

        # Mostrar la matriz de confusión en la consola
        print(f"Matriz de Confusión:\n")
        print(f"           Predicción")
        print(f"          Positivo  Negativo")
        print(f"Actual")
        print(f"Positivo    {TP}       {FN}")
        print(f"Negativo    {FP}       {TN}\n")

        # Crear un resumen de las predicciones
        summary = {
            "correct_predictions": TP + TN,
            "incorrect_predictions": FP + FN,
            "total": len(urls_data),
            "true_positive": TP,
            "false_positive": FP,
            "false_negative": FN,
            "true_negative": TN
        }

        return jsonify({"results": results, "summary": summary})

    def train_url_model(self):
        model_trainer = UrlModelTrainerService()
        model_trainer.train_model()
