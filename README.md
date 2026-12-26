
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
| Data model and CSV templates | Complete |
| Synthetic IAM datasets | Complete |
| Synthetic data generation | Complete |
| Ground-truth answer key | Complete |
| Synthetic dataset validation | Complete |
| Application data ingestion and validation | Planned |
| Identity correlation engine | Planned |
| IAM detection rules | Planned |
| Risk scoring | Planned |
| Interactive findings dashboard | Planned |
| Remediation reporting | Planned |
| Detection engine testing | Planned |

## Security Framework Alignment

IdentityAfterlife is guided by the following
cybersecurity frameworks:

| Framework | Security Focus |
|-----------|----------------|
| MITRE ATT&CK T1078 | Valid account abuse |
| CIS Control 5 | Account management |
| CIS Control 6 | Access control management |
| NIST CSF 2.0 PR.AA | Identity and access management |

## Data Model

IdentityAfterlife uses four structured input files
to correlate organizational identity records with
digital accounts and access permissions.

| Input File | Purpose |
|------------|---------|
| roster.csv | Personnel records and employment status |
| terminations.csv | Departure dates and offboarding status |
| accounts.csv | Account status, authentication activity, MFA and licenses |
| access.csv | Group memberships, roles and privileged access |

Empty CSV templates are available in the
`data/templates/` directory.

## Synthetic IAM Datasets

Three fictional organizations were generated using
Python, Faker and pandas to simulate different levels
of offboarding maturity.

| Metric | Nonprofit | Tutoring | Clinic | Total |
|--------|-----------|----------|--------|-------|
| People | 25 | 40 | 60 | 125 |
| Departures | 5 | 10 | 15 | 30 |
| Digital accounts | 25 | 41 | 61 | 127 |
| Access records | 20 | 31 | 53 | 104 |
| Planted findings | 0 | 11 | 48 | 59 |
| Dataset validation | Passed | Passed | Passed | Passed |

### Organization Profiles

- **Nonprofit:** Clean offboarding environment,
  serving as the baseline test dataset.
- **Tutoring organization:** Typical offboarding
  weaknesses and incomplete access revocation.
- **Healthcare clinic:** Severe identity lifecycle
  weaknesses and retained privileged access.

All records are synthetic and do not represent
actual employees or organizations.

## Planned Detection Rules

The synthetic datasets contain deliberately planted
security weaknesses covering eight planned IAM
detection rules.

| Rule | Security Finding | Expected Count |
|------|------------------|----------------|
| R1 | Active account after departure | 12 |
| R2 | Sign-in after departure | 8 |
| R3 | Privileged access retained | 9 |
| R4 | Leftover memberships or licenses | 2 |
| R5 | Orphaned account | 2 |
| R6 | Missing MFA on a lingering account | 12 |
| R7 | Password unchanged since departure | 12 |
| R8 | Inactive non-employee with no end date | 2 |
| **Total** | | **59** |

The expected findings are documented in
`data/synthetic/answer_key.csv`.

This answer key will serve as the ground truth
for evaluating detection accuracy and identifying
false positives and false negatives during Week 3.

The counts represent expected findings, not
confirmed detection engine results. Multiple findings
may be associated with a single account.

## Data Generation and Validation

The synthetic data generator uses Faker and a fixed
random seed to support reproducible testing.

The validation script checks:

- Expected personnel and account counts.
- Expected departure counts.
- Unique personnel identifiers.
- Unique account identifiers.
- Valid access-to-account relationships.
- Expected answer-key counts.
- Coverage of all eight planned detection rules.
- Duplicate answer-key entries.

All implemented dataset validation checks passed
across the three synthetic organizations.

Detection accuracy will be evaluated separately
during the detection engine development phase.

## Technology Stack

- Python 3.11
- Streamlit
- pandas
- Faker
- Git and GitHub
- Streamlit Community Cloud
- Visual Studio Code

## Project Structure

```text
identityafterlife/
├── data/
│   ├── templates/
│   │   ├── roster.csv
│   │   ├── terminations.csv
│   │   ├── accounts.csv
│   │   └── access.csv
│   └── synthetic/
│       ├── nonprofit/
│       │   ├── roster.csv
│       │   ├── terminations.csv
│       │   ├── accounts.csv
│       │   └── access.csv
│       ├── tutoring/
│       │   ├── roster.csv
│       │   ├── terminations.csv
│       │   ├── accounts.csv
│       │   └── access.csv
│       ├── clinic/
│       │   ├── roster.csv
│       │   ├── terminations.csv
│       │   ├── accounts.csv
│       │   └── access.csv
│       └── answer_key.csv
├── docs/
│   ├── iam_research.md
│   └── problem_statement.md
├── scripts/
│   ├── generate_data.py
│   └── validate_data.py
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## Getting Started

### Clone the repository

```bash
git clone https://github.com/yarie333/identityafterlife.git
cd identityafterlife
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Generate synthetic datasets

