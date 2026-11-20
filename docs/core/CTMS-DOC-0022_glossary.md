---
doc_id: CTMS-DOC-0022
title: "Glossary"
doc_type: standard
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
migrated_from: ""
---

# Glossary

# Glossary

## 1. Purpose

Terms, abbreviations and product names used across the CTMS documents, in one place so an auditor, sponsor or new team member reads each term the same way. Entries are alphabetical and numbered G-001 onward. Numbers are positional in this version: cite a term by its name, and use the number only with the document version. A term not listed here is added by changing this document, through the register tool.

## 2. Terms

**Table 0022.1. Glossary of terms**

| No. | Term | Meaning |
| --- | --- | --- |
| G-001 | ADaM | CDISC Analysis Data Model, the standard shape for analysis datasets. |
| G-002 | AGPL | GNU Affero General Public Licence, a network copyleft licence that applies to software offered over a network. |
| G-003 | Apache 2.0 | A permissive open-source licence requiring notices to be kept. |
| G-004 | API | Application programming interface, the defined way one piece of software calls another. |
| G-005 | Asset | Any registered CTMS object: a feature, function, table, procedure, data file, document or model, identified by a register number. |
| G-006 | Audit trail | Append-only, hash-chained record of who did what, when, and where required why. |
| G-007 | AWS | Amazon Web Services, the planned cloud host for Lambda functions. |
| G-008 | BSD | A family of permissive open-source licences. |
| G-009 | BYOK | Bring your own key: each user supplies their own model provider key for the session, and the platform never stores it. |
| G-010 | CAPA | Corrective and preventive action, the quality process that responds to a deviation. |
| G-011 | CCI | Commercially confidential information, which is redacted before public disclosure. |
| G-012 | CDASH | CDISC Clinical Data Acquisition Standards Harmonization, standard fields for data capture forms. |
| G-013 | CDISC | Clinical Data Interchange Standards Consortium, which publishes CDASH, SDTM, ADaM and controlled terminology. |
| G-014 | CFR | United States Code of Federal Regulations, for example 21 CFR Part 11 on electronic records. |
| G-015 | Channel | A functional area of the platform that groups features, such as study, core, compliance, security or licensing. |
| G-016 | Class A, B, C, D | Data classes in CTMS-DOC-0014: subject data, study confidential, study internal and public reference. |
| G-017 | Clinician | A role: a person who records or reviews subject-level clinical data at a site. |
| G-018 | CTIS | Clinical Trials Information System, the EU portal for clinical trial applications under the Clinical Trials Regulation. |
| G-019 | CTMS | The clinical trial management platform this documentation set governs. |
| G-020 | CTMS-CV-001 | The example study: wearable-guided return-to-play after exercise-related myocarditis (short code RTP-MYO). |
| G-021 | Data Manager | A role: a person who manages data quality, queries and database lock on pseudonymised data. |
| G-022 | DMC | Data Monitoring Committee, the independent group that reviews accumulating safety and efficacy data. |
| G-023 | Dossier | The assembled set of documents submitted to a regulator. |
| G-024 | EMA | European Medicines Agency. |
| G-025 | ePRO | Electronic patient-reported outcome, a questionnaire completed by a subject on a device. |
| G-026 | ETL | Extract, transform, load: a job that moves and reshapes data between stores. |
| G-027 | FDA | United States Food and Drug Administration. |
| G-028 | Frontmatter | The YAML block at the top of a Markdown document holding its number, type, owner and status. |
| G-029 | GAMP 5 | A risk-based approach to validating computerised systems in regulated industries. |
| G-030 | GCP | Good Clinical Practice, the quality standard for conducting trials, set out in ICH E6. |
| G-031 | GLOBALADMIN | A role that holds all other roles. Its use is audited like any other. |
| G-032 | GPL | GNU General Public Licence, a copyleft licence. |
| G-033 | Hash chain | Each audit entry carries a SHA-256 hash that includes the previous entry's hash, so any alteration is detectable. |
| G-034 | ICH | International Council for Harmonisation, which publishes guidelines such as E6(R3) on GCP. |
| G-035 | IMPD | Investigational Medicinal Product Dossier, the quality and non-clinical data on the product under test. |
| G-036 | ISO | International Organization for Standardization. The platform is built to be auditable against ISO management standards. |
| G-037 | JSONL | JSON Lines, one JSON object per line, used for append-only logs. |
| G-038 | Level 1 to 4 | Sensitivity levels: Reference, Internal, Confidential, Restricted. |
| G-039 | LIBRARIAN | A role: the only role that may write to the knowledge base. |
| G-040 | LLM | Large language model, a model that generates text from a prompt. |
| G-041 | LOINC | Logical Observation Identifiers Names and Codes, a code system for measurements and observations. |
| G-042 | M11 | ICH M11, the structured clinical protocol template and exchange format. |
| G-043 | MCP | Model Context Protocol, a standard way for models to call tools and read resources. |
| G-044 | MedDRA | Medical Dictionary for Regulatory Activities, the licensed vocabulary for coding adverse events. |
| G-045 | MIT | A permissive open-source licence. |
| G-046 | MSC | Member State Concerned, an EU country reviewing a CTIS application. |
| G-047 | MSSO | The Maintenance and Support Services Organization that licenses MedDRA. |
| G-048 | MVC | Model-view-controller, the structure used for every feature folder. |
| G-049 | NAS | Network-attached storage, the TrueNAS host used for databases and services. |
| G-050 | Ollama | Software that runs language models locally on the controlled machine. |
| G-051 | PII | Personally identifiable information. |
| G-052 | PMDA | Pharmaceuticals and Medical Devices Agency, the Japanese regulator. |
| G-053 | Prompt gate | A control that checks the data class of a prompt and blocks classes that may not leave the controlled environment. |
| G-054 | Qdrant | The vector database used for retrieval. |
| G-055 | RAG | Retrieval-augmented generation: a model answers using passages retrieved from a store. |
| G-056 | Register | The ctms_registry database that issues numbers and records every asset and its history. |
| G-057 | Researcher | A role: a person who works with analysis datasets and protocol content as granted. |
| G-058 | RFI | Request for information from a regulator, which can stop the review clock. |
| G-059 | SAE | Serious adverse event. |
| G-060 | SBOM | Software bill of materials, a generated list of every software component and its licence. |
| G-061 | SDTM | CDISC Study Data Tabulation Model, the standard shape for submitted tabulation data. |
| G-062 | SITE_ADMIN | A role: administrator of an organisation or site workspace, owner of its naming conventions. |
| G-063 | SOP | Standard operating procedure. |
| G-064 | SSPL | Server Side Public Licence, the licence MongoDB uses; not an OSI open-source licence. |
| G-065 | Subject | A person enrolled in a trial. The platform never uses "patient" except in the term of art patient-reported outcome. |
| G-066 | SUSAR | Suspected unexpected serious adverse reaction, which has strict reporting deadlines. |
| G-067 | TO_VERIFY | Licence status: believed correct but not yet read against the source. |
| G-068 | Trial Admin | A role: administers membership and configuration for a study. |
| G-069 | Trial Manager | A role: oversees study plans, schedules and monitoring. |
| G-070 | Vector store | A database that finds text by meaning, using embeddings. |
| G-071 | VERIFIED | Licence status: read against the licence text with date and reviewer recorded. |
| G-072 | WHO-DD | World Health Organization Drug Dictionary, a licensed vocabulary for coding medications. |
| G-073 | YAML | A human-readable data format; with Markdown it is the source format for CTMS content. |
