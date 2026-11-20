---
doc_id: CTMS-DOC-0052
title: "Declaring a trial: screens, database objects and the data dictionary"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: ""
---

# Declaring a trial: screens, database objects and the data dictionary

## 1. Purpose

This records how a trial is declared in CTMS: the screens, the API, the database objects, and how the database describes itself to a machine. It covers CTMS-RFE-0017 (`study/declare_trial`), the `study` schema in RDB8, the trial API and the changes to the CTMS tooling. The design of the wider, collaborative trial design is in CTMS-DOC-0051.

## 2. What exists

- **Create Trial** (`/trials-manager/create`): a form that starts with the hypothesis and scope, then the trial (code, short code, phase, title, trial manager, planned start), then the questionnaires it plans to use. A new trial starts at the concept stage.
- **Manage Trial** (`/trials-manager/<code>`): the same form for an existing trial. Opening a card on the Trials Manager goes here.
- **Trials Manager**: signed in, the cards come from the database through the API. Signed out, they come from the sample register and everything is read only.
- **Sample trials** are reverse-engineered from the trials register into the database by the job CTMS-ETL-0001 (`etl_study_trial_import`). Only CTMS-CV-001 is the real demonstration study; the other six are marked as sample data.

## 3. Database objects (RDB8, schema study)

**Table 0052.1. Database objects (RDB8, schema study)**

| No. | Object | Number | Holds |
| --- | --- | --- | --- |
| 1 | study.trial | CTMS-TBL-0001 | One row per declared trial |
| 2 | study.trial_questionnaire | CTMS-TBL-0002 | Which questionnaires a trial uses |
| 3 | study.trial_stage | CTMS-TBL-0003 | Lookup: the seven stages |
| 4 | study.trial_phase | CTMS-TBL-0004 | Lookup: the six phases |
| 5 | study.usp_trial_list | CTMS-PRC-0001 | List trials |
| 6 | study.usp_trial_get | CTMS-PRC-0002 | Get one trial |
| 7 | study.usp_trial_save | CTMS-PRC-0003 | Declare or update a trial and its questionnaires |

Everything was created through the tooling: numbered and named by `ctms.py new`, applied by `ctms.py apply --target RDB8`, never typed into the database by hand. Rows are never deleted: a trial or questionnaire removed is flagged. A save carries the row version that was read, so a change by someone else is refused and not silently overwritten.

## 4. How the database describes itself to a machine

Every object carries extended properties, written by the registered scripts and by the tool, so an agent can learn the database from the database:

**Table 0052.2. How the database describes itself to a machine**

| No. | Property | On | Says |
| --- | --- | --- | --- |
| 1 | MS_Description | schema, table, column, procedure, parameter | What it is, how it may be used, constraints, errors raised |
| 2 | CTMS_Row | table | What one row represents |
| 3 | CTMS_Lookup | table | 1 when the rows are lookup values |
| 4 | CTMS_Asset | table, procedure | The register number the object came from |

`python ctms.py dictionary --target RDB8` reads the database and writes `register/data_dictionary_RDB8.yaml`: every schema, table, column with data type, nullability, identity, default, check rules, foreign keys and keys, the lookup values themselves (stage and phase rows), and every procedure with its parameters and their meaning. It lists anything undescribed, and a complete dictionary reports that everything is described. Agents read this file first.

Lookup values are rows in lookup tables with foreign keys, not hidden inside check rules, so an agent can see the allowed values and what each means.

## 5. Tooling changes

`ctms.py` gained `apply --target <name>` and `dictionary --target <name>` (module `target_db.py`). A target is declared in `config/config.yaml` with the schemas it holds and a description for each schema. Credentials are read from the target's env file at run time and are never kept in the tooling repository. Applying is repeatable, writes CTMS_Asset on each object, and records what it applied in `register/applied_RDB8.yaml`.

## 6. The trial API

**Table 0052.3. The trial API**

| No. | Call | Does |
| --- | --- | --- |
| 1 | GET /api/v1/trials | List declared trials |
| 2 | GET /api/v1/trials/{code} | One trial |
| 3 | POST /api/v1/trials | Declare a trial (409 if the code exists) |
| 4 | PUT /api/v1/trials/{code} | Update a trial (needs the rowVersion read; 409 if it has changed) |

Every call carries the session id from sign-in. The server checks the session with the database on each call; the browser never says who it is. Reading needs any valid session. Writing is limited, for now, to global and site admins, because the CTMS roles and divisions are not yet seeded. When they are, this check becomes the TRIALS division capability in one place (`server/src/routes/trials.js`). Errors from the procedure (50101 to 50109) come back as 400, or 409 for a clash.

## 7. Not done

- The API changes are not deployed to the live site, and neither is the front end that calls them.
- The seven sample trials have no hypothesis or scope yet.
- The collaborative design steps (open questions, decisions, fortnightly reviews, sign-off) and the questionnaire versioning of CTMS-DOC-0051 are not built.
- The audit trail is the created and updated columns until the audit schema is extended.
- Subjects enrolled is informational until the subject register exists.
