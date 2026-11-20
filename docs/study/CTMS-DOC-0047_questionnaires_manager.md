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

## 4. Open points

- Whether the stable item ID is shared across questionnaires or versions (proposed: yes).
- Which standard concept systems are supported first.
- The data shapes for items, concepts, responses, formulas and mappings, to be detailed in later versions of this document.
