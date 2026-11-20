---
doc_id: CTMS-DOC-0040
title: "External compliance: ISO 14155 clinical investigation of medical devices"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "ISO 14155:2020"
created: 2026-11-20
---

# External compliance: ISO 14155 clinical investigation of medical devices

## 1. Purpose

Maps each requirement of ISO 14155:2020 to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: ISO 14155:2020
- Issuer: International Organization for Standardization
- Area: Clinical and ethical conduct (devices)
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

Good clinical practice for the clinical investigation of medical devices on human subjects. It applies to the platform's trials only where a wearable is an investigational device or a device used outside its intended purpose; whether it applies to the example study is to be confirmed.

## 3. Requirements and controls

**Table 0040.1. Requirements and controls**

*Provides: Each requirement of ISO 14155:2020, the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Ethical considerations | Ethics review and informed consent before the investigation | CE-01, CE-02 | CTMS-DOC-0029 | Planned |
| 2 | Clinical investigation plan | The plan defines objectives, design and device use, and is followed | CE-03 | CTMS-DOC-0029 | Planned |
| 3 | Device accountability | The device is issued, used and returned under control | CE-08 | CTMS-DOC-0029 | Planned |
| 4 | Adverse events and deficiencies | Adverse events and device deficiencies are recorded and reported | CE-04 | CTMS-DOC-0029 | Planned |
| 5 | Records and data | Data and records are complete, attributable and kept | DM-04, CE-09 | CTMS-DOC-0028, CTMS-DOC-0029 | Planned |

## 4. Map

**Figure 0040.1. Map**

*Provides: Which internal policy documents hold the controls that answer ISO 14155:2020.*

```mermaid
flowchart LR
  X["ISO 14155:2020"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I29["CTMS-DOC-0029: clinical and ethical conduct policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 5 of 5 requirements rest on controls that are still Planned.
- Decide whether the wearables in the example study fall under ISO 14155 or under normal use of a marked device.
