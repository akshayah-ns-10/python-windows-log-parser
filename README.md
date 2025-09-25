# Python Windows System Log Parser

## Description
This project automates parsing of Windows System logs to categorize by log level (Information, Warning, Error, Critical) and generate structured JSON reports for troubleshooting and monitoring.

---

## Features
- Parse Windows System logs exported from Event Viewer.
- Count logs by level and identify top recurring errors.
- Generate JSON output for easy review and analysis.

---

## Steps
1. Export Windows System logs as a text file from Event Viewer.
2. Place the text file and `windows_log_parser.py` in the same folder.
3. Run the script:

```bash
py windows_log_parser.py
```

4. Check `windows_system_log_report.json` for results.

---

## Results
Logs processed: ~44,870
 - Information: 25,696
 - Warning: 17,103
 - Error: 1,044
 - Critical: 27

---

## Sample Output & Screenshot

![Windows Log Parser Output](python_result_screenshot.png)

Example of top recurring errors (from JSON report):

```json
"top_errors": [
    ["disk | 7", 486],
    ["Microsoft-Windows-DistributedCOM | 10010", 107],
    ["Microsoft-Windows-WindowsUpdateClient | 20", 93]
]
```

---

## Repo Structure

```plaintext
python-windows-log-parser/
│
├─ python_result_screenshot.png    # Python output screenshot
├─ README.md                       # Project description & usage
├─ windows_log_parser.py           # Python script
├─ windows_logs.txt                # Exported logs
└─ windows_system_log_report.json  # Generated output
```

---

## Skills Demonstrated
- Python scripting, CSV parsing, JSON output
- Large-scale log handling
- Troubleshooting and monitoring workflows

---

## Notes
- The logs used in this project were **exported from Windows Event Viewer (System logs)** on my personal machine.  
- No sensitive or private data is included — only event metadata (Source, Event ID, Level, etc.).  
- This project was built for **learning, portfolio showcase, and support engineering practice**.  

---

## License
This project is released under the MIT License.  
You are free to use, modify, and distribute with attribution.

---

## Author
Developed by Akshayah N S


