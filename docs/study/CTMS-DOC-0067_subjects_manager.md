---
doc_id: CTMS-DOC-0067
title: "Subjects Manager: controls for the sample of a clinical trial"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-12-04
migrated_from: ""
---

# Subjects Manager: controls for the sample of a clinical trial

# Subjects Manager: controls for the sample of a clinical trial

## 1. Purpose and status

The Subjects Manager lets a trial team define, populate, communicate with, organise and label the people in a clinical trial. This is a proposal: **every capability here is Planned. Nothing is built.** It extends the subject register design (CTMS-DOC-0008), the subject schedule design (CTMS-DOC-0009) and trial access security (CTMS-DOC-0013).

## 2. Non-negotiable rules

A **Block** cannot be overridden by any role. These rules come before convenience in every control.

**Table 0067.1. Rules**

*Provides: The rules every control enforces and the subject of the regulation or guideline each addresses.*

| No. | Rule | Addresses |
| --- | --- | --- |
| 1 | No study procedure is recorded for a person without a valid consent dated before it. The only exception is a protocol-approved emergency route. | ICH E6(R3); Declaration of Helsinki; EU CTR 536/2014 Articles 29 and 35; 21 CFR 50 |
| 2 | Identity and study data are held apart. Outside the investigator site a person is a code. | GDPR pseudonymisation; ICH E6(R3) |
| 3 | An eligibility criterion cannot be waived. A change to criteria needs an approved protocol amendment. | ICH E6(R3) protocol compliance |
| 4 | Nothing is sent to a subject or candidate unless that exact version and language has ethics approval where required. | EU CTR recruitment and consent material; 21 CFR 56 |
| 5 | A withdrawal takes effect at once, needs no reason, and stops further contact within the scope withdrawn. | Declaration of Helsinki; GDPR |
| 6 | Blinded users never see or infer an arm from a list, label, filter, count or message. | ICH E9; CTMS-DOC-0013 |
| 7 | Every create, change, view of identity and message is recorded: who, what, when and why. Nothing is overwritten. | 21 CFR Part 11; EU Annex 11 |
| 8 | Subject data is never sent to an external model or analytics service. | CTMS-DOC-0014 |

## 3. Three separated stores

**Figure 0067.1. Separation**

*Provides: Which store holds what, and the only link between them.*

```mermaid
flowchart LR
  I["Identity store: name, contacts, preferences. Site only. Level 4"] -- "subject code" --- S["Study store: pseudonymised record. Levels 3 and 4"]
  R["Allocation store: randomisation and arm. Unblinding roles only"] -- "subject code" --- S
```

Sponsor-side users address a message to codes or a cohort. The identity side resolves the address and sends it; the sender never receives it.

## 4. The controls

### 4.1 Define

**Table 0067.2. Define**

*Provides: The controls that state who the trial is about.*

| No. | Control | What the user does | Safeguard |
| --- | --- | --- | --- |
| D1 | Population builder | States target, accessible population and sampling frame, and who is left out | Gaps must be recorded |
| D2 | Criteria builder | Writes inclusion and exclusion criteria as testable rules, versioned with the protocol; each yields a screening question | Block: untestable or contradictory criterion |
| D3 | Group and sample plan | Extends the existing participant groups with allocation, strata, expected screen failure and loss, and the basis of each number | Warn: shortfall against source capacity |
| D4 | Vulnerability safeguards | Declares minors, adults unable to consent, pregnancy and breastfeeding, dependent or emergency settings | Block: group opened without its consent route (legal representative, assent, witness) and justification |
| D5 | Representation plan | Sets intended spread by age band, sex and other justified factors | Warn: unjustified exclusion or drift from plan |

### 4.2 Populate

**Table 0067.3. Populate**

*Provides: The controls that bring a person from a source to enrolment.*

| No. | Control | What the user does | Safeguard |
| --- | --- | --- | --- |
| P1 | Recruitment sources | Registers each source, its lawful basis and approved material | Block: unapproved source |
| P2 | Candidate intake and screening log | Adds one at a time or imports a site file, with a preview | Only the minimum data before consent; unused candidates are erased on schedule |
| P3 | Duplicate and co-enrolment check | Reviews likely repeats within the identity store | A person decides; no silent merge |
| P4 | Consent record | Records version, language, signatories, date and time, copy given, optional parts, re-consent | Rule 1 |
| P5 | Eligibility assessment | Answers each criterion with evidence | Investigator signs; rule 3 |
| P6 | Enrolment and randomisation hand-off | Enrols, then requests allocation | Block unless P4 and P5 are complete |

### 4.3 Communicate

