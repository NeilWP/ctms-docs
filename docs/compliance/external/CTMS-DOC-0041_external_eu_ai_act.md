---
doc_id: CTMS-DOC-0041
title: "External compliance: EU Artificial Intelligence Act"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "Regulation (EU) 2024/1689"
created: 2026-11-20
---

# External compliance: EU Artificial Intelligence Act

## 1. Purpose

Maps each requirement of Regulation (EU) 2024/1689 to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: Regulation (EU) 2024/1689
- Issuer: European Union
- Area: AI governance (EU)
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The EU regulation on artificial intelligence, in force since August 2024 and applying in stages from 2025 to 2027. The platform uses third-party models, so it is mainly a deployer, and the role for each use is to be recorded.

## 3. Requirements and controls

**Table 0041.1. Requirements and controls**

*Provides: Each requirement of Regulation (EU) 2024/1689, the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Article 4 | Staff have sufficient AI literacy | QM-06 | CTMS-DOC-0030 | Planned |
| 2 | Article 5 | Prohibited practices are not used | AI-09 | CTMS-DOC-0032 | Planned |
| 3 | Classification | Each use is classified by risk and the provider or deployer role recorded | AI-08, AI-01 | CTMS-DOC-0032 | Planned |
| 4 | Article 10 | Data used for high-risk systems is governed and fit for purpose | DM-03, AI-01 | CTMS-DOC-0028, CTMS-DOC-0032 | Defined |
| 5 | Article 12 | Events are logged automatically over the system's life | AI-05 | CTMS-DOC-0032 | Defined |
| 6 | Article 14 | A natural person oversees the system and can intervene | AI-03 | CTMS-DOC-0032 | Planned |
| 7 | Article 15 | Accuracy, robustness and cybersecurity are appropriate and monitored | AI-06, IS-12 | CTMS-DOC-0031, CTMS-DOC-0032 | Planned |
| 8 | Article 50 | People are told they are interacting with AI, and AI-generated content is disclosed | AI-04 | CTMS-DOC-0032 | Planned |

## 4. Map

**Figure 0041.1. Map**

*Provides: Which internal policy documents hold the controls that answer Regulation (EU) 2024/1689.*

```mermaid
flowchart LR
  X["Regulation (EU) 2024/1689"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I30["CTMS-DOC-0030: quality management policy"]
  X --> I31["CTMS-DOC-0031: information security policy"]
  X --> I32["CTMS-DOC-0032: AI governance policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 6 of 8 requirements rest on controls that are still Planned.
- Application dates and any revision of them are not confirmed here; read the current text and record the date each article applies to this platform.
