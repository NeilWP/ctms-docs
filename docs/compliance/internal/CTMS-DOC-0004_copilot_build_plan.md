---
doc_id: CTMS-DOC-0004
title: "Compliance Co-pilot build plan and TODO"
doc_type: plan
channel: compliance
version: "0.1"
status: DRAFT
owner: TRIAL_ADMIN
created: 2026-11-20
migrated_from: "precsion-med-react/docs/COMPLIANCE_COPILOT_TODO.md"
---

# Compliance Co-pilot build plan and TODO

## GxP Compliance Co-pilot — replicate & enhance (TODO)

Reference product reviewed 2026-08-30: **ComplianceGxP**
(`https://compliancegxp-community.llmops.pro/ui/`) — an AI co-pilot that turns a
company's own SOPs / validation history / regulatory references into **draft**
compliance documents (validation protocols, deviation analyses, CAPAs) with
per-answer citations and a full audit trail. It complements a QMS (Veeva Vault,
MasterControl, TrackWise) and CSV tools (KNEAT, COMOS) — it does not replace them.

## How it slots into CTMS

This becomes **Module E** of `docs/REGULATORY_ENGINE_PLAN.md` and a new React
channel `src/channels/compliance/`, mirroring `channels/ctis/` (Model /
Controller / Validator / pages). It **reuses**, not duplicates:

- Module B's `ClaudeAuditedCallService` (BYOK, prompt-hash + model-id + actor
  logged) — every generation here goes through it.
- Module A's `dataset_lineage` table — deviation/CAPA root cause can point at a
  real dataset version, not just prose history.
- Module D's SQL Server temporal `audit_log` — stronger than ComplianceGxP's
  JSONL file; JSONL export is a view on top for portability.
- The existing `CTISItemValidator` pattern — pure `validateX(input, ctx) ->
  {isValid, errors}` for every new validator below.

---

## Part 1 — Replicate (feature parity with ComplianceGxP)

