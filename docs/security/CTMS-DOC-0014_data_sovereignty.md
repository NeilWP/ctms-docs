---
doc_id: CTMS-DOC-0014
title: "Data sovereignty and residency"
doc_type: standard
channel: security
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Data sovereignty and residency

## 1. Purpose and scope

This standard defines where each class of CTMS data may be stored and processed, and what may leave the controlled environment. It governs hosting, backups, model calls, third-party services and exports. It applies to every channel.

## 2. Data classes

**Table 0014.1. Data classes**

*Provides: The four data classes (A subject data, B study confidential, C study internal, D public reference), with examples and the sensitivity levels each covers.*

| No. | Class | Examples | Sensitivity levels |
| --- | --- | --- | --- |
| 1 | A. Subject data | Subject-level records, wearable streams, questionnaires, safety narratives | 3 and 4 |
| 2 | B. Study confidential | Protocol drafts, randomisation, monitoring findings, unblinded outputs | 3 and 4 |
| 3 | C. Study internal | Designs, plans, schedules, templates | 2 |
| 4 | D. Public reference | Regulations, guidance, published literature, catalogues | 1 |

## 3. Residency rules

1. Class A and B stay inside the controlled environment: the local machine during demonstration, and an agreed single-region deployment in production. The region is an open decision in CTMS-STD-001 section 12 and must be made before any real subject data is held.
2. Class A and B are never sent to an external model, an external search service, an external translation service or any third-party analytics.
3. Class C may be sent to an external model only if the study owner has permitted it in the study's policy and the call is audited.
4. Class D has no restriction beyond licence terms.
5. Backups follow the class of what they hold and stay in the same region.
6. Cross-border transfer of Class A needs a documented legal basis and approval by the study sponsor.

## 4. Models and sovereignty

Model use is governed by the AI dependency register (CTMS-DOC-0015). The rule that follows from this standard: a model hosted outside the controlled environment is treated as an external party, and only data classes permitted for that model in the register may reach it.

## 5. Controls

- An egress allow-list at the host: the platform may call only registered external endpoints.
- A prompt gate that checks the data class of anything about to leave and blocks Class A and B.
- Secrets are never in the repositories. Keys live in the secrets store of the environment, or in the session for bring-your-own keys.
- Exports are audited and carry the class and sensitivity of their content.

## 6. Demonstration environment

The current demonstration runs on a single desktop with local models and synthetic subjects only. No real subject data may be loaded on it, and the study CTMS-CV-001 is an illustrative example.

## 7. Evidence

Each quarter the SITE_ADMIN confirms: the list of external endpoints is unchanged or approved, no Class A or B data appears in external model logs, and the region configuration matches the declared one. The confirmation is filed as a document under this channel.

## 8. Open items

- Production region and hosting provider.
- Legal basis templates per country.
- Whether any external model is ever allowed on Class C data.
