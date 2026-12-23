import json
import os

# Sample Slack activity data
slack_data = [
    {
        "developer": "Hari",
        "channel": "general",
        "messages_sent": 12,
        "timestamp": "2026-12-23 09:00:00"
    },
    {
        "developer": "Hari",
        "channel": "development",
        "messages_sent": 8,
        "timestamp": "2026-12-23 10:00:00"
    },
    {
        "developer": "Hari",
        "channel": "project",
        "messages_sent": 5,
        "timestamp": "2026-12-23 11:00:00"
    }
]

# Create output folder
os.makedirs("data/raw", exist_ok=True)

# Save data
with open("data/raw/slack_events.json", "w", encoding="utf-8") as file:
    json.dump(slack_data, file, indent=4)

print("Slack mock data collected successfully!")
print("Total records:", len(slack_data))