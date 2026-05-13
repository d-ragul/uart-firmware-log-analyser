log_file = "sample_logs/log1.txt"

with open(log_file, "r") as file:
    logs = file.readlines()

print("Firmware Logs:\n")

for index, line in enumerate(logs, start=1):
     print(f"{index}: {line.strip()}")

print("\nTotal Logs:", len(logs))