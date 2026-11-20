---
doc_id: CTMS-DOC-0049
title: "License Manager"
doc_type: design
channel: licensing
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
migrated_from: ""
---

# License Manager

## 1. Purpose

The License Manager shows every external licence CTMS depends on and whether each has been checked against the licence text. It supports policy CTMS-DOC-0017 and replaces the hand-kept tables in CTMS-DOC-0018, 0019 and 0020 as the working register. It is read only in the product.

Registered objects:

- CTMS-RFE-0009 `licensing/license_manager`: the page (owner SITE_ADMIN, sensitivity 2).
- CTMS-DFL-0008 `licensing/license_register`: the register data (`register.yaml`) and its seal (`seal.yaml`).
- CTMS-ANP-0001 `licensing_license_register_build`: the build step (`analytics/py/licensing/license_register/build/main.py`).
- CTMS-RFE-0010 `core/slide_out_row`: the table control the page uses (CTMS-DOC-0048).

## 2. The register

`register.yaml` is the single source of truth. Each entry has an id, name, kind (software, service, dataset, model or formula), what it is used for, licence, cost, notes, status, `verified_on`, `verified_by`, the source document and, for npm software, the package names it covers. It was seeded on 2026-11-20 from CTMS-DOC-0018, 0019, 0020 and 0047 and the dependency scan: 64 entries.

Status values follow the policy: VERIFIED (read against the licence text by a named person, so a date and a name are required), TO_VERIFY, RESTRICTED. The build refuses a VERIFIED entry with no date or name.

## 3. Locked into the build

The register cannot be edited in the product, and a quiet edit of the file stops the build.

1. `seal.yaml` holds the SHA-256 of `register.yaml` and the log of every deliberate change (who, when, why).
2. `main.py build` runs before `npm start`, `npm run build`, `npm test` and `npm run deploy`. It fails if the register does not match the seal.
3. A deliberate change is recorded with `python main.py reseal --by <who> --reason <why>`. The change is then visible in git history.
4. The build validates every entry, scans the installed packages, and writes a generated module that the page reads. The page therefore shows the copy compiled into the application, not a file fetched from the server.

Limits: someone with access to the repository can reseal. The seal makes that visible and logged, not impossible. The deployed site also serves `register.yaml` as a static file (harmless, since the page does not read it).

## 4. Dependency scan

At build time the script reads the licence of every direct npm package (application and Node API) from the installed packages, matches each to a register entry, and counts the licence types across all installed packages. It lists direct packages that are not in the register and licence types that need a human decision (weak copyleft, dual licences, unknown). It does not decide anything. Rust crates, Python packages and the .NET engine are not scanned yet.

## 5. The page

A summary of counts by status, search and filters by type and status, a grid-lines switch, and the table. Six columns are visible (No., Item, Type, Licence, Status, Verified). Used for, Cost and Notes slide out as child rows beneath each row (the Slide Out Row control). Below the table is the dependency scan. Status is shown as text; colour carries no meaning yet (todo #520).

## 6. Not built yet

- The job that checks licence status on the web and proposes updates. Policy: it detects a change (new licence version, changed text, new dependency) and marks the entry for re-verification. It never sets VERIFIED, because VERIFIED means a person has read the text.
- Regenerating the GitHub licence documents from the register, so there is one source of truth. Until then the register and CTMS-DOC-0018, 0019 and 0020 can drift apart.
- Scanning for Rust, Python and .NET dependencies.
- The customer-facing part for bring-your-own licences (CTMS-DOC-0047 section 7): attestation records for licensed content a customer imports.
- Access control: the page is visible to everyone for now.

## 7. Known data points

- DS-009 (synthetic data) is VERIFIED in CTMS-DOC-0018 with no date or name. It was recorded in the register as verified on 2026-11-20 with the person noted as not recorded. A named person should confirm it.
- The register entries for Windows, SQL Server edition and others are unchanged from the source documents and remain TO_VERIFY or RESTRICTED.
