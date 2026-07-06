# PhishForge: Phishing Simulation & Awareness Toolkit

> Simulates realistic phishing campaigns, tracks simulated click behavior, and generates organizational risk reports mapped to MITRE ATT&CK.

⚠️ **LEGAL NOTICE: For authorized security awareness testing ONLY. Never use against targets without explicit written permission.**

---

## Overview

PhishForge helps security teams assess organizational resilience to phishing attacks by:

- Generating realistic phishing email templates (credential harvest, BEC, IT helpdesk, delivery lures)
- Simulating campaign behavior (click rates, credential submission, reporting rates)
- Producing department-level risk reports with MITRE ATT&CK mapping
- Providing risk-rated remediation recommendations

---

## Requirements

- Python 3.9+ (no external dependencies — pure standard library)

---

## Setup

```bash
git clone https://github.com/<your-username>/phishforge.git
cd phishforge
python phishforge.py
```

No pip install needed.

---

## Usage

### Run with built-in sample targets
```bash
python phishforge.py
```

### Choose a lure type
```bash
python phishforge.py --lure executive_impersonation
python phishforge.py --lure it_helpdesk
python phishforge.py --lure package_delivery
python phishforge.py --lure software_update
```

### List all available lures
```bash
python phishforge.py --list-lures
```

### Run with your own target list
```bash
python phishforge.py --targets sample_targets.json --lure credential_harvest --output report.txt
```

### Save raw JSON results
```bash
python phishforge.py --json-out results.json --output report.txt
```

---

## Lure Types

| Lure | Risk Level | MITRE Technique |
|---|---|---|
| credential_harvest | Critical | T1566.002 - Spearphishing Link |
| executive_impersonation | Critical | T1078 - Valid Accounts / BEC |
| it_helpdesk | High | T1566.001 - Spearphishing Link |
| package_delivery | Medium | T1566.002 - Spearphishing Link |
| software_update | High | T1566.001 - Malicious Link/Download |

---

## Target Input Format

```json
[
  {
    "id": "T001",
    "name": "Alice Johnson",
    "email": "alice@company.com",
    "department": "Finance",
    "company": "AcmeCorp",
    "click_probability": 0.6
  }
]
```

---

## Sample Output

```
======================================================================
  PhishForge — Phishing Simulation Risk Report
  Campaign   : Q3 Security Awareness Test
  Generated  : 2026-07-06 14:00:00 UTC
  Lure Type  : credential_harvest
  MITRE      : T1566.002 - Spearphishing Link
======================================================================

EXECUTIVE SUMMARY
  Targets Tested       : 10
  Clicked Link         : 6 (60.0%)
  Entered Credentials  : 3 (30.0%)
  Reported Suspicious  : 1
  Organization Risk    : CRITICAL

DEPARTMENT BREAKDOWN
  Finance                   Clicked: 2/2 (100%)  |  Creds: 1
  HR                        Clicked: 1/2 (50%)   |  Creds: 0
  IT                        Clicked: 0/2 (0%)    |  Creds: 0
  Marketing                 Clicked: 2/2 (100%)  |  Creds: 1

RECOMMENDATIONS
  1. Mandatory phishing awareness training for departments above 20% click rate.
  2. Implement email gateway controls to flag external sender spoofing.
  3. Deploy MFA across all systems to mitigate credential harvesting impact.
  ...
```

---

## Project Structure

```
phishforge/
├── phishforge.py        # Main campaign engine and CLI
├── sample_targets.json  # Example target list
└── README.md
```

---

## Author

**Krutika Jagdale**
M.S. Cybersecurity — University of Colorado Denver
[LinkedIn](https://www.linkedin.com/in/krutikajagdale/) | krutikarajeshjagdale@gmail.com
