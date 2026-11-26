---
doc_id: CTMS-DOC-0063
title: "CTMS product scope: compliance assistant"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-26
migrated_from: ""
---

# CTMS product scope: compliance assistant

## 1. Purpose

Helping quality staff find answers in their own documents and prepare first drafts of quality records. Drafts require human review.

Status values used below are defined in the product scope overview: **Working**, **Release check** (built, awaiting release verification), **Demonstration** and **Planned**. No status claims formal validation or certification.

## 2. Screens and capabilities

*Provides: Each capability of this area with its reference, what a user can do and its current status.*

**Table 0063.1. Screens and capabilities**

| No. | Reference | Capability | What a user can do | Status |
| --- | --- | --- | --- | --- |
| 1 | CO-01 | Knowledge base | Add and remove the documents the assistant may answer from. Requires the answering service. | Release check |
| 2 | CO-02 | Question with sources | Ask in plain English and receive an answer drawn from the documents, with its sources. Requires the answering service. | Release check |
| 3 | CO-03 | Deviation investigation | Describe an event and receive a draft root-cause investigation. Drafting uses stand-in logic. | Demonstration |
| 4 | CO-04 | Corrective and preventive action | Turn an investigation into a draft action plan. Drafting uses stand-in logic. | Demonstration |
| 5 | CO-05 | System validation protocol | Draft installation, operational and performance qualification protocols. Drafting uses stand-in logic. | Demonstration |
| 6 | CO-06 | Draft register | List drafts and mark them checked or approved. Entries are lost when the page is reloaded. | Demonstration |
| 7 | CO-07 | Activity log | View questions and drafts made in the current visit. It is not a permanent or tamper-evident audit trail. | Demonstration |
| 8 | CO-08 | Country standards questions | A service that answers about one country's standards only from stored text, with citations and a date, and declines when unsupported. No screen yet. | Release check |

## 3. Logic and controls

*Provides: The rules the product applies in this area, which an auditor can test against the running system.*

**Table 0063.2. Logic and controls**

| No. | Rule | What the product does |
| --- | --- | --- |
| 1 | Grounded answers | The question service is designed to answer only from the supplied documents and to show its sources. Users must check each answer against them. |
| 2 | Human decision | The assistant drafts. It does not make quality decisions. |
| 3 | Draft marking | Marking a draft approved on screen is not an electronic signature and creates no lasting record. |

## 4. Not yet provided

- Permanent storage of drafts, approvals and activity.
- Electronic signatures.
- Links from deviations and actions to trial records.
- Published measures of answer accuracy.
