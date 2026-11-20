---
doc_id: CTMS-DOC-0010
title: "Subject register build brief"
doc_type: build
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: "rewritten for clinical trial subjects; originally derived from the MedTec-Compliance ctms-Code design and build briefs"
---

# Subject register build brief

## 1. Purpose

This brief tells software generators, schema builders and migration tools how to turn the Subject Register Catalogue (`study/subject_register`, `spec.yaml`) into the physical persistence layer for a clinical trial. It supports: subject master data, protocol-required data capture, safety reporting, auditability, regulatory traceability and CDISC mapping.

**Governing rules.** Every object is created through the register-backed tool (`ctms.py new ...`) and named by the platform standard (CTMS-STD-001): snake_case, singular, inside the `study` schema, with register numbers in script names. The examples below use those names. A generator must not invent names.

## 2. Architecture

```text
Catalogue (YAML)  ->  Logical data model  ->  Physical database objects  ->  Operational services
```

The catalogue defines metadata only. Generators produce tables, views, indexes, keys, constraints, stored procedures, functions, audit and history tables, and (optionally) API endpoints.

## 3. Generation rules

1. **Each domain becomes an entity.** Domain `adverse_events` becomes table `study.subject_adverse_event`.
2. **Repeatable domains become child tables** keyed to the subject: `subject_id` (foreign key to `study.subject`).
3. **Non-repeatable domains** become columns on `study.subject` or one-to-one tables (`study.subject_demographics`, `study.subject_disposition`).
4. **Questions become columns** typed from the catalogue type (`string` to `varchar`, `date` to `date`, `datetime` to `datetime2(3)`, `enum` to a constrained value or a reference-table foreign key, `number` to a decimal of stated precision, `boolean` to `bit`).
5. **Coded fields** (MedDRA, WHO-DD) store the verbatim term, the coded term and the dictionary version.
6. **Primary key** `<table>_id`; foreign keys named for the referenced key; constraints `pk_`, `fk_`, `uq_`, `ck_`, `df_` per the platform standard.

## 4. Mandatory columns (every table)

`sensitivity_level` (tinyint, 4 for subject data), `data_class`, `is_deleted`, `deleted_at`, `created_at`, `created_by`, `updated_at`, `updated_by`, `row_version`. Records are never physically deleted without an approved change; deletion is a status change with a recorded reason.

## 5. Core entities

**Table 0010.1. Core entities**

*Provides: The core database tables of the subject register build, the design domain each comes from and notes for the builder.*

| No. | Table | From domain | Notes |
| --- | --- | --- | --- |
| 1 | study.subject | subject_identification | Subject identifier (naming convention), study, site, screening and randomisation numbers, arm label, status |
| 2 | study.subject_consent | informed_consent | Form version, signed date, type, withdrawal |
| 3 | study.subject_eligibility | eligibility | Criterion, met flag, assessor, screening attempt |
| 4 | study.subject_demographics | demographics | Non-identifying only |
| 5 | study.subject_medical_history | medical_history | MedDRA coded |
| 6 | study.subject_concomitant_medication | concomitant_medications | WHO-DD coded |
| 7 | study.subject_adverse_event | adverse_events | Seriousness, causality, outcome, report timestamps |
| 8 | study.subject_vital_sign | vital_signs | Timestamped, visit-linked |
| 9 | study.subject_clinical_measurement | clinical_measurements | Test code, value, unit, reference range |
| 10 | study.subject_questionnaire | questionnaires | Instrument, score, mode, completion date |
| 11 | study.subject_device_data | device_data | Device id, wear time, quality flag, derived measures |
| 12 | study.subject_protocol_deviation | protocol_deviations | Category, importance, CAPA reference |
| 13 | study.subject_disposition | disposition | Completion or discontinuation |
| 14 | study.subject_identity_key | (separate) | Re-identification key, site-held, level 4, separate store and permissions |

## 6. Audit and history

Each entity has a `<table>_history` table written by trigger on every change (old and new values, who, when, reason). An append-only, hash-chained access audit records every read of Restricted data with the stated purpose. Reads and writes of the identity key and unblinding information are always audited.

## 7. Views and procedures

- Views (`vw_` prefix), for example `study.vw_subject_current`, `study.vw_subject_open_adverse_event`, `study.vw_subject_visit_status`. BI reads views only, never base tables, with row-level security by site and role.
- Procedures (`usp_` prefix), for example `study.usp_subject_save`, `study.usp_subject_adverse_event_save`, `study.usp_subject_withdraw`. Procedures that touch Restricted data take a purpose parameter and write the access audit in the same transaction.
- Serious adverse event procedures start the expedited reporting clocks.

## 8. Integrity rules

- A subject has exactly one `study.subject` row and at most one disposition.
- Consent must precede any protocol-specific data: no clinical data row may have a date earlier than the first valid consent date for the subject.
- A subject cannot be randomised unless all eligibility criteria are met.
- Subject identifiers must match the trial naming convention.
- Coded terms must reference an active dictionary version.

## 9. Security

Row-level security by site and role. Pseudonymised data, identity key and unblinding information are held in separate stores with separate permissions. Access from mobile devices is not permitted.

## 10. Verification

The generated schema is verified against the catalogue (every domain and question present, types and constraints as specified), tested with synthetic subjects, and recorded as validation evidence (CSV). Every generated object appears in the register.
