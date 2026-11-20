---
doc_id: CTMS-DOC-0015
title: "AI model and dataset dependencies"
doc_type: techspec
channel: security
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# AI model and dataset dependencies

## 1. Purpose and scope

This register lists every model and dataset the platform relies on, whether it runs on the local machine or at an external provider, what data classes may reach it, and what happens when it is unavailable. Data classes are those of the data sovereignty standard (CTMS-DOC-0014). The register is reviewed whenever a dependency is added, changed or retired.

Diagrams of the data landscape, the class-to-destination rules and the model call sequence are in CTMS-DOC-0016. The licences of the models, datasets and software listed here are recorded in CTMS-DOC-0017 to CTMS-DOC-0020.

## 2. Principles

1. Local first. Anything touching subject or study confidential data runs on a local model.
2. External models are optional services, never a single point of failure. Each has a local fallback or a documented manual process.
3. Every model call is audited: model identifier and version, prompt hash, data class, actor, time. Prompts and retrieved passages are stored for inspection.
4. A model is never an authority. Its output is a draft until a role-holder accepts it.
5. A model change is a controlled change and is recorded through the register tool.

## 3. Internal models on the local machine

**Table 0015.1. Internal models on the local machine**

| Model | Use | Permitted data classes | Notes |
|---|---|---|---|
| BioMistral-7B (quantised) | Biomedical drafting and summarising | A, B, C, D | Local only; clinical text understanding |
| Meditron 7B | Clinical question support | A, B, C, D | Local only |
| Qwen3 8B | General reasoning, structured output to YAML | A, B, C, D | Local only |
| Llama 3 8B | General drafting | A, B, C, D | Local only |
| nomic-embed-text | Embeddings for retrieval | A, B, C, D | Local only |
| all-minilm | Light embeddings | A, B, C, D | Local only |

All run in Ollama bound to localhost on the desktop, with the context length set explicitly on every call. They are not reachable from other machines. Limits: an 8 GB GPU, so larger models partially offload to memory and run slower.

## 4. Local infrastructure dependencies

**Table 0015.2. Local infrastructure dependencies**

| Component | Role | Location |
|---|---|---|
| Ollama | Model serving | Desktop, localhost only |
| Qdrant | Vector store for retrieval | Local network host, controlled environment |
| SQL Server 2025 | Register and study data | Local instance during demonstration |
| Superset | Analytics, later | Controlled environment |

## 5. External models

**Table 0015.3. External models**

| Provider and model | Use | Permitted data classes | Conditions |
|---|---|---|---|
| Anthropic Claude | Drafting and review of non-subject material | C, D | Bring-your-own key, session-only, never stored; audited through the Claude call service |
| Google (Gemini family) | Optional second opinion on public and internal material | D only until approved for C | Planned; not enabled; requires a register update and approval |
| Other external providers | As proposed | D only | Each needs an entry here before first use |

Class A and B data are never sent to any external model. If an external model is withdrawn or unreachable, the platform falls back to the local models above, accepting lower quality, and the fallback is noted in the audit entry.

## 6. Datasets and knowledge sources

**Table 0015.4. Datasets and knowledge sources**

| Source | Class | Use | Licence and handling |
|---|---|---|---|
| EMA and CTIS reference data | D | Regulatory dossier structure | Official wording kept as published |
| ICH guidance, EU regulations | D | Regulatory catalogue (CTMS-DOC-0006) | Public |
| MedDRA | D (licensed) | Adverse event coding | Licence required; held in a controlled store |
| WHO Drug Dictionary | D (licensed) | Concomitant medication coding | Licence required |
| CDISC CDASH and SDTM standards | D | Data capture and tabulation alignment | Per CDISC terms |
| Published literature | D | Hypothesis and methodology support | Citation retained with each use |
| Synthetic subject data | C | Demonstration only | Generated; contains no real subjects |

## 7. Validation of model use

Each model use case has a defined purpose, an acceptance check against a reference set, and a reviewer role. Results are filed as documents. A model used for anything that touches a regulatory submission is validated before use and revalidated on every version change.

## 8. Change and retirement

A dependency is added by registering it here through the tool, with owner, permitted classes, fallback and review date. It is retired by superseding the entry, never by silent removal.

## 9. Open items

- Approval path for any external model on Class C data.
- Confirmation of the external provider list beyond Claude and Google.
- Hosting decision for models in production (local box versus a controlled hosted environment).
- Licence status for MedDRA and WHO Drug Dictionary.
