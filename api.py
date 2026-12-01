
import json, joblib, pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
model = joblib.load("model.joblib")

class Person(BaseModel):
    age: int
    workclass: str
    education_num: int
    marital_status: str
    occupation: str
    relationship: str
    race: str
    sex: str
    capital_gain: int
    capital_loss: int
    hours_per_week: int
    native_country: str

@app.post("/predict")
def predict(p: Person):
    data = p.dict()
    data["capital_net"] = data["capital_gain"] - data["capital_loss"]
    X = pd.DataFrame([data])
    pred = int(model.predict(X)[0])
    result = {"prediction": ">50K" if pred == 1 else "<=50K"}
    if hasattr(model, "predict_proba"):
        result["probability"] = float(model.predict_proba(X)[0][1])
    return result

@app.get("/metrics")
def metrics():
    return json.load(open("metrics.json"))

@app.get("/importance")
def importance():
    return json.load(open("importance.json"))
