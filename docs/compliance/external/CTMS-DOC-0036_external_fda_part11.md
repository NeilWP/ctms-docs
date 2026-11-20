---
doc_id: CTMS-DOC-0036
title: "External compliance: 21 CFR Part 11 electronic records and signatures"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "21 CFR Part 11"
created: 2026-11-20
---

# External compliance: 21 CFR Part 11 electronic records and signatures

## 1. Purpose

Maps each requirement of 21 CFR Part 11 to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: 21 CFR Part 11
- Issuer: United States Food and Drug Administration
- Area: Electronic records (US)
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The United States rule on electronic records and electronic signatures. The EU counterpart is EudraLex Volume 4 Annex 11 on computerised systems; the same controls serve both, and Annex 11 is noted where it differs.

## 3. Requirements and controls

**Table 0036.1. Requirements and controls**

*Provides: Each requirement of 21 CFR Part 11, the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | 11.10(a) | Systems are validated for accuracy, reliability and the ability to discern invalid records | QM-05 | CTMS-DOC-0030 | Planned |
| 2 | 11.10(b) | Accurate and complete copies of records can be produced for inspection | DM-07 | CTMS-DOC-0028 | Planned |
| 3 | 11.10(c) | Records are protected and readily retrievable for the retention period | DM-07, DM-09 | CTMS-DOC-0028 | Planned |
| 4 | 11.10(d) | System access is limited to authorised individuals | IS-01 | CTMS-DOC-0031 | Defined |
| 5 | 11.10(e) | Secure, computer-generated, time-stamped audit trails record changes without hiding earlier entries | DM-04, IS-04 | CTMS-DOC-0028, CTMS-DOC-0031 | Planned |
| 6 | 11.10(g) | Authority checks ensure only authorised individuals use the system, sign or alter a record | IS-01, IS-02 | CTMS-DOC-0031 | Defined |
| 7 | 11.10(i) | Persons who develop, maintain or use the system have the training for their tasks | QM-06 | CTMS-DOC-0030 | Planned |
| 8 | 11.10(k) | Documentation and change control over system operation and maintenance | QM-01, QM-04 | CTMS-DOC-0030 | Planned |
| 9 | 11.50 and 11.70 | A signature shows printed name, date, time and meaning, and is linked to its record | IS-11 | CTMS-DOC-0031 | Planned |
| 10 | 11.100, 11.200, 11.300 | Signatures are unique to one individual; identification codes and passwords are controlled | IS-03, IS-11 | CTMS-DOC-0031 | Planned |

## 4. Map

**Figure 0036.1. Map**

*Provides: Which internal policy documents hold the controls that answer 21 CFR Part 11.*

```mermaid
flowchart LR
  X["21 CFR Part 11"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I30["CTMS-DOC-0030: quality management policy"]
  X --> I31["CTMS-DOC-0031: information security policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 8 of 10 requirements rest on controls that are still Planned.
- Paragraph labels are from memory of the rule and must be checked against the text.
- Annex 11 adds supplier assessment and periodic review; both are covered by QM-09 and QM-05 once built.