**Table 0067.4. Communicate**

*Provides: The controls for contact with candidates and subjects.*

| No. | Control | What the user does | Safeguard |
| --- | --- | --- | --- |
| C1 | Approved message library | Keeps invitations, reminders and notices by version and language, with approval evidence | Rule 4; fields limited to an approved list |
| C2 | Contact permissions | Records channel, times, language, accessibility needs and who may be contacted | Block: contact outside permission |
| C3 | Send and schedule | Chooses a cohort, previews, sends; reminders follow the visit schedule | One recipient per message; no health detail in subject lines or text messages; frequency cap against pressure |
| C4 | Replies and safety triage | Reads and answers replies | Every reply reaches a named site person; a possible adverse event starts the safety clock only after their assessment, timed from receipt |
| C5 | New safety information and re-consent | Targets everyone affected and tracks acknowledgement | Open items stay visible until closed |
| C6 | Results to participants | Sends the approved lay summary | Honours the choice not to be told |

### 4.4 Organise

**Table 0067.5. Organise**

*Provides: The controls for arranging and following the sample.*

| No. | Control | What the user does | Safeguard |
| --- | --- | --- | --- |
| O1 | Subject board | Lists, filters and expands subjects using the existing slide out row control | A site sees only its own subjects |
| O2 | Status life cycle | Moves a subject through the states in Figure 0067.2 | Only permitted moves; reason where required |
| O3 | Cohorts and strata | Builds saved or fixed cohorts | Frozen cohorts are versioned; rule 6 |
| O4 | Recruitment funnel | Sees planned against actual: approached, consented, screened, enrolled, completed | Small counts suppressed outside the site |
| O5 | Withdrawal and retention | Records scope: treatment, follow-up, optional parts, samples, further data use; sets retention dates | Rule 5; lawful retention is explained, not hidden |

**Figure 0067.2. Subject status**

*Provides: The states a person passes through and the permitted moves.*

```mermaid
stateDiagram-v2
  [*] --> Candidate
  Candidate --> Consented
  Candidate --> NotProceeding
  Consented --> Screening
  Screening --> ScreenFailed
  Screening --> Enrolled
  Enrolled --> Allocated
  Allocated --> Completed
  Allocated --> Discontinued
  Discontinued --> FollowUp
  FollowUp --> Completed
  Consented --> Withdrawn
  Screening --> Withdrawn
  Enrolled --> Withdrawn
  Allocated --> Withdrawn
  FollowUp --> Withdrawn
```

### 4.5 Label

**Table 0067.6. Label**

*Provides: The controls that identify and mark subjects and their materials.*

| No. | Control | What the user does | Safeguard |
| --- | --- | --- | --- |
| L1 | Subject code | Issues codes under the trial naming convention with a check character | No initials or birth date; never changed or reused |
| L2 | Controlled tags | Applies tags from an approved list with meaning and owner | No free text; sensitivity inherited; rule 6 |
| L3 | Printed labels and scan codes | Prints for samples, kits, devices and questionnaires | Code, trial, visit and item only; scan verifies the match |
| L4 | Analysis population flags | Derives screened, safety, intention to treat and per protocol sets from written rules | Rules fixed and sets locked before unblinding |

## 5. Who may do what

**Table 0067.7. Roles**

*Provides: The proposed duties of each role, to be confirmed against trial access security.*

| No. | Role | May | May not |
| --- | --- | --- | --- |
| 1 | CLINICIAN (investigator site) | See identity at own site; consent, screen, enrol, contact | See other sites |
| 2 | TRIAL_MANAGER | Define, view coded progress, request cohort messages | See identity |
| 3 | TRIAL_ADMIN | Manage membership, message library and tags; perform logged unblinding | Edit consent or eligibility |
| 4 | DATA_MANAGER | Work with coded records and lock analysis sets | See identity or contact |
| 5 | RESEARCHER | Use granted analysis datasets | See identity or contact |

## 6. Proposed build order

1. Define (D1 to D5) and the subject code (L1): no personal data.
2. Consent, status, board and tags, on synthetic subjects only.
3. Identity store, intake and communication.
4. Randomisation hand-off, analysis sets, label printing.

## 7. Decisions needed before real people are recorded

1. Where identity data is held, in which region, and how it is encrypted and keyed (open under CTMS-DOC-0014).
2. Whether only the investigator site contacts people (recommended).
3. Which message channels and providers are permitted.
4. Whether randomisation is built here or connected from an external system.
5. A data protection impact assessment, computer system validation and an electronic signature method.
6. Regulatory review of section 2 for each jurisdiction. The references name subjects addressed and are not a statement of conformity.
