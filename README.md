1. Overview

This project is a simple automated system that:

Accepts a list of targets (IP, domain, etc.)

Collects OSINT using safe, non-intrusive methods

Correlates potential vulnerabilities

Performs basic, non-destructive port verification

Generates a results report for the instructor

The platform does not perform exploitation, does not deliver payloads, and follows all ethical requirements of the course.


2. Project Structure
hacking-platform/
│
├── main.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── __init__.py
│   ├── osint.py
│   ├── correlate.py
│   ├── ai_module.py
│   ├── verify.py
│
├── data/
│   ├── darkweb.json
│   ├── google_dorks.json
│
├── targets/
│   └── targets.txt
│
├── logs/
│   └── verification.log
│
└── reports/
    └── results.json


3. Installation

- Install all dependencies using:
pip install -r requirements.txt

- Ensure the folder structure remains exactly as shown above.

4. Setting Up Targets
- Edit the file: targets/targets.txt
- Add only legal, instructor-approved targets:
scanme.nmap.org
hackthissite.org
testphp.vulnweb.com
demo.owasp-juice.shop

5. How to Run the Platform
From inside the project folder, run this: python3 main.py
The script will:

- Read targets

- Collect OSINT

- Correlate findings

- Perform safe port checks

- Generate reports

6. Where to View Results

- Main results (OSINT + correlation + AI): reports/results.json
- Safe verification logs (port checks): logs/verification.log
NB: If verification.log is empty, it means no open ports were detected or the target blocked scanning.

7. Ethical and Legal Rules

This platform is strictly for educational use:

Only scan approved targets

No exploitation

No brute force

No payload creation

No unauthorized active testing

The goal is to demonstrate OSINT collection and safe verification only.