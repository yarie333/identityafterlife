
# IdentityAfterlife

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-red)
![Security](https://img.shields.io/badge/Security-IAM-purple)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

An Identity and Access Management (IAM) security
assessment tool focused on residual access, employee
offboarding, and identity lifecycle security.

**Live Application:**  
https://identityafterlife.streamlit.app

## Overview

An employee may leave an organization, but their digital
identity can remain active long after their departure.

Incomplete offboarding, unmanaged accounts, and retained
access privileges create security exposures that can
be exploited by former employees or adversaries.

IdentityAfterlife is designed to help identify these
exposures by correlating employee records, account
inventories, termination information, and access
permissions.

This project is being developed as part of my
cybersecurity research fellowship at the Chicago
Education Advocacy Cooperative (ChiEAC).

## Project Objectives

- Identify enabled accounts associated with former
  employees.
- Detect orphaned and dormant accounts.
- Identify retained administrative privileges.
- Assess delays in access revocation.
- Identify authentication activity after termination,
  where relevant logs are available.
- Provide risk-based findings and actionable
  remediation recommendations.

## Planned Capabilities

| Capability | Status |
|------------|--------|
| Streamlit application foundation | Complete |
| Public cloud deployment | Complete |
| IAM security framework research | Complete |
| Synthetic IAM datasets | Planned |
| Data ingestion and validation | Planned |
| Identity correlation engine | Planned |
| IAM detection rules | Planned |
| Risk scoring | Planned |
| Interactive findings dashboard | Planned |
| Remediation reporting | Planned |
| Testing and validation | Planned |

## Security Framework Alignment

IdentityAfterlife is guided by the following
cybersecurity frameworks:

| Framework | Security Focus |
|-----------|----------------|
| MITRE ATT&CK T1078 | Valid account abuse |
| CIS Control 5 | Account management |
| CIS Control 6 | Access control management |
| NIST CSF 2.0 PR.AA | Identity and access management |

## Technology Stack

- Python 3.11
- Streamlit
- Git and GitHub
- Streamlit Community Cloud
- Visual Studio Code

Additional libraries will be introduced as the
application's analytical capabilities are developed.

## Project Structure

    identityafterlife/
    ├── docs/
    │   ├── iam_research.md
    │   └── problem_statement.md
    ├── .gitignore
    ├── app.py
    ├── requirements.txt
    └── README.md

## Getting Started

### Clone the repository

    git clone https://github.com/yarie333/identityafterlife.git
    cd identityafterlife

### Create a virtual environment

    python -m venv .venv

### Activate the virtual environment (Windows)

    .\.venv\Scripts\Activate.ps1

### Install dependencies

    python -m pip install -r requirements.txt

### Run the application

    python -m streamlit run app.py

The application will be available locally at:

http://localhost:8501

## Research and Documentation

- [IAM Security Research](docs/iam_research.md)
- [Project Problem Statement](docs/problem_statement.md)

## Privacy and Security

IdentityAfterlife will use synthetic datasets for
development, demonstration, and testing.

The application is intended for security assessment
and educational purposes. It will not automatically
modify accounts or revoke access in production systems.

Identified exposures do not independently confirm
that a security incident has occurred.

## Current Development Status

Week 1 — Project Foundation

- Development environment established.
- GitHub repository initialized.
- Initial Streamlit application developed.
- Application deployed over HTTPS.
- IAM security framework research documented.
- Project problem statement established.

## Author

**Progress Nyaradzo Ngirivana**

Cybersecurity Research Fellow  
Chicago Education Advocacy Cooperative (ChiEAC)

GitHub: https://github.com/yarie333

## References

- [MITRE ATT&CK T1078](https://attack.mitre.org/techniques/T1078/)
- [CIS Control 5](https://www.cisecurity.org/controls/account-management)
- [CIS Control 6](https://www.cisecurity.org/controls/access-control-management)
- [NIST CSF 2.0](https://doi.org/10.6028/NIST.CSWP.29)
