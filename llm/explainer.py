import requests


def explain_anomaly(anomaly):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": f"You are a data engineer assistant. Explain this anomaly in a data pipeline and suggest a possible cause: {anomaly}",
            "stream": False
        }
    )

    return response.json()["response"]

if __name__ == "__main__":
    test_anomaly = {
        "type": "spike",
        "detail": "Found unusual spikes in: {datetime.date(2026, 3, 26): 30811.72}"
    }
    print(explain_anomaly(test_anomaly))