# Pipeline Monitor 
LLM-powered data pipeline monitoring system with real-time anomaly detection and natural language explanations.

## Tech Stack
| Layer | Technology |
|---|---|
| Data Processing | Pandas, SQLAlchemy |
| Database | Postgres |
| Streaming | Kafka |
| Orchestration | Airflow |
| LLM | Mistral |
| API | FastAPI |
| Infrastructure | Docker |

## Architecture
```
Raw Data → Kafka → Airflow Pipeline → PostgreSQL
                                          ↓
                                  Anomaly Detector
                                          ↓
                                    Mistral LLM
                                          ↓
                                  FastAPI Dashboard
```

## How It Works

1. **Data Ingestion** — raw sales data is sent to Kafka as a stream
2. **Pipeline** — Airflow picks up the data, cleans and transforms it, then stores it in PostgreSQL
3. **Anomaly Detection** — the monitor scans the database for missing values, negative totals, and revenue spikes
4. **LLM Explanation** — detected anomalies are sent to Mistral which explains them in plain English and suggests possible causes
5. **Dashboard** — FastAPI serves everything via a REST API you can query from any browser

## How To Run

### Prerequisites
- Docker Desktop
- Ollama with Mistral (`ollama pull mistral`)
- Python 3.10+

### Steps

1. **Clone the repo**
```bash
git clone https://github.com/achraf-oubakouz/pipeline-monitor
cd pipeline-monitor
```

2. **Start the containers**
```bash
docker-compose up -d
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the pipeline**
```bash
python -m pipelines.sales_pipeline
```

5. **Start the dashboard**
```bash
python -m uvicorn dashboard.app:app --reload
```

### Endpoints
| URL | Description |
|---|---|
| `http://localhost:8000/` | Pipeline status |
| `http://localhost:8000/anomalies` | Detected anomalies |
| `http://localhost:8000/explain/0` | LLM explanation of first anomaly |



