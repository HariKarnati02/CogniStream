import json

# 1. Read raw GitHub data
input_path = "data/raw/github_events.json"

with open(input_path, "r", encoding="utf-8") as file:
    events = json.load(file)

# 2. Extract required information
processed_data = []

for event in events:
    data = {
        "event_id": event["id"],
        "event_type": event["type"],
        "developer": event["actor"]["login"],
        "repository": event["repo"]["name"],
        "created_at": event["created_at"]
    }

    processed_data.append(data)

# 3. Save processed data
output_path = "data/processed/github_processed.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(processed_data, file, indent=4)

print("Data processing completed!")
print("Total processed events:", len(processed_data))