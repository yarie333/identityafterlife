
# IdentityAfterlife — Problem Statement

**Author:** Progress Nyaradzo Ngirivana  
**Organization:** Chicago Education Advocacy Cooperative (ChiEAC)  
**Project:** Identity and Access Management Security Assessment

## Background and Problem

Employee offboarding is a critical component of identity
and access management (IAM). When an employee leaves an
organization, their access to systems, applications, and
sensitive information should be revoked promptly.

However, inadequate coordination between human resources
and IT departments, inconsistent offboarding procedures,
and incomplete account inventories can result in accounts
and access permissions remaining active after employment
termination.

These overlooked identities create opportunities for
unauthorized access, insider threats, privilege abuse,
and adversary persistence. Former employees may also
no longer monitor their accounts, allowing suspicious
activity to go unnoticed.

## Proposed Solution

IdentityAfterlife is a proposed IAM security assessment
tool designed to identify residual access risks and
potential failures in employee offboarding.

The application will correlate employee records,
termination information, account inventories, and
access permissions to identify discrepancies between
employment status and existing access rights.

Identified risks will be presented through an interactive
dashboard with severity classifications, supporting
evidence, security framework mappings, and recommended
remediation actions.

## Project Scope

The project will focus on:

- Enabled accounts associated with terminated employees.
- Orphaned and dormant accounts.
- Retained administrative privileges.
- Delayed access revocation.
- Authentication activity after termination, where
  relevant records are available.
- Identity risk assessment and remediation reporting.

Development and testing will use synthetic datasets
to protect employee privacy and organizational information.

The application will provide assessment and reporting
capabilities rather than automatically modifying or
disabling accounts in production environments.

## Security Framework Alignment

The project will be guided by:

- MITRE ATT&CK T1078 — Valid Accounts.
- CIS Control 5 — Account Management.
- CIS Control 6 — Access Control Management.
- NIST CSF 2.0 — PR.AA: Identity Management,
  Authentication, and Access Control.

## Expected Outcomes

IdentityAfterlife aims to improve visibility into
identity lifecycle security gaps, support the
identification and prioritization of residual access
risks, and provide actionable recommendations for
strengthening employee offboarding processes.

The project will also serve as an educational resource
for understanding practical IAM security assessments
and identity governance.
