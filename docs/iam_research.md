
# IdentityAfterlife — IAM Security Research

## 1. MITRE ATT&CK T1078 — Valid Accounts

### Overview

MITRE ATT&CK T1078 describes the abuse of legitimate
account credentials by adversaries to gain or maintain
access to systems and organizational resources.

### Relevance to IdentityAfterlife

Inadequate employee offboarding can leave accounts
enabled after employment termination. These accounts
may retain access to sensitive systems, applications,
and organizational resources.

Such residual access creates opportunities for valid
account abuse, unauthorized access, and insider threats.

### Relevant Sub-techniques

- T1078.001 — Default Accounts
- T1078.002 — Domain Accounts
- T1078.003 — Local Accounts
- T1078.004 — Cloud Accounts

### Proposed Detection Opportunities

- Enabled accounts associated with terminated employees.
- Authentication activity after employment termination.
- Retained privileged access after offboarding.
- Dormant accounts that remain enabled.
- Accounts without identifiable owners.

### Recommended Remediation

- Disable accounts promptly upon employee termination.
- Revoke unnecessary roles and permissions.
- Revoke active sessions and access tokens.
- Conduct periodic account and access reviews.
- Investigate authentication activity after termination.
- Maintain documented offboarding procedures.

### Detection Limitations

An enabled account associated with a former employee
indicates a potential security exposure. It does not
independently confirm that an adversary has exploited
the account.

### Reference

MITRE ATT&CK — T1078: Valid Accounts
https://attack.mitre.org/techniques/T1078/



## 2. CIS Control 5 — Account Management

### Overview

CIS Control 5 focuses on managing user, administrator,
and service accounts throughout their lifecycle.

Effective account management reduces the security risks
associated with unnecessary, dormant, and unmanaged
accounts.

### Relevant Safeguards

- 5.1 — Establish and Maintain an Inventory of Accounts
- 5.3 — Disable Dormant Accounts
- 5.4 — Restrict Administrator Privileges to Dedicated
  Administrator Accounts
- 5.5 — Establish and Maintain an Inventory of
  Service Accounts

### Relevance to IdentityAfterlife

IdentityAfterlife will compare employee records with
account inventories to identify accounts that remain
enabled after employee termination, dormant accounts,
and accounts without documented ownership.

### Proposed Detection Opportunities

- Enabled accounts belonging to terminated employees.
- Enabled accounts inactive for 45 days or longer.
- Accounts without identifiable owners.
- Service accounts without documented ownership.

### Recommended Remediation

- Maintain accurate account inventories.
- Disable unnecessary and dormant accounts.
- Assign responsible owners to service accounts.
- Conduct periodic account reviews.
- Investigate discrepancies between HR and IT records.

### Reference

https://www.cisecurity.org/controls/account-management


## 3. CIS Control 6 — Access Control Management

### Overview

CIS Control 6 focuses on managing access rights and
privileges throughout the identity lifecycle.

Access should be granted according to business needs,
adjusted when responsibilities change, and revoked
when no longer authorized.

### Relevant Safeguards

- 6.1 — Establish an Access Granting Process
- 6.2 — Establish an Access Revoking Process
- 6.8 — Define and Maintain Role-Based Access Control

### Relevance to IdentityAfterlife

Failures in employee offboarding can result in former
employees retaining access to organizational systems
and sensitive resources.

IdentityAfterlife will assess residual access and
identify potential failures in access revocation.

### Proposed Detection Opportunities

- Access retained after employment termination.
- Administrative privileges retained after offboarding.
- Delayed access revocation.
- Permissions inconsistent with authorized roles,
  where role and entitlement data are available.

### Recommended Remediation

- Establish documented offboarding procedures.
- Revoke access promptly upon termination.
- Remove unnecessary roles and permissions.
- Apply the principle of least privilege.
- Conduct periodic access certification reviews.
- Maintain coordination between HR and IT departments.

### Detection Limitations

Account and permission records alone cannot establish
complete CIS compliance or confirm unauthorized access.

Additional authentication logs, organizational policies,
role definitions, and access review records may be
required.

### Reference

https://www.cisecurity.org/controls/access-control-management



## 4. NIST Cybersecurity Framework (CSF) 2.0

### Overview

The NIST Cybersecurity Framework 2.0 provides a
structured approach to understanding, managing,
and reducing organizational cybersecurity risks.

The framework consists of six core functions:
Govern, Identify, Protect, Detect, Respond, and
Recover.

### Relevant Category

PR.AA — Identity Management, Authentication,
and Access Control.

This category focuses on ensuring that access
to organizational assets is restricted to
authorized identities and managed according
to security requirements.

### Relevant Subcategories

- PR.AA-01 — Management of identities and
  credentials for authorized users, services,
  and hardware.

- PR.AA-02 — Identity proofing and binding
  identities to credentials.

- PR.AA-03 — Authentication of users, services,
  and hardware.

- PR.AA-05 — Management and review of access
  permissions, entitlements, and authorizations,
  incorporating least privilege and separation
  of duties.

### Relevance to IdentityAfterlife

IdentityAfterlife will assess identity lifecycle
management by comparing employee records,
account inventories, and access permissions.

The application will identify potential security
exposures resulting from inadequate offboarding,
unmanaged accounts, and retained privileges.

PR.AA-01 and PR.AA-05 provide the primary
framework mappings for these assessments.

### Proposed Detection Opportunities

- Active accounts associated with former employees.
- Accounts without documented ownership.
- Dormant accounts that remain enabled.
- Retained administrative privileges.
- Access permissions retained after termination.
- Authentication activity after termination,
  where authentication logs are available.

### Recommended Remediation

- Maintain accurate identity and account records.
- Revoke unnecessary access and credentials.
- Conduct periodic access reviews.
- Enforce the principle of least privilege.
- Establish documented offboarding procedures.
- Investigate identity lifecycle discrepancies.

### Detection Limitations

IdentityAfterlife provides evidence of potential
identity and access management control gaps.

Its findings do not independently establish
full NIST CSF alignment or confirm that a
security incident has occurred.

### Reference

National Institute of Standards and Technology.
The NIST Cybersecurity Framework (CSF) 2.0 (2024).

https://doi.org/10.6028/NIST.CSWP.29


## 5. Research Summary

IdentityAfterlife combines three complementary
cybersecurity frameworks:

- MITRE ATT&CK T1078 provides the adversary
  behavior perspective.

- CIS Controls 5 and 6 provide practical account
  management and access control safeguards.

- NIST CSF 2.0 provides identity security and
  cybersecurity risk management outcomes.

These frameworks will guide the development of
the application's detection rules, risk scoring,
findings, and remediation recommendations.
