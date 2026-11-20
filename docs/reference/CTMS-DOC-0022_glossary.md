---
doc_id: CTMS-DOC-0022
title: "Glossary"
doc_type: standard
channel: reference
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
migrated_from: ""
---

# Glossary

## 1. Purpose

Terms, abbreviations and product names used across the CTMS documents, in one place so an auditor, sponsor or new team member reads each term the same way. Entries are grouped by first letter, in alphabetical order, with a jump bar at the head of the terms and a link back to the top after each letter. A term is cited by its name. To add a term, write one line in the form `- **Term**: meaning` anywhere under the terms heading; `collate.py` sorts it into its letter. The same terms are published as the data file `public/data/reference/glossary/terms.yaml` (CTMS-DFL-0005), which the platform reads to show a term's meaning to users; it is generated from this document and never edited by hand.

## 2. Terms

Jump to a letter: [0-9](#0-9) · [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [V](#v) · [W](#w) · [Y](#y)

### 0-9

- **21 CFR Part 11**: United States rule on electronic records and electronic signatures.

[Back to top](#glossary)

### A

- **ADaM**: CDISC Analysis Data Model, the standard shape for analysis datasets.
- **AGPL**: GNU Affero General Public Licence, a network copyleft licence that applies to software offered over a network.
- **Apache 2.0**: A permissive open-source licence requiring notices to be kept.
- **API**: Application programming interface, the defined way one piece of software calls another.
- **Asset**: Any registered CTMS object: a feature, function, table, procedure, data file, document or model, identified by a register number.
- **Atom**: In the formula dictionary, a single, indivisible symbol: one Unicode character such as a Greek letter, a digit, an operator or a bracket. Every atom has a unique code point. Atoms carry no meaning of their own; meaning belongs to the compounds built from them.
- **Audit trail**: Append-only, hash-chained record of who did what, when, and where required why.
- **AWS**: Amazon Web Services, the planned cloud host for Lambda functions.

[Back to top](#glossary)

### B

- **Bring your own licence**: The model in which a customer imports licensed statistical content under their own licence, attested in the License Manager and stored only in their own installation.
- **BSD**: A family of permissive open-source licences.
- **BYOK**: Bring your own key: each user supplies their own model provider key for the session, and the platform never stores it.

[Back to top](#glossary)

### C

- **CAPA**: Corrective and preventive action, the quality process that responds to a deviation.
- **Card Row**: The reusable control that shows data-driven cards, never more than five across, paged with a slide.
- **CCI**: Commercially confidential information, which is redacted before public disclosure.
- **CDASH**: CDISC Clinical Data Acquisition Standards Harmonization, standard fields for data capture forms.
- **CDISC**: Clinical Data Interchange Standards Consortium, which publishes CDASH, SDTM, ADaM and controlled terminology.
- **CFR**: United States Code of Federal Regulations, for example 21 CFR Part 11 on electronic records.
- **Channel**: A functional area of the platform that groups features, such as study, core, compliance, security or licensing.
- **Check-only rule**: The rule that external references such as ISO 3534-1, OpenMath and the NIST e-Handbook are used only to check CTMS entries, never copied from, so no licence obligation arises.
- **Class A, B, C, D**: Data classes in CTMS-DOC-0014: subject data, study confidential, study internal and public reference.
- **Clinician**: A role: a person who records or reviews subject-level clinical data at a site.
- **Collation**: A set of controlled documents on one subject held in one channel folder, optionally split into internal and external halves.
- **Compound**: In the formula dictionary, an element defined as an arrangement of atoms, slots, text and layouts, for example the normal distribution or a standard error. Every compound can be taken apart into atoms.
- **Control code**: A stable two-letter, two-digit code for an internal control, such as DM-04, never reused or renumbered.
- **CTIS**: Clinical Trials Information System, the EU portal for clinical trial applications under the Clinical Trials Regulation.
- **CTMS**: The clinical trial management platform this documentation set governs.
- **CTMS-CV-001**: The example study: wearable-guided return-to-play after exercise-related myocarditis (short code RTP-MYO).

[Back to top](#glossary)

### D

- **Data element**: A score or item that analysis can use, with a stable id, a kind of measure and a range. Listed under each questionnaire in the questionnaire register, with elements from the trial design (arm, visit, subject).
- **Data Manager**: A role: a person who manages data quality, queries and database lock on pseudonymised data.
- **Division**: A part of the security matrix such as Trials, Data or Quality Assurance. Roles and capabilities are held within a division, and the Manage menu shows a manager when the person holds anything in its division.
- **DMC**: Data Monitoring Committee, the independent group that reviews accumulating safety and efficacy data.
- **Dossier**: The assembled set of documents submitted to a regulator.
- **DPIA**: Data protection impact assessment, required by GDPR for high-risk processing.

[Back to top](#glossary)

### E

- **EMA**: European Medicines Agency.
- **ePRO**: Electronic patient-reported outcome, a questionnaire completed by a subject on a device.
- **ETL**: Extract, transform, load: a job that moves and reshapes data between stores.
- **External reference**: The official identifier of an outside body's instrument, held in the frontmatter of an external document and set with the register tool.

[Back to top](#glossary)

### F

- **FDA**: United States Food and Drug Administration.
- **Formula element**: Any entry in the formula dictionary: an atom, a layout or a compound.
- **Frontmatter**: The YAML block at the top of a Markdown document holding its number, type, owner and status.

[Back to top](#glossary)

### G

- **GAMP 5**: A risk-based approach to validating computerised systems in regulated industries.
- **GCP**: Good Clinical Practice, the quality standard for conducting trials, set out in ICH E6.
- **GDPR**: General Data Protection Regulation, Regulation (EU) 2016/679.
- **GLOBALADMIN**: A role that holds all other roles. Its use is audited like any other.
- **GPL**: GNU General Public Licence, a copyleft licence.

[Back to top](#glossary)

### H

- **Hash chain**: Each audit entry carries a SHA-256 hash that includes the previous entry's hash, so any alteration is detectable.

[Back to top](#glossary)

### I

- **ICH**: International Council for Harmonisation, which publishes guidelines such as E6(R3) on GCP.
- **IMPD**: Investigational Medicinal Product Dossier, the quality and non-clinical data on the product under test.
- **Input rule**: A rule an input of a method commands, such as the kind of measure it accepts, the number of levels, a minimum number of subjects, or that it covers the same subjects as another input. Checked as data is assigned, and again when the data arrives.
- **ISO**: International Organization for Standardization. The platform is built to be auditable against ISO management standards.

[Back to top](#glossary)

### J

- **JSONL**: JSON Lines, one JSON object per line, used for append-only logs.

[Back to top](#glossary)

### L

- **Layout**: In the formula dictionary, a rule for arranging parts, such as superscript, subscript, fraction, root, over-mark, big operator with limits and stack.
- **Level 1 to 4**: Sensitivity levels: Reference, Internal, Confidential, Restricted.
- **LIBRARIAN**: A role: the only role that may write to the knowledge base.
- **Licence register**: The sealed list of every external licence CTMS depends on, with each one's verification status, shown in the License Manager.
- **LLM**: Large language model, a model that generates text from a prompt.
- **LOINC**: Logical Observation Identifiers Names and Codes, a code system for measurements and observations.

[Back to top](#glossary)

### M

- **M11**: ICH M11, the structured clinical protocol template and exchange format.
- **MCP**: Model Context Protocol, a standard way for models to call tools and read resources.
- **MedDRA**: Medical Dictionary for Regulatory Activities, the licensed vocabulary for coding adverse events.
- **Method**: In the formula dictionary, a statistical test or procedure built from compounds. It names its inputs and the rules they command, its assumptions, its steps, its outputs, its decision rule and its code for each statistical package.
- **MIT**: A permissive open-source licence.
- **MSC**: Member State Concerned, an EU country reviewing a CTIS application.
- **MSSO**: The Maintenance and Support Services Organization that licenses MedDRA.
- **MVC**: Model-view-controller, the structure used for every feature folder.

[Back to top](#glossary)

### N

- **NAS**: Network-attached storage, the TrueNAS host used for databases and services.

[Back to top](#glossary)

### O

- **Ollama**: Software that runs language models locally on the controlled machine.

[Back to top](#glossary)

### P

- **PII**: Personally identifiable information.
- **PMDA**: Pharmaceuticals and Medical Devices Agency, the Japanese regulator.
- **Prompt gate**: A control that checks the data class of a prompt and blocks classes that may not leave the controlled environment.

[Back to top](#glossary)

### Q

- **Qdrant**: The vector database used for retrieval.

[Back to top](#glossary)

### R

- **RAG**: Retrieval-augmented generation: a model answers using passages retrieved from a store.
- **Register**: The ctms_registry database that issues numbers and records every asset and its history.
- **Researcher**: A role: a person who works with analysis datasets and protocol content as granted.
- **RFI**: Request for information from a regulator, which can stop the review clock.

[Back to top](#glossary)

### S

- **SAE**: Serious adverse event.
- **SBOM**: Software bill of materials, a generated list of every software component and its licence.
- **SDTM**: CDISC Study Data Tabulation Model, the standard shape for submitted tabulation data.
- **Seal**: A recorded fingerprint (SHA-256) of a register or dictionary file, with a log of who changed it, when and why. The build fails if the file does not match its seal, so a quiet change cannot ship.
- **SITE_ADMIN**: A role: administrator of an organisation or site workspace, owner of its naming conventions.
- **Slide Out Row**: The reusable table control in which a master row opens to show child rows beneath it, opened by an icon or a tap on the row.
- **Slot**: A named place in a compound that takes a value or an expression, with a type, for example the mean and variance of a normal distribution.
- **SOP**: Standard operating procedure.
- **SSPL**: Server Side Public Licence, the licence MongoDB uses; not an OSI open-source licence.
- **Subject**: A person enrolled in a trial. The platform never uses "patient" except in the term of art patient-reported outcome.
- **SUSAR**: Suspected unexpected serious adverse reaction, which has strict reporting deadlines.
- **Symbol Dictionary**: The read-only page, and the sealed data behind it, that lists every atom, layout and compound a formula is built from and how each is written in R, Python, SAS, SPSS, Stata and SQL.

[Back to top](#glossary)

### T

- **TO_VERIFY**: Licence status: believed correct but not yet read against the source.
- **Trial Admin**: A role: administers membership and configuration for a study.
- **Trial Manager**: A role: oversees study plans, schedules and monitoring.

[Back to top](#glossary)

### V

- **Vector store**: A database that finds text by meaning, using embeddings.
- **VERIFIED**: Licence status: read against the licence text with date and reviewer recorded.

[Back to top](#glossary)

### W

- **WHO-DD**: World Health Organization Drug Dictionary, a licensed vocabulary for coding medications.

[Back to top](#glossary)

### Y

- **YAML**: A human-readable data format; with Markdown it is the source format for CTMS content.

[Back to top](#glossary)
