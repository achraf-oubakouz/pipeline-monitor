from fastapi import FastAPI
from monitor.anomaly_detector import detect_anomalies
from llm.explainer import explain_anomaly

app = FastAPI()

@app.get("/")
def home():
    return {"status": "pipeline monitor is running"}

@app.get("/anomalies")
def anomalies():
    return detect_anomalies()

@app.get("/explain/{anomaly_id}")
def explain(anomaly_id: int):
    anomalies = detect_anomalies()
    return explain_anomaly(anomalies[anomaly_id])