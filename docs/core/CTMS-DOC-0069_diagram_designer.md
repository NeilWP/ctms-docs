---
doc_id: CTMS-DOC-0069
title: "Diagram Designer: create, version and reuse diagrams"
doc_type: design
channel: core
version: "0.1"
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
- Export as SVG, PNG or source text, or copy the picture.
- See which documents use each version.

## 3. The drawing engine

The open source library Mermaid (MIT licence) draws diagrams in the visitor's browser. Hosting serves static files, as today. A diagram is stored as text, so it can be compared, searched and reviewed.

**The limit to accept:** Mermaid lays diagrams out itself. A user cannot drag a box to a chosen position.

| Option | Drag and position | Sequence diagrams | Stored as text | Verdict |
| --- | --- | --- | --- | --- |
| Mermaid with forms | No | Yes | Yes | Recommended |
| A drag canvas such as React Flow | Yes | No, to be built | No | Possible later for flowcharts only |

## 4. Screens

One component, used two ways: on its own page, like the molecule designer, and inside another screen.

- **Diagram Library**: search by title, type, tag, owner and status; cards with a preview.
- **Designer**: forms and source on one side, picture on the other with zoom and fit; on a phone, one under the other.
- **History**: versions, who, when, why, comparison and where used.

## 5. Versions and control

| Rule | Effect |
| --- | --- |
| A draft can be changed by its authors | Each save is recorded |
| An approved version never changes | A change creates the next version |
| A new version needs a reason | The reason shows in history |
| A document holds one named version | It does not change until someone chooses to update it |
| Nothing is deleted | A diagram is withdrawn and stays readable where used |

## 6. Records

| Record | Holds |
| --- | --- |
| Diagram | Code, title, type, owner, tags, withdrawn state |
| Diagram version | Number, source text, status, reason, author, time |
| Diagram use | Which document holds which version |

Objects are created through the register tooling and fully described. Writing goes through stored procedures behind the Node API.

## 7. Joining the document editor

| Part | Contract |
| --- | --- |
| Designer | Opens on a new or named version; returns the saved code and version |
| Viewer | Draws a named version, read only |
| Document block | Stores the diagram code and version, never a loose picture |
| Document export | Writes the stored version into the exported file as a picture |

The document editor can then offer "Insert diagram", "Edit diagram" and "Update to newest version".

## 8. Safety

- Diagrams are drawn in strict mode, so source text cannot run script or add active links.
- No diagram is sent to an outside drawing service.
- The library loads only on pages that show a diagram, so other pages stay as fast.
- Exports use plain text labels so pictures open correctly in office documents.
- A diagram must not carry subject identity.

## 9. Delivery in phases

| Phase | Delivers |
| --- | --- |
| 1 | Designer page, flowchart and sequence, live picture, save, versions, export |
| 2 | Forms for adding items, other diagram types, comparison, approval |
| 3 | Embedding and "where used", with the document editor |

## 10. Decisions needed

1. Accept automatic layout, with no dragging of boxes?
2. Who may approve a version: the author, or a second person?
3. Is the library site wide, or also split by trial?
4. Is export to Word needed in phase 1, beyond SVG and PNG?
