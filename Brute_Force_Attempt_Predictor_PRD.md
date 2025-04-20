# Product Requirements Document (PRD)

**Project Title:** Brute Force Attempt Predictor
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** System Administrators, Security Teams.

## 1. Executive Summary & Objective
The Brute Force Attempt Predictor analyzes standard authentication logs (like auth.log or web access logs) to identify and predict potential brute force attacks. It uses Python to track failed login frequencies and OpenAI to analyze the distribution pattern of failures to classify them as either "user error" or "automated brute force."

## 2. Core Features & Capabilities
- **Log Parsing:** Reads login attempts from text logs, grouping them by IP address and User ID.
- **Frequency Analysis:** Basic thresholding to detect high-volume failures.
- **AI Pattern Recognition:** Sends a summarized timeline of login failures to the LLM to differentiate between a human forgetting their password and an automated script.
- **Risk Score Report:** Outputs JSON containing blocked IPs and risk scores.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`, `collections`

### 3.1 Required Directory Structure
```text
Brute_Force_Attempt_Predictor/
├── Brute_Force_Attempt_Predictor_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── brute_force_predictor.py
└── tests/
    └── test_predictor.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Ops-centric documentation.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup base structure for brute force predictor`.
  - **Commit 2:** Message: `Add IP frequency tracking and log parsing`.
  - **Commit 3:** Message: `Integrate LLM pattern analysis`.

## 5. Security & Edge Cases
- **Data Anonymization:** IP addresses might be sensitive; the tool should have an option to mask IPs before sending to OpenAI.
- **Cost Management:** Only send IPs that cross a minimum failure threshold (e.g., >5 failures) to the AI for deep analysis.
