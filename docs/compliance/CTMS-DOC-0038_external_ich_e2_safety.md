---
doc_id: CTMS-DOC-0038
title: "External compliance: ICH E2 safety reporting guidelines"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "ICH E2A, E2B(R3), E2F"
created: 2026-11-20
---

# External compliance: ICH E2 safety reporting guidelines

## 1. Purpose

Maps each requirement of ICH E2A, E2B(R3), E2F to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: ICH E2A, E2B(R3), E2F
- Issuer: International Council for Harmonisation
- Area: Safety reporting
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The ICH family on clinical safety data: E2A defines expedited reporting, E2B(R3) the electronic format for individual case safety reports, and E2F the development safety update report.

## 3. Requirements and controls

**Table 0038.1. Requirements and controls**

| Source reference | Requirement | Controls | Internal documents | Status |
|---|---|---|---|---|
| E2A | Definitions of adverse event, serious event and reaction; expedited reporting of serious unexpected reactions | CE-04 | CTMS-DOC-0029 | Planned |
| E2A | Causality and expectedness are assessed against the reference safety information | CE-04 | CTMS-DOC-0029 | Planned |
| E2B(R3) | Individual case safety reports use the standard electronic data elements and transmission | DM-06, CE-04 | CTMS-DOC-0028, CTMS-DOC-0029 | Planned |
| E2F | A development safety update report summarises safety for the reporting period | CE-04, CE-10 | CTMS-DOC-0029 | Planned |
| MedDRA | Events are coded in MedDRA at a recorded version | DM-06 | CTMS-DOC-0028 | Planned |
| Reconciliation | The safety database is reconciled with the clinical database | DM-05 | CTMS-DOC-0028 | Planned |

## 4. Map

```mermaid
flowchart LR
  X["ICH E2A, E2B(R3), E2F"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I29["CTMS-DOC-0029: clinical and ethical conduct policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 6 of 6 requirements rest on controls that are still Planned.
- Reporting transmission to the regulator's gateway is not built; until it is, reports are prepared by the platform and sent by a named person.
