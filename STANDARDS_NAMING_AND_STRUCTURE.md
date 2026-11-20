---
doc_id: CTMS-STD-001
title: Naming and structure standard (MVC, data layer, AWS)
version: 0.1
status: DRAFT - awaiting sign-off
owner: Quality / Architecture
applies_to: React app, data layer, AWS Lambda and supporting AWS resources, YAML/Markdown data files
audit_scope: ISO audit (document control, asset identification, traceability)
document_class: root standard (exempt from register numbering and from the docs/ folder)
---

# 0. Status of this document

This is the **root standard**. It defines the naming, numbering and folder conventions, so it cannot itself be issued under them: it sits **outside** the numbered scheme and outside the `docs/` folder, at the top of the documentation repository, under the fixed file name `STANDARDS_NAMING_AND_STRUCTURE.md` and the fixed reference `CTMS-STD-001`. It is the only document with a reference that is not allocated by the register. The repository `README.md` is the landing page (the platform rationale); it is a presentation page, not a controlled document, and is the only other file exempt from the document numbering.

**From this point on, every other document follows this standard.** Each further document is registered as an asset of kind `document` (`python ctms.py new document ...`), receives a register number `CTMS-DOC-NNNN`, is held at `docs/CTMS-DOC-NNNN_<slug>.md` with the number as `doc_id` in its frontmatter, and goes through the document control rules in section 11. Likewise every code, database, cloud, BI and analytics asset is created through the register-backed tool (section 9a), with names derived by section 4 and folders laid out by section 5. A document, file or folder that does not follow these conventions is a non-conformance, with the single exception of this root standard and the bootstrap scripts that create the register itself.

# 1. Purpose

One name per function, used identically in every layer. An auditor (or an agent) must be able to take a feature name and find, by rule rather than by search, its view, controller, model, database objects, API route, Lambda, permissions, audit events and data files.

# 2. Principles

1. **Atomic feature folders.** Each function lives in one folder holding its own model, view and controller. Nothing is shared by accident; shared code lives in `common/` and is named as such.
2. **One feature code, derived names.** Every feature has a code in `snake_case`. All other names are derived from it by the fixed transforms in section 4. No ad hoc names.
3. **Manifest per feature.** Each feature folder carries a `feature.yaml` declaring its code, owner, roles, sensitivity, data objects, API routes and Lambdas. The manifest is the traceability record.
4. **YAML and Markdown are source of truth** for configuration, policy, content and documentation so humans and agents read the same files.
5. **Controlled change.** Names are stable. A rename is a change request, recorded in section 11.

# 3. Vocabulary

- **Channel**: a top-level product area (e.g. `study`, `compliance`). The channel `core` holds platform-wide functions that belong to no single product area (e.g. `naming_convention`, access and audit).
- **Feature**: one function inside a channel (e.g. `study_object`, `access_audit`).
- **Feature code**: `snake_case`, singular noun phrase, 1 to 3 words, lowercase `a-z0-9_`, starts with a letter. Reserved words: `common`, `test`, `tmp`.
- **Environment**: `dev`, `test`, `prod`.

# 4. Name derivation rules (the core standard)

Given channel `study` and feature `study_object`:

**Table STD-001.1. Name derivation rules (the core standard)**

*Provides: How every layer's name is derived from a channel and a feature name: folders, files, database objects, routes, AWS resources, roles and audit events.*

