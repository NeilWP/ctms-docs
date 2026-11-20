---
doc_id: CTMS-DOC-0012
title: "Platform access security"
doc_type: design
channel: security
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Platform access security

## 1. Purpose and scope

This document defines how a person or an agent gets into the CTMS platform at all, before any study is opened. Access to an individual trial is covered in the trial access design (CTMS-DOC-0013). Where data may physically go is covered in the data sovereignty standard (CTMS-DOC-0014). Model and dataset dependencies are in the AI dependency register (CTMS-DOC-0015).

## 2. Principles

1. Deny by default. No role means no access, including to reference material.
2. Least privilege. Roles are the unit of grant; a person holds the fewest roles that do their job. GLOBALADMIN is the only role that holds all others.
3. Everything is attributable. Every grant, sign-in, read of a protected object and denial is written to the hash-chained audit trail.
4. The platform is a desktop tool. Subject-level and study-confidential content is not served to phones or tablets (data leakage and sovereignty).
5. Agents are users. An agent has its own identity, its own role set and its own audit trail, and never inherits a human's session.

## 3. Identities

**Table 0012.1. Identities**

*Provides: The types of identity that can sign in to the platform (people, agents and others), with examples and how each authenticates.*

| No. | Identity type | Examples | Authentication |
| --- | --- | --- | --- |
| 1 | Human, internal | Trial manager, data manager, librarian | Single sign-on through the platform's existing auth package (the nrgCore auth reused per architecture decision), multi-factor required |
| 2 | Human, external | Site clinician, monitor, auditor | Invited account, multi-factor required, time-boxed, scoped to named studies and sites |
| 3 | Agent | Scaffolding agent, retrieval agent | Service identity with a registered owner (a human role), key held outside the browser, no interactive login |
| 4 | Break-glass | Emergency access | Two named GLOBALADMIN holders, reason mandatory, reviewed within 24 hours |

## 4. Roles

Roles are those of CTMS-DOC-0007: LIBRARIAN (sole writer to the knowledge base), RESEARCHER, CLINICIAN, TRIAL_MANAGER, TRIAL_ADMIN, DATA_MANAGER, SITE_ADMIN (administers the organisation or site workspace and owns the naming conventions) and GLOBALADMIN (holds all). Role changes are performed by SITE_ADMIN within their own site and by GLOBALADMIN across sites, and both are audited.

## 5. Session and device controls

- Desktop-only gate on all study content, in the application and enforced again at the API.
- Session idle timeout of 15 minutes for Level 3 and Level 4 content; re-authentication before any Restricted object is opened.
- No persistence of subject-level data in the browser. The audit hash chain held in browser session storage is a demonstration measure only; production audit is server-side and append-only.
- Bring-your-own model keys are session-only and are never written to storage (see the AI dependency register).
- Downloads of Level 3 and Level 4 objects require a stated reason and are audited.

## 6. Audit

Each audit entry records who, what, when, from where, with which role, the outcome and, where the object requires it, the stated reason. Entries are hash-chained (SHA-256) so that alteration is detectable, and the chain is verified on a schedule and before any inspection. The register database already follows this pattern (reg.asset_event).

## 7. Joiners, movers, leavers

1. Access is requested by the line owner and approved by SITE_ADMIN.
2. Role changes are re-approved, never edited silently.
3. Leavers are disabled the same day. Accounts are disabled, not deleted, so the audit trail stays attributable.
4. Quarterly access review by SITE_ADMIN, evidence kept as a document under this channel.

## 8. Open items

- Choice of identity provider for external users.
- Whether production audit storage is SQL Server (ledger tables) or an external immutable store.
- Penetration test scope and schedule.
