
import json

# Load ActivityWatch data
input_path = "data/raw/activitywatch_events.json"

with open(input_path, "r", encoding="utf-8") as file:
    data = json.load(file)

print("ActivityWatch data loaded successfully!")
print("Total records:", len(data))

# Display activity durations
print("\nActivity Durations:")

for record in data:
    print(record["activity"], ":", record["duration_minutes"], "minutes")


from collections import defaultdict

# Calculate activity-wise duration
activity_time = defaultdict(int)

for record in data:
    activity = record["activity"]
    duration = record["duration_minutes"]

    activity_time[activity] += duration

print("\nActivity-wise Time:")

for activity, duration in activity_time.items():
    print(activity, ":", duration, "minutes")

# Calculate total focus time
total_focus_time = sum(activity_time.values())

print("\nTotal Focus Time:", total_focus_time, "minutes")

# Convert minutes into hours
hours = total_focus_time // 60
minutes = total_focus_time % 60

print("Focus Time:", hours, "hours", minutes, "minutes")

# Calculate productivity score
coding_time = activity_time.get("Coding", 0)

if total_focus_time > 0:
    productivity_score = (
        coding_time / total_focus_time
    ) * 100
else:
    productivity_score = 0

print("\nProductivity Score:",
      round(productivity_score, 2), "%")

# Prepare productivity report
productivity_report = {
    "activity_time": dict(activity_time),
    "total_focus_time": total_focus_time,
    "coding_time": coding_time,
    "research_time": activity_time.get("Research", 0),
    "debugging_time": activity_time.get("Debugging", 0),
    "productivity_score": round(productivity_score, 2)
}

# Save report
output_path = "data/processed/productivity_report.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(productivity_report, file, indent=4)

print("\nProductivity report saved successfully!")
print("Output:", output_path)
