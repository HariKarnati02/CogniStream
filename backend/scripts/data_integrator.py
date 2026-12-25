import json

# Read all three datasets
with open("data/processed/github_processed.json", "r") as file:
    github_data = json.load(file)

with open("data/raw/slack_events.json", "r") as file:
    slack_data = json.load(file)

with open("data/raw/activitywatch_events.json", "r") as file:
    activity_data = json.load(file)

# Create common dataset
unified_data = []

# Standardize GitHub data
for event in github_data:
    unified_data.append({
        "source": "GitHub",
        "developer": event["developer"],
        "activity": event["event_type"],
        "timestamp": event["created_at"]
    })

# Standardize Slack data
for event in slack_data:
    unified_data.append({
        "source": "Slack",
        "developer": event["developer"],
        "activity": "Messages sent: " + str(event["messages_sent"]),
        "timestamp": event["timestamp"]
    })

# Standardize ActivityWatch data
# Standardize ActivityWatch data
for event in activity_data:
    unified_data.append({
        "source": "ActivityWatch",
        "developer": event["developer"],
        "activity": event["activity"],
        "timestamp": event["timestamp"]
    })

# Save standardized data
with open("data/processed/unified_activity.json", "w") as file:
    json.dump(unified_data, file, indent=4)

print("Data standardization completed!")
print("Total records:", len(unified_data))