
import json
import os

# Sample IDE activity data
activity_data = [
    {
        "developer": "Hari",
        "application": "VS Code",
        "activity": "Coding",
        "duration_minutes": 60,
        "timestamp": "2026-12-23 09:00:00"
    },
    {
        "developer": "Hari",
        "application": "Chrome",
        "activity": "Research",
        "duration_minutes": 25,
        "timestamp": "2026-12-23 10:00:00"
    },
    {
        "developer": "Hari",
        "application": "VS Code",
        "activity": "Debugging",
        "duration_minutes": 30,
        "timestamp": "2026-12-23 11:00:00"
    }
]

# Create output folder
os.makedirs("data/raw", exist_ok=True)

# Save activity data
with open("data/raw/activitywatch_events.json", "w", encoding="utf-8") as file:
    json.dump(activity_data, file, indent=4)

print("ActivityWatch mock data collected successfully!")
print("Total records:", len(activity_data))