| No. | Layer | Rule | Result |
| --- | --- | --- | --- |
| 1 | Feature folder | `src/channels/<channel>/<feature>/` | `src/channels/study/study_object/` |
| 2 | Model file | `<FeaturePascal>Model.js` in `model/` | `model/StudyObjectModel.js` |
| 3 | View file | `<FeaturePascal>View.jsx` in `view/` | `view/StudyObjectView.jsx` |
| 4 | Controller file | `<FeaturePascal>Controller.js` in `controller/` | `controller/StudyObjectController.js` |
| 5 | React component | PascalCase, prefixed by feature | `StudyObjectList`, `StudyObjectForm` |
| 6 | Hook | `use<FeaturePascal><Thing>` | `useStudyObjectQuery` |
| 7 | Feature manifest | `feature.yaml` | `study_object/feature.yaml` |
| 8 | Feature readme | `README.md` | `study_object/README.md` |
| 9 | Database schema | `<channel>` | `study` |
| 10 | Database table | `<feature>` (singular) or `<feature>_<entity>` | `study.study_object`, `study.study_object_version` |
| 11 | Primary key | `<table>_id` | `study_object_id` |
| 12 | Foreign key column | name of the referenced PK | `study_id` |
| 13 | Columns | `snake_case`, no abbreviations except the glossary | `sensitivity_level` |
| 14 | Stored procedure | `usp_<feature>_<verb>` | `usp_study_object_get`, `usp_study_object_save` |
| 15 | View (DB) | `vw_<feature>_<purpose>` | `vw_study_object_current` |
| 16 | Constraints | `pk_`, `fk_`, `uq_`, `ck_`, `df_` + table + column | `fk_study_object_study_id` |
| 17 | Index | `ix_<table>_<columns>` | `ix_study_object_stage` |
| 18 | API route | `/api/v1/<channel>/<feature-kebab>/<action-or-id>` | `/api/v1/study/study-object/{id}` |
| 19 | BFF channel handler | `<channel>.<feature>` | `study.study_object` |
| 20 | Lambda function | `ctms-<env>-<channel>-<feature-kebab>-<verb>` | `ctms-prod-study-study-object-get` |
| 21 | Register number | `CTMS-<KIND3>-<NNNN>`, allocated by the register, never typed by hand | `CTMS-LMB-0001` |
| 22 | Lambda source folder | `aws/lambda/<channel>/<feature>/<verb>/` | `aws/lambda/study/study_object/get/` |
| 23 | Lambda handler | file `handler.js`, export `handler` | `handler.handler` |
| 24 | IAM role | `<lambda-name>-role` | `ctms-prod-study-study-object-get-role` |
| 25 | Log group | `/aws/lambda/<lambda-name>` | as named |
| 26 | API Gateway | `ctms-<env>-<channel>-api` | `ctms-prod-study-api` |
| 27 | S3 bucket | `ctms-<env>-<channel>-<purpose>-<region>` | `ctms-prod-study-documents-eu-west-2` |
| 28 | Permission (capability) | `<FEATURE_UPPER>_<ACTION_UPPER>` | `STUDY_OBJECT_READ` |
| 29 | Role | `UPPER_SNAKE` | `TRIAL_MANAGER` |
| 30 | Audit event | `<feature>.<action>` lower snake, dot-separated | `study_object.view` |
| 31 | Data file (content) | `<ID>.md`, ID = `<TYPE-PREFIX>-<NNN>` | `OBJ-002.md` |
| 32 | Config / policy file | `<purpose>.yaml` snake_case | `access_policy.yaml` |

Transforms: **Pascal** = capitalise each `_` segment and join; **kebab** = replace `_` with `-`; **UPPER** = uppercase. These are the only permitted transforms.

# 4a. Collations and external reference names

A **collation** is a set of controlled documents on one subject, held in one channel folder under `docs/`. A channel may be split into an **internal** collation (our own policies, standards and designs) and an **external** collation (the instruments of outside bodies and how we meet them). The split is carried by an optional prefix on the document feature name.

**Table STD-001.2. Collation prefixes and external reference names**

*Provides: The rules for internal and external collations: name prefixes, sub-folders, official external reference names, control codes and how moves are recorded.*

| No. | Item | Rule | Example |
| --- | --- | --- | --- |
| 1 | Internal collation | Feature name starts `internal_`; the prefix does not count towards the three-word limit; the document is filed in the `internal/` sub-folder of its channel | `docs/compliance/internal/CTMS-DOC-0028_internal_data_management.md` |
| 2 | External collation | Feature name starts `external_` followed by the body's own short identifier; the document is filed in the `external/` sub-folder of its channel | `docs/compliance/external/CTMS-DOC-0033_external_ich_e6r3.md` |
| 3 | Index documents | A register or overview of a channel stays at the channel folder root, outside both sub-folders | `docs/compliance/CTMS-DOC-0027_compliance_register.md` |
| 4 | Moving a document | A document that predates the rule is moved with `ctms.py move <number> --to internal` or `--to external`; the register records the move and the number does not change | `CTMS-DOC-0004` |
| 5 | External identifier | Use the identifier the issuing body itself uses, lower snake_case: ICH, ISO, IEC, CFR, CDISC, GDPR, EU regulation or directive number | `external_gdpr_2016_679` |
| 6 | External reference field | A document in an external collation of a channel that holds outside instruments (currently `compliance`) carries `external_ref` in its frontmatter, set with `--extref`, holding the official identifier exactly as the body writes it. External views in other channels, such as architecture, do not | `external_ref: "ICH E6(R3)"` |
| 7 | One instrument per document | An external document covers one instrument, or one closely bound family from one body | `external_ich_e2_safety` for ICH E2A, E2B(R3) and E2F |
| 8 | Requirement mapping | An external document holds a table mapping each requirement to an internal control code and the internal document that meets it | Table in `CTMS-DOC-0033` |
| 9 | Control codes | Internal controls carry a stable code, two letters and two digits, that is never reused or renumbered | `DM-04` |
| 10 | Verification | The external reference is checked against the issuing body's text, with date and reviewer, before a mapping is marked verified | Status `TO_VERIFY` until then |
| 11 | Reference channel | Indexes, glossaries and other lookups live in the `reference` channel, not in `core`. The index of tables (feature `table_index`) and the index of diagrams (feature `diagram_index`) are generated by `collate.py`, grouped by host page in folder then document-number order, each entry linking to its section. A document is moved into another channel with `ctms.py move <number> --channel <channel>`; the register records the move and the frontmatter channel is updated | `docs/reference/CTMS-DOC-0021_table_index.md` |

