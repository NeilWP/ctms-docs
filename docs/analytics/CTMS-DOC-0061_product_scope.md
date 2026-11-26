---
doc_id: CTMS-DOC-0061
title: "CTMS product scope: analytics"
doc_type: design
channel: analytics
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: analytics

## 1. Purpose

Preparing the statistical analysis of a trial: a controlled dictionary of formulas and methods, and the binding of trial data to a method.

Status values used below are defined in the product scope overview: **Working**, **Release check** (built, awaiting release verification), **Demonstration** and **Planned**. No status claims formal validation or certification.

## 2. Screens and capabilities

**Table 0061.1. Screens and capabilities**

*Provides: Each capability of this area with its reference, what a user can do and its current status.*

| No. | Reference | Capability | What a user can do | Status |
| --- | --- | --- | --- | --- |
| 1 | AN-01 | Formula dictionary | Browse symbols, formulas and methods, with their meaning and, where one exists, how each is written in R, Python, SAS, SPSS, Stata and SQL. Read only in the product. | Working |
| 2 | AN-02 | Assign data | Choose a statistical method, assign a data element to each input, see whether each input's rules pass, and see indicative code and a data query. Nothing is saved or run. | Demonstration |
| 3 | AN-03 | Create a formula | Build a new formula from the dictionary. | Planned |
| 4 | AN-04 | Import licensed content | Import symbol or formula sets the customer holds a licence for. | Planned |
| 5 | AN-05 | Data sets | Define and maintain the data sets that formulas run on. | Planned |

## 3. Logic and controls

**Table 0061.2. Logic and controls**

*Provides: The rules the product applies in this area, which an auditor can test against the running system.*

| No. | Rule | What the product does |
| --- | --- | --- |
| 1 | Sealed content | The dictionary is fixed into each build and cannot be edited from the screens. |
| 2 | Review status | Dictionary meanings and translations are draft and await review by a biostatistician. |
| 3 | Gaps are shown | Where a language has no single expression for a formula, the dictionary says so and does not invent one. |
| 4 | Input rules | Each method states what kind of data each input accepts. Data elements that are not accepted cannot be chosen. |
| 5 | Indicative output | Generated code and queries are illustrations. The query uses placeholder names because response storage is not built. |

## 4. Not yet provided

- Running analyses.
- Saving assignments against a trial.
- Verification of generated code against reference results.
