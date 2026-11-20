---
doc_id: CTMS-DOC-0011
title: "Subject schedule build brief"
doc_type: build
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: "rewritten for clinical trial subjects; originally derived from the MedTec-Compliance ctms-Code design and build briefs"
---

# Subject schedule build brief

## 1. Purpose

This brief tells generators how to turn the Subject Schedule Catalogue (`study/subject_schedule`, `spec.yaml`) into the physical persistence layer that holds a trial's schedule of assessments. The generated solution holds the **schedule only**. It must not record what actually happened at a visit; that belongs to the Visit Execution Register, which is built from its own brief.

**Governing rules.** Every object is created through the register-backed tool (`ctms.py new ...`) and named by the platform standard (CTMS-STD-001): snake_case, singular, in the `study` schema, register numbers in script names. A generator must not invent names.

## 2. Generation rules

1. **Each domain becomes an entity**: `schedule_definition` becomes `study.schedule`; `visit_definitions` becomes `study.schedule_visit`; `procedure_assignments` becomes `study.schedule_procedure`; `intervention_schedule` becomes `study.schedule_intervention`; `questionnaire_schedule` becomes `study.schedule_questionnaire`; `device_schedule` becomes `study.schedule_device`; `visit_window_rules` becomes `study.schedule_window_rule`; `schedule_amendments` becomes `study.schedule_amendment`.
2. **Child entities** reference their parent by foreign key: visits, procedures, interventions, questionnaires and device items reference `study.schedule` (and `study.schedule_visit` where visit-specific).
3. **Questions become columns** typed from the catalogue (`string`, `number`, `boolean`, `date`, `datetime`, `enum`).
4. **Mandatory columns** on every table: `sensitivity_level`, `data_class`, `is_deleted`, `deleted_at`, `created_at`, `created_by`, `updated_at`, `updated_by`, `row_version`. Schedules are versioned, never overwritten: a change creates a new schedule version.

## 3. Core entities

**Table 0011.1. Core entities**

*Provides: The core database tables of the subject schedule build, with the purpose and key columns of each.*

| No. | Table | Purpose | Key columns |
| --- | --- | --- | --- |
| 1 | study.schedule | One row per schedule version | study_id, protocol_version, arm_label, effective_from, effective_to, status |
| 2 | study.schedule_visit | Visits | visit_code, visit_name, target_day, window_before_days, window_after_days, is_mandatory, visit_type |
| 3 | study.schedule_procedure | Assessments per visit and arm | schedule_visit_id, procedure_code, is_mandatory, arm_label |
| 4 | study.schedule_intervention | Investigational product or intervention per arm | product_code, dose, route, frequency, start_day, end_day, modification_rule |
| 5 | study.schedule_questionnaire | Instruments per visit | instrument_code, schedule_visit_id, collection_mode |
| 6 | study.schedule_device | Wearable provisioning and wear | device_type, provision_visit_code, wear_days, return_visit_code |
| 7 | study.schedule_window_rule | Window and missed-visit rules | rule_code, description, deviation_category |
| 8 | study.schedule_amendment | Protocol amendments | protocol_version, effective_date, summary, applies_to |

## 4. Rules and constraints

- Visit codes must match the trial naming convention.
- Window values are non-negative integers; the target day is relative to randomisation unless stated.
- A procedure assignment must reference a visit within the same schedule version.
- Only one schedule version per arm may be active on a given date.
- Approval is required before a schedule version becomes active; the approver and date are recorded.

## 5. Views and procedures

- Views: `study.vw_schedule_current` (active schedule per arm), `study.vw_schedule_visit_matrix` (visit by procedure matrix).
- Procedures: `study.usp_schedule_save`, `study.usp_schedule_approve`, `study.usp_schedule_visit_save`. A subject's expected visit dates are calculated from randomisation date and the active schedule by `study.fn_schedule_visit_due`.

## 6. Relationship to execution

The Visit Execution Register references schedule visits by identifier but never alters them. Out-of-window and missed visits are detected by comparing execution to the schedule and raise protocol deviations.

## 7. Verification

The generated schema is verified against the catalogue, tested with a synthetic protocol schedule (including an amendment), and recorded as validation evidence. Every generated object appears in the register.
