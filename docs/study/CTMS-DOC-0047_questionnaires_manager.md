---
doc_id: CTMS-DOC-0047
title: "Questionnaire design"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: ""
---

# Questionnaire design

## 1. Purpose

This document describes, at a high level, how questionnaires are defined in CTMS and why. All trial data is collected through questionnaires: a clinician, trial manager or other administrator completes them online, and the responses are the data that analysis runs on. The questionnaire definition is therefore the metadata of the trial, and the first layer of the CTMS ontology.

## 2. Principles

- **Questionnaire as metadata.** The questionnaire definition describes every item: its meaning, data type, scale and allowed values. It acts as the data dictionary for everything downstream.
- **Stable item identity.** Each questionnaire item carries a stable ID that never changes. An item may belong to more than one questionnaire or questionnaire version without changing its ID.
- **Link to a standard concept.** Each item can carry a link to a standard concept (for example LOINC, SNOMED CT or CDISC CDASH terms). The link is optional at first, so a trial can start with its own terms and align them to the standards later.
- **First layer of the ontology.** Because items carry stable IDs and concept links, formulas, mappings and exports refer to concepts, not to raw fields. Other trial documentation, not yet defined, will join the same ontology later.
- **Responses are tied to context.** A response is tied to the subject, the visit and the person who administered the questionnaire.

## 3. How analytics uses it

The Analytics Manager holds formulas as engine-neutral typed expression trees built from a governed dictionary of statistical symbols and functions. Each variable in a formula is mapped to a questionnaire item (or a score derived from items). Type checks use the item definition, for example a mean needs a numeric item.

A formula, together with its mapping, can be exported to any statistical package (R, SAS, Python, SPSS, Stata and others) along with the query that retrieves the responses for that package to analyse. No execution engine is assumed. Each package has an adapter that translates the same formula tree, and a symbol with no translation for a chosen package is flagged at export.

## 4. Statistical dictionary

The formula builder draws on a governed dictionary of statistical symbols and functions. Each entry records the symbol, a plain-English meaning, argument types, the LaTeX rendering and one translation per target package. The dictionary is a CTMS data file (YAML), versioned and approved like other registered objects.

Sources for seeding it:

- ISO 3534-1, Statistics: vocabulary and symbols, Part 1 (informative Annex A lists recommended symbols).
- OpenMath content dictionaries s_data1 and s_dist1 (mean, median, mode, moment, sdev, variance and distributions), which align with the Content MathML statistics elements.
- Our own additions for trial-specific measures, recorded as such.

## 5. Formula editor

The editor is how a person builds a formula. The working proposal is the open source MathLive web component (virtual keyboard, equation display, MathJSON output) with a palette generated from the dictionary, so a person picks symbols and functions from a list and sees the equation as it is written in a textbook. MathQuill, KaTeX-only input and commercial editors have not been compared yet.

## 6. Proprietary engine and IP protection

The formula engine (expression tree, validation, mapping and the export adapters to R, SAS, Python, SPSS, Stata and others, plus query generation) is to be proprietary and written in Rust. It runs server-side as a standalone compiled Rust application (a service with its own API), called by the CTMS Node API and never by the browser directly. Only the compiled binary is deployed, with no source on the server. Code that is compiled to WebAssembly and sent to a browser can be extracted, so the browser only hosts the editor and never the engine or the adapters.

Rust is not among the languages permitted by decision CTMS-DOC-0002 (Python, R, T-SQL, JS for UI only, PowerShell for host admin only). A new decision document is needed to add it before any Rust is written.

## 7. Licensing

Governed by CTMS-DOC-0017 (licence policy) and registered in CTMS-DOC-0020 (software licences). Nothing below may be used in production until it is entered there and verified against the licence text. All statuses are TO_VERIFY at the date of this document.

| Item | Believed terms | Points to check | Status |
|---|---|---|---|
| MathLive | MIT | Commercial use and redistribution inside a proprietary product; keep the copyright notice | TO_VERIFY |
| MathLive Compute Engine (if used) | MIT | As above; confirm it is a separate package with its own licence | TO_VERIFY |
| OpenMath content dictionaries | OpenMath Society royalty-free policy plus a notice in each dictionary | Derived works need credit and a statement that they are not the original; contributed dictionaries keep their authors' terms | TO_VERIFY |
| ISO 3534-1 | Copyrighted ISO standard, paid | The text and Annex A are not ours to copy. Use it as a reference only, record our own wording and cite the standard, or buy a licence | RESTRICTED |
| Rust and its libraries | Rust is MIT/Apache-2.0; each crate has its own licence | Audit every crate before release (for example with a licence scanner); avoid strong copyleft in a proprietary engine | TO_VERIFY |
| Output for third-party packages (R, SAS, SPSS, Stata) | Generated text only | Confirm that producing code for a package needs no licence from its vendor; running it may | TO_VERIFY |

The licence of our own engine, and what we may grant to sponsors and customers, is a separate decision.

## 8. Open points

- Whether the stable item ID is shared across questionnaires or versions (proposed: yes).
- Which standard concept systems are supported first.
- Whether to add Rust as a permitted language (new decision document).
- The editor choice after comparing alternatives to MathLive.
- Whether to buy ISO 3534-1 or write our own definitions.
- The data shapes for items, concepts, responses, formulas and mappings, to be detailed in later versions of this document.
