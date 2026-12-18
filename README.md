# Python Security Log Analyzer

## Project Overview

A beginner-friendly Python cybersecurity project that analyses security logs to identify failed login attempts, repeated authentication failures and potentially suspicious IP addresses.

This project was developed as part of my hands-on cybersecurity learning journey, with a focus on practical SOC Analyst skills.

## Features

- Reads and analyses security log files.
- Extracts usernames, IP addresses and login statuses.
- Counts successful and failed login attempts.
- Tracks failed login attempts by IP address.
- Tracks failed login attempts by username.
- Flags IP addresses with three or more failed login attempts.
- Handles incomplete, empty and invalid log entries.
- Generates a security investigation summary and basic recommendations.

## Technologies Used

- Python 3.13.5
- Python dictionaries
- Loops and conditional statements
- File handling
- Exception handling
- String manipulation

## Project Structure

```text
python-security-log-analyzer/
├── log_analyzer.py
├── security.log
├── README.md
└── Project_Screenshots/
    └── analyzer-output.png
```

## How to Run

1. Download or clone this repository.
2. Make sure Python 3 is installed.
3. Open a terminal in the project folder.
4. Run:

```bash
python log_analyzer.py
```

No external Python libraries are required.

## Sample Results

Using the included fictional security log file, the program identifies:

- Total login attempts: 13
- Successful logins: 5
- Failed logins: 8
- Suspicious IP addresses: 2
- Accounts with repeated failures: 2
  
## Program Output

![Python Security Log Analyzer output](Project_Screenshots/analyzer-output.png)

## Security Note

The sample log entries and IP addresses are fictional.

The threshold of three failed login attempts is an illustrative project setting, not a universal security standard. Repeated failed logins may warrant investigation but do not independently prove malicious activity.

## Learning Objectives

This project helped me practise:

- Python programming fundamentals.
- Security log analysis.
- Authentication failure monitoring.
- Basic suspicious activity identification.
- Error handling and input validation.
- Security investigation reporting.

## Future Improvements

- Support additional log formats.
- Add date and time-based analysis.
- Improve reporting and alert generation.
- Integrate with a SIEM platform.

---

**Project status:** Completed beginner-level portfolio project.
