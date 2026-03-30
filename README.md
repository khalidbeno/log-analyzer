# Log Analyzer

> Security-focused Python CLI tool for analyzing JSON scan logs and detecting suspicious patterns

## Overview

Log Analyzer is a modular Python project that processes JSON-based scan results and identifies potentially relevant security findings.

It was built as part of a backend and security portfolio to demonstrate practical log analysis, structured data handling, CLI tooling, and basic detection logic.

## Features

* JSON log parsing
* Detection of suspicious or relevant open ports
* Service/banner-based pattern analysis
* JSON export of analysis reports
* Command-line interface
* Clean modular architecture

## Project Structure

```bash
log-analyzer/
├── analyzer/
│   ├── __init__.py
│   ├── detector.py
│   ├── parser.py
│   └── storage.py
├── data/
│   └── logs.sample.json
├── .gitignore
├── cli.py
├── README.md
└── requirements.txt
```

## Tech Stack

* Python
* JSON
* argparse
* pathlib

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python cli.py data/logs.sample.json
```

### Custom output file

```bash
python cli.py data/logs.sample.json --output my_report.json
```

## Example Output

```text
[+] Log Analyzer
[+] Source file: data/logs.sample.json
[+] Total log entries: 5
[+] Total alerts: 5

Alerts detected:

- FTP service detected on port 21
- SSH service detected on port 22
- SSH banner identified on port 22: SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
- Apache service identified on port 80
- MySQL service detected on port 3306
```

## Integration with Port Scanner

This project is designed to work together with the Python Port Scanner project.

### Workflow

1. Run the port scanner:

```bash
py cli.py scanme.nmap.org 20 100 --output results.json
```

2. Analyze the generated logs:

```bash
python cli.py results.json
```

This demonstrates a simple security analysis pipeline:
scan → collect data → analyze → detect patterns

## Why I Built This

This project is part of a broader backend and security portfolio.

Its goal is to demonstrate:

* Python development
* Log parsing and structured data handling
* Basic detection logic
* CLI-based tooling
* Modular project design
* Security-oriented thinking

## Next Improvements

* Rule-based severity levels
* Support for multiple input sources
* PostgreSQL storage
* FastAPI integration
* Docker support

## Disclaimer

This project is for educational and authorized analysis purposes only.
Do not use it against systems or data you do not own or have permission to assess.
