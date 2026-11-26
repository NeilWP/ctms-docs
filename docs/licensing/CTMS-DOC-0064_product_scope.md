---
doc_id: CTMS-DOC-0064
title: "CTMS product scope: licence management"
doc_type: design
channel: licensing
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: licence management

## 1. Purpose

Showing the external licences the product depends on, so a buyer or auditor can see their recorded state.

Status values used below are defined in the product scope overview: **Working**, **Release check** (built, awaiting release verification), **Demonstration** and **Planned**. No status claims formal validation or certification.

## 2. Screens and capabilities

**Table 0064.1. Screens and capabilities**

*Provides: Each capability of this area with its reference, what a user can do and its current status.*

| No. | Reference | Capability | What a user can do | Status |
| --- | --- | --- | --- | --- |
| 1 | LI-01 | Licence register | View each recorded external licence for software, data sets and models, its verification status and the result of the dependency scan. Read only. | Working |
| 2 | LI-02 | Customer licence records | Record licences a customer brings, before importing licensed content. | Planned |

## 3. Logic and controls

**Table 0064.2. Logic and controls**

*Provides: The rules the product applies in this area, which an auditor can test against the running system.*

| No. | Rule | What the product does |
| --- | --- | --- |
| 1 | Sealed register | The register is fixed into each build and cannot be edited from the screens. |
| 2 | Status is shown | Each entry carries its verification status. An entry that is not verified is not presented as verified. |

## 4. Not yet provided

- Renewal reminders.
- Enforcement of licence limits.
