---
doc_id: CTMS-DOC-0013
title: "Trial access security"
doc_type: design
channel: security
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Trial access security

## 1. Purpose and scope

Having a platform account (CTMS-DOC-0012) does not give access to any trial. This document defines how access to a single study, such as CTMS-CV-001, is granted, limited and evidenced, covering the study objects, the subject data, the blinded and unblinded views, and the people at sites.

## 2. Study membership

1. Access to a study is an explicit membership: person (or agent), study, role within the study, and optionally country and site.
2. Membership is granted by TRIAL_ADMIN for the study and approved by TRIAL_MANAGER. SITE_ADMIN cannot grant study membership outside their own site.
3. Membership has a start date and an end date. It lapses by default.
4. A site user sees only the subjects of their own site.

## 3. Sensitivity levels

**Table 0013.1. Sensitivity levels**

*Provides: The four sensitivity levels (Reference, Internal, Confidential, Restricted), what each typically holds and who may open it.*

| No. | Level | Name | Typical content | Who may open |
| --- | --- | --- | --- | --- |
| 1 | 1 | Reference | Public guidance, catalogues | Any signed-in user |
| 2 | 2 | Internal | Designs, plans, templates | Study members |
| 3 | 3 | Confidential | Protocol drafts, schedules, monitoring reports, pseudonymised data | Named roles on the study; access is logged |
| 4 | 4 | Restricted | Identifiable subject data, randomisation, unblinded data, SAE narratives, DMC material | Named people only; a stated reason is required on each open |

Each object carries its level in its frontmatter and in the register, and the access policy file resolves level plus role to allow or deny.

## 4. Role matrix, summary

- TRIAL_MANAGER: study plans, schedule, monitoring, oversight dashboards; no identifiable subject data.
- TRIAL_ADMIN: membership, study configuration, naming convention for the study.
- CLINICIAN: subject-level data for the subjects at their site, safety reporting.
- DATA_MANAGER: pseudonymised data, queries, locking; no identifying details.
- RESEARCHER: analysis datasets and protocol content as granted; never raw identifiable data.
- LIBRARIAN: writes the knowledge base only; no subject data.
- GLOBALADMIN: holds all roles but each use is audited like any other.

## 5. Blinding and randomisation

1. The randomisation list and treatment-arm mapping are Level 4 and are held outside the general data store.
2. Blinded users cannot see arm labels in any view, export or model prompt.
3. Unblinding is an event: a named person, a reason, a time, an audit entry and a notification to the trial manager.
4. Interim analyses for the Data Monitoring Committee are served only to DMC members through a separate scope.

## 6. Pseudonymisation

Subjects are identified in the platform by subject code only. Direct identifiers (name, contact, date of birth) are held in a separate store at the site, are never copied into study documents and are never sent to any model. Dates are held as study days wherever the analysis allows it.

## 7. Safety reporting access

SAE and SUSAR records are visible to the safety role at the site, the sponsor safety lead and the DMC. Access to the narrative requires a reason. Deadlines and clocks are in the regulatory engine plan.

## 8. Trial-level evidence

For each study the platform can answer, from the audit trail: who had access to what, who opened a Level 4 object, when and why, who changed a role, and who was unblinded. Evidence is exported as YAML for inspection.

## 9. Agents on a study

An agent receives study membership like a person, with a named human owner. It may read only what its role permits, may not read Level 4 objects unless the owner has explicitly granted that for the stated task, and every prompt and tool call it makes is audited.

## 10. Open items

- Country-level restrictions where local law limits who may view data.
- Process for sponsor-delegated roles at contract research organisations.
