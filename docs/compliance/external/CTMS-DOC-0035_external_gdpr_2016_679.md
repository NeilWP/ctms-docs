---
doc_id: CTMS-DOC-0035
title: "External compliance: General Data Protection Regulation"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "Regulation (EU) 2016/679"
created: 2026-11-20
---

# External compliance: General Data Protection Regulation

## 1. Purpose

Maps each requirement of Regulation (EU) 2016/679 to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: Regulation (EU) 2016/679
- Issuer: European Union
- Area: Data protection (EU)
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The EU regulation on the processing of personal data. Health data is a special category, so it applies to all subject-level data held by the platform, whether or not pseudonymised.

## 3. Requirements and controls

**Table 0035.1. Requirements and controls**

*Provides: Each requirement of Regulation (EU) 2016/679, the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Article 5 | Lawfulness, purpose limitation, minimisation, accuracy, storage limitation, integrity and accountability | DM-01, DM-07 | CTMS-DOC-0028 | Planned |
| 2 | Articles 6 and 9 | A lawful basis for processing and a condition for special category health data | DM-01, CE-02 | CTMS-DOC-0028, CTMS-DOC-0029 | Planned |
| 3 | Articles 12 to 22 | Rights of the data subject: information, access, correction, erasure, restriction, objection | DM-11 | CTMS-DOC-0028 | Planned |
| 4 | Article 25 | Data protection by design and by default | DM-02, IS-01 | CTMS-DOC-0028, CTMS-DOC-0031 | Defined |
| 5 | Article 28 | Processors act only on instruction and are bound by contract | QM-09, IS-10 | CTMS-DOC-0030, CTMS-DOC-0031 | Planned |
| 6 | Article 30 | Records of processing activities are kept | DM-12 | CTMS-DOC-0028 | Planned |
| 7 | Article 32 | Security of processing appropriate to the risk, including encryption and logging | IS-05, IS-01, IS-04 | CTMS-DOC-0031 | Planned |
| 8 | Articles 33 and 34 | Personal data breaches are notified to the authority within 72 hours where required, and to subjects where high risk | IS-06 | CTMS-DOC-0031 | Planned |
| 9 | Article 35 | A data protection impact assessment is made for high-risk processing | DM-12 | CTMS-DOC-0028 | Planned |
| 10 | Chapter V | Transfers outside the EU need a lawful transfer mechanism | DM-10 | CTMS-DOC-0028 | Defined |

## 4. Map

**Figure 0035.1. Map**

*Provides: Which internal policy documents hold the controls that answer Regulation (EU) 2016/679.*

```mermaid
flowchart LR
  X["Regulation (EU) 2016/679"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I29["CTMS-DOC-0029: clinical and ethical conduct policy"]
  X --> I30["CTMS-DOC-0030: quality management policy"]
  X --> I31["CTMS-DOC-0031: information security policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 8 of 10 requirements rest on controls that are still Planned.
- Research provisions of member-state law add to the Regulation; record the member states in play for the first trial.
- A data protection officer decision is needed; it is not recorded yet.
