---
doc_id: CTMS-DOC-0029
title: "Internal compliance: clinical and ethical conduct policy"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Internal compliance: clinical and ethical conduct policy

## 1. Purpose

How the platform supports the ethical and clinical conduct of a trial: approval before enrolment, consent, protocol adherence, safety reporting, blinding and the trial master file.
 It is part of the internal compliance collation; the external instruments it answers to are listed in CTMS-DOC-0027.

## 2. Policy statements

1. No subject is enrolled before the required ethics and regulatory approvals are recorded.
2. Consent is recorded against the version the subject saw, and withdrawal is honoured.
3. A protocol deviation is recorded when it is found, not when it is convenient.
4. Safety events are assessed and reported inside the legal time, by a named person.

## 3. Controls

Each control has a stable code that is never reused or renumbered, so external documents can cite it. Status is Planned (not built), Defined (rule written in a controlled document) or Built (working in the tooling).

**Table 0029.1. Controls**

*Provides: The 10 controls of the clinical and ethical conduct policy, each with a stable code, statement, owner role, evidence and status.*

| Code | Control | Owner role | Evidence | Status |
| --- | --- | --- | --- | --- |
| CE-01 | Approvals before enrolment: ethics opinion and regulatory authorisation are recorded for the protocol version in use | TRIAL_MANAGER | Approval record | Planned |
| CE-02 | Informed consent: consent version, date and signer are recorded for every subject, with re-consent on a new version | CLINICIAN | Consent record | Planned |
| CE-03 | Protocol adherence and deviations: deviations are recorded, assessed and linked to a corrective action | TRIAL_MANAGER | Deviation log | Planned |
| CE-04 | Safety reporting: events are assessed for seriousness, causality and expectedness and reported inside the legal timelines | CLINICIAN | Safety log | Planned |
| CE-05 | Blinding and independent oversight: blind is protected; the monitoring committee sees unblinded data through a restricted view only | TRIAL_MANAGER | CTMS-DOC-0013 | Defined |
| CE-06 | Investigator and site qualification: qualification, delegation and training are recorded before a person acts | TRIAL_MANAGER | Site file | Planned |
| CE-07 | Withdrawal and vulnerable subjects: withdrawal is honoured, data handling after withdrawal follows the protocol, and extra safeguards apply to vulnerable subjects | CLINICIAN | Protocol | Planned |
| CE-08 | Device accountability: each wearable is issued, returned and accounted for against a subject | TRIAL_ADMIN | Device log | Planned |
| CE-09 | Trial master file: the essential records of the trial are filed, complete and findable | TRIAL_ADMIN | Trial master file index | Planned |
| CE-10 | Regulatory submission and transparency: submissions, registrations and result summaries are made by a named person, never by an agent alone | TRIAL_MANAGER | Submission record | Planned |

## 4. External instruments served

- ICH E6(R3) (CTMS-DOC-0033): CE-01, CE-02, CE-03, CE-04, CE-05, CE-06, CE-07, CE-08, CE-09
- Regulation (EU) No 536/2014 (CTMS-DOC-0034): CE-01, CE-02, CE-04, CE-07, CE-09, CE-10
- Regulation (EU) 2016/679 (CTMS-DOC-0035): CE-02
- WMA Declaration of Helsinki (CTMS-DOC-0037): CE-01, CE-02, CE-03, CE-07, CE-10
- ICH E2A, E2B(R3), E2F (CTMS-DOC-0038): CE-04, CE-10
- ISO 14155:2020 (CTMS-DOC-0040): CE-01, CE-02, CE-03, CE-04, CE-08, CE-09

## 5. Open items

- Name the owner person for each role listed in Controls.
- Move each Planned control to Defined by writing its procedure as a controlled document.
