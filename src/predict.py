import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
model_path = os.path.join(BASE_DIR, "models", "model.pkl")

class FraudModel:
    def __init__(self):
        self.model = joblib.load(model_path)

    def predict(self, data):
        data = np.array(data).reshape(1, -1)   # ✅ IMPORTANT FIX

        prob = self.model.predict_proba(data)[0][1]

        return {
            "fraud": int(prob > 0.7),
            "confidence": float(prob)
        }