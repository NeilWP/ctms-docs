---
doc_id: CTMS-DOC-0024
title: "Internal architecture: data, deployment and control flow"
doc_type: design
channel: architecture
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Internal architecture: data, deployment and control flow

## 1. Purpose

How data and requests move inside the controlled environment, where each part runs, and how a change travels from creation to published record. Companion to CTMS-DOC-0023. External connections are in CTMS-DOC-0025 and CTMS-DOC-0026.

## 2. Request and audit flow

**Figure 0024.1. Request and audit flow**

*Provides: The path of a request from user through the engine and authorisation to the study database, with an audit entry for both permitted and denied requests.*

```mermaid
sequenceDiagram
  participant U as User or agent
  participant A as Front end
  participant E as Engine API
  participant Z as Authorisation
  participant D as Study database
  participant T as Audit trail

  U->>A: action
  A->>E: request with identity
  E->>Z: role, study membership, sensitivity
  alt allowed
    Z-->>E: permit
    E->>D: read or write
    D-->>E: result
    E->>T: append entry (who, what, when, why)
    E-->>A: result
  else denied
    Z-->>E: deny
    E->>T: append denial
    E-->>A: refusal
  end
  A-->>U: response
```

## 3. Hosts and network

**Figure 0024.2. Hosts and network**

*Provides: Where each part runs: the controlled desktop, the NAS and the hosted proof of concept, and how they connect.*

```mermaid
flowchart TB
  subgraph DESK["Controlled desktop (Windows 11 Pro)"]
    SQL[("SQL Server 2025, instance CORE_2025")]
    OLL["Ollama, 127.0.0.1 only"]
    TL["Tooling: ctms.py, collate.py, publish_docs.py"]
    ENG["Engine API"]
    FE["Front end, development server"]
  end

  subgraph NAS["NAS host (TrueNAS)"]
    QD[("Qdrant")]
    PG[("Databases and services, to confirm")]
  end

  subgraph WEB["Hosted proof of concept"]
    MS[("Hosted SQL Server database for the proof of concept")]
    TUN["Tunnel exposing the engine API"]
  end

  FE --> ENG
  ENG --> SQL
  ENG --> OLL
  ENG --> QD
  TL --> SQL
  ENG -. "proof of concept only" .-> TUN
  TUN -.-> MS
```

**Table 0024.1. Hosts**

*Provides: The hosts the platform runs on, what runs on each, where each can be reached from and notes.*

| No. | Host | Runs | Reachable from | Notes |
| --- | --- | --- | --- | --- |
| 1 | Controlled desktop | Engine API, SQL Server register, Ollama, tooling, front end | The desktop only | Ollama listens on localhost only, so nothing else can reach it |
| 2 | Hosted proof of concept | Proof-of-concept database and tunnel | Public, through the tunnel | Proof of concept only; no Class A or B data |
| 3 | NAS | Qdrant and other services | Local network | Not for subject data until the residency rules in CTMS-DOC-0014 are met |

## 4. Change and publication flow

**Figure 0024.3. Change and publication flow**

*Provides: How a change moves from creation through numbering, collation and checking to publication, with code kept local and documents pushed.*

```mermaid
flowchart LR
  A["Author or agent"] --> N["ctms.py new: number, name, scaffold"]
  N --> R[("Register")]
  N --> F["File in repository"]
  F --> C["collate.py: number tables, rebuild index"]
  C --> K["ctms.py check"]
  K -->|passes| P["publish_docs.py: standard comment, commit"]
  K -->|fails| X["Stop: nothing committed"]
  P --> L["Code: local git only"]
  P --> G["Documentation: pushed to the docs repository"]
```

## 5. Rules

1. Code is committed to local git only; only Markdown documentation is pushed.
2. A change that fails the register check is not committed.
3. Every request, permitted or denied, leaves an audit entry.
4. The proof-of-concept host holds no Class A or B data.

## 6. Open items

- Decide the production host, region and identity provider (CTMS-STD-001 section 12).
- Confirm what runs on the NAS beyond the vector store.
