---
doc_id: CTMS-DOC-0034
title: "External compliance: EU Clinical Trials Regulation"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "Regulation (EU) No 536/2014"
created: 2026-11-20
---

# External compliance: EU Clinical Trials Regulation

## 1. Purpose

Maps each requirement of Regulation (EU) No 536/2014 to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: Regulation (EU) No 536/2014
- Issuer: European Union
- Area: Regulatory and transparency (EU)
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The EU regulation that governs the authorisation, conduct and transparency of clinical trials of medicines in the EU. Applicable since 31 January 2022; all trials moved to it and to the Clinical Trials Information System (CTIS) by 30 January 2025.

## 3. Requirements and controls

**Table 0034.1. Requirements and controls**

*Provides: Each requirement of Regulation (EU) No 536/2014, the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Authorisation | One application through the EU portal covers all member states concerned | CE-10, CE-01 | CTMS-DOC-0029 | Planned |
| 2 | Transparency | Trial information and results summaries are published through the portal | CE-10 | CTMS-DOC-0029 | Planned |
| 3 | Safety reporting | Suspected unexpected serious adverse reactions are reported electronically inside fixed times | CE-04 | CTMS-DOC-0029 | Planned |
| 4 | Annual safety report | A development safety update is submitted each year | CE-04, CE-10 | CTMS-DOC-0029 | Planned |
| 5 | Substantial modification | Changes with a substantial effect are assessed and notified before they are applied | QM-04, CE-10 | CTMS-DOC-0029, CTMS-DOC-0030 | Planned |
| 6 | Informed consent | Consent requirements, including for vulnerable groups | CE-02, CE-07 | CTMS-DOC-0029 | Planned |
| 7 | Protection of subjects | Subject rights, safety and wellbeing prevail over interests of science and society | CE-01, CE-07 | CTMS-DOC-0029 | Planned |
| 8 | Trial master file and archiving | The master file is kept and archived for at least 25 years after the trial ends | CE-09, DM-07 | CTMS-DOC-0028, CTMS-DOC-0029 | Planned |
| 9 | Serious breach | A serious breach of the regulation or protocol is notified within seven days of awareness | QM-03, CE-10 | CTMS-DOC-0029, CTMS-DOC-0030 | Planned |

## 4. Map

**Figure 0034.1. Map**

*Provides: Which internal policy documents hold the controls that answer Regulation (EU) No 536/2014.*

```mermaid
flowchart LR
  X["Regulation (EU) No 536/2014"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I29["CTMS-DOC-0029: clinical and ethical conduct policy"]
  X --> I30["CTMS-DOC-0030: quality management policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 9 of 9 requirements rest on controls that are still Planned.
- Reporting timelines and the 25-year archive period are stated from memory and must be read against the Regulation text before the mapping is verified.
- Whether the platform submits to the portal directly or only prepares the dossier is open (CTMS-DOC-0025).
