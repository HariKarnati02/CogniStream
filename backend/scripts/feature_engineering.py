
import json
from datetime import datetime

# Read cleaned data
input_path = "data/processed/cleaned_activity.json"

with open(input_path, "r", encoding="utf-8") as file:
    data = json.load(file)

print("Cleaned data loaded successfully!")
print("Total records:", len(data))

# Create new features
for record in data:
    if record["timestamp"]:
        date_time = datetime.fromisoformat(
            record["timestamp"].replace("Z", "+00:00")
        )

        record["hour"] = date_time.hour
        record["day"] = date_time.strftime("%A")

# Display results
print("\nFeature Engineering Results:")

for record in data:
    print(
        record["source"],
        record["activity"],
        record.get("hour"),
        record.get("day")
    )

# Save feature-engineered data
output_path = "data/processed/feature_engineered.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("\nFeature engineering completed!")
print("Output saved to:", output_path)
