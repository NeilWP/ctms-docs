---
doc_id: CTMS-DOC-0032
title: "Internal compliance: AI governance policy"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Internal compliance: AI governance policy

## 1. Purpose

How models are chosen, gated, overseen and recorded. Complements the model and dataset rules in CTMS-DOC-0015 and the data classes in CTMS-DOC-0014.
 It is part of the internal compliance collation; the external instruments it answers to are listed in CTMS-DOC-0027.

## 2. Policy statements

1. A model is registered and its licence status recorded before use.
2. Class A and B data go only to local models; the prompt gate enforces it.
3. A person reviews and owns every model output that enters a controlled record.
4. People are told when they are interacting with a model or reading model-generated content.

## 3. Controls

Each control has a stable code that is never reused or renumbered, so external documents can cite it. Status is Planned (not built), Defined (rule written in a controlled document) or Built (working in the tooling).

**Table 0032.1. Controls**

*Provides: The 9 controls of the AI governance policy, each with a stable code, statement, owner role, evidence and status.*

| Code | Control | Owner role | Evidence | Status |
| --- | --- | --- | --- | --- |
| AI-01 | Model inventory: every model, local or hosted, is registered with owner, purpose, version and licence | SITE_ADMIN | CTMS-DOC-0015, CTMS-DOC-0019 | Defined |
| AI-02 | Data class gate: each prompt is checked against the data class before any model call | SITE_ADMIN | CTMS-DOC-0014, CTMS-DOC-0016 | Defined |
| AI-03 | Human oversight: a named person reviews model output before it enters a controlled record | TRIAL_MANAGER | Review record | Planned |
| AI-04 | Transparency: model use and model-generated content are disclosed to the user | SITE_ADMIN | Interface design | Planned |
| AI-05 | Model call logging: class, model and outcome are recorded for every call | SITE_ADMIN | CTMS-DOC-0016 | Defined |
| AI-06 | Evaluation and monitoring: accuracy is tested before release and watched for drift | RESEARCHER | Evaluation record | Planned |
| AI-07 | Key handling: external model keys are supplied by the user for the session and never stored | SITE_ADMIN | CTMS-DOC-0015 | Defined |
| AI-08 | AI risk classification: each use is classified under the EU AI Act and the provider or deployer role recorded | SITE_ADMIN | Classification record | Planned |
| AI-09 | Prohibited practices: each use is screened against the practices the EU AI Act forbids | SITE_ADMIN | Screening record | Planned |

## 4. External instruments served

- Regulation (EU) 2024/1689 (CTMS-DOC-0041): AI-01, AI-03, AI-04, AI-05, AI-06, AI-08, AI-09

## 5. Open items

- Name the owner person for each role listed in Controls.
- Move each Planned control to Defined by writing its procedure as a controlled document.
- Controls not yet cited by any external document: AI-02, AI-07.
