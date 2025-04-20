# Brute Force Attempt Predictor

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Brute Force Attempt Predictor analyzes authentication logs (like sshd logs or application access logs) to identify high-volume failed login attempts. It uses OpenAI's LLM to distinguish between likely user mistakes (e.g., forgetting a password) and automated brute-force attacks based on failure patterns.

## Features
- **Log Parsing:** Extracts IPs, users, and timestamps from generic log formats.
- **Frequency Thresholding:** Filters out noise and focuses on IPs with high failure counts.
- **AI Pattern Recognition:** Sends a summarized activity timeline to an LLM for classification.
- **Masking:** Options to mask IPs for privacy before sending data to the cloud.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the analysis on a log file:
```bash
python src/brute_force_predictor.py --log auth.log --threshold 5
```

Mask IPs before AI analysis:
```bash
python src/brute_force_predictor.py --log auth.log --mask-ips
```
