---
doc_id: CTMS-DOC-0068
title: "Rules Manager: rules a machine applies and a person reads"
doc_type: design
channel: compliance
version: "0.4"
status: DRAFT
owner: TRIAL_ADMIN
created: 2026-12-04
migrated_from: ""
---

# Rules Manager: rules a machine applies and a person reads

## 1. Purpose and status

The Rules Manager holds each rule once, in a form a machine applies and a person reads. It serves the whole site: a rule may govern one function or many. **Released 4 December 2026; end-to-end verification while signed in is outstanding. The first eight rules were drafted by an AI agent and approved by the owner's instruction, without independent or regulatory review. No governed function exists yet to enforce a rule.** Its first rules are those of the Subjects Manager (CTMS-DOC-0067, section 2).

## 2. One definition, two views

The structured definition is the only source. The readable text is generated from it, so the two cannot drift apart.

**Figure 0068.1. From definition to use**

*Provides: How one rule definition produces both the readable rule and the enforced decision.*

```mermaid
flowchart LR
  D["Rule definition (YAML)"] --> T["Tests on examples"]
  T --> A["Second person approves"]
  A --> H["Readable rule, generated"]
  A --> E["Rule engine decides"]
  E --> L["Decision log"]
```

### Rules and what they govern form a graph

A rule is a node, a governed function is a node, and an assignment is an edge between them. An edge records who assigned it, when and why. Removing an assignment closes the edge; it is never deleted.

**Figure 0068.2. Rule graph**

*Provides: How rules connect to the functions they govern, one rule to many functions and one function to many rules.*

```mermaid
flowchart LR
  R1(("SUB-001 Consent first")) -- governs --> F1["Consent record"]
  R1 -- governs --> F2["Eligibility assessment"]
  R7(("SUB-007 Full audit")) -- governs --> F1
  R7 -- governs --> F2
```

### Sources, knowledge gaps and tasks

Each regulation, guideline or internal document a rule addresses is also a node, joined to the rule. Where the knowledge base holds no approved version, a task is raised for the Librarian in a site-wide task list. An icon in the top bar carries the number of tasks waiting, up to three digits. The task closes itself once an approved version is held, or a person closes it and says why. There is not yet a screen for adding a source to the knowledge base.

## 3. Example

**What the machine applies**

```yaml
id: SUB-001
version: 1
status: draft
title: Consent before any study procedure
severity: block
applies_to: study_procedure.record
require:
  any:
    - exists: consent
      where:
        - [consent.subject, equals, procedure.subject]
        - [consent.signed_at, at_or_before, procedure.performed_at]
        - [consent.withdrawn_at, empty_or_after, procedure.performed_at]
    - all:
        - [procedure.emergency_route, equals, true]
        - [protocol.emergency_route_approved, equals, true]
on_missing_data: block
message: Record valid consent before this procedure.
sources: ["ICH E6(R3)", "EU CTR 536/2014 Art. 29 and 35"]
tests:
  - {case: consent signed the day before, expect: pass}
  - {case: consent signed an hour after, expect: block}
  - {case: no consent recorded, expect: block}
```

**What the person reads**

> **SUB-001, version 1 (draft). Consent before any study procedure. Blocks.**
> A study procedure can be recorded only if this subject signed consent at or before the time it was performed and had not withdrawn it by then, or if the emergency route was used and the protocol approves it. If information is missing, the record is refused.

## 4. How the first rules can be enforced

Not every rule can be decided by a formula, and the Rules Manager says which is which.

**Table 0068.1. Enforcement of the Subjects Manager rules**

*Provides: For each rule of CTMS-DOC-0067, whether a machine decides it, the design of the platform guarantees it, or a person must attest to it.*

| No. | Rule | Enforced by | Limit |
| --- | --- | --- | --- |
| 1 | Consent first | Rule engine | Relies on honest dates; source verification still needed |
| 2 | Identity held apart | Platform design and access control, tested | Cannot be switched on by a rule |
| 3 | No eligibility waiver | Rule engine | Judging the evidence for a criterion stays with the investigator |
| 4 | Approved material only | Rule engine | A person records the ethics approval |
| 5 | Withdrawal immediate | Rule engine | A person records the withdrawal and its scope |
| 6 | Blinding | Access control, tested | A person must judge whether free text reveals an arm |
| 7 | Full audit | Database design, tested | Not adjustable |
| 8 | No external models | Network and prompt controls, tested | Evidence is reviewed periodically |

## 5. What the user does

**Table 0068.2. Capabilities**

*Provides: The screens and actions of the Rules Manager.*

| No. | Capability | What the user does |
| --- | --- | --- |
| 1 | Catalogue | Finds rules by area, severity, source and status |
| 2 | Readable view | Reads, prints and compares versions |
| 3 | Builder | Composes a rule from approved fields and operators, with no program code |
| 4 | Test bench | Runs examples and sees which condition decided |
| 5 | Approval | A second person approves; the author cannot |
| 6 | Trial binding | Sees which versions apply to a trial and from when |
| 7 | Decision log | Sees each decision, the rule version and the facts used |

## 6. Controls

**Table 0068.3. Controls**

*Provides: The safeguards on the rules themselves.*

| No. | Control |
| --- | --- |
| 1 | An approved version is never edited; a change is a new version with a reason |
| 2 | A rule cannot be approved unless its tests pass, including at least one refusal |
| 3 | Only a fixed set of operators is allowed; a rule cannot run code |
| 4 | A blocking rule that cannot be evaluated refuses the action |
| 5 | Core protections cannot be weakened or disabled by a trial; a trial may only add stricter rules |
| 6 | The server decides; the screen only explains |
| 7 | Artificial intelligence may draft a rule but never approves or decides one |

## 7. Audit evidence

Every save, approval, retirement, assignment and removal is added to a history in which each entry carries a fingerprint of the one before. A check reports altered entries, versions or assignments. Removal of the newest entries can be detected only if the latest fingerprint is also kept outside the system; a person with full control of the database is not otherwise prevented.

## 8. Decisions needed

1. Naming the second Rule Manager: the author of a rule cannot approve it.
2. Where the latest history fingerprint is kept outside the system.
3. Review of each rule against its sources by a regulatory adviser.
