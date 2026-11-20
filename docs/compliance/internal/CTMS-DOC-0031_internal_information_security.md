---
doc_id: CTMS-DOC-0031
title: "Internal compliance: information security policy"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Internal compliance: information security policy

## 1. Purpose

How the platform protects confidentiality, integrity and availability: access, authentication, logging, encryption, incidents, vulnerabilities, backup, suppliers and electronic signatures.
 It is part of the internal compliance collation; the external instruments it answers to are listed in CTMS-DOC-0027.

## 2. Policy statements

1. Access is granted by role and by study, for the shortest time needed, and removed when the need ends.
2. Every person and agent has their own identity; shared accounts are not used.
3. A suspected breach is reported at once and assessed against the legal notification time.
4. Electronic signatures are linked to the record they sign and cannot be reused.

## 3. Controls

Each control has a stable code that is never reused or renumbered, so external documents can cite it. Status is Planned (not built), Defined (rule written in a controlled document) or Built (working in the tooling).

**Table 0031.1. Controls**

*Provides: The 13 controls of the information security policy, each with a stable code, statement, owner role, evidence and status.*

| Code | Control | Owner role | Evidence | Status |
| --- | --- | --- | --- | --- |
| IS-01 | Access control: role-based access to the platform; least privilege; no shared accounts | SITE_ADMIN | CTMS-DOC-0012 | Defined |
| IS-02 | Study access: membership, sensitivity level and blinding decide what a user sees inside a study | TRIAL_ADMIN | CTMS-DOC-0013 | Defined |
| IS-03 | Authentication and session: strong authentication, session timeout and device controls | SITE_ADMIN | CTMS-DOC-0012 | Defined |
| IS-04 | Logging and monitoring: security-relevant events are logged, protected and reviewed | SITE_ADMIN | CTMS-DOC-0024 | Planned |
| IS-05 | Encryption: data is encrypted in transit and at rest on every store holding Class A or B data | SITE_ADMIN | CTMS-DOC-0014 | Planned |
| IS-06 | Incident and breach response: incidents are reported, assessed and notified inside the legal time | SITE_ADMIN | Incident procedure | Planned |
| IS-07 | Joiners, movers and leavers: access is granted, changed and removed on a recorded request | SITE_ADMIN | CTMS-DOC-0012 | Defined |
| IS-08 | Vulnerability and patch management: components are tracked and patched on a schedule | SITE_ADMIN | Software bill of materials | Planned |
| IS-09 | Backup and continuity: recovery objectives are set and recovery is rehearsed | SITE_ADMIN | Recovery test record | Planned |
| IS-10 | Supplier security: hosted services and processors are assessed before use and bound by contract | SITE_ADMIN | CTMS-DOC-0020 | Planned |
| IS-11 | Electronic signatures: each signature shows name, date, time and meaning, is linked to its record, and is unique to one person | SITE_ADMIN | Signature design | Planned |
| IS-12 | Security risk assessment: risks to information are assessed and treated, with a statement of applicable controls | SITE_ADMIN | Risk treatment plan | Planned |
| IS-13 | Physical security: hosts and storage holding study data are in controlled premises | SITE_ADMIN | Premises record | Planned |

## 4. External instruments served

- ICH E6(R3) (CTMS-DOC-0033): IS-01
- Regulation (EU) 2016/679 (CTMS-DOC-0035): IS-01, IS-04, IS-05, IS-06, IS-10
- 21 CFR Part 11 (CTMS-DOC-0036): IS-01, IS-02, IS-03, IS-04, IS-11
- Regulation (EU) 2024/1689 (CTMS-DOC-0041): IS-12
- ISO/IEC 27001:2022 (CTMS-DOC-0042): IS-01, IS-03, IS-04, IS-05, IS-06, IS-07, IS-08, IS-09, IS-10, IS-12, IS-13

## 5. Open items

- Name the owner person for each role listed in Controls.
- Move each Planned control to Defined by writing its procedure as a controlled document.
