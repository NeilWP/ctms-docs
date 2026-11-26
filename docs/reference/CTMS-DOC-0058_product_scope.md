---
doc_id: CTMS-DOC-0058
title: "CTMS product scope: overview"
doc_type: design
channel: reference
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: overview

## 1. Purpose and audience

This set describes what the Clinical Trial Management Platform (CTMS) does, for prospective buyers and auditors. It describes screens, behaviour and controls. It does not describe how the product is built.

It describes the development build as at 26 November 2026. It does not state that any capability is present in a particular installation. Where this set differs from a general description of the product vision, this set states the current position.

## 2. How to read the status of a capability

**Table 0058.1. How to read the status of a capability**

*Provides: The four status values used in every area document and what a reader may rely on for each.*

| No. | Status | Meaning |
| --- | --- | --- |
| 1 | Working | The screen or rule operates on data the product stores. It has not been formally validated. |
| 2 | Release check | Built and partly tested. End-to-end verification and release are outstanding. |
| 3 | Demonstration | The screen can be shown, but uses sample data, data held only in the browser, or stand-in logic. Not for real trial use. |
| 4 | Planned | Not built. |

## 3. Validation and certification

No computer system validation has been completed, and this set claims no certification or regulatory compliance. References to regulations and standards describe the subject a capability addresses. They are not a statement of conformity.

## 4. Product areas

**Table 0058.2. Product areas**

*Provides: The product areas, what each covers and the reference prefix of its capabilities.*

| No. | Area | Covers | Prefix |
| --- | --- | --- | --- |
| 1 | Platform and access | Accounts, navigation and shared screen controls | PL |
| 2 | Trial design and management | Creating a trial, hypothesis versions, trial type, sub-projects, questionnaires and the study workbench | TR |
| 3 | Analytics | Formula dictionary and assignment of data to statistical methods | AN |
| 4 | Chemistry and formulary | Periodic table, molecule library, molecule designer and formulary | CH |
| 5 | Compliance assistant | Knowledge base, questions with sources, and quality drafting | CO |
| 6 | Licence management | The register of external licences the product depends on | LI |
| 7 | Compute cost estimate | An estimate of what an analysis run would cost | CE |

## 5. How the areas relate

**Figure 0058.1. How the areas relate**

*Provides: The main flow of work between the product areas, showing intended use; each area document gives the current status of its links.*

```mermaid
flowchart LR
  A["Sign in"] --> B["Trial design and management"]
  B --> C["Analytics"]
  D["Compliance assistant"] -. informs .-> B
  E["Chemistry and formulary"] -. reference .-> B
  F["Licence management"] -. governs .-> C
```

## 6. Planned areas

- Subject register, visit schedule and electronic data capture.
- Regulatory submission packaging, including the EU Clinical Trials Information System.
- Medical device and in vitro diagnostic regulatory workflows.
- Precision medicine analytics.
- Safety reporting, deviation and corrective action workflows tied to trial records.
- Electronic signatures and long-term archive.
