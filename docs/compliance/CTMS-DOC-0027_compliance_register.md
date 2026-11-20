---
doc_id: CTMS-DOC-0027
title: "Compliance register"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Compliance register

## 1. Purpose

The compliance collation has two halves. The internal half is our own policies and standards; the external half is one document per outside instrument, named by the issuing body's own identifier, mapping each requirement to an internal control. This register lists both halves so an auditor can start from either. Naming rules are in CTMS-STD-001 section 4a.

## 2. Internal collation

- CTMS-DOC-0028: data management policy (controls DM-01 onward)
- CTMS-DOC-0029: clinical and ethical conduct policy (controls CE-01 onward)
- CTMS-DOC-0030: quality management policy (controls QM-01 onward)
- CTMS-DOC-0031: information security policy (controls IS-01 onward)
- CTMS-DOC-0032: AI governance policy (controls AI-01 onward)

## 3. External collation

**Table 0027.1. External collation**

*Provides: Register of external compliance instruments, each with its issuer, area, the document that maps it to our controls and its verification status.*

| No. | Identifier | Issuer | Area | Document | Verification |
| --- | --- | --- | --- | --- | --- |
| EB-001 | 21 CFR Part 11 | United States Food and Drug Administration | Electronic records (US) | CTMS-DOC-0036 | TO_VERIFY |
| EB-002 | CDISC CDASH, SDTM, ADaM; MedDRA | CDISC; MedDRA Maintenance and Support Services Organization | Data standards and coding | CTMS-DOC-0039 | TO_VERIFY |
| EB-003 | ICH E2A, E2B(R3), E2F | International Council for Harmonisation | Safety reporting | CTMS-DOC-0038 | TO_VERIFY |
| EB-004 | ICH E6(R3) | International Council for Harmonisation | Clinical and ethical conduct | CTMS-DOC-0033 | TO_VERIFY |
| EB-005 | ISO 14155:2020 | International Organization for Standardization | Clinical and ethical conduct (devices) | CTMS-DOC-0040 | TO_VERIFY |
| EB-006 | ISO/IEC 27001:2022 | International Organization for Standardization and International Electrotechnical Commission | Information security | CTMS-DOC-0042 | TO_VERIFY |
| EB-007 | Regulation (EU) 2016/679 | European Union | Data protection (EU) | CTMS-DOC-0035 | TO_VERIFY |
| EB-008 | Regulation (EU) 2024/1689 | European Union | AI governance (EU) | CTMS-DOC-0041 | TO_VERIFY |
| EB-009 | Regulation (EU) No 536/2014 | European Union | Regulatory and transparency (EU) | CTMS-DOC-0034 | TO_VERIFY |
| EB-010 | WMA Declaration of Helsinki | World Medical Association | Ethics | CTMS-DOC-0037 | TO_VERIFY |

## 4. How the halves connect

**Figure 0027.1. How the halves connect**

*Provides: How each external compliance instrument maps to the internal policies that meet its requirements.*

```mermaid
flowchart LR
  subgraph EXT["External instruments"]
    E33["ICH E6(R3)"]
    E34["Regulation (EU) No 536/2014"]
    E35["Regulation (EU) 2016/679"]
    E36["21 CFR Part 11"]
    E37["WMA Declaration of Helsinki"]
    E38["ICH E2A, E2B(R3), E2F"]
    E39["CDISC CDASH, SDTM, ADaM; MedDRA"]
    E40["ISO 14155:2020"]
    E41["Regulation (EU) 2024/1689"]
    E42["ISO/IEC 27001:2022"]
  end
  subgraph INT["Internal policies"]
    I28["CTMS-DOC-0028: data management policy"]
    I29["CTMS-DOC-0029: clinical and ethical conduct policy"]
    I30["CTMS-DOC-0030: quality management policy"]
    I31["CTMS-DOC-0031: information security policy"]
    I32["CTMS-DOC-0032: AI governance policy"]
  end
  E33 --> I28
  E33 --> I29
  E33 --> I30
  E33 --> I31
  E34 --> I28
  E34 --> I29
  E34 --> I30
  E35 --> I28
  E35 --> I29
  E35 --> I30
  E35 --> I31
  E36 --> I28
  E36 --> I30
  E36 --> I31
  E37 --> I28
  E37 --> I29
  E38 --> I28
  E38 --> I29
  E39 --> I28
  E39 --> I30
  E40 --> I28
  E40 --> I29
  E41 --> I28
  E41 --> I30
  E41 --> I31
  E41 --> I32
  E42 --> I30
  E42 --> I31
```

## 5. Maintenance

Add an external instrument by creating a document through `ctms.py new document` with a feature starting `external_` and the `--extref` option. Add an internal policy with a feature starting `internal_`. Then run `python publish_docs.py`, which renumbers this register and the index of tables.

## 6. Open items

- Verify every external entry against the issuing body's text, with date and reviewer.
- Add the instruments of each member state or country in which a trial is run.
- Name the quality lead who approves the mapping.
