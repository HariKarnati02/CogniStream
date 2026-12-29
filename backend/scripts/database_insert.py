
import os
import json
import clickhouse_connect
from dotenv import load_dotenv

load_dotenv()

# Load processed data
with open("data/processed/feature_engineered.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Connect to ClickHouse
client = clickhouse_connect.get_client(
    host="127.0.0.1",
    port=8123,
    username="default",
    password=os.getenv("CLICKHOUSE_PASSWORD"),
    database="cognistream"
)

# Prepare records
records = [
    (
        item["source"],
        item["developer"],
        item["activity"],
        item["timestamp"],
        item["hour"],
        item["day"]
    )
    for item in data
]

# Insert records
client.insert(
    "developer_activities",
    records,
    column_names=[
        "source", "developer", "activity",
        "timestamp", "hour", "day"
    ]
)

print("Records inserted successfully:", len(records))

client.close()
