from kafka import KafkaProducer
from pipelines.sales_pipeline import generate_sales_data
import json
import os


def run_producer():
    kafka_host = os.getenv("KAFKA_HOST", "localhost")
    kafka_port = "9092" if kafka_host == "kafka" else "29092"
    producer = KafkaProducer(
        bootstrap_servers=f'{kafka_host}:{kafka_port}',
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    df = generate_sales_data(100)

    for i, (index, row) in enumerate(df.iterrows()):
        message = row.to_dict()
        message['date'] = str(message['date'])
        
        producer.send('sales_data', message)

        if i % 10 == 0:
            print(f"Sent {i}/100 messages")

    producer.flush()
    print("Done.")

if __name__ == "__main__":
    run_producer()