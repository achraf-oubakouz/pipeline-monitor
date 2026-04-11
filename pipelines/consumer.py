from kafka import KafkaConsumer
from datetime import datetime
from pipelines.sales_pipeline import get_engine
import os
import json
import sqlalchemy as sa
import pandas as pd


engine = get_engine()

def run_consumer():
    kafka_host = os.getenv("KAFKA_HOST", "localhost")
    kafka_port = "9092" if kafka_host == "kafka" else "29092"
    consumer = KafkaConsumer(
        'sales_data',
        bootstrap_servers=f'{kafka_host}:{kafka_port}',
        value_deserializer=lambda v: json.loads(v.decode('utf-8')),
        consumer_timeout_ms=5000,
        auto_offset_reset='earliest',
        group_id=f'pipeline-monitor-{int(datetime.now().timestamp())}'
    )

    engine = get_engine()
    count = 0
    for message in consumer:
        pd.DataFrame([message.value]).to_sql("sales", engine, if_exists="append", index=False)
        print(f"Message received: {message.value}")
        count += 1
    
    print(f"Consumer finished. Processed {count} messages.")

if __name__ == "__main__":
    run_consumer()