The tool enforces the folder rules and the external reference rules: `ctms.py new document` refuses an `external_` feature without `--extref`, and refuses `--extref` on any other feature.

# 4b. Published rules and the build (outside docs/)

Three folders at the top of the documentation repository sit outside `docs/`, because they are machine-readable rules and the build that checks the documents, not controlled documents. They are not assets: they carry no register number, and `ctms.py check` ignores them.

**Table STD-001.3. Published rules and build folders**

*Provides: The three folders outside docs/ that publish the naming and document rules as data and run the build that validates every document, with what each holds, who writes it and the rule it follows.*

| No. | Folder | Holds | Written by | Rule |
| --- | --- | --- | --- | --- |
| 1 | `rules/` | `document_standard.yaml` (the rules of CTMS-DOC-0043), `naming.yaml` (the naming convention of this standard), `register_snapshot.yaml` (the documents the register has issued) | Generated by `export_rules.py` on every publish; never edited by hand | Data only. Follows the register, so each new, moved or retired document changes it |
| 2 | `build/` | `validate_docs.py` | Changed only by a controlled change to this standard | The only code in this repository, and a named exception to the rule that code is never pushed: documentation-only, reads only `rules/` and the documents, changes nothing, needs only PyYAML |
| 3 | `.github/workflows/` | `docs-build.yml` | Changed only by a controlled change to this standard | Runs the validator and a Markdown lint on every push and pull request; a failing build blocks the merge |
| 4 | `.markdownlint-cli2.yaml` (repository root) | The lint configuration: only the rules that back CTMS-DOC-0043 are switched on | Changed only by a controlled change to this standard | Read by the build lint step. Besides the three folders, the only files at the repository root are this standard, `README.md`, `.gitignore` and this file |

The validator and the register tooling share one definition of a table and a diagram, so the build and the tools cannot disagree. A document that fails the build is a non-compliance with CTMS-DOC-0043 and is recorded in the defect list.

# 5. Folder structure (MVC, atomic)

```
src/channels/<channel>/
  <feature>/
    feature.yaml
    README.md
    model/        data shapes, validation, API client calls for this feature only
    view/         presentational components, no data fetching
    controller/   orchestration: state, permission checks, audit calls, wiring model to view
  common/         only code used by 2+ features of the channel
aws/lambda/<channel>/<feature>/<verb>/
  handler.js
  handler.test.js
db/<channel>/<feature>/
  CTMS-TBL-0007_create_<table>.sql
  CTMS-PRC-0012_usp_<feature>_<verb>.sql
public/data/<channel>/...      YAML and Markdown content (see CTMS-STD data conventions)
docs/                           controlled documents only: CTMS-DOC-NNNN_<slug>.md
```

This root standard lives above `docs/` (see section 0).

```
```

Rules: a view never calls the API; a model never imports a view; a controller never builds HTML. A feature never imports another feature's internals, only its `controller` public exports.

# 6. Database standards

- One schema per channel. All objects are `snake_case`, singular, lowercase.
- Every table carries: `<table>_id`, `created_at`, `created_by`, `updated_at`, `updated_by`, `row_version`. Soft delete uses `is_deleted` and `deleted_at`; hard deletion needs an approved change record.
- Every table holding personal or study data has a `sensitivity_level` (1 to 4, as in the access policy) and `data_class`.
- Subject identity and subject data are stored in separate tables and never joined in a general-purpose view.
- Access to Restricted data is only through stored procedures that write an access-audit row (who, what, when, why) in the same transaction.
- The access-audit table is append-only (no update or delete permission for any application role) and hash-chained (`prev_hash`, `hash`).
- Scripts are named with their register number, are idempotent, and are committed to `db/<channel>/<feature>/`.
- Engine and dialect to confirm (section 12).

# 7. AWS standards

