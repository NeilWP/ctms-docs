---
doc_id: CTMS-DOC-0020
title: "External software licences"
doc_type: design
channel: licensing
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# External software licences

## 1. Purpose

Register of external software the platform runs on or ships with. Policy is CTMS-DOC-0017. The list is the working understanding; it is replaced by a generated software bill of materials once the tool is chosen. Status values as in the policy. All entries are TO_VERIFY or RESTRICTED at this version.

## 2. Platform and infrastructure

Databases are listed by what the platform runs or may adopt. Only SQL Server 2025 is in use for the register today; the other database entries are recorded now so that a licence decision exists before any of them is chosen. Which of them enter the platform is an architecture decision, not implied by this list.

**Table 0020.1. Platform and infrastructure**

*Provides: Register of platform and infrastructure software (databases, model server, vector store, analytics, NAS and host operating system), with use, licence, cost, notes and verification status.*

| No. | Software | Used for | Licence | Cost | Notes | Status |
| --- | --- | --- | --- | --- | --- | --- |
| SW-001 | Apache Superset | Analytics (later) | Apache 2.0 | Free | Not yet deployed | TO_VERIFY |
| SW-002 | Microsoft SQL Server 2025 | Register and study data | Microsoft commercial licence (edition determines terms) | Paid, per edition | Confirm the edition of the local instance; Developer edition is not for production | RESTRICTED |
| SW-003 | MongoDB Atlas | Hosted MongoDB, if used | MongoDB cloud terms | Paid | Counts as an external service: residency and data class rules of CTMS-DOC-0014 apply | TO_VERIFY |
| SW-004 | MongoDB Community Server | Document store, if adopted for unstructured study content | Server Side Public Licence (SSPL), not an OSI open-source licence | Free to run | Offering MongoDB as a service to third parties triggers SSPL source-release obligations; legal review before any hosted or multi-tenant use; drivers are separately Apache 2.0 | RESTRICTED |
| SW-005 | Neo4j Community Edition | Graph store, for example for regulatory and subject-relationship graphs | GPL v3 | Free | Copyleft; no role-based access control, no online backup and a single database in the Community edition, which matters for Level 3 and 4 data (CTMS-DOC-0012); review before distributing | RESTRICTED |
| SW-006 | Neo4j Enterprise or Aura | Graph store with access control, if adopted | Neo4j commercial licence or Aura terms | Paid | Required if role-based access to graph data is needed; Aura is an external service under CTMS-DOC-0014 | TO_VERIFY |
| SW-007 | Ollama | Local model serving | MIT | Free | Keep notice | TO_VERIFY |
| SW-008 | PostgreSQL | Alternative relational store (open decision in CTMS-STD-001 section 12); a Postgres instance already exists on the NAS | PostgreSQL Licence (permissive, BSD-style) | Free | Keep copyright notice; extensions carry their own licences, record each | TO_VERIFY |
| SW-009 | Qdrant | Vector store | Apache 2.0 | Free (managed cloud is separate) | Local deployment only | TO_VERIFY |
| SW-010 | SQLite | Embedded local storage, if used by tooling | Public domain | Free | None | TO_VERIFY |
| SW-011 | TrueNAS CORE | NAS hosting | BSD licences | Free | Infrastructure only | TO_VERIFY |
| SW-012 | TrueNAS SCALE | NAS hosting, Linux-based successor to CORE, if adopted | Mixed open-source licences, Debian-based with GPL components; iXsystems terms apply to commercial support | Free; paid support optional | Infrastructure only; the licences of apps and containers run on it are recorded separately; check iXsystems terms if used for production hosting | TO_VERIFY |
| SW-013 | Windows 11 Pro | Host OS | Microsoft licence | Paid | Host only | TO_VERIFY |

## 3. Application stack

**Table 0020.2. Application stack**

*Provides: Register of application stack software (front end, back end, languages and libraries), with use, licence, notes and verification status.*

| No. | Software | Used for | Licence | Notes | Status |
| --- | --- | --- | --- | --- | --- |
| SW-014 | .NET runtime and ASP.NET | Engine backend | MIT |  | TO_VERIFY |
| SW-015 | Create React App tooling and build dependencies | Build | MIT and others | Replace with a generated bill of materials | TO_VERIFY |
| SW-016 | Jinja2 | Scaffolding templates | BSD 3-clause |  | TO_VERIFY |
| SW-017 | js-yaml | Reading YAML in the browser | MIT |  | TO_VERIFY |
| SW-018 | Mermaid | Diagrams in documents | MIT | Rendered by GitHub | TO_VERIFY |
| SW-019 | pyodbc | Register access | MIT |  | TO_VERIFY |
| SW-020 | Python 3.12 | Tooling and analysis | PSF licence |  | TO_VERIFY |
| SW-021 | PyTorch | Machine learning, later | BSD-style |  | TO_VERIFY |
| SW-022 | PyYAML | YAML | MIT |  | TO_VERIFY |
| SW-023 | R | Biostatistics, later | GPL | Copyleft; fine for use, review before distributing R code bundled with the product | RESTRICTED |
| SW-024 | React and React DOM | Front end | MIT | Version 19 | TO_VERIFY |
| SW-025 | React Router | Routing | MIT | Version 7 | TO_VERIFY |
| SW-026 | Rust toolchain (rustc, cargo, standard library) | Systems components and command-line tools, if adopted | MIT or Apache 2.0, at the user's option | Each crate carries its own licence; record them from a generated list (for example cargo-license or cargo-deny), and watch for copyleft crates | TO_VERIFY |

## 4. Hosted services

**Table 0020.3. Hosted services**

*Provides: Register of hosted services the platform uses or plans to use, with use, terms and notes.*

| No. | Service | Used for | Terms | Notes |
| --- | --- | --- | --- | --- |
| SW-027 | Amazon Web Services | Lambda functions and hosting, later | AWS customer agreement | Region undecided (CTMS-STD-001 section 12) |
| SW-028 | Cloudflare Tunnel | Engine API exposure for the proof of concept | Cloudflare terms | Proof of concept only |
| SW-029 | GitHub | Documentation repository | GitHub terms of service | Documentation only; code is never pushed |

## 5. Rules specific to software

1. No AGPL or other network-copyleft component enters the product without legal review.
2. Where R packages are used, each package licence is recorded, not only R itself.
3. The software bill of materials is regenerated at each release and compared with this document. Differences are explained in the release record.
4. Developer-only editions must not be used for production data.

## 6. Open items

- Confirm the SQL Server edition and licence for any production use.
- Choose the software bill of materials tool. Rust crates need their own source, for example cargo-deny.
- Rust is not yet in the language decision of CTMS-DOC-0002 (Python, R, T-SQL, JavaScript, PowerShell). Record where Rust may be used and add it there.
- Decide whether PostgreSQL replaces SQL Server (open decision in CTMS-STD-001 section 12), which would change this register.
- Decide whether the NAS stays on TrueNAS CORE or moves to TrueNAS SCALE; CORE is the BSD line and SCALE the Linux line, and the choice changes the licence mix and the support position.
- Decide whether MongoDB and Neo4j are adopted at all. If MongoDB is hosted for other organisations, take legal advice on SSPL. If graph data holds anything above Level 2, Neo4j Community cannot enforce role access and Enterprise or another store is needed.
- Confirm which vector, cache and search stores beyond Qdrant are wanted (for example Redis or OpenSearch) and add them.
