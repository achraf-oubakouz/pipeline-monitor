from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def explain_anomaly(anomaly):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": f"You are a helpful data engineer assistant. Explain this data pipeline anomaly in simple, conversational language — no bullet points, no markdown, no code examples. Just 2-3 clear sentences explaining what happened and what might have caused it: {anomaly}"}
        ]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    test_anomaly = {
        "type": "spike",
        "detail": "Found unusual spikes in: {datetime.date(2026, 3, 26): 30811.72}"
    }
    print(explain_anomaly(test_anomaly))