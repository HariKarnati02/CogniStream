import json
from collections import Counter

# Read processed data
input_path = "data/processed/github_processed.json"

with open(input_path, "r", encoding="utf-8") as file:
    events = json.load(file)

# Count event types
event_counts = Counter(event["event_type"] for event in events)

# Count repository activity
repo_counts = Counter(event["repository"] for event in events)

# Display summary
print("===== CogniStream Activity Summary =====")

print("Total Events:", len(events))

print("\nEvent Type Summary:")
for event, count in event_counts.items():
    print(event, ":", count)

print("\nRepository Activity:")
for repo, count in repo_counts.items():
    print(repo, ":", count)