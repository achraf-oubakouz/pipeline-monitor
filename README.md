# Pipeline Monitor 
LLM-powered data pipeline monitoring system with real-time anomaly detection and natural language explanations.

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Airflow Dashboard
![Airflow](screenshots/airflow.png)

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logo=groq&logoColor=white)
![Meta](https://img.shields.io/badge/Llama_3.3-0467DF?style=for-the-badge&logo=meta&logoColor=white)

##  Architecture
```
Raw Data → Kafka → Airflow Pipeline → PostgreSQL
                                          ↓
                                  Anomaly Detector
                                          ↓
                                    Mistral LLM
                                          ↓
                                  FastAPI Dashboard
```
##  How It Works

1. **Data Ingestion** — raw sales data is sent to Kafka as a stream
2. **Pipeline** — Airflow picks up the data, cleans and transforms it, then stores it in PostgreSQL
3. **Anomaly Detection** — the monitor scans the database for missing values, negative totals, and revenue spikes
4. **LLM Explanation** — detected anomalies are sent to Llama 3.3 via Groq which explains them in plain English and suggests possible causes
5. **Dashboard** — FastAPI serves everything via a REST API you can query from any browser

##  How To Run

### Prerequisites
- Docker Desktop
- Groq API key (free at [console.groq.com](https://console.groq.com))
- Python 3.10+

### Steps

1. **Clone the repo**
```bash
git clone https://github.com/achraf-oubakouz/pipeline-monitor
cd pipeline-monitor
```

2. **Add your Groq API key**
```bash
echo GROQ_API_KEY=your_key_here > .env
```

3. **Start the containers**
```bash
docker-compose up -d
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Run the pipeline**
```bash
python -m pipelines.sales_pipeline
```

6. **Start the dashboard**
```bash
python -m uvicorn dashboard.app:app --reload
```

### Endpoints
| URL | Description |
|---|---|
| `http://localhost:8000/` | Pipeline status |
| `http://localhost:8000/anomalies` | Detected anomalies |
| `http://localhost:8000/explain/0` | LLM explanation of first anomaly |