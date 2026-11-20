---
doc_id: CTMS-DOC-0009
title: "Subject schedule design (schedule of assessments)"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: "rewritten for clinical trial subjects; originally derived from the MedTec-Compliance ctms-Code design and build briefs"
---

# Subject schedule design (schedule of assessments)

## 1. Purpose

The Subject Schedule Catalogue defines **what the protocol requires of each subject and when**: the visits, the assessments and procedures at each visit, the intervention or device regimen for each arm, the visit windows, and how the schedule changes with protocol amendments. It is the machine-readable schedule of assessments.

It does **not** record what actually happened. Completed visits, administered interventions and collected data are recorded separately in the Visit Execution Register.

Data specification: `study/subject_schedule` data file (`spec.yaml`). Build rules: the subject schedule build brief.

## 2. Scope

### In scope

- Protocol visits (screening, baseline, scheduled follow-up, end of study) and their timing and windows
- Assessments and procedures required at each visit (measurements, laboratory samples, imaging, questionnaires)
- The investigational intervention or device regimen for each randomised arm (product, dose, route, frequency, duration)
- Wearable device provisioning, wear periods and return
- Rules for unscheduled, missed and out-of-window visits
- Schedule versions linked to protocol versions

### Out of scope

- Delivery of routine clinical care outside the protocol
- Travel, accommodation and reimbursement logistics (managed in site operations)
- The data collected at a visit (see the Subject Register Catalogue)

## 3. Domains

**Table 0009.1. Domains**

*Provides: The domains of the subject schedule of assessments, with the purpose of each.*

| No. | Domain | Purpose |
| --- | --- | --- |
| 1 | schedule_definition | The schedule as a whole: study, protocol version, arm, effective dates, status |
| 2 | visit_definitions | Each visit: code (per the trial naming convention), name, target day, window before and after, mandatory or optional, visit type |
| 3 | procedure_assignments | The matrix of which assessments and procedures occur at which visit, for which arm, and whether mandatory |
| 4 | intervention_schedule | Investigational product or intervention per arm: product, dose, route, frequency, start and end relative to randomisation, dose-modification rules |
| 5 | questionnaire_schedule | Which instruments are completed at which visits and in which mode |
| 6 | device_schedule | Wearable provisioning, wear periods, data upload expectations and return |
| 7 | visit_window_rules | Allowed windows, handling of missed and out-of-window visits, and unscheduled visits |
| 8 | schedule_amendments | Protocol amendments: version, effective date, change summary and which subjects move to the new schedule |

## 4. Visit codes and windows

Visit codes follow the trial naming convention (`V0` screening, `V1` baseline, `V2` onwards scheduled, `V99` end of study; unscheduled visits add `U<n>`). A window is stated as days before and after the target day, counted from randomisation unless the protocol states otherwise. A visit outside its window is not rejected; it is recorded and raises a protocol deviation for review.

## 5. Reviews

Every schedule version is reviewed and approved before use. Review supports subject safety, data quality, and the decision to amend the protocol. Interim reviews by the data monitoring committee may trigger a schedule amendment.

## 6. Relationship to other registers

```text
Subject Register            identifies the subject and holds their trial data
Subject Schedule            defines the required visits, assessments and regimen
Visit Execution Register    records what actually took place at each visit
Endpoint Register           records endpoint events and adjudication outcomes
```
