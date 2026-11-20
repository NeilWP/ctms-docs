---
doc_id: CTMS-DOC-0033
title: "External compliance: ICH E6(R3) Good Clinical Practice"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "ICH E6(R3)"
created: 2026-11-20
---

# External compliance: ICH E6(R3) Good Clinical Practice

## 1. Purpose

Maps each requirement of ICH E6(R3) to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: ICH E6(R3)
- Issuer: International Council for Harmonisation
- Area: Clinical and ethical conduct
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The international standard for the ethical and scientific quality of trials involving human subjects. Adopted in its third revision in January 2025. Regulators in the EU, the United States and elsewhere expect trials to follow it.

## 3. Requirements and controls

**Table 0033.1. Requirements and controls**

*Provides: Each requirement of ICH E6(R3), the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Principles | Trials follow ethical principles; the rights, safety and wellbeing of subjects prevail | CE-01, CE-02 | CTMS-DOC-0029 | Planned |
| 2 | Principles | Trials are scientifically sound and described in a clear protocol | CE-03 | CTMS-DOC-0029 | Planned |
| 3 | Principles | Quality by design; processes and risk management proportionate to the trial | QM-08 | CTMS-DOC-0030 | Planned |
| 4 | Roles and responsibilities | Persons are qualified by education, training and experience for their tasks | CE-06, QM-06 | CTMS-DOC-0029, CTMS-DOC-0030 | Planned |
| 5 | Informed consent | Free, informed consent recorded before any trial procedure; re-consent on new information | CE-02, CE-07 | CTMS-DOC-0029 | Planned |
| 6 | Safety assessment and reporting | Safety information is assessed and reported to the right parties in time | CE-04 | CTMS-DOC-0029 | Planned |
| 7 | Data governance | Data integrity, audit trail, change control and data lifecycle through retention | DM-04, DM-05, DM-07 | CTMS-DOC-0028 | Planned |
| 8 | Computerised systems | Systems used in the trial are fit for purpose and validated in proportion to risk | QM-05 | CTMS-DOC-0030 | Planned |
| 9 | Randomisation and blinding | Blinding is protected and unblinding is controlled and recorded | CE-05, DM-08 | CTMS-DOC-0028, CTMS-DOC-0029 | Defined |
| 10 | Essential records | Essential records are kept so the conduct of the trial can be reconstructed | CE-09 | CTMS-DOC-0029 | Planned |
| 11 | Confidentiality | Subject identity and records are protected | DM-02, IS-01 | CTMS-DOC-0028, CTMS-DOC-0031 | Defined |
| 12 | Investigational product | Product, including a device, is accounted for | CE-08 | CTMS-DOC-0029 | Planned |
| 13 | Noncompliance | Deviations are recorded, assessed and corrected | CE-03, QM-03 | CTMS-DOC-0029, CTMS-DOC-0030 | Planned |

## 4. Map

**Figure 0033.1. Map**

*Provides: Which internal policy documents hold the controls that answer ICH E6(R3).*

```mermaid
flowchart LR
  X["ICH E6(R3)"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I29["CTMS-DOC-0029: clinical and ethical conduct policy"]
  X --> I30["CTMS-DOC-0030: quality management policy"]
  X --> I31["CTMS-DOC-0031: information security policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 11 of 13 requirements rest on controls that are still Planned.
- ICH E6(R3) has a principles part and Annex 1. Annex 2 is a separate part still to be adopted; confirm status before relying on it.
- Section references above are topic names, not clause numbers; add clause numbers when the text is read.
