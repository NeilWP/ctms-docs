---
doc_id: CTMS-DOC-0005
title: "Regulatory research and dossier compilation engine plan"
doc_type: plan
channel: compliance
version: "0.1"
status: DRAFT
owner: TRIAL_ADMIN
created: 2026-11-20
migrated_from: "precsion-med-react/docs/REGULATORY_ENGINE_PLAN.md"
---

# Regulatory research and dossier compilation engine plan

## Regulatory Research & Dossier Compilation Engine — End-to-End Solution Plan

Status: **Planning document (Phase 1 deliverable). No application code, database, or infrastructure changes have been made yet.**

## 1. Executive Summary

The long-term goal is to grow `precsion-med-react` from a CTIS-focused proof-of-concept React app into an autonomous **Regulatory Research & Dossier Compilation Engine**: a system that ingests raw laboratory data, standardizes it to CDISC (SEND/SDTM/ADaM), tracks it with Git-like semantic versioning, drives Claude-assisted scientific authoring (Study Reports, IMPD, IB, ICH M11 protocols) and bibliography management, compiles that material into region-specific regulatory packages (EU CTIS, FDA eCTD v4.0, PMDA, Health Canada), redacts CCI/PII for public variants, and surfaces all of it through an embedded Superset BI layer with a Part 11/CTIS-Article-58-compliant audit trail.

