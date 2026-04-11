from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

sys.path.insert(0, '/opt/airflow/dags')

def run_pipeline_task():
    from pipelines.producer import run_producer
    run_producer()

def run_consumer_task():
    from pipelines.consumer import run_consumer
    run_consumer()

def run_detector_task():
    from monitor.anomaly_detector import detect_anomalies
    detect_anomalies()

with DAG(
    'pipeline_monitor',
    start_date=datetime(2026, 1, 1),
    schedule_interval='@hourly',
    catchup=False
) as dag:

    task1 = PythonOperator(
        task_id='run_pipeline',
        python_callable=run_pipeline_task
    )

    task2 = PythonOperator(
        task_id='run_consumer',
        python_callable=run_consumer_task
    )

    task3 = PythonOperator(
        task_id='detect_anomalies',
        python_callable=run_detector_task
    )

task1 >> task2 >> task3