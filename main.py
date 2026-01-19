from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema import CarFeatures, PredictionResponse
from model import load_artifacts, predict_price


application = FastAPI(title="Car Price Prediction API", description="API to predict car prices based on features", version="1.0.0")

@application.on_event("startup")
def startup_event():
    load_artifacts()

@application.get("/")
def test():
    return JSONResponse(status_code=200 ,content = {"success":True,"message": "Car Price Prediction API is up and running!"})

@application.post("/predict", response_model=PredictionResponse)
def predict(features: CarFeatures):
    price = predict_price(features.model_dump())
    return PredictionResponse(prediction_price=price)

