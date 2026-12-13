🔐 Linux SSH Log Analyzer
![Dashboard](screenshot.png)
A lightweight Security Monitoring tool that detects Brute Force attacks on Linux servers by analyzing SSH logs.

Built with Python + HTML + CSS + JavaScript.
Tested on Kali Linux with real system logs.

🚀 What Does It Do?
Reads SSH logs from Linux (journalctl / /var/log/auth.log)
Detects Brute Force attacks: 3+ failed logins from one IP
Calculates Risk Score (0 - 100)
Shows attacker Country (Geo IP)
Auto-blocks suspicious IPs into blocked.txt
Shows Live Alert banner for new attacks
Exports security report as report.txt
Web Dashboard with Login Protection
🧠 How It Works
Linux writes SSH logs
Python reads and analyzes the logs
Python detects Brute Force and creates data.js
Web Dashboard shows results in Red / Green
Detection Rule:

Failed Count >= 3 => Suspicious / Brute Force
Attack on root => +30 Risk Score
Risk Score => Failed Count * 20 + 30 (if root)

▶️ How To Run
python3 main.py
python3 app.py

Then open:

http://localhost:8000/log.html

Password:

1234

📸 Example
Total Logs: 6
Failed: {'10.0.2.15': 2, '::1': 3}
Blocked: ['::1']
Risk Score: 90
Status: BRUTE FORCE DETECTED

🛠 Tech Stack
Python 3
HTML / CSS / JavaScript
Linux
SSH
journalctl
auth.log
📁 Project Structure
log-analyzer/
├── main.py
├── app.py
├── log.html
├── data.js
├── sample.log
├── README.md

🎯 What I Learned
How Linux SSH logs work
How Brute Force attacks look in logs
How fail2ban works internally
How to build a mini SIEM / SOC Dashboard
How to connect Python to Web
