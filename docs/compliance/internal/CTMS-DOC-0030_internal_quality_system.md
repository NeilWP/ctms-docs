---
doc_id: CTMS-DOC-0030
title: "Internal compliance: quality management policy"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Internal compliance: quality management policy

## 1. Purpose

The quality system that holds the platform and its documents under control: document control, procedures, deviations and corrective action, change, validation, training, audit and review.
 It is part of the internal compliance collation; the external instruments it answers to are listed in CTMS-DOC-0027.

## 2. Policy statements

1. Every controlled document and asset has a register number and a recorded history.
2. A deviation is recorded and given a corrective and preventive action with an owner and a date.
3. A change to a validated system is assessed, approved and recorded before release.
4. Each supplier and each licensed dependency is registered before use.

## 3. Controls

Each control has a stable code that is never reused or renumbered, so external documents can cite it. Status is Planned (not built), Defined (rule written in a controlled document) or Built (working in the tooling).

**Table 0030.1. Controls**

*Provides: The 10 controls of the quality management policy, each with a stable code, statement, owner role, evidence and status.*

| Code | Control | Owner role | Evidence | Status |
| --- | --- | --- | --- | --- |
| QM-01 | Document and asset control: register-issued numbers, versions, approvals and retirement, never deletion | SITE_ADMIN | CTMS-STD-001, CTMS-DOC-0001 | Built |
| QM-02 | Procedure management: every procedure is a controlled document with an owner and a review date | SITE_ADMIN | Document register | Planned |
| QM-03 | Deviation and corrective action: deviations, incidents and serious breaches are recorded and closed with a corrective and preventive action | SITE_ADMIN | Deviation log | Planned |
| QM-04 | Change control: changes are assessed for impact, approved and recorded before release | SITE_ADMIN | Change record | Planned |
| QM-05 | Computerised system validation: a risk-based validation plan, evidence and release record for each system, following GAMP 5 | SITE_ADMIN | Validation plan | Planned |
| QM-06 | Training and competence: training is recorded before a person acts, including awareness of AI use | TRIAL_ADMIN | Training record | Planned |
| QM-07 | Internal audit: a planned programme of audits with findings tracked to closure | SITE_ADMIN | Audit programme | Planned |
| QM-08 | Risk management: risk-based approach to quality, with critical processes and data identified and reviewed | SITE_ADMIN | Risk register | Planned |
| QM-09 | Supplier and licence management: suppliers, datasets, models and software are registered with a licence status before use | SITE_ADMIN | CTMS-DOC-0017 to CTMS-DOC-0020 | Defined |
| QM-10 | Management review: leadership reviews audit results, deviations, risks and objectives on a fixed cycle | GLOBALADMIN | Review minutes | Planned |

## 4. External instruments served

- ICH E6(R3) (CTMS-DOC-0033): QM-03, QM-05, QM-06, QM-08
- Regulation (EU) No 536/2014 (CTMS-DOC-0034): QM-03, QM-04
- Regulation (EU) 2016/679 (CTMS-DOC-0035): QM-09
- 21 CFR Part 11 (CTMS-DOC-0036): QM-01, QM-04, QM-05, QM-06
- CDISC CDASH, SDTM, ADaM; MedDRA (CTMS-DOC-0039): QM-09
- Regulation (EU) 2024/1689 (CTMS-DOC-0041): QM-06
- ISO/IEC 27001:2022 (CTMS-DOC-0042): QM-01, QM-03, QM-06, QM-07, QM-08, QM-10

## 5. Open items

- Name the owner person for each role listed in Controls.
- Move each Planned control to Defined by writing its procedure as a controlled document.
- Controls not yet cited by any external document: QM-02.