### E1. Knowledge base & retrieval
- [ ] `documents` + `document_chunks` tables (Postgres), per-client namespace column, chunk text + metadata (SOP id, effective date, section, doc type)
- [ ] Ingestion pipeline: upload → parse (PDF / DOCX / XLSX) → chunk → embed → store. Handle SOPs, validation reports, deviation records, regulatory PDFs
- [ ] **pgvector** index (CTMS's chosen stack) instead of FAISS; per-namespace filtering enforced in the query, not just by convention
- [ ] Hybrid retrieval: vector + BM25/full-text, reranked; return chunk + source pointer (doc, page, section, effective date)
- [ ] Re-index on document supersession; keep superseded chunks flagged `historical` for "as-was" queries
- [ ] React: Knowledge Base page — upload, list, per-doc status (indexed / stale / superseded), namespace switcher

### E2. Mode — QA Query
- [ ] Controller hook `useComplianceQAController`; input = plain-language question + namespace; output = answer + ranked citations
- [ ] Prompt template (versioned — see E7) that forces "answer only from retrieved context; if not covered, say so"
- [ ] **Citation faithfulness check** (enhancement, but do it from day 1): verify each cited claim actually appears in its cited chunk; flag unsupported sentences
- [ ] React: chat-style page, each answer with expandable source cards (doc, section, effective date, quoted span)

### E3. Mode — Deviation Analysis (5M root cause)
- [ ] Structured input form: deviation description, batch/system affected, date, immediate actions
- [ ] Retrieve similar historical deviations from the KB; summarise the pattern
- [ ] 5M / Ishikawa output: Man, Machine, Method, Material, Measurement (+ Environment as 6th, optional) — each with candidate causes, supporting evidence citations, and a likelihood
- [ ] `deviation` + `deviation_cause` tables; link to source deviation chunks and (enhancement) to `dataset_lineage` where a data issue is implicated
- [ ] `deviationValidator` — required fields, cause-category coverage, every cause has ≥1 citation
- [ ] React: fishbone diagram (SVG) + editable cause table; export to PDF/DOCX

### E4. Mode — CAPA Drafting
- [ ] Input = a completed deviation (E3) or free-text problem statement
- [ ] Output = corrective actions + preventive actions, each with: rationale, regulatory traceability (ICH Q10 / 21 CFR 211 / Annex 1 refs), owner placeholder, due-date placeholder, effectiveness-check criterion
- [ ] `capa` + `capa_action` tables; `capaValidator` — CA and PA both present, each action has a traceability ref and an effectiveness check
- [ ] React: CAPA builder page; "generate from deviation" button on the E3 page

### E5. Mode — CSV Protocol Generation (IQ/OQ/PQ)
- [ ] Input = system name, GAMP category, intended use, linked SOPs (picked from KB)
- [ ] Output = IQ / OQ / PQ protocol **with executable test cases** (enhancement over ComplianceGxP's "outlines"): step, expected result, acceptance criterion, evidence-capture field, pass/fail, reviewer sign-off row
- [ ] `protocol` + `protocol_test_case` tables; template per GAMP category (3 / 4 / 5)
- [ ] `protocolValidator` — every requirement traced to ≥1 test case; sign-off tables present
- [ ] React: protocol builder + a "traceability matrix" view (URS/FS → test case → result)
- [ ] Cross-channel: a generated CSV protocol can be attached to a CTIS/eCTD package in Module C

### E6. Citations, audit & refusals
- [ ] Every generated artifact stores: the exact prompt (hash + full text), retrieved chunk ids, model id, actor, timestamp — via `ClaudeAuditedCallService`
- [ ] **Refused / low-confidence queries are logged too** (ComplianceGxP does this) with the refusal reason
- [ ] JSONL export endpoint over the temporal `audit_log` (21 CFR Part 11 / EU Annex 11 shape)
- [ ] React: Audit Trail page — filter by mode / actor / date; view the prompt + citations for any past generation

### E7. Prompt & model governance (GAMP5 for the AI itself)
- [ ] `prompt_templates` table: id, version, body, purpose, created_by, validated_by, status (`draft` / `validated` / `retired`). Generations record which prompt version they used
- [ ] Change-control: a prompt edit creates a new version; only `validated` versions run in prod
- [ ] Model allow-list per environment; model id recorded on every call

### E8. Deployment & validation package
- [ ] Managed (NAS cloud, isolated namespace) vs on-prem config toggle; on-prem sends only per-query prompts out
- [ ] BYOK Claude key — session-only in the browser, never persisted (already the plan's §3 stance)
- [ ] Ship a GAMP5 Cat 4 validation pack for this module: `IQ-CGXP-E-001`, `OQ-CGXP-E-001` (test the retrieval, citation-faithfulness, audit-completeness, refusal-logging), `PQ-CGXP-E-001` templates
- [ ] Regulatory gap-mapping report generator: requirement set (ICH / FDA / EMA) → matched SOP evidence → gaps

---

## Part 2 — Enhance (do it better than ComplianceGxP)

- [ ] **Citation-faithfulness gate** — block or visibly flag any generated sentence not supported by a retrieved chunk (hallucination guard); show a per-document "groundedness" score
- [ ] **Living gap matrix**, not a one-shot report — requirement → SOP → evidence → gap → owner, re-evaluated whenever a document is re-indexed
- [ ] **Lineage-grounded root cause** — where a deviation implicates data, link the 5M "Measurement/Method" arm to the actual `dataset_lineage` version and transform that produced it
- [ ] **Executable IQ/OQ/PQ** — test cases with evidence-capture and sign-off rows, not prose outlines; a traceability matrix that stays live
- [ ] **On-prem LLM option** — Ollama (local) as an alternative to Claude for sensitive sites, selectable per namespace; same audit contract
- [ ] **Evaluation harness** — a regulatory-reviewer rubric (completeness, traceability, tone, groundedness) scored automatically on every generated doc; regression set of gold examples
- [ ] **Human-in-the-loop e-signature workflow** — draft → review → approve with Part 11 §11.50/11.70/11.100 signature manifestation, on the SQL Server temporal store
- [ ] **EU AI Act Annex IV** technical-documentation generator for this system itself (risk classification, data governance, human oversight, accuracy/robustness) — turn the compliance burden into a feature
- [ ] **Cross-channel packaging** — CSV protocols, deviation/CAPA summaries flow into the CTIS/eCTD Package Builder (Module C) as artifacts
- [ ] **Multi-tenant-ready but single-tenant-default** — namespace isolation designed in even though the plan is single-tenant, so a second client is config not rework
- [ ] **Structured output everywhere** — deviations, CAPAs, protocols authored as JSON (queryable, diffable across versions), with DOCX/PDF as an export layer — same principle the plan already applies to ICH M11
- [ ] **Retrieval transparency panel** — show which chunks were retrieved, their scores, and which made it into the prompt, for every generation (debuggability + reviewer trust)

---

## Sequencing

**Table 0004.1. Sequencing**

*Provides: Build order of the compliance co-pilot: each step, what it delivers and which earlier steps it depends on.*

| No. | Step | Deliverable | Depends on |
| --- | --- | --- | --- |
| 1 | 0 | `channels/compliance/` React skeleton + routes + placeholder pages; reconcile the duplicate router first | — |
| 2 | 1 | E1 knowledge base + ingestion + pgvector retrieval + KB page | backend folder (Plan Phase 0), NAS Postgres (Plan Phase 1) |
| 3 | 2 | E2 QA Query end-to-end (retrieval → Claude/Ollama → cited answer) + E6 audit + E7 prompt registry | Module B `ClaudeAuditedCallService` |
| 4 | 3 | E3 Deviation 5M + fishbone UI | E1, E2 |
| 5 | 4 | E4 CAPA (generate-from-deviation) | E3 |
| 6 | 5 | E5 CSV protocol + executable test cases + traceability matrix | E1 |
| 7 | 6 | E8 validation pack + gap-mapping report; enhancements: faithfulness gate, eval harness, e-sig workflow | E2–E5, Module D audit store |

**MVP demo:** steps 0–2 — upload a folder of SOPs, ask a plain-language QA question, get a source-cited answer, see the audit row. That alone matches ComplianceGxP's core loop.

## Open questions

- [ ] Confirm the backend folder name (still open in Plan §7) — this module's backend lives there too
- [ ] Namespace model: one per client, or one per client × product? affects the index and audit schema
- [ ] Is on-prem Ollama in scope for v1 or a later add?
- [ ] Which regulatory reference corpus do we ship pre-indexed (ICH Q7/Q9/Q10, Annex 1, Part 11, Annex 11, GAMP5) vs client-supplied only?
