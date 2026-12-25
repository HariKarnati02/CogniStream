import json

# Read unified data
with open("data/processed/unified_activity.json", "r") as file:
    data = json.load(file)

print("Total records:", len(data))

# Check missing values
print("\nChecking missing values:")

for index, record in enumerate(data):
    for key, value in record.items():
        if value is None or value == "":
            print("Record", index, "- Missing:", key)

print("\nData inspection completed!")

# Check duplicate records
unique_data = []

for record in data:
    if record not in unique_data:
        unique_data.append(record)

print("Original records:", len(data))
print("Unique records:", len(unique_data))
print("Duplicate records:", len(data) - len(unique_data))

# Save cleaned data
output_path = "data/processed/cleaned_activity.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(unique_data, file, indent=4)

print("Cleaned data saved successfully!")
print("Final records:", len(unique_data))