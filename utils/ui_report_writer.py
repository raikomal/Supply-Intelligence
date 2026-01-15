import csv
import os
from datetime import datetime

REPORT_PATH = "reports/supply_intelligence_report.csv"

def start_supply_report():
    os.makedirs("reports", exist_ok=True)
    with open(REPORT_PATH, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp",
            "Test Step",
            "Status",
            "Details"
        ])

def write_supply_report(step, status, details=""):
    with open(REPORT_PATH, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            step,
            status,
            details
        ])
