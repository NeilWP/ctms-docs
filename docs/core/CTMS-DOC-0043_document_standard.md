---
doc_id: CTMS-DOC-0043
title: "Document standard: tables, diagrams and metadata"
doc_type: standard
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Document standard: tables, diagrams and metadata

## 1. Purpose

The rules every controlled document must meet for its tables and diagrams, and for the metadata that lets a reader or an auditor find them and know what they show. The rules are enforced by a YAML file read by `build/validate_docs.py`, which also runs as the repository build; the same YAML is printed in section 4, and the audit fails if the two differ. A document that breaks a rule is reported as non-compliant with this standard, with the rule code, the item and the problem.

## 2. Scope

Applies to every numbered document (CTMS-DOC) and to the root standard CTMS-STD-001, in every channel and collation. Rules DR-08 to DR-10 apply to documents as a whole; the others apply to each table or diagram.

## 3. Rules

**Table 0043.1. Document rules**

*Provides: The thirteen rules a document must meet, each with a stable code, what it applies to, the requirement and how it is checked.*

| Code | Applies to | Requirement | Checked by |
| --- | --- | --- | --- |
| DR-01 | table | Every table has a leading index column headed "No." or "Code". | collate.py adds the column; the validator checks it |
| DR-02 | table, diagram | Every table and every diagram has a caption directly above it, "Table <doc>.<n>. <title>" or "Figure <doc>.<n>. <title>", in bold. | collate.py adds the caption; the validator checks it |
| DR-03 | table, diagram | The number in the caption equals the item's position in its document, counted separately for tables and diagrams. | collate.py renumbers; the validator checks it |
| DR-04 | table, diagram | Every table and every diagram has a description line, "*Provides: <text>*", directly under its caption. | Written by a person; the validator flags a missing line |
| DR-05 | table, diagram | The description says what the item shows, in 30 to 300 characters, and is written by a person. | The validator checks length, forbidden words and generated text |
| DR-06 | table | Every row of a table has the same number of cells as its header. | The validator |
| DR-07 | index | The index of tables and the index of diagrams each list every table, or every diagram, once, grouped by host page with a link to its section, and are current. | collate.py regenerates; the validator checks |
| DR-08 | document | A numbered document has the frontmatter keys below; the root standard has the root keys. | The validator |
| DR-09 | document | A numbered document has exactly one level-1 heading, equal to its frontmatter title. | The validator |
| DR-10 | document | A document whose feature starts external_, in a channel that holds outside instruments, carries external_ref in its frontmatter. | ctms.py refuses a missing extref; the validator checks it |
| DR-11 | diagram | A diagram is a recognised mermaid type and has no more than 40 nodes, so it stays readable. | The validator |
| DR-12 | document | Every numbered document file is in the register snapshot at the folder the register records, and every active registered document has a file. | The validator, against rules/register_snapshot.yaml |
| DR-13 | document | A document path is docs/<channel>/CTMS-DOC-NNNN_<feature>.md, with an internal or external sub-folder after the channel where the feature has that prefix; channel and feature match the naming convention and the frontmatter channel equals the folder. | The validator, against rules/naming.yaml |

`collate.py` supplies the caption, the number and the index column, but the description line is always written by a person. The layout of an item is: caption, blank line, description line, blank line, then the table or diagram.

## 4. Enforcement YAML

This is the content of `rules/document_standard.yaml`, published from the register tooling (CTMS-STD-001 section 4b). Change the rules by changing this document and the tool's `config/document_standard.yaml` together, then publish; the build fails if the two differ.

