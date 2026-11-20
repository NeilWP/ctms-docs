---
doc_id: CTMS-DOC-0016
title: "Data landscape diagrams"
doc_type: design
channel: security
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Data landscape diagrams

## 1. Purpose

Diagrams for the security and sovereignty set. They show where data lives, which models and sources it can reach, and how a model call is gated. The rules behind them are in CTMS-DOC-0014 (residency) and CTMS-DOC-0015 (model and dataset dependencies). If a diagram and a rule disagree, the rule governs and the diagram is corrected.

## 2. Data landscape and trust zones

**Figure 0016.1. Data landscape and trust zones**

*Provides: Map of users, the controlled environment, external services and reference datasets, showing which paths carry which data classes.*

```mermaid
flowchart LR
  subgraph USERS["Users (desktop only)"]
    U1["Human roles"]
    U2["Agents (own identity)"]
  end

  subgraph ZONE1["Controlled environment (Class A, B, C, D)"]
    APP["CTMS React app"]
    API["Engine API"]
    GATE["Prompt gate: data class check, audit"]
    SQL[("SQL Server 2025: register and study data")]
    QD[("Qdrant: vector store")]
    OLL["Ollama, localhost only"]
    subgraph LOCALM["Local models"]
      M1["BioMistral 7B"]
      M2["Meditron 7B"]
      M3["Qwen3 8B"]
      M4["Llama 3 8B"]
      M5["Embeddings: nomic-embed-text, all-minilm"]
    end
    AUD[("Audit trail: hash-chained")]
  end

  subgraph ZONE2["External services (Class D, and C if approved)"]
    CLA["Anthropic Claude, bring-your-own key"]
    GEM["Google Gemini, planned, not enabled"]
    OTH["Other providers, each registered first"]
  end

  subgraph SRC["Reference datasets (Class D)"]
    EMA["EMA and CTIS reference"]
    ICH["ICH guidance and EU regulation"]
    LIC["MedDRA, WHO Drug Dictionary (licensed)"]
    CDISC["CDISC CDASH, SDTM"]
    LIT["Published literature"]
  end

  U1 --> APP
  U2 --> API
  APP --> API
  API --> SQL
  API --> QD
  API --> GATE
  GATE --> OLL
  OLL --> M1
  OLL --> M2
  OLL --> M3
  OLL --> M4
  OLL --> M5
  GATE -. "Class C, D only, if permitted" .-> CLA
  GATE -. "Class D only" .-> GEM
  GATE -. "Class D only" .-> OTH
  SRC --> QD
  SRC --> SQL
  API --> AUD
  GATE --> AUD
```

## 3. Which data class may reach which destination

**Figure 0016.2. Which data class may reach which destination**

*Provides: Which data classes may reach local models, external models and public services, with the blocked paths marked.*

```mermaid
flowchart TB
  A["Class A: subject data (L3, L4)"]
  B["Class B: study confidential (L3, L4)"]
  C["Class C: study internal (L2)"]
  D["Class D: public reference (L1)"]

  LOC["Local models and local stores"]
  EXT["External models"]

  A --> LOC
  B --> LOC
  C --> LOC
  D --> LOC
  C -. "only if the study policy permits, audited" .-> EXT
  D --> EXT
  A --x|blocked| EXT
  B --x|blocked| EXT
```

## 4. Model call sequence

**Figure 0016.3. Model call sequence**

*Provides: Sequence of a model call through the prompt gate, including the data-class check and the audit entry.*

```mermaid
sequenceDiagram
  actor U as User or agent
  participant APP as CTMS app
  participant API as Engine API
  participant G as Prompt gate
  participant R as Qdrant retrieval
  participant L as Local model
  participant X as External model
  participant AU as Audit trail

  U->>APP: ask question or request draft
  APP->>API: request with identity, role, study
  API->>API: check role, study membership, sensitivity
  API->>R: retrieve permitted passages only
  R-->>API: passages with class and source
  API->>G: assembled prompt, highest data class
  G->>AU: log prompt hash, class, actor, model target
  alt class A or B present
    G->>L: send to local model
    L-->>G: draft answer
  else class C or D only and external permitted
    G->>X: send, using session key
    X-->>G: draft answer
  end
  G->>AU: log model id, version, response hash
  G-->>API: draft with citations
  API-->>APP: draft marked for review
  APP-->>U: shown as draft until a role-holder accepts
```

## 5. Fallback when an external model is unavailable

**Figure 0016.4. Fallback when an external model is unavailable**

*Provides: What happens when an external model is unavailable: the call falls back to a local model, or stops if the data class forbids an external one.*

```mermaid
flowchart LR
  REQ["Request permitted for external use"] --> TRY{"External model reachable?"}
  TRY -- yes --> EXT["Use external model"]
  TRY -- no --> LOC["Fall back to local model"]
  EXT --> LOG["Audit entry: model, version"]
  LOC --> LOG2["Audit entry: fallback noted"]
```

## 6. Change control

Diagrams are updated in the same change as the register entry they depict, through the register tool, with the standard commit comment.
