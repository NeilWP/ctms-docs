---
doc_id: CTMS-DOC-0026
title: "External architecture: services, datasets and hosting"
doc_type: design
channel: architecture
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# External architecture: services, datasets and hosting

## 1. Purpose

Every external service, dataset and hosting dependency the platform touches, with the direction of flow and the data class allowed. The licence position of each is in CTMS-DOC-0018 to CTMS-DOC-0020 and the model rules are in CTMS-DOC-0015. Companion to CTMS-DOC-0025.

## 2. External connections

**Figure 0026.1. External connections**

*Provides: The external connections (hosted models, reference datasets, hosting and services) and the data class each may carry.*

```mermaid
flowchart LR
  subgraph CORE["CTMS controlled environment"]
    ENG["Engine API"]
    GATE["Prompt gate"]
    KB["Knowledge base"]
    TL["Tooling"]
  end

  subgraph MODELS["Hosted models"]
    CLA["Anthropic Claude (bring-your-own key)"]
    GEM["Google Gemini (planned, not enabled)"]
  end

  subgraph DATASETS["Reference datasets"]
    DS["EMA, ICH, EUR-Lex, CDISC, LOINC, PubMed"]
    LICD["MedDRA, WHO-DD (licensed)"]
  end

  subgraph HOSTS["Hosting and services"]
    GH["GitHub: documentation only"]
    AWS["AWS: Lambda, later"]
    CF["Cloudflare Tunnel: proof of concept"]
  end

  GATE -. "Class C, D only" .-> CLA
  GATE -. "planned, Class D" .-> GEM
  DS -- "download, Class D" --> KB
  LICD -- "licensed download" --> KB
  TL -- "Markdown only, push" --> GH
  ENG -. "later" .-> AWS
  ENG -. "proof of concept" .-> CF
```

**Table 0026.1. External dependencies**

*Provides: The external dependencies (models, datasets, hosting and services), with kind, direction, the data class allowed and status.*

| No. | Dependency | Kind | Direction | Data class allowed | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Amazon Web Services | Hosting | Out, later | C, D, until residency is decided | Planned |
| 2 | Anthropic Claude | Model | Out | C if approved, D | In use, session key only |
| 3 | CDISC, ICH, EMA, EUR-Lex, LOINC, PubMed | Datasets | In | D | In use or planned |
| 4 | Cloudflare Tunnel | Hosting | In to engine API | No A or B data | Proof of concept only |
| 5 | GitHub | Hosting | Out | Documentation only, never code or subject data | In use |
| 6 | Google Gemini | Model | Out | D | Planned, not enabled |
| 7 | MedDRA and WHO-DD | Datasets | In | D | Planned, licence to confirm |

## 3. External model call

**Figure 0026.2. External model call**

*Provides: Sequence of an external model call, including the fallback to a local model and the audit entry.*

```mermaid
sequenceDiagram
  participant U as User
  participant E as Engine API
  participant G as Prompt gate
  participant L as Local model
  participant X as External model
  participant T as Audit trail

  U->>E: prompt, with own key if external
  E->>G: classify data class
  alt Class A or B
    G->>L: local model only
    L-->>G: answer
  else Class C or D, external permitted
    G->>X: send, key held for session only
    X-->>G: answer
  else external unavailable
    G->>L: fall back to local model
    L-->>G: answer
  end
  G->>T: record class, model, outcome
  G-->>E: answer
  E-->>U: response
```

## 4. Hosting path for a future production deployment

**Figure 0026.3. Hosting path for a future production deployment**

*Provides: The planned production hosting path from users to edge, API, functions and database, with region and identity provider still open.*

```mermaid
flowchart LR
  USR["Users"] --> EDGE["Public edge, region to decide"]
  EDGE --> API["API layer"]
  API --> FN["Functions (AWS Lambda)"]
  FN --> DBP[("Production database, region to decide")]
  API --> IDP["Identity provider, to decide"]
  FN -. "Class D" .-> EXT["External models"]
```

## 5. Rules

1. A new external dependency is registered in the licensing set and in this document before it is used.
2. No external service receives Class A or B data.
3. Keys for external models are supplied by the user for the session and never stored.
4. Each dependency has a recorded fallback, or a statement that none is needed.

## 6. Open items

- Production region and identity provider (CTMS-STD-001 section 12).
- Fallback for each external dependency, recorded per row of Table 0026.1.
- Enable Gemini only after its licence and data-handling terms are read.