```yaml
# Enforcement rules for the document standard CTMS-DOC-0043.
# doc_audit.py reads this file. The same text is embedded in CTMS-DOC-0043 and the audit fails if the two differ.
standard: CTMS-DOC-0043
version: "0.1"
rules:
  DR-01:
    applies: table
    text: "Every table has a leading index column headed \"No.\" or \"Code\"."
    accepted_headers: ["No.", "Code"]
  DR-02:
    applies: table, diagram
    text: "Every table and every diagram has a caption directly above it, \"Table <doc>.<n>. <title>\" or \"Figure <doc>.<n>. <title>\", in bold."
  DR-03:
    applies: table, diagram
    text: "The number in the caption equals the item's position in its document, counted separately for tables and diagrams."
  DR-04:
    applies: table, diagram
    text: "Every table and every diagram has a description line, \"*Provides: <text>*\", directly under its caption."
  DR-05:
    applies: table, diagram
    text: "The description says what the item shows, in 30 to 300 characters, and is written by a person."
    min_chars: 30
    max_chars: 300
    forbidden: ["TODO", "TBD", "(auto)", "EXCEPTION", "FIXME", "lorem"]
  DR-06:
    applies: table
    text: "Every row of a table has the same number of cells as its header."
  DR-07:
    applies: index
    text: "The index of tables (feature table_index) and the index of diagrams (feature diagram_index) each list every table, or every diagram, once, grouped by the page that holds it, with a link to its section, and are current."
    index_features: [table_index, diagram_index]
  DR-08:
    applies: document
    text: "A numbered document has the frontmatter keys below; the root standard has the root keys."
    required: [doc_id, title, doc_type, channel, version, status, owner, created]
    root_required: [doc_id, title, version, status, owner]
    status_pattern: "^(DRAFT|PROPOSED|APPROVED|SUPERSEDED)\\b"
  DR-09:
    applies: document
    text: "A numbered document has exactly one level-1 heading, equal to its frontmatter title."
  DR-10:
    applies: document
    text: "A document whose feature starts external_, in a channel that holds outside instruments, carries external_ref in its frontmatter."
    channels: [compliance]
  DR-11:
    applies: diagram
    text: "A diagram is a recognised mermaid type and has no more than 40 nodes, so it stays readable."
    max_nodes: 40
    types: [Flowchart, Sequence diagram, Class diagram, Entity-relationship diagram, State diagram, Gantt chart]
  DR-12:
    applies: document
    text: "Every numbered document file is in the register snapshot at the folder the register records, and every active registered document has a file."
  DR-13:
    applies: document
    text: "A document path is docs/<channel>/CTMS-DOC-NNNN_<feature>.md, with an internal or external sub-folder after the channel where the feature has that prefix; channel and feature match the naming convention and the frontmatter channel equals the folder."
```

## 5. How the standard is enforced

**Figure 0043.1. Enforcement flow**

*Provides: How a table or diagram is checked from authoring to publication: collation, the audit against this standard, and the block on publishing a non-compliant document.*

```mermaid
flowchart LR
  A["Author writes table or diagram and its Provides line"] --> B["collate.py: index column, caption, number, index"]
  B --> C["doc_audit.py: check every rule in the YAML"]
  C -->|"all compliant"| D["publish_docs.py: check, commit, push"]
  C -->|"non-compliant"| E["Report: rule, item, problem"]
  E --> A
```

## 6. Non-compliance and remediation

1. `python build/validate_docs.py` (or `python doc_audit.py` from the tools) lists each non-compliance as the rule code, the document, the item and the problem.
2. The author fixes the document, never the audit. A rule is changed only by a controlled change to this standard.
3. `publish_docs.py` refuses to publish a new document that is non-compliant, or an out-of-date index, unless told with `--allow-exceptions`, which is recorded in the commit comment. Non-compliances in existing documents do not stop a publish; they are managed in the defect list.
4. Every non-compliance is recorded in the defect list of the documentation repository (section 7), where it is owned, tracked and closed. It is never hidden.

## 7. Defect list

The defect list is the set of GitHub issues in the documentation repository carrying the label `doc-defect`. It is separate from the engineering backlog and from any other project's issue list, and it is the list that can be shared with a prospective client or auditor. `python defect_sync.py` keeps it in step with the audit:

1. Each non-compliance becomes one issue, titled with the rule code, the document and the problem, and labelled `doc-defect` and `rule:<code>`.
2. The issue carries a hidden key built from the rule, document and item, so a repeat run updates the same issue and never opens a duplicate.
3. An issue whose non-compliance no longer appears in the audit is closed with a comment naming the run that found it fixed. If it comes back, the issue is reopened.
4. Issue text states only the standard, the document, the item and the problem. It holds no personal data, credentials or study data.
5. Triage (owner, due date, wontfix with a reason) is done on the issue by a person.

## 8. Open items

- Decide whether the audit should also check that every cross-reference names a document that exists.
- Decide whether descriptions need a second person's review before a document is approved.