- Resource name prefix `ctms-<env>-`. Names are lowercase kebab.
- **Mandatory tags** on every resource: `Project=ctms`, `Environment`, `Channel`, `Feature`, `Owner`, `DataClass` (1 to 4), `ComplianceScope` (e.g. `gxp`, `none`), `ManagedBy`.
- One Lambda = one verb on one feature. No shared mega-handlers.
- One IAM role per Lambda, least privilege, no wildcard actions or resources.
- Region restricted to an approved EU/UK region for data sovereignty (section 12). No cross-region replication of Restricted data.
- Logs must never contain Restricted payloads. Log group retention is set explicitly.
- Infrastructure is defined as code, and the resource name is generated from the rules in section 4, never typed by hand.

# 8. Security, roles and audit naming

- Roles: `LIBRARIAN`, `RESEARCHER`, `CLINICIAN`, `TRIAL_MANAGER`, `TRIAL_ADMIN`, `DATA_MANAGER`, `SITE_ADMIN` (administers the organisation or site workspace, including the platform and trial naming conventions), `GLOBALADMIN` (holds all).
- Sensitivity levels: 1 Reference, 2 Internal, 3 Confidential, 4 Restricted.
- A feature's permissions are declared in its `feature.yaml` and mirrored into `access_policy.yaml`. A mismatch fails the check in section 10.
- Audit event record: `seq`, `ts` (ISO 8601 UTC), `user_id`, `roles`, `action` (`<feature>.<action>`), `object_type`, `object_id`, `sensitivity`, `purpose`, `outcome` (`ALLOWED` or `DENIED`), `prev_hash`, `hash`.
- Mobile and small-screen access to study data is blocked by design; production adds device-posture enforcement at the server.

# 9. `feature.yaml` schema

```yaml
code: study_object            # feature code
channel: study
owner: trial_manager          # accountable role
purpose: One sentence.
sensitivity: 3                # highest level handled
roles:
  read:  [RESEARCHER, CLINICIAN, TRIAL_MANAGER]
  write: [TRIAL_MANAGER]
purpose_required: false       # "why" prompt before reveal
data:
  tables: [study.study_object]
  procedures: [usp_study_object_get, usp_study_object_save]
  files: [studies/<STUDY-ID>/objects/*.md]
api:
  - GET /api/v1/study/study-object/{id}
lambdas:
  - ctms-<env>-study-study-object-get
audit_events: [study_object.view, study_object.create, study_object.update]
```

# 9a. Register and scaffolding tool

Every asset (React feature, Lambda, SQL table, procedure, view or function, ETL job, BI dataset or report, R or Python analysis, PyTorch model, data-file set, controlled document) is created only through `ctms-tools` (`ctms.py new`). The tool validates names against this standard, derives every name by the section 4 rules, allocates the next number from the register (SQL Server 2025, database `ctms_registry`, schema `reg`), writes the files from templates carrying that number in their header, and appends to a hash-chained event trail. Assets are retired with a reason, never deleted. `ctms.py check` proves every numbered file is registered and every active asset has a file. The register database is the system of record; `register/assets.yaml` is its exported snapshot. Kinds, name rules and templates live in `config/kinds.yaml` and are changed only by a controlled change to that file.

# 10. Verification (audit evidence)

A script (to be written) walks every `feature.yaml` and fails the build if: a derived name is missing or misspelled in any layer; a table, procedure, route or Lambda exists with no manifest; a role or sensitivity in the manifest differs from `access_policy.yaml`; a mandatory AWS tag is missing. Its output is retained as audit evidence for each release.

# 11. Document control

- This document is held in git; every change is a commit with a stated reason, and the version and status above are updated.
- Renames of any feature code, table, route or Lambda require a recorded change request and an update of every derived name in the same release.
- Status values: DRAFT, APPROVED, SUPERSEDED. Only the Quality lead moves a document to APPROVED.

# 12. Open decisions (need sign-off before this goes APPROVED)

1. **Folder root**: use the existing `src/channels/<channel>/` or introduce `src/features/`? (Draft assumes the existing `channels`.)
2. **Database engine and dialect**: SQL Server (matches the existing MedTech and webland MSSQL setup, so `usp_` and schemas as drafted) or PostgreSQL.
3. **AWS region**: which approved EU/UK region (draft example uses `eu-west-2`)?
4. **Lambda runtime**: Node.js or .NET (the existing engine is .NET).
5. **Singular vs plural tables**: draft says singular.
6. **ISO scope**: which standards the audit is against (for example ISO 27001, ISO 9001, ISO 13485 for the wearable, ISO 14155 for device investigations) so the manifest and verification map to the right clauses. Clause mappings are to be completed with the Quality lead and are intentionally not asserted here.
7. **Glossary of allowed abbreviations** for column names.
