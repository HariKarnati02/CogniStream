
import os
import json
import clickhouse_connect
from dotenv import load_dotenv

load_dotenv()

client = clickhouse_connect.get_client(
    host="127.0.0.1",
    port=8123,
    username="default",
    password=os.getenv("CLICKHOUSE_PASSWORD"),
    database="cognistream"
)

# Activity-wise analysis
activity = client.query("""
    SELECT activity, COUNT(*)
    FROM developer_activities
    GROUP BY activity
""")

# Source-wise analysis
source = client.query("""
    SELECT source, COUNT(*)
    FROM developer_activities
    GROUP BY source
""")

# Hour-wise analysis
hour = client.query("""
    SELECT hour, COUNT(*)
    FROM developer_activities
    GROUP BY hour
    ORDER BY hour
""")

# Prepare report
report = {
    "activity_analysis": dict(activity.result_rows),
    "source_analysis": dict(source.result_rows),
    "hour_analysis": dict(hour.result_rows)
}

# Save JSON report
os.makedirs("data/processed", exist_ok=True)

with open("data/processed/clickhouse_analysis.json", "w") as file:
    json.dump(report, file, indent=4)

print("Analysis report generated successfully!")

client.close()