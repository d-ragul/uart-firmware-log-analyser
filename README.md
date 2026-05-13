# UART Firmware Log Analyzer

## Overview

UART Firmware Log Analyzer is a Python and Streamlit-based embedded diagnostics tool designed to analyze firmware UART logs, detect critical runtime issues, visualize system behavior, and simulate live firmware monitoring.

The project demonstrates embedded debugging workflows commonly used in firmware development environments.

---

## Features

- UART firmware log parsing
- INFO/WARN/ERROR classification
- Timing analysis
- Critical error detection
- CSV-based structured analytics
- Graph visualization
- Interactive Streamlit dashboard
- Live UART monitoring simulation
- Firmware diagnostics filtering

---

## Technologies Used

- Python
- Streamlit
- pandas
- matplotlib

---

## Project Structure
``` 
uart-log-analyser/
│
├── app.py
├── parser/
├── dashboard/
├── sample_logs/
├── exports/
├── graphs/
├── screenshots/
├── README.md
└── requirements.txt
```
---

## Sample Critical Errors Detected

- I2C Timeout
- Buffer Overflow
- CRC Check Failed
- Watchdog Near Timeout

---

## How To Run

### Install Dependencies

pip install -r requirements.txt

### Generate Graphs

python dashboard/graphs.py

### Run Dashboard

python -m streamlit run app.py

---

## Project Highlights

- Simulates real firmware debugging workflow
- Demonstrates embedded diagnostics concepts
- Uses structured analytics for firmware monitoring
- Mimics live UART console behavior

---

## Author
```
Ragul D 
Mtech in Vlsi And Embedded Systems Engineering