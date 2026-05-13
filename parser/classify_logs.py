log_file = "sample_logs/log1.txt"

with open(log_file, "r") as file:
    logs = file.readlines()

info_count = 0
warn_count = 0
error_count = 0

info_logs = []
warn_logs = []
error_logs = []

for line in logs:

    clean_line = line.strip()

    if "[INFO]" in clean_line:
        info_count += 1
        info_logs.append(clean_line)

    elif "[WARN]" in clean_line:
        warn_count += 1
        warn_logs.append(clean_line)

    elif "[ERROR]" in clean_line:
        error_count += 1
        error_logs.append(clean_line)

print("Log Summary")
print("----------------")

print("INFO :", info_count)
print("WARN :", warn_count)
print("ERROR:", error_count)

print("\nERROR LOGS")
print("----------------")

for error in error_logs:
    print(error)