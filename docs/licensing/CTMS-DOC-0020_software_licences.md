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

| Software | Used for | Licence | Cost | Notes | Status |
|---|---|---|---|---|---|
| Microsoft SQL Server 2025 | Register and study data | Microsoft commercial licence (edition determines terms) | Paid, per edition | Confirm the edition of the local instance; Developer edition is not for production | RESTRICTED |
| Windows 11 Pro | Host OS | Microsoft licence | Paid | Host only | TO_VERIFY |
| Ollama | Local model serving | MIT | Free | Keep notice | TO_VERIFY |
| Qdrant | Vector store | Apache 2.0 | Free (managed cloud is separate) | Local deployment only | TO_VERIFY |
| Apache Superset | Analytics (later) | Apache 2.0 | Free | Not yet deployed | TO_VERIFY |
| TrueNAS CORE | NAS hosting | BSD licences | Free | Infrastructure only | TO_VERIFY |

## 3. Application stack

| Software | Used for | Licence | Notes | Status |
|---|---|---|---|---|
| React and React DOM | Front end | MIT | Version 19 | TO_VERIFY |
| React Router | Routing | MIT | Version 7 | TO_VERIFY |
| js-yaml | Reading YAML in the browser | MIT | | TO_VERIFY |
| Create React App tooling and build dependencies | Build | MIT and others | Replace with a generated bill of materials | TO_VERIFY |
| .NET runtime and ASP.NET | Engine backend | MIT | | TO_VERIFY |
| Python 3.12 | Tooling and analysis | PSF licence | | TO_VERIFY |
| pyodbc | Register access | MIT | | TO_VERIFY |
| PyYAML | YAML | MIT | | TO_VERIFY |
| Jinja2 | Scaffolding templates | BSD 3-clause | | TO_VERIFY |
| PyTorch | Machine learning, later | BSD-style | | TO_VERIFY |
| R | Biostatistics, later | GPL | Copyleft; fine for use, review before distributing R code bundled with the product | RESTRICTED |
| Mermaid | Diagrams in documents | MIT | Rendered by GitHub | TO_VERIFY |

## 4. Hosted services

| Service | Used for | Terms | Notes |
|---|---|---|---|
| GitHub | Documentation repository | GitHub terms of service | Documentation only; code is never pushed |
| Amazon Web Services | Lambda functions and hosting, later | AWS customer agreement | Region undecided (CTMS-STD-001 section 12) |
| Cloudflare Tunnel | Engine API exposure for the proof of concept | Cloudflare terms | Proof of concept only |

## 5. Rules specific to software

1. No AGPL or other network-copyleft component enters the product without legal review.
2. Where R packages are used, each package licence is recorded, not only R itself.
3. The software bill of materials is regenerated at each release and compared with this document. Differences are explained in the release record.
4. Developer-only editions must not be used for production data.

## 6. Open items

- Confirm the SQL Server edition and licence for any production use.
- Choose the software bill of materials tool.
- Decide whether PostgreSQL replaces SQL Server (open decision in CTMS-STD-001 section 12), which would change this register.
