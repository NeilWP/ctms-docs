---
doc_id: CTMS-DOC-0060
title: "CTMS product scope: trial design and management"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: trial design and management

## 1. Purpose

Starting a trial, developing its hypothesis as the driving focus of the work, and organising its design.

Status values used below are defined in the product scope overview: **Working**, **Release check** (built, awaiting release verification), **Demonstration** and **Planned**. No status claims formal validation or certification.

## 2. Screens and capabilities

*Provides: Each capability of this area with its reference, what a user can do and its current status.*

**Table 0060.1. Screens and capabilities**

| No. | Reference | Capability | What a user can do | Status |
| --- | --- | --- | --- | --- |
| 1 | TR-01 | Trials overview | See trials as cards and filter by lead, name and stage. Open a trial's design. | Release check |
| 2 | TR-02 | Create a trial | Choose where the trial is managed, say whether a version repository will be used, name the trial and its current lead (default: the signed-in user), and save. | Release check |
| 3 | TR-03 | Permanent identifier | The first save gives the trial an identifier that cannot be changed. | Release check |
| 4 | TR-04 | Versioned hypothesis | Draft the hypothesis, record the kind of claim, save drafts, fix working versions and read the full history. | Release check |
| 5 | TR-05 | Trial type and suggested requirements | Choose the type of trial and see regulations and guidelines that usually or conditionally apply. | Release check |
| 6 | TR-06 | Sub-projects | Add any number of sub-projects, each with its own lead and its own versioned hypothesis. | Release check |
| 7 | TR-07 | Trial details | Record code, phase, planned start, stage and the questionnaires used. Available for trials that already have a trial code. | Release check |
| 8 | TR-08 | Questionnaire catalogue | Browse questionnaires, how many trials list each, and the statistical tests their scores suit. The catalogue is sample content. | Demonstration |
| 9 | TR-09 | Study workbench | Walk through study stages, a policy library, roles and an access log, using demonstration identities. The access log is held in the browser only. Desktop screens only. | Demonstration |

## 3. Logic and controls

*Provides: The rules the product applies in this area, which an auditor can test against the running system.*

**Table 0060.2. Logic and controls**

| No. | Rule | What the product does |
| --- | --- | --- |
| 1 | Management options | A trial records one of: inside the organisation's own domain and network; the organisation's domain with a secured cloud, Amazon Web Services only; or outside the organisation's domain. The choice is currently a record: it does not yet control where data is held. |
| 2 | Version repository | The user answers yes or no. If yes: use an existing repository, create one, or install the version tool and create one. The choice is recorded; the product does not yet install, create or connect to a repository. |
| 3 | Record of versions | The product's own history is the record. A repository is intended only as an optional copy. |
| 4 | Immutable identifier | The database refuses any change to a trial's permanent identifier. |
| 5 | History cannot be edited | A saved hypothesis version cannot be changed or deleted. Each is linked to the one before by a cryptographic hash. A screen to verify the chain is not yet provided. |
| 6 | Numbering | Drafts raise the minor number (0.1, 0.2). The first working version is 1.0. A later substantial amendment raises the major number; any other change raises the minor number. |
| 7 | Amendments | Fixing a version after 1.0 requires the author to say whether it is substantial and why. |
| 8 | No silent overwriting | If another person has saved since a record was opened, the later save is refused and the user is told to reload. |
| 9 | Suggestions are advisory | Suggested requirements are a starting point, not regulatory advice. They have not yet had regulatory review and do not cover most national rules. |
| 10 | Who may change trials | Signed-in users may read. Changes are currently limited to platform and site administrators. |

## 4. Hypothesis version life cycle

*Provides: How a hypothesis moves from draft to working version and on through amendments, with the version number given at each step.*

**Figure 0060.1. Hypothesis version life cycle**

```mermaid
stateDiagram-v2
  [*] --> Draft_0_x : first save
  Draft_0_x --> Draft_0_x : save draft
  Draft_0_x --> Working_1_0 : fix first version
  Working_1_0 --> Draft_1_x : save draft
  Draft_1_x --> Working_1_x : fix, not substantial
  Draft_1_x --> Working_2_0 : fix, substantial
```

## 5. Not yet provided

- Approval of a version by a second person, and electronic signature.
- Design checks that must pass before a hypothesis is fixed.
- Participant pools, sample size calculation and open-item tracking.
- Per-trial confirmation of which requirements apply.
- Subject register, visit schedule and response capture.
- Questionnaire building and questionnaire change control.
