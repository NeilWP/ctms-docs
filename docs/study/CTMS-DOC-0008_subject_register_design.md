---
doc_id: CTMS-DOC-0008
title: "Subject register design"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: "rewritten for clinical trial subjects; originally derived from the MedTec-Compliance ctms-Code design and build briefs"
---

# Subject register design

## 1. Purpose

The Subject Register Catalogue defines **what data a clinical trial collects about each enrolled subject**, how it is grouped, how it is validated and which parts repeat. It is a blueprint, not a record: it contains no subject data. Subject records, electronic case report forms (eCRFs), APIs and database objects are generated from it.

The catalogue serves the conduct of a clinical trial: identification and consent, eligibility, safety reporting, protocol-required measurements and questionnaires, and trial disposition. It is not a clinical care record and does not manage treatment outside the protocol.

Data specification: `study/subject_register` data file (`spec.yaml`). Build rules: the subject register build brief.

## 2. Design philosophy

All CTMS catalogues share one shape:

```text
Catalogue
 ├── Metadata
 ├── Domains
 └── Domain elements (questions / fields)
```

Actual subject information is stored separately from the catalogue, in subject records created from it.

## 3. Principles specific to clinical trials

1. **Subjects are pseudonymised.** Every subject is identified by a subject identifier that follows the trial naming convention (for example `RTP-UK01-014`) and contains no personal data. Direct identifiers (name, address, contact details, national identifier) are **not** part of this catalogue; the re-identification key is held at the investigator site only (Restricted, sensitivity level 4).
2. **Protocol-driven.** A field exists because the protocol, statistical analysis plan or a regulation requires it. Data minimisation applies.
3. **Standards-aligned.** Fields map to CDISC CDASH for collection and SDTM for tabulation; adverse events and medical history are coded with MedDRA, medications with the WHO Drug Dictionary.
4. **Auditable.** Every create, change and read of subject data is recorded (who, what, when, and why where required), consistent with 21 CFR Part 11 and EU Annex 11.
5. **Versioned.** The catalogue is versioned with the protocol; a protocol amendment may add or change domains from a stated effective date.

## 4. Metadata

`subject_register_metadata` carries governance information:

**Table 0008.1. Metadata**

*Provides: The metadata fields of the subject register design (identity and control of the design) with a description of each field.*

| No. | Field | Description |
| --- | --- | --- |
| 1 | title | Catalogue name |
| 2 | study_id | Study the catalogue belongs to |
| 3 | protocol_version | Protocol version the catalogue implements |
| 4 | schema_version | Catalogue version |
| 5 | last_updated | Revision date |
| 6 | data_standards | For example CDASH, SDTM, MedDRA, WHO-DD |
| 7 | jurisdictions | Regulatory applicability |
| 8 | notes | Implementation notes |

## 5. Domain model

Each domain is a logical section of the subject's trial data. Repeatable domains hold many records per subject.

**Table 0008.2. Domain model**

*Provides: The domains of subject trial data in the subject register, with the purpose of each and whether it repeats per subject.*

| No. | Domain | Purpose | Repeatable |
| --- | --- | --- | --- |
| 1 | subject_identification | Subject identifier, site, screening and randomisation numbers, arm, enrolment status | No |
| 2 | informed_consent | Consent form versions signed, dates, re-consent, optional sub-study consent, withdrawal of consent | Yes |
| 3 | eligibility | Inclusion and exclusion criteria assessed at screening, with outcome and assessor | Yes (per screening attempt) |
| 4 | demographics | Minimal, non-identifying: age band or year of birth, sex at birth, ethnicity, country | No |
| 5 | medical_history | Relevant prior and current conditions, MedDRA coded, with onset and ongoing status | Yes |
| 6 | concomitant_medications | Medications taken during the trial: WHO-DD coded, dose, route, frequency, indication, start and stop | Yes |
| 7 | adverse_events | Adverse events and serious adverse events: term, onset, end, severity, seriousness criteria, causality, action taken, outcome, expectedness, report date | Yes |
| 8 | vital_signs | Protocol-required measurements: blood pressure, heart rate, temperature, weight, oxygen saturation | Yes |
| 9 | clinical_measurements | Protocol-required laboratory, ECG, imaging and biomarker results with units and reference ranges | Yes |
| 10 | questionnaires | Subject-reported outcome instruments (for example KCCQ-12, EQ-5D-5L): responses, score, date, collection mode | Yes |
| 11 | device_data | Wearable device identifier, wear time, data-quality flag and derived summary measures | Yes |
| 12 | protocol_deviations | Departures from the protocol: category, date, description, importance, corrective action reference | Yes |
| 13 | disposition | Trial completion or discontinuation, reason, date and last contact | No |

Visit-level timing and what was performed at each visit are defined by the Subject Schedule (schedule of assessments) and recorded in the Visit Execution Register, not in this catalogue.

## 6. Question structure

Each field in a domain is a question definition:

```yaml
- id: AE001
  field: adverse_event_term
  type: string
  required: true
  coding: MedDRA
```

Supported types: `string`, `number`, `boolean`, `date`, `datetime`, `enum`, `array`, `object`. A question may also state units, allowed values, a coding dictionary, a CDASH variable, and a validation rule.

## 7. Relationship to subject data

```yaml
# Catalogue (this design)
subject_register_metadata: {}
domains: []
```

```yaml
# Subject record (generated from it, stored separately)
subject_id: RTP-UK01-014
subject_identification: {}
informed_consent: []
adverse_events: []
questionnaires: []
```

## 8. Sensitivity and access

Subject data is Restricted (sensitivity level 4) and available only to the roles permitted by the access policy, with a stated reason recorded for each access. Pseudonymised subject data is separate from the re-identification key. Unblinding information is held separately and available only to the trial administrator.

## 9. Future roadmap

Alignment with CDISC ODM and Dataset-JSON for exchange, HL7 FHIR for electronic health record data capture at sites, and EU Health Data Space interoperability.
