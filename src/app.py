from fastapi import FastAPI
from src.predict import FraudModel
from src.schema import Transaction

app = FastAPI()

model = FraudModel()

@app.post("/predict")
def predict(transaction: Transaction):
    return model.predict(transaction.features)

@app.get("/")
def home():
    return {"message": "Fraud Detection API Running"}