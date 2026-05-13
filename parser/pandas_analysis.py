import pandas as pd

log_file = "sample_logs/log1.txt"

with open(log_file, "r") as file:
    logs = file.readlines()

# Empty lists for table columns
timestamps = []
log_types = []
messages = []

# Parse logs
for line in logs:

    clean_line = line.strip()

    parts = clean_line.split("]")

    timestamp = parts[0].replace("[", "").strip()

    log_type = parts[1].replace("[", "").strip()

    message = parts[2].strip()

    timestamps.append(timestamp)

    log_types.append(log_type)

    messages.append(message)

# Create DataFrame
data = {
    "Time": timestamps,
    "Type": log_types,
    "Message": messages
}

df = pd.DataFrame(data)

# Print full table
print("Firmware Log Table")
print("----------------------")

print(df)

# Export CSV
df.to_csv("exports/analysis.csv", index=False)

print("\nCSV file exported successfully!")

# Log statistics
print("\nLog Statistics")
print("----------------")

print(df["Type"].value_counts())

# Show only ERROR logs
print("\nERROR LOGS")
print("----------------")

error_logs = df[df["Type"] == "ERROR"]

print(error_logs)

# Show only WARN logs
print("\nWARNING LOGS")
print("----------------")

warn_logs = df[df["Type"] == "WARN"]

print(warn_logs)