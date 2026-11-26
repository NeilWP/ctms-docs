---
doc_id: CTMS-DOC-0057
title: "Trial initiation, versioned hypothesis and sub-projects"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-26
migrated_from: ""
---

# Trial initiation, versioned hypothesis and sub-projects

# Trial initiation, versioned hypothesis and sub-projects

Status: built locally and applied to RDB8. The API and front end are not deployed.

## 1. Flow

1. **Create Trial** (CTMS-RFE-0052): management option; git yes or no; if yes, use an existing repository, create one, or install git and create one; trial name; current lead (default: the signed-in user).
2. The first save assigns the **permanent identifier** (`study.trial.trial_uid`). A trigger refuses any change to it.
3. **Trial design** (CTMS-RFE-0053): hypothesis, type of trial with suggested compliance, sub-projects.

This replaces the Create Trial form of CTMS-DOC-0052. Trial code, short code and phase are now optional at the start.

## 2. Screens

**Table 0057.1. Screens**

| No. | Route | Screen |
| --- | --- | --- |
| 1 | `/trials-manager/create` | Create Trial |
| 2 | `/trials-manager/design/{trial_uid}` | Trial design |
| 3 | `/trials-manager/{trial code}` | Earlier details and questionnaires form, for trials that have a code |

## 3. Data model (RDB8, schema study)

**Figure 0057.1. Data model (RDB8, schema study)**

```mermaid
erDiagram
    trial ||--o{ sub_project : has
    trial ||--o{ hypothesis : "has (one of its own)"
    sub_project ||--o| hypothesis : has
    hypothesis ||--o{ hypothesis_version : "versioned as"
    hosting_model ||--o{ trial : "managed as"
    git_setup ||--o{ trial : "repository by"
    trial_type ||--o{ trial : classifies
    trial_type ||--o{ trial_type_compliance : suggests
    compliance_requirement ||--o{ trial_type_compliance : "suggested in"
    claim_type ||--o{ hypothesis_version : "claim of"
    version_state ||--o{ hypothesis_version : "state of"
```

Columns and lookup values are in `register/data_dictionary_RDB8.yaml`. The API is CTMS-API-0005.

## 4. Versions

**Table 0057.2. Versions**

| No. | Save | Number |
| --- | --- | --- |
| 1 | Draft | Minor rises: 0.1, 0.2; after 1.0: 1.1 |
| 2 | First working version | 1.0 |
| 3 | Amendment, substantial | Next major: 2.0 |
| 4 | Amendment, not substantial | Next minor |

An amendment needs a reason. Every save is a new row with a sequence number and a SHA-256 hash chained to the one before. A trigger refuses update and delete.

## 5. Dependency on the survey design

This feature depends on the Survey Manager study design, SVM-DOC-0002, located through `documents/surveys.json` in the code repository.

**Table 0057.3. Dependency on the survey design**

| No. | Taken from SVM-DOC-0002 | State in CTMS |
| --- | --- | --- |
| 1 | Claim types (section 3) | Built as `study.claim_type` |
| 2 | Drafts, working version, major.minor, hash chain (section 6) | Built |
| 3 | Database history is the record; git is an optional mirror (section 6) | Git choice recorded; mirror not built |
| 4 | Link by `study_ref` (section 6) | `trial_uid` is offered as the reference |
| 5 | Approval by a second person, and Superseded state | Not built |
| 6 | Gates, input statuses, open items (sections 5 and 6) | Not built: fixing a version needs only wording and a claim type |
| 7 | Pools, sample plan, constructs (sections 3 and 4) | Not built |
| 8 | Versioning schemes other than major.minor | Not built |

Its decisions P1 to P12 are still open. This build assumes P1 (one primary hypothesis, here one per trial and per sub-project), P7, P8 and P10.

## 6. Limits and open points

- **Management option is a record only.** The CTMS database is hosted outside the user's network. A trial marked "entirely inside our own domain and network" is not yet kept there. Real trial content for such a trial should wait until CTMS can be hosted on the internal network.
- **Outside our domain** needs a definition: who hosts it, where, and whether the AWS-only rule applies.
- **Git** is not installed, created or contacted. That needs a Node API on the internal server (SVM-DOC-0002 section 6).
- **Compliance suggestions** are a starting list that a regulatory adviser has not reviewed. They do not cover most national rules, and per-trial confirmation is not recorded.
- The current lead is held as a name, with a user reference only when it is the signed-in user. There is no user picker yet.
- New trials have no trial code, so the earlier details and questionnaires form is not reachable for them.
- Access: any signed-in user can read; global and site administrators can write, as before. There is no read audit yet.
