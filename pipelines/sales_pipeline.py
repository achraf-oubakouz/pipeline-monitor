import pandas as pd
import os
import sqlalchemy as sa
from datetime import datetime, timedelta
import random

def get_engine():
        host = os.getenv("DB_HOST", "localhost")
        return sa.create_engine(f"postgresql://admin:admin123@{host}:5432/pipeline_db")

def generate_sales_data(n_rows=100):
    products = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]
    
    data = []
    for _ in range(n_rows):
        date = (datetime.now() - timedelta(days=random.randint(0,30))).date()  # random number of days between 0 and 30
        product = random.choice(products)                  # pick from products list
        quantity = random.randint(1, 10)           # between 1 and 10
        price = round(random.uniform(100, 1500), 2)    # between 100 and 1500
        total = round(quantity * price, 2)                   # quantity x price
        
        data.append({
            "date": date,
            "product": product,
            "quantity": quantity,
            "price": price,
            "total": total
        })
    
    return pd.DataFrame(data)


def run_pipeline():
    df = generate_sales_data(100)
    engine = get_engine()
    df.to_sql("sales", engine, if_exists="replace", index=False)

if __name__ == "__main__":
    run_pipeline()