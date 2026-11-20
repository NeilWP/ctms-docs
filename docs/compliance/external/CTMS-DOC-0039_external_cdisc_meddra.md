---
doc_id: CTMS-DOC-0039
title: "External compliance: CDISC standards and MedDRA coding"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
external_ref: "CDISC CDASH, SDTM, ADaM; MedDRA"
created: 2026-11-20
---

# External compliance: CDISC standards and MedDRA coding

## 1. Purpose

Maps each requirement of CDISC CDASH, SDTM, ADaM; MedDRA to the internal control that meets it, so an auditor can trace from the outside instrument to our own policy. Part of the external compliance collation listed in CTMS-DOC-0027. The document is named by the body's own identifier under CTMS-STD-001 section 4a.

## 2. The instrument

- Identifier: CDISC CDASH, SDTM, ADaM; MedDRA
- Issuer: CDISC; MedDRA Maintenance and Support Services Organization
- Area: Data standards and coding
- Verification: TO_VERIFY. The summary below is the working understanding and has not been read against the issuing body's text.

The data standards regulators expect for captured, tabulated and analysed trial data (CDASH, SDTM, ADaM, with Define-XML metadata) and the medical dictionary for coding events. MedDRA and the WHO Drug Dictionary are licensed; see CTMS-DOC-0018.

## 3. Requirements and controls

**Table 0039.1. Requirements and controls**

*Provides: Each requirement of CDISC CDASH, SDTM, ADaM; MedDRA, the internal controls and documents that meet it, and how far each is built.*

| No. | Source reference | Requirement | Controls | Internal documents | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | CDASH | Data capture forms use standard fields and terms | DM-06 | CTMS-DOC-0028 | Planned |
| 2 | SDTM | Tabulation datasets follow the standard model for submission | DM-06 | CTMS-DOC-0028 | Planned |
| 3 | ADaM | Analysis datasets follow the standard model and are traceable to SDTM | DM-06, DM-04 | CTMS-DOC-0028 | Planned |
| 4 | Define-XML | Dataset metadata is complete and describes every variable | DM-03 | CTMS-DOC-0028 | Built |
| 5 | Controlled terminology | Terminology versions are recorded and changes controlled | DM-03 | CTMS-DOC-0028 | Built |
| 6 | MedDRA | Events are coded at a recorded version under a current licence | DM-06, QM-09 | CTMS-DOC-0028, CTMS-DOC-0030 | Planned |
| 7 | WHO Drug Dictionary | Medications are coded at a recorded version under a current licence | DM-06, QM-09 | CTMS-DOC-0028, CTMS-DOC-0030 | Planned |

## 4. Map

**Figure 0039.1. Map**

*Provides: Which internal policy documents hold the controls that answer CDISC CDASH, SDTM, ADaM; MedDRA.*

```mermaid
flowchart LR
  X["CDISC CDASH, SDTM, ADaM; MedDRA"]
  X --> I28["CTMS-DOC-0028: data management policy"]
  X --> I30["CTMS-DOC-0030: quality management policy"]
```

## 5. Gaps and open items

- Read the source text, record date and reviewer, and move the status to VERIFIED (CTMS-STD-001 section 4a).
- 5 of 7 requirements rest on controls that are still Planned.
- The licences for MedDRA and the WHO Drug Dictionary are not yet verified (CTMS-DOC-0018).
- Standard versions in force for the first submission are to be named.
