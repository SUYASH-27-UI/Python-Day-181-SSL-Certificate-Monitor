# Python-Day-181-SSL-Certificate-Monitor
# Python Day 181 – SSL Certificate Expiry Monitor

## Description
A Python monitoring tool that checks SSL certificate expiry dates for multiple websites and identifies certificates that are expired or expiring soon.

## Features
- Checks multiple website certificates
- Retrieves certificate expiry dates
- Calculates remaining validity days
- Identifies expiring certificates
- Uses concurrent execution
- Generates a CSV report

## Technologies
- Python
- SSL Module
- Socket Module
- Datetime
- CSV
- Concurrent Futures

## Input
Add website hostnames to `websites.txt`.

## Run
```bash
python ssl_monitor.py
```

## Output
Generates `ssl_report.csv`.

## Learning Outcomes
- SSL/TLS basics
- Network programming
- Certificate monitoring
- Concurrent execution
- CSV reporting

## Day
181
