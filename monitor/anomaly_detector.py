import pandas as pd
import sqlalchemy as sa
from pipelines.sales_pipeline import get_engine

def detect_anomalies():
    engine = get_engine()
    
    # check if table exists first
    if not sa.inspect(engine).has_table("sales"):
        print("Sales table does not exist yet, skipping anomaly detection.")
        return []
    
    df = pd.read_sql("SELECT * FROM sales", engine)
    
    if df.empty:
        print("No data in sales table yet.")
        return []
    
    anomalies = []

    if(df.isnull().any().any()):
        anomalies.append({
            "type": "missing_values",
            "detail": f"Found null values: {df.isnull().sum().to_dict()}"
        })

    if len(df[df["total"] <= 0]) > 0: 
        anomalies.append({
            "type": "zero/negative_totals",
            "detail" : "Found negative or zero values in totals"
        })

    daily_totals = df.groupby("date")["total"].sum()
    median = daily_totals.median()
    spikes = daily_totals[daily_totals > 2 * median]

    if( len(spikes) > 0):
        anomalies.append({
            "type": "spike",
            "detail" : f"Found unusual spikes in:  {spikes.to_dict()}"
        })


    return anomalies

if __name__ == "__main__":
    detect_anomalies()