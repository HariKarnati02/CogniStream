
import requests
import json
import os

# GitHub username
USERNAME = "HariKarnati02"

# GitHub public events API
url = f"https://api.github.com/users/{USERNAME}/events/public"

# Fetch developer activity
response = requests.get(url, timeout=30)

if response.status_code == 200:
    events = response.json()

    # Save raw data
    output_path = "data/raw/github_events.json"

    os.makedirs("data/raw", exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print("GitHub data collected successfully!")
    print("Total events:", len(events))
    print("Saved to:", output_path)

else:
    print("Error:", response.status_code)
    print(response.text)
