import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import joblib
from pydantic import BaseModel

# Load models
logistic_model = joblib.load("models/logistic_regression_model.joblib")
decision_tree_model = joblib.load("models/decision_tree_model.joblib")
scaler = joblib.load("models/scaler.joblib")

app = FastAPI()

# Mount frontend using absolute path
frontend_path = os.path.join(os.path.dirname(__file__), "frontend")
app.mount("/frontend", StaticFiles(directory=frontend_path), name="frontend")

# Prediction endpoint
class InputData(BaseModel):
    variance: float
    skewness: float
    curtosis: float
    entropy: float
    model: str


@app.post("/predict")
def predict(data: InputData):
    # Prepare input
    X = [[data.variance, data.skewness, data.curtosis, data.entropy]]
    X_scaled = scaler.transform(X)

    # Select model
    if data.model == "logistic":
        raw_prediction = logistic_model.predict(X_scaled)[0]
    else:
        raw_prediction = decision_tree_model.predict(X_scaled)[0]

    # Convert numeric prediction to readable text
    # Assuming 0 = Fake, 1 = Authenticated
    prediction_text = "Authenticated" if raw_prediction == 1 else "Fake"

    # Return JSON
    return {"prediction": prediction_text}
