---
doc_id: CTMS-DOC-0065
title: "CTMS product scope: compute cost estimate"
doc_type: design
channel: computecost
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: compute cost estimate

## 1. Purpose

Giving a plain-English estimate of what an analysis run would cost, before it is run.

Status values used below are defined in the product scope overview: **Working**, **Release check** (built, awaiting release verification), **Demonstration** and **Planned**. No status claims formal validation or certification.

## 2. Screens and capabilities

**Table 0065.1. Screens and capabilities**

*Provides: Each capability of this area with its reference, what a user can do and its current status.*

| No. | Reference | Capability | What a user can do | Status |
| --- | --- | --- | --- | --- |
| 1 | CE-01 | Cost estimate | Answer three questions and receive an estimate based on published cloud prices. Requires the estimating service. | Release check |

## 3. Logic and controls

**Table 0065.2. Logic and controls**

*Provides: The rules the product applies in this area, which an auditor can test against the running system.*

| No. | Rule | What the product does |
| --- | --- | --- |
| 1 | Sign-in | The user signs in before requesting an estimate. |
| 2 | Estimate only | The result is an estimate, not a quotation. Actual charges depend on the provider and on use. |

## 4. Not yet provided

- Comparison with actual spend.
- Budgets and alerts.
