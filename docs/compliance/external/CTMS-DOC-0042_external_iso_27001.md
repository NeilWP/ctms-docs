---
doc_id: CTMS-DOC-0042
title: "External compliance: ISO/IEC 27001 information security management"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "ISO/IEC 27001:2022"
created: 2026-11-20
---

# External compliance: ISO/IEC 27001 information security management

## 1. Purpose

Maps each requirement of ISO/IEC 27001:2022 to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: ISO/IEC 27001:2022
- Issuer: International Organization for Standardization and International Electrotechnical Commission
- Area: Information security
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The international standard for an information security management system. Certification is not planned; the platform is built so that it could be audited against it, and the controls map to its Annex A themes.

## 3. Requirements and controls

**Table 0042.1. Requirements and controls**

*Provides: Each requirement of ISO/IEC 27001:2022, the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Clauses 4 and 5 | Context, scope and leadership commitment | QM-10 | CTMS-DOC-0030 | Planned |
| 2 | Clause 6 | Information security risks are assessed and treated; a statement of applicable controls is kept | IS-12, QM-08 | CTMS-DOC-0030, CTMS-DOC-0031 | Planned |
| 3 | Clause 7 | Competence, awareness and controlled documented information | QM-06, QM-01 | CTMS-DOC-0030 | Planned |
| 4 | Clause 9 | Monitoring, internal audit and management review | QM-07, QM-10 | CTMS-DOC-0030 | Planned |
| 5 | Clause 10 | Nonconformity and continual improvement | QM-03 | CTMS-DOC-0030 | Planned |
| 6 | Annex A, organisational | Access, suppliers, incidents, continuity and compliance controls | IS-01, IS-10, IS-06, IS-09 | CTMS-DOC-0031 | Planned |
| 7 | Annex A, people | Screening, awareness and leaving procedures | IS-07, QM-06 | CTMS-DOC-0030, CTMS-DOC-0031 | Planned |
| 8 | Annex A, physical | Secure areas and equipment | IS-13 | CTMS-DOC-0031 | Planned |
| 9 | Annex A, technological | Authentication, encryption, logging, vulnerabilities and secure configuration | IS-03, IS-05, IS-04, IS-08 | CTMS-DOC-0031 | Planned |

## 4. Map

**Figure 0042.1. Map**

*Provides: Which internal policy documents hold the controls that answer ISO/IEC 27001:2022.*

```mermaid
flowchart LR
  X["ISO/IEC 27001:2022"]
  X --> I30["CTMS-DOC-0030: quality management policy"]
  X --> I31["CTMS-DOC-0031: information security policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 9 of 9 requirements rest on controls that are still Planned.
- Annex A control numbering changed in the 2022 edition; add control numbers when the text is read.
