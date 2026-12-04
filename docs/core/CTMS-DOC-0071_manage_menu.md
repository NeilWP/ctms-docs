---
doc_id: CTMS-DOC-0071
title: "Manage Menu Order and Controlled Substances"
doc_type: design
channel: core
version: "0.2"
status: DRAFT
owner: GLOBALADMIN
created: 2026-12-04
migrated_from: ""
---

# Manage Menu Order and Controlled Substances

## 1. Purpose and status

Suggestions for ordering the Manage menu by the work each role does, and for restricting and watching controlled substances. **The menu order in section 2 was accepted and built on 2026-12-04; controlled substances are not built.**

## 2. Suggested menu: three tiers

**Table 0071.1. Suggested menu: three tiers**

| No. | Tier | Entry | Holds | Main roles |
| --- | --- | --- | --- | --- |
| 1 | Run the trial | Trials | Trials, tasks and plan | Trial manager, trial administrator |
| 2 | Run the trial | Library | Knowledge base, sources, standards, templates, diagrams | Librarian |
| 3 | Run the trial | Participants | Subjects Manager, consent, eligibility, population | Clinician, trial administrator |
| 4 | Run the trial | Rules | Rules, assignments, rule explorer | Rule manager |
| 5 | Run the trial | Tests | Questionnaires, questions database, formulas, assigning and completing tests | Clinician, researcher |
| 6 | Run the trial | Quality | Deviations, corrective actions, audit trail, system validation | Quality manager |
| 7 | Science and materials | Data | Data sets, data standards, analytics | Data manager, researcher |
| 8 | Science and materials | Chemistry and biology | Molecules, periodic table, protein, sequence, genome and pathway viewers | Researcher |
| 9 | Science and materials | Formulary and materials | Products, materials, physical items, stock | Pharmacist, researcher |
| 10 | Administration | Access and licensing | People, roles, licences, computing cost | Site administrator |

- The first tier is the Manage bar. The other two sit behind a divider, shown only to people who hold a role there.
- The present entries "Test", "Quality Assurance", "Analytics", "Physicals" and "Materials" fold into the rows above.

## 3. Controlled substances

Treat "controlled" as a property of a substance that follows it wherever it is used, not as a menu item.

**Table 0071.2. Controlled substances**

| No. | Part | Suggestion |
| --- | --- | --- |
| 1 | Register of controls | Each listed substance, the list it is on, the schedule, the country, the effective dates and the source held in the knowledge base |
| 2 | Lists to start with | The UN drug conventions, the United Kingdom misuse of drugs schedules, the United States controlled substance schedules, the sporting prohibited list where relevant |
| 3 | Recognition | Match on the structure key already held for each molecule, then on names and synonyms; salts and close forms go to a person to judge |
| 4 | Restriction | Seeing, drawing, adding to a formulation and ordering each need a clearance for that schedule, and a site licence where the law requires one |
| 5 | Custody | Receipt, storage, issue, use, return and destruction recorded by batch and quantity, with a second person as witness |
| 6 | Monitoring | A check whenever a substance appears: formulary, trial product, a participant's other medicines, a test result |
| 7 | Alert | A task for the controlled substance officer, shown in the task count, with the trial and where it appeared |
| 8 | Evidence | Every look, change and decision recorded; nothing deleted |

The server enforces each restriction; hiding a button is not a control. Which lists and licences apply must be confirmed by a qualified person for each country.

## 4. Roles to add

- Controlled substance officer: owns the register, clearances and alerts.
- Pharmacist or custodian: holds and issues stock.
- Quality manager: if not already held as a role.

## 5. Suggested order of work

1. Re-order the menu.
2. Controlled substance register and flags on molecules and formulations.
3. Clearances and restrictions.
4. Monitoring and alerts, using the rules manager and task manager.
5. Custody records.

## 6. Decisions needed

1. Accept the six first tier entries in the order shown? **Accepted 2026-12-04.**
2. Do chemistry and biology share one entry?
3. Which countries do the first trials run in?
4. Will the system record physical stock, or only watch for appearances?
