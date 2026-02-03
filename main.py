from fastapi import FastAPI
from model import PatientData
from decision_engine import evaluate_patient

app = FastAPI(title="Clinical Decision Support Engine")

@app.post("/analyze")
def analyze_patient(patient: PatientData):
    return evaluate_patient(patient)
