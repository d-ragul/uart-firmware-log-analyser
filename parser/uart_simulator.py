import time

# Correct path
log_file = "sample_logs/log1.txt"

# Read logs
with open(log_file, "r") as file:
    logs = file.readlines()

# Console banner
print("=" * 50)
print("UART Firmware Debug Console")
print("=" * 50)

# Simulate UART stream
for line in logs:

    clean_line = line.strip()

    if "[ERROR]" in clean_line:

        print("CRITICAL :", clean_line)

        time.sleep(3)

    elif "[WARN]" in clean_line:

        print("WARNING  :", clean_line)

        time.sleep(2)

    else:

        print("INFO     :", clean_line)

        time.sleep(1)

print("\nSimulation Completed!")