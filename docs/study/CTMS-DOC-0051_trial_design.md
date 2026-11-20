---
doc_id: CTMS-DOC-0051
title: "Collaborative trial design and questionnaire change control"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: ""
---

# Collaborative trial design and questionnaire change control

## 1. Purpose

This document describes how a clinical trial is designed in CTMS, by a team, in iterations, and how questionnaires change while the trial is running without losing or rewriting any recorded response. It is a proposal for approval. Nothing in it has been built or created in the database.

The trial is designed in the order of the science:

1. **Hypothesis and scope**: what the trial is trying to prove or establish, and its endpoints.
2. **Participants**: who takes part, and the rules for adding them.
3. **Questionnaires**: what each participant is asked, once or repeatedly, so that every subject has a full set of responses (including their histology) that bears on the hypothesis.
4. **Statistical tests**: chosen from the endpoints, with each test's inputs mapped to the questionnaire items that supply them.

There is no separate data set object. The data set follows from the design: the participants, the questionnaires at their visits, and the responses.

## 2. A shared, iterative design

A team shapes the design together over several iterations, often meeting every two weeks to say where it has got to. The team often does not yet know what to test or what to ask, so the design must hold unfinished thinking as well as decisions.

- **Sections.** The design has a section for each of the four steps above. Each section has a status: idea, drafted or agreed. A section can move back.
- **Open questions.** Anything the team does not yet know is recorded as an open question against a section, with who raised it, and is closed when it is answered. The design can be agreed while questions remain open elsewhere.
- **Decisions.** Each decision records what was decided, why, who decided it and at which review. A decision that changes a questionnaire points at the questionnaire version it created.
- **Fortnightly review.** A review records the date, who attended, a short summary and the decisions taken, and keeps an unchangeable snapshot of the whole design as it stood. Snapshots let the team see how the trial took shape sprint by sprint, and let an auditor see what was believed when.
- **Several people at once.** Edits are attributed to a person and time. If two people change the same section, the second is told and chooses what to keep. Nothing is overwritten silently.
- **Who may do what** follows the roles in CTMS-DOC-0007: a trial manager runs the design, researchers author the hypothesis and statistical plan, clinicians contribute clinical content, a data manager designs capture, and a trial admin controls team access. Reading and writing are checked on the server for every call.

## 3. Changing a questionnaire while the trial runs

By the fourth iteration the team may find it needs a new questionnaire, or to change one that subjects are already completing: adding questions, or removing them. A questionnaire that is in flight is therefore versioned.

### 3.0 Validation: draft, review, approved or rejected

A questionnaire is not used with subjects until it has been validated. Every version goes through the same route:

1. **Draft.** The author builds and edits it. Nothing in a draft is given to subjects.
2. **In review.** The author submits it. The draft is frozen while it is reviewed.
3. **Approved** (accepted) or **Rejected.** The reviewers record the outcome, their comments and the date. An approved version can be made live. A rejected version cannot, and records why. The author starts a new draft from it to correct the points raised, so the rejected version stays on record.

Rules:

- The reviewer cannot be the author of the version they review. Who reviews is by role (for example a clinician for clinical content and a researcher or data manager for measurement), and a reviewer's decision is attributed and timed.
- Only an approved version can go live. Approval alone does not start collection; making it live is a separate recorded step.
- A change to a live questionnaire is a new version that starts again as a draft and goes through the same route. The earlier version stays live until the new one is approved and made live, and then it is retired. Subjects in the middle of a questionnaire are not switched without a recorded decision.
- Approval, rejection, going live and retirement are decisions: each records who, when, why and at which review, and is written to the audit trail. Nothing is deleted.

### 3.1 Versions

- A questionnaire has versions. A new version is made for any change after the questionnaire has gone live, with a reason and the review that decided it. A version is draft, in review, approved, rejected, live or retired, with the dates it applied.
- Every item (question) has a stable id that never changes across versions. A reworded or re-scaled item is a new item that replaces the old one, so the two are never confused in analysis.
- Every response records the questionnaire version it was given under.

### 3.2 Removing questions: hide, never delete

