
import json

# Load ActivityWatch data
input_path = "data/raw/activitywatch_events.json"

with open(input_path, "r", encoding="utf-8") as file:
    data = json.load(file)

print("ActivityWatch data loaded successfully!")
print("Total records:", len(data))

# Display activities
print("\nDeveloper Activities:")

for record in data:
    print(
        record["application"],
        "-",
        record["activity"],
        "-",
        record["duration_minutes"],
        "minutes"
    )

# Define focus activities
focus_activities = ["Coding", "Debugging", "Research"]

focus_data = []

for record in data:
    if record["activity"] in focus_activities:
        focus_data.append(record)

print("\nFocus Activities:")

for record in focus_data:
    print(record["activity"], "-", record["duration_minutes"], "minutes")

print("\nTotal Focus Records:", len(focus_data))

# Identify distraction activities
distraction_data = []

for record in data:
    if record["activity"] not in focus_activities:
        distraction_data.append(record)

print("\nDistraction Activities:")

for record in distraction_data:
    print(
        record["activity"],
        "-",
        record["duration_minutes"],
        "minutes"
    )

print("\nTotal Distraction Records:", len(distraction_data))

# Calculate focus time
focus_time = sum(
    record["duration_minutes"] for record in focus_data
)

# Calculate distraction time
distraction_time = sum(
    record["duration_minutes"] for record in distraction_data
)

print("\nFocus Time:", focus_time, "minutes")
print("Distraction Time:", distraction_time, "minutes")

# Calculate total activity time
total_time = focus_time + distraction_time

# Calculate focus percentage
if total_time > 0:
    focus_percentage = (focus_time / total_time) * 100
else:
    focus_percentage = 0

# Calculate distraction percentage
if total_time > 0:
    distraction_percentage = (
        distraction_time / total_time
    ) * 100
else:
    distraction_percentage = 0

print("\nFocus Percentage:", round(focus_percentage, 2), "%")
print("Distraction Percentage:", round(distraction_percentage, 2), "%")

# Prepare focus analysis report
focus_report = {
    "total_activity_time": total_time,
    "focus_time": focus_time,
    "distraction_time": distraction_time,
    "focus_percentage": round(focus_percentage, 2),
    "distraction_percentage": round(distraction_percentage, 2)
}

# Save report
output_path = "data/processed/focus_analysis.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(focus_report, file, indent=4)

print("\nFocus analysis report saved successfully!")
print("Output:", output_path)