```bash
python scripts/generate_data.py
```

This command creates the four CSV templates,
three synthetic organization datasets and the
ground-truth answer key.

Running the generator overwrites the existing
generated CSV files.

### Validate synthetic datasets

```bash
python scripts/validate_data.py
```

Expected final output:

```text
All dataset validation checks passed.
```

### Run the application

```bash
python -m streamlit run app.py
```

The application will be available locally at:

http://localhost:8501

## Research and Documentation

- [IAM Security Research](docs/iam_research.md)
- [Project Problem Statement](docs/problem_statement.md)
- [CSV Templates](data/templates/)
- [Synthetic Datasets](data/synthetic/)
- [Ground-Truth Answer Key](data/synthetic/answer_key.csv)

## Privacy and Security

IdentityAfterlife uses synthetic datasets for
development, demonstration, and testing.

Fictional account email addresses use the reserved
`.example` domain to avoid referencing real
organizational email systems.

The application is intended for security assessment
and educational purposes. It will not automatically
modify accounts or revoke access in production systems.

Identified exposures do not independently confirm
that a security incident has occurred.

## Current Development Status

### Week 1 — Project Foundation

- Development environment established.
- GitHub repository initialized.
- Initial Streamlit application developed.
- Application deployed over HTTPS.
- IAM security framework research documented.
- Project problem statement established.

### Week 2 — Data Model and Synthetic Data

- Defined four structured IAM input schemas.
- Created four reusable CSV templates.
- Developed a reproducible Python data generator.
- Generated three synthetic organizations.
- Created 125 synthetic personnel records and
  127 digital accounts.
- Introduced 59 expected security findings covering
  all eight planned detection rules.
- Created a ground-truth answer key.
- Developed a dataset validation script.
- Successfully passed all implemented dataset
  validation checks.

### Week 3 — Detection Engine (Upcoming)

- Implement data ingestion and identity correlation.
- Develop eight IAM detection rules.
- Compare detected findings against the answer key.
- Evaluate detection accuracy, false positives
  and false negatives.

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


## Week 3 — Identity Detection Engine

The Week 3 milestone focused on developing and testing the core identity security detection engine. The engine compares organizational roster, termination, account and access records to identify weaknesses associated with incomplete offboarding and unmanaged identities.

### Implemented Features

- CSV ingestion for all four organizational datasets.
- Data normalization for dates, Boolean values and account identifiers.
- Identity correlation using person ID with email-based fallback.
- Identity enrichment using termination records and assigned access privileges.
- Eight rule-based identity security detections.
- Data quality warnings for invalid values, duplicate identifiers and conflicting departure dates.
- Automated benchmark and edge-case testing.

### Detection Rules

| Rule | Description |
|---|---|
| R1 | Account remains enabled after departure |
| R2 | Sign-in recorded after departure |
| R3 | Privileged access retained after departure |
| R4 | Disabled account retains memberships or paid licenses |
| R5 | Orphaned account |
| R6 | Lingering account without registered MFA |
| R7 | Lingering account with password unchanged since departure |
| R8 | Inactive contractor, intern or volunteer without an end date |

### Detection Benchmark Results

| Organization | Expected | Detected | False Positives | False Negatives |
|---|---:|---:|---:|---:|
| Nonprofit | 0 | 0 | 0 | 0 |
| Tutoring | 11 | 11 | 0 | 0 |
| Clinic | 48 | 48 | 0 | 0 |
| Total | 59 | 59 | 0 | 0 |

- Precision: 100%
- Recall: 100%
- Edge-case tests: 8/8 passed
- Final regression test: Passed

### Running the Tests

```bash
python scripts/test_detection.py
python scripts/test_edge_cases.py
```

### Current Limitations

The detection engine has been evaluated using synthetic organizational datasets. The benchmark results do not establish equivalent performance on real-world identity data.

Data quality validation currently reports warnings separately from security findings. Additional validation, configurable license classification and application integration will be addressed as the project develops.

### Next Milestone

Week 4 will focus on implementing the identity risk scoring methodology and prioritizing findings according to their security impact.