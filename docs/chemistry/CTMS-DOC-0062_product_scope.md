---
doc_id: CTMS-DOC-0062
title: "CTMS product scope: chemistry and formulary"
doc_type: design
channel: chemistry
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: chemistry and formulary

## 1. Purpose

Reference and design tools for scientists working on compounds and formulations.

Status values used below are defined in the product scope overview: **Working**, **Release check** (built, awaiting release verification), **Demonstration** and **Planned**. No status claims formal validation or certification.

## 2. Screens and capabilities

*Provides: Each capability of this area with its reference, what a user can do and its current status.*

**Table 0062.1. Screens and capabilities**

| No. | Reference | Capability | What a user can do | Status |
| --- | --- | --- | --- | --- |
| 1 | CH-01 | Periodic table | View the 118 elements and open one to see its properties. | Release check |
| 2 | CH-02 | Molecule library | Search molecules, see structure, formula and weight, and calculate moles. | Release check |
| 3 | CH-03 | Molecule designer | Draw a compound, have the structure checked, and save it as a draft. A saved draft can be changed. | Release check |
| 4 | CH-04 | Formulary | View formulations and their ingredients, roles and amounts, and add or change a draft formulation. | Release check |

## 3. Logic and controls

*Provides: The rules the product applies in this area, which an auditor can test against the running system.*

**Table 0062.2. Logic and controls**

| No. | Rule | What the product does |
| --- | --- | --- |
| 1 | Checks in two places | Entries are checked on screen and again by the server and database. |
| 2 | Drafts | Molecules and formulations added by users are saved as drafts, and only drafts can be changed. |
| 3 | Who may change | Signed-in users may read. Changes are limited to researchers and administrators. |
| 4 | No silent overwriting | A change based on an out-of-date copy is refused. |
| 5 | Reference use | Reference values must be checked against an authoritative source before they are relied on for laboratory, clinical or regulatory work. |

## 4. Not yet provided

- Approval of drafts.
- Laboratory system integration.
- Regulatory submission of formulation data.
