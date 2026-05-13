import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import time

# ---------------- DASHBOARD TITLE ----------------

st.title("UART Firmware Log Analyzer")

# ---------------- READ CSV FILE ----------------

df = pd.read_csv("exports/analysis.csv")

# ---------------- LIVE UART MONITOR ----------------

st.header("Live UART Monitor")

live_log_placeholder = st.empty()

live_logs = []

for line in df["Message"]:

    live_logs.append(line)

    latest_logs = "\n".join(live_logs[-5:])

    live_log_placeholder.code(latest_logs)

    time.sleep(1)

# ---------------- LOG FILTER ----------------

st.header("Firmware Logs")

log_option = st.selectbox(
    "Select Log Type",
    ["ALL", "INFO", "WARN", "ERROR"]
)

if log_option == "ALL":

    filtered_df = df

else:

    filtered_df = df[df["Type"] == log_option]

st.dataframe(filtered_df)

# ---------------- LOG STATISTICS ----------------

st.header("Log Statistics")

log_counts = df["Type"].value_counts()

st.write(log_counts)

# ---------------- CRITICAL ERRORS ----------------

st.header("Critical Errors")

critical_keywords = [
    "timeout",
    "overflow",
    "watchdog",
    "failed",
    "corruption",
    "crc"
]

critical_logs = []

for message in df["Message"]:

    lower_message = message.lower()

    for keyword in critical_keywords:

        if keyword in lower_message:

            critical_logs.append(message)

            break

for log in critical_logs:

    st.error(log)

# ---------------- PIE CHART ----------------

plt.figure(figsize=(6, 6))

plt.pie(
    log_counts,
    labels=log_counts.index,
    autopct='%1.1f%%'
)

plt.title("Firmware Log Distribution")

plt.tight_layout()

plt.savefig("graphs/log_pie_chart.png")

# ---------------- BAR GRAPH ----------------

plt.figure(figsize=(8, 5))

log_counts.plot(kind='bar')

plt.title("Log Type Counts")

plt.xlabel("Log Type")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("graphs/log_bar_chart.png")

# ---------------- SHOW GRAPHS ----------------

st.header("Visualization")

st.image("graphs/log_pie_chart.png")

st.image("graphs/log_bar_chart.png")

# ---------------- SUCCESS MESSAGE ----------------

st.success("Dashboard Loaded Successfully!")