error_keywords = [
    "timeout",
    "overflow",
    "watchdog",
    "failed",
    "corruption",
    "crc"
]

log_file = "sample_logs/log1.txt"

with open(log_file, "r") as file:
    logs = file.readlines()

critical_count = 0

critical_logs = []

print("Critical Error Detection")
print("--------------------------")

for line in logs:

    clean_line = line.strip().lower()

    for keyword in error_keywords:

        if keyword in clean_line:

            critical_count += 1

            critical_logs.append(clean_line)

            if "watchdog" in clean_line:
                print("HIGH SEVERITY :", clean_line)

            elif "timeout" in clean_line:
                print("MEDIUM SEVERITY :", clean_line)

            else:
                print("CRITICAL :", clean_line)

            break

print("\nTotal Critical Errors :", critical_count)

print("\nStored Critical Logs")
print("--------------------------")

for log in critical_logs:
    print(log)