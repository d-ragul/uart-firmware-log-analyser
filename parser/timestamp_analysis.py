from datetime import datetime

log_file = "sample_logs/log1.txt"

with open(log_file, "r") as file:
    logs = file.readlines()

timestamps = []
delay_list = []

# Extract timestamps
for line in logs:

    clean_line = line.strip()

    timestamp = clean_line.split("]")[0]

    timestamp = timestamp.replace("[", "")

    time_object = datetime.strptime(timestamp, "%H:%M:%S")

    timestamps.append(time_object)

# Print parsed timestamps
print("Parsed Time Objects")
print("---------------------")

for time in timestamps:
    print(time)

# Delay analysis
print("\nDelay Analysis")
print("----------------")

for i in range(1, len(timestamps)):

    delay = timestamps[i] - timestamps[i - 1]

    delay_seconds = delay.total_seconds()

    delay_list.append(delay_seconds)

    print(f"Delay between log {i} and {i+1}: {delay_seconds} sec")

# Timing statistics
average_delay = sum(delay_list) / len(delay_list)

max_delay = max(delay_list)

min_delay = min(delay_list)

print("\nTiming Statistics")
print("--------------------")

print(f"Average Delay : {average_delay:.2f} sec")
print(f"Maximum Delay : {max_delay:.2f} sec")
print(f"Minimum Delay : {min_delay:.2f} sec")

# Detect abnormal delays
print("\nSlow Events")
print("----------------")

for i in range(len(delay_list)):

    if delay_list[i] > 3:

        print(f"High delay detected after log {i+1}")

        print(logs[i].strip())