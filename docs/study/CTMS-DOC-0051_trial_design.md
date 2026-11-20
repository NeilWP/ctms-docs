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
- **Who may do what** follows the roles in CTMS-DOC-0007: the trial manager runs the design and signs off everything the team sets to ready for review, researchers author the hypothesis and statistical plan, clinicians contribute clinical content, a data manager designs capture, and a trial admin controls team access. Reading and writing are checked on the server for every call.

## 3. Changing a questionnaire while the trial runs

By the fourth iteration the team may find it needs a new questionnaire, or to change one that subjects are already completing: adding questions, or removing them. A questionnaire that is in flight is therefore versioned.

### 3.0 Validation: consensus, then the trial manager signs off

The trial manager signs off everything, and relies on the designers and collaborators to have reached a consensus, before they set it to ready for review, that the work fits the bill. A questionnaire is not used with subjects until it has been signed off. Every version goes through the same route:

1. **Draft.** The author builds and edits it, and collaborators comment. Nothing in a draft is given to subjects.
2. **Consensus.** When the team believes it is ready, the collaborators record their position: agree, agree with a note, or object, each with their name and comment. The version can be set to ready for review only when no objection stands, and the people who agreed are recorded with it. Disagreement is not hidden: an objection that was overruled stays on record.
3. **Ready for review.** The author sets it to ready for review, with a short statement of what it is for and what changed, and it goes to the trial manager. It is frozen while the trial manager considers it.
4. **Approved** (signed off) or **Rejected.** The trial manager records the outcome, their comments and the date. An approved version can be made live. A rejected version cannot be used. It is **returned to draft**, with the reasons recorded, and goes through the same route again: edited, the team's consensus recorded afresh, and set to ready for review. Each rejection and return stays in the history of the version, so the number of rounds and the reasons can be seen.

Rules:

- The trial manager is the single accountable sign-off. The consensus of the team is a condition of setting a version to ready for review, and it is recorded, but it does not replace the sign-off. The trial manager may also send a version back to draft with comments before deciding.
- If the trial manager is also the author of a version, the sign-off is given by another named person with the trial manager role or higher, so no one signs off their own work.
- Only an approved version can go live. Approval alone does not start collection; making it live is a separate recorded step.
- A change to a live questionnaire is a new version that starts again as a draft and goes through the same route. The earlier version stays live until the new one is approved and made live, and then it is retired. Subjects in the middle of a questionnaire are not switched without a recorded decision.
- Consensus, submission, approval, rejection, going live and retirement are each recorded with who, when, why and at which review, and written to the audit trail. Nothing is deleted.
- The same route applies to a section of the trial design: it is agreed by the team and then signed off by the trial manager before its status becomes agreed.

### 3.1 Versions

- A questionnaire has versions. A new version is made for any change after the questionnaire has gone live, with a reason and the review that decided it. A version is draft, ready for review, approved, live or retired, with the dates it applied. A rejection is a decision recorded against the version, which then returns to draft.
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
| 7 | questionnaire_version | The versions of a questionnaire: number, status (draft, ready for review, approved, live, retired), dates, reason, review |
| 8 | questionnaire_consensus | Each collaborator's position on a version before it is set to ready for review, for each round: agree, agree with a note or object, with comment, who and when |
| 9 | questionnaire_signoff | The trial manager's decision on a version that is ready for review: approved or rejected (a rejection returns it to draft), comments, who and when; every round is kept |
| 10 | questionnaire_item | Items with stable ids: text, kind of measure, range, live or hidden, and why |
| 11 | response | One completed questionnaire: subject, visit, questionnaire, version, who administered it, when |
| 12 | response_answer | One answer: response, item, value, who entered it, when; superseded entries kept |
| 13 | backfill_task | Subject, questionnaire, item, why, review, open or filled or not obtainable |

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
- Whether any other role must also confirm a questionnaire (for example a clinician for clinical content) before the trial manager signs off, or whether consensus alone covers it.
- Whether a response entered by a subject (electronic collection) and one entered by a clinician are held in the same table with a flag, as proposed here.
- Histology and other clinical records that are not questionnaires: whether they are captured as questionnaires or as their own structured records.
- Retention rules for hidden responses and for snapshots, against data protection requirements.
- The meeting itself (agenda, minutes) is outside the system for now; only its outcome is recorded.
