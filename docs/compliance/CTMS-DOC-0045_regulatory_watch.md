---
doc_id: CTMS-DOC-0045
title: "Regulatory watch through Lab_1"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: GLOBALADMIN
created: 2026-11-20
migrated_from: ""
---

# Regulatory watch through Lab_1

## 1. Purpose

This design sets out how CTMS keeps its regulatory knowledge current by subscribing to an external regulatory-watch service, Lab_1 of WMOS Labs, instead of reviewing it by hand each quarter. CTMS is the first customer of that service. The design covers what CTMS asks for, how the results arrive, where they are shown, what is recorded for audit, and what CTMS pays. It describes the interface only; how the service works inside is outside this document.

## 2. Current state

CTMS holds a catalogue of 33 EU, UK and US standards (CTMS-DOC-0006 and the data file CTMS-DFL-0002) and a compliance register with a document for each standard CTMS follows (CTMS-DOC-0027 and the documents 0033 to 0042). The catalogue was compiled on 2026-09-11 and is reviewed by hand, quarterly, or on notice of a change. Nothing tells CTMS when a standard it relies on changes between reviews, and a change can sit unseen for up to three months.

## 3. What CTMS asks for

**Table 0045.1. CTMS's subscription**

*Provides: What CTMS registers for with the regulatory-watch service: its sector, its jurisdictions, and the part of its own catalogue each choice answers to.*

| No. | Choice | Value | Answers to |
| --- | --- | --- | --- |
| 1 | Sector | Clinical trials | The standards in CTMS-DOC-0006 and the compliance documents 0033 to 0042 |
| 2 | Jurisdictions | UK, EU, US | The jurisdictions in the CTMS catalogue |
| 3 | Bodies and documents to watch | Every body the service already holds for the sector, then those CTMS accepts, plus any CTMS adds from its own catalogue | The `body` and `url` fields of each catalogue entry |
| 4 | Monthly spending cap | Set by the CTMS owner | See section 7 |

The service first presents every regulatory body it holds for the sector at no cost. CTMS compares that list with its own 33 entries. A body in the service and not in the catalogue is a candidate for addition. A catalogue entry the service does not hold is the case for a paid search for more, which may find nothing.

## 4. How results arrive

1. CTMS calls the service's versioned API with a credential held on the CTMS server. The credential is never in the browser and never in the React code.
2. CTMS reads the changes, the diary of planned releases and consultation periods, and the version history of each watched document. Reading results costs nothing.
3. Each change names the document, the old and new versions, the date it takes effect, what changed, and how relevant it is to CTMS.
4. CTMS may instead subscribe to events, and then the service sends each new change to a CTMS address. Which of the two CTMS uses is an open decision.
5. Only regulatory material crosses the boundary. CTMS sends no trial data, no subject data and no personal data to the service. If CTMS uploads its own policies or procedures for comparison, those are documents of sensitivity level 2 or lower, chosen one by one by a named person.

## 5. Where CTMS shows it

The results appear in the compliance channel as a new feature, `regulatory_watch`, created through the register tooling and not by hand. It has three views: the changes since the last review, the diary of what is coming and when consultations close, and the history of any watched document with a comparison of two versions.

**Table 0045.2. How a change moves through CTMS**

*Provides: The steps from a change arriving to a recorded decision, who acts at each step, and what is written to the audit trail, so that an auditor can see that no change went unreviewed.*

| No. | Step | Who acts | What is recorded |
| --- | --- | --- | --- |
| 1 | Change received | The system | The change, its source, the version pair and the time received |
| 2 | Linked to CTMS | The system, then a person confirms | The catalogue entry and the compliance document the change affects |
| 3 | Impact assessed | The person responsible for regulatory affairs | Whether CTMS procedures, systems or training are affected, with a reason |
| 4 | Action raised or none needed | The same person | A corrective action in the existing CAPA feature, or a stated reason for none |
| 5 | Closed | The same person, checked by a second | The decision, who made it and when |

Every step writes to the existing compliance audit trail. A change that is not closed within a set number of days is shown as overdue on the compliance home page.

## 6. Keeping the CTMS catalogue current

When a watched document changes, the catalogue entry is updated through a controlled change and its `last_updated` date moves. The quarterly manual review is then replaced by a check that every catalogue entry is watched and every change has been closed. Entries the service cannot watch, such as licensed formularies, stay on the manual review and are marked as such.

## 7. Cost and access

1. The service is paid for in tokens. CTMS is a customer like any other, with its own balance, topped up by the CTMS owner, and no exemption because it is the first customer.
2. CTMS sets a monthly cap and warning steps at 25, 50, 75 and 90 per cent. A paid search for more is run only by a named role and is approved against its quoted price.
3. Reading results, and reviewing changes, costs no tokens.
4. Who may spend tokens, who may view results and who may close a change are roles in the CTMS roles design (CTMS-DOC-0007); the exact roles are to be named when that document is next revised.

## 8. Open items

1. Decide whether CTMS pulls changes by API or receives them as events.
2. Name the CTMS roles for spending tokens, closing a change and approving a paid search.
3. Set the number of days after which an unclosed change is overdue.
4. Confirm the service's licence terms for each body before CTMS relies on its text as evidence in an audit.
5. Decide whether CTMS uploads any of its own policies for comparison.
6. Create the `regulatory_watch` feature through the tooling once the service's interface is stable.