**Explicit scope boundary for this phase:** this document is the design and roadmap. It does not stand up a backend, provision databases, embed Superset, or call the Claude API. Those are Phase 2+ and depend on the sign-offs in [§7](#7-open-decisions-requiring-sign-off).

## 2. Current State Assessment

Direct inspection of the repository (no subagents were used, per the user's standing instruction to do all work in the main session):

- **This is a Create React App frontend only.** `package.json` dependencies are limited to React 19, `react-router-dom` 7, `react-hook-form`, `zod`, `axios`, `bootstrap`/`react-bootstrap`, `@tanstack/react-query`, and `sass`. There is no server framework, no DB driver, no HTTP server, no ORM.
- **No backend exists anywhere.** No `/server`, `/api`, `.env`, Dockerfile, or docker-compose file anywhere in the repo.
- **No PostgreSQL, SQL Server, Superset, or Claude API/MCP integration exists.** Zero references anywhere in `src/`.
- **A CTIS-only "channel" already exists** at [src/channels/ctis/](../src/channels/ctis) with an embryonic MVC-ish pattern worth generalizing rather than replacing:
  - **Model** — [CTISProjectModel.js](../src/channels/ctis/models/CTISProjectModel.js) flattens static JSON reference lists from [src/channels/ctis/data/list_values/entities/](../src/channels/ctis/data/list_values/entities) (e.g. trial status, allocation method, therapeutic area — EMA/CTIS controlled vocabularies) into a `REGULATORY_DATA` constant via an `extractLabels()` helper.
  - **Controller** — [CTISProjectController.js](../src/channels/ctis/controllers/CTISProjectController.js) is a React hook (`useCTISProjectController`) holding project state in memory only (`useState`), with no persistence layer. It exposes a `registerNewDossier` action and a paginated/sorted `viewModel`.
  - **Validator** — [CTISItemValidator.js](../src/channels/validators/CTISItemValidator.js) is a plain, side-effect-free function (`validateItem`) returning `{ isValid, errors }`, already decoupled from the Model and Controller. **This is the pattern to replicate for every new Validator class in Modules A–C** (CDISC validators, redaction scanners, eCTD structure checks) — same signature shape, same separation from data access.
  - **Views** — pages under [src/channels/ctis/pages/](../src/channels/ctis/pages): Item Register, Rules Checklist, Field Limits, Templates, Member State Overlays are implemented against the static reference data. **[CTISPackageBuilderPage.js](../src/channels/ctis/pages/CTISPackageBuilderPage.js) and [CTISValidationPage.js](../src/channels/ctis/pages/CTISValidationPage.js) are literal placeholders** (`<p>Placeholder page...</p>`) — these are the natural first concrete slice of Module C.
- **Routing is defined twice, redundantly.** [src/routes/routeConfig.js](../src/routes/routeConfig.js) is a label-only config that appears unused; [src/AppRoutes.js](../src/AppRoutes.js) holds the actual `createBrowserRouter` tree used by `App.js`, including a `CTISSchemaProvider` wrapper and breadcrumb `handle` metadata. New routes (MDR/IVDR, Precision Medicine, and the new Command Center) should extend `AppRoutes.js` only; `routeConfig.js` should either be reconciled into it or removed once confirmed dead.
- No test suite exercises any of the above beyond the CRA-default `App.test.js`.

## 3. Target Architecture

```
┌─────────────────────────┐        ┌──────────────────────────┐
│   React SPA (this repo) │◄──────►│  New Backend API service │
│  channels/{ctis,fda,...}│  REST/ │  (MVC + Validator layers)│
│  Command Center, Lineage│  GQL   │                           │
└─────────────────────────┘        └───────────┬───────────────┘
        ▲    ▲                                  │
        │    │ embedded guest token              ├──► PostgreSQL (+pgvector)
        │    ▼                                  │     raw/versioned datasets,
        │  ┌────────────┐                        │     lineage graph, bibliography
        │  │  Superset   │                       │
        │  │  dashboards │                       ├──► SQL Server (temporal tables)
        │  └────────────┘                        │     audit trail, eTMF snapshots,
        │                                        │     submission manifests
        └────────────────────────────────────────┤
                                                   └──► Claude API / MCP
                                                        (authoring, redaction,
                                                         literature synthesis)
```

The three architectural questions from the original draft of this document are now **resolved** (see [§7](#7-open-decisions-requiring-sign-off) for the full sign-off record):

- **Backend location:** a new, clearly distinguishable physical folder **outside** the `precsion-med-react` repo folder — a sibling directory under `F:\0000_CLOUD\PRECISION_MED\`, not a `/server` subfolder inside the React repo. Exact folder name to be confirmed (see §7).
- **Database posture:** real infrastructure, not scaffold-only — new PostgreSQL and new SQL Server instances hosted on the TrueNAS. SQL Server is built as a **local dev instance first**, then deployed to a **remote NAS instance**. Postgres is a single new NAS instance. Credentials for each are requested from the user only when that build step is actually reached, not up front. Single-tenant site — no multi-tenant isolation design needed. Auth reuses the packages already used in the Sportgramme (`nrgCore`) and "Sustina" projects rather than building new auth from scratch.
- **Superset / Claude:** Superset is a separate new NAS instance (credentials requested when that step is reached). Claude integration is **bring-your-own-key**: the application never holds, stores, or persists a Claude API key on the user's behalf — each user supplies their own Anthropic API key, kept session-only in the browser, and must re-enter it every time the app is closed and reopened. Build order is to mock/mimic the Claude interaction first to land a clean React integration UX, then wire the real Anthropic API call through the user-supplied key.

**MVC + Validator convention** (generalized from `channels/ctis`, applied to every new module):
- `models/` — pure data-shape + data-access functions, one per aggregate (Dataset, Paper, DossierPackage, AuditEntry).
- `controllers/` — orchestration only: call Validator, call Model, no business rules embedded here.
- `validators/` — pure functions `validateX(input, context) -> { isValid, errors }`, zero I/O, unit-testable in isolation.
- `pages/` (views) — render only; get everything through a controller hook, same shape as `useCTISProjectController`.

## 4. Module Designs

### Module A — Data Ingestion, CDISC Standardization & Versioning
- **Ingestion pipeline:** raw lab data lands in a PostgreSQL `raw_datasets` table (JSONB payload + source metadata); a promotion step transforms it into CDISC-shaped tables under validator control.
- **Semantic versioning:** each dataset revision gets a tag of the form `vMAJOR.MINOR.PATCH-<stage>` (e.g. `v1.0.0-raw`, `v1.1.0-standardized`, `v2.0.0-locked`). A `dataset_lineage` table records `(dataset_id, version_tag, parent_version_id, transform_type, created_by, created_at)` so lineage can be walked both directions — this table is also the backbone of the Module D Lineage Graph Visualizer.
- **CDISC Validator classes:** `SendValidator`, `SdtmValidator`, `AdamValidator`, one per standard, each exposing the same `validate(dataset, context) -> { isValid, errors }` shape as `CTISItemValidator.js`. They run **before** a promotion/version-bump is allowed to commit — mirrors the "Validator before Controller" rule in the original spec.

### Module B — Scientific Synthesis, Bibliography & Structured Authoring
- **Reference indexing:** BibTeX/RIS import parses references into a `references` table; a background job computes embeddings (pgvector) per reference abstract/full-text chunk for semantic retrieval during authoring.
- **Iterative document generation:** a `DocumentGenerationService` listens for dataset version-bump events (from Module A's lineage table) and re-invokes Claude to refresh the affected Study Report/IMPD/IB sections, always through the shared Claude-call service so every generation is audit-logged (see §5). Every call carries the requesting user's own Claude API key (BYOK — see §3/§7); the service never stores that key.
- **ICH M11 structured protocol:** protocols are authored as structured JSON internally, with an XML export/import layer matching the ICH M11 schema, rather than free-text documents — this keeps protocol data queryable and diffable across versions.

### Module C — Global Dossier Compilation & Automated Redaction Engine
- **Artifact → package mapping:** a `PackagingService` maps versioned research artifacts (datasets, papers, protocols) onto region-specific structures:
  - CTIS: Part I (harmonized IMPD/Protocol/IB) vs. Part II (national/site-specific) partitioning.
  - eCTD v4.0: Module 1 (regional), 2 (summaries), 3 (quality/IMPD), 4 (non-clinical), 5 (clinical).
  - PMDA and Health Canada follow the same mapping-table-driven approach, each as a distinct mapping config rather than hardcoded logic, so a fifth region is a config addition, not a code fork.
- **First concrete slice:** replace the two placeholder pages — [CTISPackageBuilderPage.js](../src/channels/ctis/pages/CTISPackageBuilderPage.js) becomes the CTIS Part I/II builder UI, [CTISValidationPage.js](../src/channels/ctis/pages/CTISValidationPage.js) becomes the CTIS structural-validation UI — both driven by the new backend once it exists, following the existing `useCTISProjectController` hook pattern.
- **Redaction engine:** a `RedactionScanner` sends each document through Claude with a CCI/PII-detection prompt, returns span-level redaction candidates for human confirmation, then emits two immutable variants (`*_public_redacted`, `*_confidential`) satisfying CTIS Article 81(4). Every scan is audit-logged.

### Module D — Apache Superset Embedding & React Regulatory Command Center
- **Superset embedding:** backend issues short-lived guest tokens (via Superset's guest token API) scoped to a dashboard + row-level filters (e.g. by sponsor/site); React uses `@superset-ui/embedded-sdk` to mount dashboards inside the Command Center.
- **Temporal audit/eTMF storage:** SQL Server system-versioned temporal tables store eTMF snapshot records; every write is naturally immutable and timestamped, satisfying CTIS Article 58 and 21 CFR Part 11 / EU Annex 11 without bespoke history tables.
- **New React surfaces** under a new `src/channels/command-center/` (mirroring the `channels/ctis` structure):
  - **Data Lineage Graph Visualizer** — renders the Module A lineage table as Raw Data → CDISC Dataset → Generated Paper → CTIS/eCTD Module.
  - **Global Regulatory Command Center** — CTIS MSC review status board, RFI clock-stop countdown timers, eCTD submission readiness indicators, plus embedded Superset panels.

## 5. Cross-Cutting: Audit Trail

Every Claude-driven operation (document generation, redaction scan, dataset promotion) goes through a single shared service (`ClaudeAuditedCallService` or equivalent) that:
1. Computes and stores a hash of the exact prompt sent.
2. Records the model version/ID used.
3. Records the actor ID (human or system) that triggered the call.
4. Writes an immutable row to a SQL Server temporal `audit_log` table before returning the result to the caller.

No module calls the Claude API directly — all paths go through this service, so the audit guarantee can't be bypassed by a future feature forgetting to log.

**BYOK constraint:** the user's Claude API key travels with each request (e.g. a per-request header from the React app, sourced from browser session storage) and is used transiently for that one call only. It is explicitly excluded from what gets written to `audit_log` — the audit row proves *that* a call was made, by whom, with which prompt/model, never the credential used to make it. The backend holds no long-term store of any user's key.

## 6. Phased Roadmap

**Table 0005.1. Phased Roadmap**

*Provides: Phases of the regulatory research and dossier engine, with the scope of each, the outcome that can be demonstrated and what blocks it.*

| No. | Phase | Scope | Demo-able outcome | Blocked on |
| --- | --- | --- | --- | --- |
| 1 | 0 — Foundation | Scaffold the new backend folder (sibling to `precsion-med-react`, outside the React repo), local SQL Server dev instance, generalized MVC+Validator convention, reconcile the duplicate routing files | Backend boots, empty schema migrates cleanly against local SQL Server, React app still runs unchanged | Backend folder name confirmation (§7); local SQL Server stand-up |
| 2 | 1 — Module A | Ingestion endpoint, semantic versioning + lineage table, CDISC Validator classes | Upload a raw dataset, promote it through `raw → standardized`, see lineage recorded | New NAS PostgreSQL instance + admin credentials (prompted for when this step is reached) |
| 3 | 2 — Module B | Bibliography import + pgvector search, Claude-call service with audit logging (BYOK, key never persisted — §5), ICH M11 JSON/XML protocol shape | Import a BibTeX file, semantic-search references, generate a protocol section against the mocked Claude interaction | Mock Claude interaction first; real Anthropic call wired once the React BYOK key-entry UX is in place |
| 4 | 3 — Module C | Fill in CTIS Package Builder & Validation pages, PackagingService + region mapping configs, RedactionScanner | Build a real CTIS Part I/II package from existing item-register data, redact it, download both variants | Phase 1 (artifacts to package), Phase 2 (Claude service) |
| 5 | 4 — Module D | Superset guest-token endpoint + embedding, remote SQL Server deployment, temporal eTMF tables, Command Center + Lineage Visualizer UI | Command Center shows live dashboards, lineage graph, MSC/RFI status | New NAS Superset instance + admin credentials (prompted for when this step is reached); remote SQL Server deployment; Phases 1–3 for real data |

Phases 1–3 can proceed with the Claude call mocked/mimicked if a real key isn't supplied yet (BYOK means it may never be supplied by every user) — only Phase 4's Superset embedding strictly requires a real Superset instance to demo end-to-end (a static/storybook mock can stand in otherwise).

## 7. Open Decisions Requiring Sign-off

Resolved 2026-08-07:

1. **Backend location** — a clearly distinguishable physical folder **outside** the `precsion-med-react` repo, sibling to it under `F:\0000_CLOUD\PRECISION_MED\`. **Still open:** exact folder name — to confirm before Phase 0 scaffolding begins.
2. **Database infrastructure** — real, new instances on the TrueNAS, not scaffold-only. New PostgreSQL instance (credentials to be requested from the user when that build step is reached); SQL Server built as a local dev instance first, then deployed to a new remote NAS instance. Single-tenant. Auth reuses the Sportgramme (`nrgCore`) and "Sustina" auth packages — **Sustina's location is still to be confirmed** with the user before the auth-integration step.
3. **Superset & Claude integration** — Superset is a separate new NAS instance (credentials requested when that step is reached). Claude is bring-your-own-key: no key is ever stored by the app; each user enters their own Anthropic API key each session (browser session storage only, cleared on close); the Claude interaction is mocked/mimicked first to land the React UX before the real API is wired in.

## 8. Compliance Notes

**Table 0005.2. Compliance Notes**

*Provides: How the engine's design meets each compliance requirement, requirement against design element.*

| No. | Requirement | Design element that satisfies it |
| --- | --- | --- |
| 1 | 21 CFR Part 11 (electronic records/signatures, audit trail) | SQL Server temporal tables + shared `ClaudeAuditedCallService` (§5); no direct, unaudited write paths to regulated records |
| 2 | EU Annex 11 (computerised systems) | Same temporal-table immutability; Validator-before-Controller enforcement gives a documented, testable control point |
| 3 | CTIS Article 58 (sponsor audit trail obligations) | eTMF snapshot temporal tables (Module D) — every state change is a new immutable temporal row, never an overwrite |
| 4 | CTIS Article 81(4) (public transparency vs. CCI/PII protection) | RedactionScanner (Module C) always emits paired Public/Confidential variants, never a single mutable document |
| 5 | CDISC conformance (SEND/SDTM/ADaM) | Dedicated Validator classes (Module A) gating every version promotion, same pattern as the existing `CTISItemValidator` |
