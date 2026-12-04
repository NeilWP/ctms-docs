---
doc_id: CTMS-DOC-0069
title: "Diagram Designer: create, version and reuse diagrams"
doc_type: design
channel: core
version: "0.2"
status: DRAFT
owner: SITE_ADMIN
created: 2026-12-04
migrated_from: ""
---

# Diagram Designer: create, version and reuse diagrams

## 1. Purpose and status

People create flow, sequence and other diagrams, save and version them, export them, and place them in other documents. This is a proposal: **every capability here is Planned. Nothing is built.** The rich text document editor is a separate design, not yet written; section 7 fixes only how diagrams plug into it.

## 2. What the user can do

- Create a diagram from a starter: flowchart, sequence, state, entity relationship, Gantt, timeline or class.
- Edit it beside a live picture, with errors shown against the line that caused them.
- Add steps, participants, messages and links from forms, without learning the notation.
- Save a draft, approve a version, and start a new version from any earlier one.
- Compare two versions as pictures and as text.
- Export as Word, RTF, OpenDocument, SVG, PNG or source text, or copy the picture.
- Associate a diagram with more than one trial, each trial holding its own version.
- See which documents use each version.

## 3. The drawing engine

The open source library Mermaid (MIT licence) draws diagrams in the visitor's browser. Hosting serves static files, as today. A diagram is stored as text, so it can be compared, searched and reviewed.

**Agreed:** Mermaid lays diagrams out itself. A user cannot drag a box to a chosen position.

**Table 0069.1. The drawing engine**

| No. | Option | Drag and position | Sequence diagrams | Stored as text | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | Mermaid with forms | No | Yes | Yes | Agreed |
| 2 | A drag canvas such as React Flow | Yes | No, to be built | No | Possible later for flowcharts only |

## 4. Screens

One component, used two ways: on its own page, like the molecule designer, and inside another screen.

- **Diagram Library**: search by trial, title, type, tag, owner and status; cards with a preview.
- **Designer**: forms and source on one side, picture on the other with zoom and fit; on a phone, one under the other.
- **History**: versions, who, when, why, comparison and where used.

## 5. Trials, versions and control

A diagram is always used as a trial's own version. One diagram can be associated with many trials; adding a trial copies a chosen version, and later changes in one trial do not touch the others.

**Table 0069.2. Trials, versions and control**

| No. | Rule | Effect |
| --- | --- | --- |
| 1 | Each trial has its own run of versions | The history shows which trial and version each was copied from |
| 2 | A draft can be changed by its authors | Each save is recorded |
| 3 | The author may approve their own diagram | Independent review happens when the document containing it is approved |
| 4 | An approved version never changes | A change creates the next version for that trial |
| 5 | A new version needs a reason | The reason shows in history |
| 6 | A document holds one named version of its own trial | It does not change until someone chooses to update it |
| 7 | Nothing is deleted | A diagram is withdrawn and stays readable where used |

Document approval by a second person, to the regulatory standard, is a later design.

## 6. Records

**Table 0069.3. Records**

| No. | Record | Holds |
| --- | --- | --- |
| 1 | Diagram | Code, title, type, owner, tags, withdrawn state |
| 2 | Trial diagram | The link between a diagram and a trial, and the version it was copied from |
| 3 | Diagram version | Trial diagram, number, source text, status, reason, author, approval, time |
| 4 | Diagram use | Which document holds which version |

Objects are created through the register tooling and fully described. Writing goes through stored procedures behind the Node API.

## 7. Joining the document editor

**Table 0069.4. Joining the document editor**

| No. | Part | Contract |
| --- | --- | --- |
| 1 | Designer | Opens on a new or named version; returns the saved code and version |
| 2 | Viewer | Draws a named version, read only |
| 3 | Document block | Stores the diagram code and version, never a loose picture |
| 4 | Document export | Writes the stored version into the exported file as a picture |

The document editor can then offer "Insert diagram", "Edit diagram" and "Update to newest version".

## 8. Export

Exports are made in the browser. Each carries the title, trial, version, status and date.

**Table 0069.5. Export**

| No. | Format | Opens in |
| --- | --- | --- |
| 1 | Word (docx) | Microsoft Word, Apple Pages, LibreOffice |
| 2 | RTF | Word, Apple TextEdit, LibreOffice |
| 3 | OpenDocument (odt) | OpenOffice, LibreOffice, Word |
| 4 | SVG and PNG | Pictures for any other use |
| 5 | Source text | The diagram notation |

Inside a document file the diagram is a picture; it is edited in the designer. A version not yet approved is marked as a draft on the export.

## 9. Safety

- Diagrams are drawn in strict mode, so source text cannot run script or add active links.
- No diagram is sent to an outside drawing or conversion service.
- The library loads only on pages that show a diagram, so other pages stay as fast.
- Exports use plain text labels so pictures open correctly in office documents.
- A diagram must not carry subject identity.

## 10. Delivery in phases

**Table 0069.6. Delivery in phases**

| No. | Phase | Delivers |
| --- | --- | --- |
| 1 | 1 | Designer page, flowchart and sequence, live picture, trial versions, author approval, all exports |
| 2 | 2 | Forms for adding items, other diagram types, comparison |
| 3 | 3 | Embedding and "where used", with the document editor |

## 11. Decisions

**Table 0069.7. Decisions**

| No. | Question | Decision |
| --- | --- | --- |
| 1 | Layout | Automatic; no dragging |
| 2 | Approval | The author approves; independent review comes with document approval |
| 3 | Scope | Trial specific versions; one diagram can serve many trials |
| 4 | Export | Word, RTF and OpenDocument, as well as pictures and source |
