---
doc_id: CTMS-DOC-0053
title: "Everything on the site is tooled: the retrofit and the checks"
doc_type: design
channel: core
version: "0.1"
status: DRAFT
owner: GLOBALADMIN
created: 2026-11-20
migrated_from: ""
---

# Everything on the site is tooled: the retrofit and the checks

## 1. Purpose

From now on nothing is served by the CTMS site that was not made through the tooling, named by its rules and described by metadata. This records how the code that predated the tooling was brought in line, the checks that now keep it so, and what is not covered.

## 2. What was retrofitted

Legacy code was moved into registered features (`ctms.py new`), split into model, controller and view, and its original file kept under an `XXX_` name (soft delete, never removed). Behaviour is unchanged. All 29 front-end routes were opened in a headless browser after the move and none raised an error. The study workbench pages only showed their desktop-only gate in that test, so their inner screens were not exercised.

**Table 0053.1. What was retrofitted**

| No. | Area | Features | Numbers |
| --- | --- | --- | --- |
| 1 | Platform pages | modules, data_standards | CTMS-RFE-0018, 0019 |
| 2 | Study workbench | studies, study_library, study_people, study_audit, study_access, study_shell, study_data | CTMS-RFE-0020 to 0026 |
| 3 | Compute cost | compute_cost | CTMS-RFE-0027 |
| 4 | Compliance Co-pilot | compliance_shell, compliance_api, compliance_home, knowledge_base, qa_query, audit_trail, deviation_analysis, capa_builder, csv_protocol, compliance_register | CTMS-RFE-0028 to 0037 |
| 5 | Sign-in and security | auth_session, auth_widget, sign_in, reset_password, verify_email, post_login, security_context | CTMS-RFE-0038 to 0044 |
| 6 | Application | app_shell (entry point, providers, route table), global_styles | CTMS-RFE-0045, 0046 |
| 7 | Node API | health route, trials route, API core (server.js, config, database layer) | CTMS-API-0001, 0002, CTMS-ACR-0001 |

Two new asset kinds were added to the tooling for the Node API, `api_route` (prefix API) and `api_core` (prefix ACR), and `ctms.py kind-sync` registers any kind named in `config/kinds.yaml` that the register does not know yet.

Unused legacy code (a ping page, a register choice page, guards and token helpers that nothing imported, an old home page, a breadcrumb component, stale compiled styles) was soft-deleted with the `XXX_` prefix, not retrofitted.

## 3. Metadata

- Every feature has a `feature.yaml` with its purpose, kind (page, control or library), route, the features it uses, tags and where it came from, and a README listing its files.
- `python ctms.py ui` writes `register/ui_inventory.yaml`: for every feature its components and props, its form fields (element, label, type, id, the state each is bound to), the controller hooks it calls, the model it exports and the routes that open it. It is read from the code, so it cannot drift.
- The database describes itself in `register/data_dictionary_RDB8.yaml` (CTMS-DOC-0052).

## 4. What `ctms.py check` now enforces

It fails when:

1. a registered number is missing from its files, or a file carries a number that is not registered;
2. a `feature.yaml` does not parse, has no purpose or still says TODO;
3. a feature has no README, or a stub one;
4. a feature lacks its model, controller or view (a library feature needs only a model), or a file's header lacks its number;
5. a SQL script writes no extended properties or still says TODO;
6. any script under `src` or `server/src` has no registered number in its header (an `XXX_` file is a soft-deleted original and is skipped);
7. any style sheet sits outside a registered feature.

## 5. Not covered yet

- Build and deploy scripts (`deploy.js`, the server build package), the tooling repository itself, and the data files under `public/data` that predate the register (the register data files and the new dictionary data are registered).
- The legacy files kept under `XXX_` names are still in the repository; they are not bundled into the site.
- The live site still serves the earlier build until the next deploy.
- Field-level metadata in the inventory is a read of the source (regular expressions), so a field built in an unusual way may be absent.
