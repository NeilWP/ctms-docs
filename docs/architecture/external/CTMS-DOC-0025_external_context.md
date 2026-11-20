---
doc_id: CTMS-DOC-0025
title: "External architecture: context and actors"
doc_type: design
channel: architecture
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# External architecture: context and actors

## 1. Purpose

The platform seen from outside: who uses it, which organisations and systems it exchanges information with, and where its boundary is. Internal structure is in CTMS-DOC-0023 and CTMS-DOC-0024. Connections to services and datasets are in CTMS-DOC-0026. Residency rules are in CTMS-DOC-0014.

## 2. System context

**Figure 0025.1. System context**

*Provides: The platform in context: the people and agents who use it, and the regulators, study bodies and sites it exchanges information with.*

```mermaid
flowchart LR
  subgraph PEOPLE["People and agents"]
    TM["Trial manager and trial admin"]
    CL["Clinician (site)"]
    DM["Data manager"]
    RS["Researcher"]
    LB["Librarian"]
    AG["Agents, each with own identity"]
  end

  CTMS(("CTMS platform"))

  subgraph REG["Regulators and portals"]
    CTIS["CTIS (EU)"]
    EMA["EMA"]
    FDA["FDA"]
  end

  subgraph BODIES["Study bodies"]
    EC["Ethics committee"]
    DMC["Data Monitoring Committee"]
    SP["Sponsor"]
  end

  subgraph SITES["Sites"]
    SI["Site systems and wearables"]
  end

  TM --> CTMS
  CL --> CTMS
  DM --> CTMS
  RS --> CTMS
  LB --> CTMS
  AG --> CTMS
  CTMS -- "dossier, reports (planned)" --> CTIS
  CTMS -- "reference content, in" --> EMA
  CTMS -- "reference content, in" --> FDA
  CTMS -- "packs, in and out" --> EC
  CTMS -- "unblinded reports (restricted)" --> DMC
  CTMS -- "status, oversight" --> SP
  SI -- "subject data, in (planned)" --> CTMS
```

**Table 0025.1. External parties**

*Provides: The external parties the platform exchanges information with, the direction, what passes and the status of each.*

| No. | Party | Direction | What passes | Status |
| --- | --- | --- | --- | --- |
| 1 | CTIS | Out | Application dossier and reports | Planned; manual submission until an integration is decided |
| 2 | Data Monitoring Committee | Out | Unblinded safety and efficacy reports, restricted | Planned |
| 3 | Ethics committee | In and out | Review packs and opinions | Planned, manual |
| 4 | EMA and FDA | In | Public reference content and guidance | In use as reference data |
| 5 | Sites and wearables | In | Subject data under the study protocol | Planned |
| 6 | Sponsor | Out | Status and oversight views | Planned |

## 3. Boundary and trust

**Figure 0025.2. Boundary and trust**

*Provides: The trust boundary: which data classes stay inside, which controls sit at the edge and what may leave.*

```mermaid
flowchart TB
  subgraph INSIDE["Inside the boundary: controlled environment"]
    A["Class A: subject data"]
    B["Class B: study confidential"]
    C["Class C: study internal"]
  end
  subgraph EDGE["Boundary controls"]
    ID["Identity and role check"]
    PG["Prompt gate"]
    AU["Audit"]
  end
  subgraph OUTSIDE["Outside"]
    D["Class D: public reference"]
    X["External services"]
  end
  INSIDE --> EDGE
  EDGE -->|"Class D, and C if approved"| X
  A --x|blocked| X
  B --x|blocked| X
  D --> INSIDE
```

## 4. Rules

1. Class A and B data never cross the boundary to an external service.
2. Everything that crosses the boundary passes an identity check and leaves an audit entry.
3. Regulatory submissions are made by a named person, not by an agent alone.
4. Public reference content comes in; nothing study-specific goes out except to a recipient the protocol names.

## 5. Open items

- Decide which regulator integrations are built and which stay manual.
- Define the site data feed (format, transport) before the first site is onboarded.
