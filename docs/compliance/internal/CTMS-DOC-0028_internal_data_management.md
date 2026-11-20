---
doc_id: CTMS-DOC-0028
title: "Internal compliance: data management policy"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Internal compliance: data management policy

## 1. Purpose

How subject, study and reference data are classified, held, changed, kept and moved. Applies to every store and every person or agent that touches study data.
 It is part of the internal compliance collation; the external instruments it answers to are listed in CTMS-DOC-0027.

## 2. Policy statements

1. Every dataset has a data class (A, B, C or D) defined in CTMS-DOC-0014 before it is created.
2. Subject data is pseudonymised before it reaches anyone outside the site.
3. Every change to a record carries who, what, when and why, and cannot be removed.
4. Data is kept and destroyed on the retention schedule, never earlier and never later.

## 3. Controls

Each control has a stable code that is never reused or renumbered, so external documents can cite it. Status is Planned (not built), Defined (rule written in a controlled document) or Built (working in the tooling).

**Table 0028.1. Controls**

*Provides: The 12 controls of the data management policy, each with a stable code, statement, owner role, evidence and status.*

| Code | Control | Owner role | Evidence | Status |
| --- | --- | --- | --- | --- |
| DM-01 | Data classification: every dataset carries class A, B, C or D, with handling rules per class | SITE_ADMIN | CTMS-DOC-0014 | Defined |
| DM-02 | Pseudonymisation: subject identifiers are replaced by study codes outside the site; the key is held separately | DATA_MANAGER | CTMS-DOC-0013 | Defined |
| DM-03 | Metadata and data dictionary: every dataset and register table is described, with controlled-terminology versions recorded | DATA_MANAGER | Register data dictionary | Built |
| DM-04 | Data audit trail: append-only, hash-chained record of every create, change and delete, with reason | DATA_MANAGER | CTMS-DOC-0001, CTMS-DOC-0024 | Planned |
| DM-05 | Query and change management: data changes after entry need a reason and an approver; queries are tracked to closure | DATA_MANAGER | Query log | Planned |
| DM-06 | Data standards and coding: CDASH capture, SDTM tabulation, ADaM analysis, MedDRA and WHO-DD coding at recorded versions | DATA_MANAGER | CTMS-DOC-0018 | Planned |
| DM-07 | Retention and archiving: records kept for the required period in readable, complete copies, then destroyed on the schedule | TRIAL_ADMIN | Retention schedule | Planned |
| DM-08 | Database lock and unblinding: lock is a recorded, approved step; unblinded data is restricted to named roles | DATA_MANAGER | CTMS-DOC-0013 | Defined |
| DM-09 | Backup and restore: backups are taken on schedule and restores are tested and recorded | SITE_ADMIN | Restore test record | Planned |
| DM-10 | Residency and transfer: Class A and B data stay in the controlled environment; transfers need a recorded basis | SITE_ADMIN | CTMS-DOC-0014 | Defined |
| DM-11 | Data subject rights: requests for access, correction, restriction and erasure are logged and answered within the legal time | TRIAL_ADMIN | Request log | Planned |
| DM-12 | Records of processing and impact assessment: processing activities are recorded and high-risk processing has an impact assessment | SITE_ADMIN | Processing record | Planned |

## 4. External instruments served

- ICH E6(R3) (CTMS-DOC-0033): DM-02, DM-04, DM-05, DM-07, DM-08
- Regulation (EU) No 536/2014 (CTMS-DOC-0034): DM-07
- Regulation (EU) 2016/679 (CTMS-DOC-0035): DM-01, DM-02, DM-07, DM-10, DM-11, DM-12
- 21 CFR Part 11 (CTMS-DOC-0036): DM-04, DM-07, DM-09
- WMA Declaration of Helsinki (CTMS-DOC-0037): DM-02
- ICH E2A, E2B(R3), E2F (CTMS-DOC-0038): DM-05, DM-06
- CDISC CDASH, SDTM, ADaM; MedDRA (CTMS-DOC-0039): DM-03, DM-04, DM-06
- ISO 14155:2020 (CTMS-DOC-0040): DM-04
- Regulation (EU) 2024/1689 (CTMS-DOC-0041): DM-03

## 5. Open items

- Name the owner person for each role listed in Controls.
- Move each Planned control to Defined by writing its procedure as a controlled document.
