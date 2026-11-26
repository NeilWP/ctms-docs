---
doc_id: CTMS-DOC-0059
title: "CTMS product scope: platform and access"
doc_type: design
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: platform and access

## 1. Purpose

The shared parts of the product: accounts, sign-in, navigation and the screen patterns every area uses.

Status values used below are defined in the product scope overview: **Working**, **Release check** (built, awaiting release verification), **Demonstration** and **Planned**. No status claims formal validation or certification.

## 2. Screens and capabilities

**Table 0059.1. Screens and capabilities**

*Provides: Each capability of this area with its reference, what a user can do and its current status.*

| No. | Reference | Capability | What a user can do | Status |
| --- | --- | --- | --- | --- |
| 1 | PL-01 | Registration | Register an account and verify the email address by code or link. Registration can be closed by the operator. | Release check |
| 2 | PL-02 | Sign-in and password reset | Sign in, and reset a forgotten password from an emailed link. | Release check |
| 3 | PL-03 | Role-aware navigation | See the management areas that match the user's divisions. Roles are not yet fully set up, so navigation currently shows all areas. | Release check |
| 4 | PL-04 | Standard management pages | Each management area presents its existing items, filters and the actions available. Unbuilt actions are marked as coming soon. | Working |
| 5 | PL-05 | Data standards information | Read a summary of regional submission expectations for the EU, US, UK and Japan. | Working |
| 6 | PL-06 | Naming rules | Platform and per-trial naming rules. The rules can be read by the product; there is no screen yet. | Planned |

## 3. Logic and controls

**Table 0059.2. Logic and controls**

*Provides: The rules the product applies in this area, which an auditor can test against the running system.*

| No. | Rule | What the product does |
| --- | --- | --- |
| 1 | Server-side session check | Stored trial and chemistry data is returned only after the server confirms the session. The browser is not trusted to state who the user is. |
| 2 | Hiding is not access control | Menus hide what a user cannot use. The server decides what a user may change. |
| 3 | Accessible controls | Shared expanding rows work from the keyboard, report their state to screen readers and respect reduced-motion settings. |

## 4. Not yet provided

- Single sign-on and multi-factor authentication.
- A screen for administering roles and divisions.
- A server-side record of who read what.
