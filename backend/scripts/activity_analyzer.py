
import json

# Load feature-engineered data
input_path = "data/processed/feature_engineered.json"

with open(input_path, "r", encoding="utf-8") as file:
    data = json.load(file)

print("Data loaded successfully!")
print("Total activities:", len(data))

from collections import Counter

# Count activity types
activity_counts = Counter(
    record["activity"] for record in data
)

print("\nActivity Analysis:")

for activity, count in activity_counts.items():
    print(activity, ":", count)


print("\nActivity Distribution:")

total_activities = len(data)

for activity, count in activity_counts.items():
    percentage = (count / total_activities) * 100

    print(activity, ":", round(percentage, 2), "%")

# Count activities by source
source_counts = Counter(
    record["source"] for record in data
)

print("\nSource-wise Activity Analysis:")

for source, count in source_counts.items():
    print(source, ":", count)


# Prepare analysis results
analysis_results = {
    "total_activities": total_activities,
    "activity_counts": dict(activity_counts),
    "source_counts": dict(source_counts)
}

# Save analysis results
output_path = "data/processed/activity_analysis.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(analysis_results, file, indent=4)

print("\nAnalysis results saved successfully!")
print("Output file:", output_path)

