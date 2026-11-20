---
doc_id: CTMS-DOC-0023
title: "Internal architecture: components and structure"
doc_type: design
channel: architecture
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Internal architecture: components and structure

## 1. Purpose

What the platform is made of inside the controlled environment, and how the parts depend on one another. The external view (what the platform talks to) is in CTMS-DOC-0025 and CTMS-DOC-0026. Data classes and residency are in CTMS-DOC-0014; the data landscape is in CTMS-DOC-0016. If a diagram and a rule disagree, the rule governs and the diagram is corrected. Items marked "to confirm" are the current working understanding, not decided.

## 2. Components

**Figure 0023.1. Components**

*Provides: The platform's components (front end, services, stores, local AI and tooling) and how they depend on one another.*

```mermaid
flowchart TB
  subgraph UI["Front end (React)"]
    WB["Study Workbench"]
    CMP["Compliance channel"]
    SHELL["Shell: sign-in, navigation, role-aware menus"]
  end

  subgraph SVC["Services"]
    ENG["Engine API (.NET)"]
    GATE["Prompt gate"]
    AUTHZ["Authorisation: roles, study membership, sensitivity"]
    AUDS["Audit writer"]
  end

  subgraph DATA["Stores"]
    REG[("ctms_registry: register and event trail")]
    STUDY[("Study databases (SQL Server)")]
    VEC[("Qdrant: vector store")]
    KB["Knowledge base: Markdown and YAML"]
  end

  subgraph AI["Local AI"]
    OLL["Ollama, localhost only"]
    MODELS["Local models and embeddings"]
  end

  subgraph TOOL["Tooling (local)"]
    CTMS["ctms.py: scaffolding and register"]
    COL["collate.py: tables, index, glossary"]
    PUB["publish_docs.py: documentation publishing"]
  end

  SHELL --> WB
  SHELL --> CMP
  WB --> ENG
  CMP --> ENG
  ENG --> AUTHZ
  ENG --> STUDY
  ENG --> VEC
  ENG --> GATE
  GATE --> OLL
  OLL --> MODELS
  ENG --> AUDS
  AUDS --> REG
  CTMS --> REG
  COL --> KB
  PUB --> KB
  CTMS --> KB
```

**Table 0023.1. Components**

*Provides: The platform's components, with the responsibility, technology and build status of each.*

| No. | Component | Responsibility | Technology | Status |
| --- | --- | --- | --- | --- |
| 1 | Audit writer | Writes every action to the hash-chained trail | .NET, SQL Server | Planned |
| 2 | Authorisation | Role, study membership and sensitivity checks before any read or write | .NET, stored procedures | Planned |
| 3 | collate.py | Numbers and sorts register tables, captions tables, rebuilds the index of tables | Python | Built |
| 4 | ctms.py | Creates, names, numbers and registers every asset | Python, SQL Server | Built |
| 5 | ctms_registry | Issues numbers and holds asset history and event trail | SQL Server 2025 | Built |
| 6 | Engine API | Single entry point for the front end | .NET | Proof of concept (compliance channel) |
| 7 | Knowledge base | Documents and reference content, written only by the librarian role | Markdown, YAML | Built |
| 8 | Ollama and local models | Local inference, no network egress | Ollama | Built (host) |
| 9 | Prompt gate | Checks the data class of each prompt before any model call | .NET | Planned |
| 10 | publish_docs.py | Refreshes collations, checks the register, commits and pushes documentation | Python, git | Built |
| 11 | Qdrant | Retrieval store for reference content | Qdrant | Built (local) |
| 12 | Study databases | Study data, pseudonymised where required | SQL Server | Planned |
| 13 | Study Workbench | Study setup and oversight screens | React | Built (prototype) |

## 3. Layering rules

1. The front end never reads a store directly; it calls the engine API only.
2. Authorisation runs in the engine and in the stored procedures, never only in the front end.
3. Every model call goes through the prompt gate.
4. Only the librarian role writes to the knowledge base.
5. Tooling runs on the controlled host and writes through the register; objects are not created by hand.

## 4. Feature structure

Every feature is a folder with model, view and controller, created by `ctms.py`. Features belong to a channel (a functional area). The channels in use are study, core, compliance, security, licensing and architecture.

**Figure 0023.2. Feature structure**

*Provides: How a channel contains features, how each feature divides into model, view and controller, and how it is registered.*

```mermaid
flowchart LR
  CH["Channel: study, core, compliance"] --> FE["Feature folder"]
  FE --> MO["model: data shapes and access"]
  FE --> VI["view: screens"]
  FE --> CO["controller: behaviour"]
  FE -. "registered as" .-> REG[("CTMS-FEA-NNNN in register")]
```

## 5. Open items

- Confirm which services are separate processes and which are one engine (to confirm).
- Decide where authorisation procedures live relative to the study databases.
- Migrate the Study Workbench onto the feature structure.