- A removed item is **hidden**, not deleted. Its status changes, with the reason, the review and the date.
- Responses already collected for a hidden item are kept exactly as recorded. They are excluded from every data set and analysis, but remain visible to people with audit access.
- A hidden item can be shown again if the decision is reversed. The change is logged.
- No response, item or version is ever deleted. A mistake in a recorded value is corrected by a new entry that supersedes the old one, with who and why, and the old one stays.

### 3.3 Adding questions: backfill

- When an item is added to a questionnaire that subjects have already completed, the earlier responses lack it. The system lists every affected subject and occasion as a **backfill task**: subject, questionnaire, item, why, and the review that decided it.
- A task is open until it is filled (a response is recorded by going back to the subject), or marked not obtainable with a reason (for example the subject has withdrawn). Open tasks are visible on the trial's design page and to the data manager.
- The data set is complete when no task remains open for the items the analysis uses. Analysis can see how many values are missing and why.
- A brand new questionnaire added to the schedule creates the same tasks for subjects already past the visit where it is given.

### 3.4 What analysis sees

An analysis uses the items that are live at the point it is run, taken from all the versions, so a response given under an older version still counts when its item is unchanged. Hidden items are never offered to a statistical test. A statistical test maps its inputs to stable item ids, so a version change does not break the mapping.

## 4. Proposed tables (not created)

These are names and purposes for review. They would be created through the CTMS tooling, in the `study` schema of RDB8, once approved.

**Table 0051.1. Proposed tables (not created)**

| No. | Table | Holds |
| --- | --- | --- |
| 1 | trial_design | One design per trial and phase, with its current version and status |
| 2 | design_section | The four sections of a design and the status of each, with the content |
| 3 | design_question | Open questions: section, text, who raised it, open or answered |
| 4 | design_decision | Decisions: what, why, who, review, and the questionnaire version it produced |
| 5 | design_review | Each fortnightly review: date, attendees, summary |
| 6 | design_snapshot | The unchangeable copy of the design at a review |
| 7 | questionnaire_version | The versions of a questionnaire: number, status (draft, in review, approved, rejected, live, retired), dates, reason, review |
| 8 | questionnaire_review | Each review of a version: reviewer, role, outcome (approved or rejected), comments, date |
| 9 | questionnaire_item | Items with stable ids: text, kind of measure, range, live or hidden, and why |
| 10 | response | One completed questionnaire: subject, visit, questionnaire, version, who administered it, when |
| 11 | response_answer | One answer: response, item, value, who entered it, when; superseded entries kept |
| 12 | backfill_task | Subject, questionnaire, item, why, review, open or filled or not obtainable |

Every table carries who and when, and changes are written to the audit trail (hash-chained, as for the rest of CTMS). Sensitivity follows the data: responses are at least Confidential and are pseudonymised for anyone without clinical access.

## 5. How it fits what exists

- The Trials Manager is the entry point. Create Trial opens a design for a new trial, and Update Trial opens the current design.
- The Subjects Manager, Manage Questionnaires, Trial Plan and Manage Formulas become the sections or tools used within the design.
- The questionnaire register and the questionnaire cards gain versions and item status.
- The statistical methods and the Assign Data page map a test's inputs to stable item ids of the questionnaires the trial uses, within the design's statistical tests section.
- The Node API carries all writes, with sign-in and a check of the person's role on every call.

## 6. Open points

- How a phase relates to the previous one: a new population, or the same population again. Whether a phase copies the earlier design and starts a new design record is to be decided.
- Whether the hypothesis section has a fixed structure (question, null and alternative hypotheses, primary and secondary endpoints, population) or a free structure with prompts.
- How a section is agreed: by the trial manager alone, or by a recorded confirmation from named roles.
- How many reviewers a questionnaire needs, and which roles must approve it before it can go live.
- Whether a rejected version can be reopened for correction or always needs a new draft (proposed: a new draft).
- Whether a response entered by a subject (electronic collection) and one entered by a clinician are held in the same table with a flag, as proposed here.
- Histology and other clinical records that are not questionnaires: whether they are captured as questionnaires or as their own structured records.
- Retention rules for hidden responses and for snapshots, against data protection requirements.
- The meeting itself (agenda, minutes) is outside the system for now; only its outcome is recorded.
