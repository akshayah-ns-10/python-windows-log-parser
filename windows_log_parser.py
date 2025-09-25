import csv
import json
from collections import Counter

log_file = r"E:\Akshayah\Cert Courses\Python Log Parser\windows_logs.txt"
log_levels = Counter()
error_messages = Counter()

with open(log_file, "r", encoding="utf-8", errors="ignore") as f:
    reader = csv.DictReader(f, delimiter='\t')
   
    if reader.fieldnames[0].startswith('\ufeff'):
        reader.fieldnames[0] = reader.fieldnames[0].replace('\ufeff','')
        
    for row in reader:
        level = row.get('Level')
        if level:
            log_levels[level] += 1
            if level.lower() == "error":
                msg = f"{row.get('Source','')} | {row.get('Event ID','')}"
                error_messages[msg] += 1

print("Log Level Counts:", dict(log_levels))

report = {
    "log_summary": dict(log_levels),
    "top_errors": error_messages.most_common(10)
}

output_file = r"E:\Akshayah\Cert Courses\Python Log Parser\windows_system_log_report.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(report, f, indent=4)

print(f"Report saved to {output_file}")
