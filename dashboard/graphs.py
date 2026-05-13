import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("exports/analysis.csv")

# Count log types
log_counts = df["Type"].value_counts()

print("Log Counts")
print("----------------")
print(log_counts)

# ---------------- PIE CHART ----------------

plt.figure(figsize=(6, 6))

plt.pie(
    log_counts,
    labels=log_counts.index,
    autopct='%1.1f%%'
)

plt.title("Firmware Log Distribution")

plt.savefig("graphs/log_pie_chart.png")

plt.show()

# ---------------- BAR GRAPH ----------------

plt.figure(figsize=(6, 4))

log_counts.plot(kind='bar')

plt.title("Log Type Counts")

plt.xlabel("Log Type")

plt.ylabel("Count")

plt.savefig("graphs/log_bar_chart.png")

plt.show()

print("\nGraphs saved successfully!")