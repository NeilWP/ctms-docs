---
doc_id: CTMS-DOC-0054
title: "Country standards in the Knowledge Base and a Standards Agent"
doc_type: design
channel: compliance
version: "0.1"
status: DRAFT
owner: LIBRARIAN
created: 2026-11-20
migrated_from: ""
---

# Country standards in the Knowledge Base and a Standards Agent

## 1. Purpose

The Data Standards page names the regulator and standard for four regions (EU, US, UK, Japan). Today that is a fixed paragraph in the page code. This design makes each country's standards real, searchable knowledge in the Knowledge Base, and adds an agent that answers questions about them with citations. It is a design for approval; nothing is built yet.

## 2. What exists

- The Compliance Co-pilot Knowledge Base takes documents with a type (SOP, Work Instruction, Validation Report, Deviation Record, Regulatory Guidance), an effective date (for "as it was" queries) and a namespace. In the front end it is still a mock (everything "indexes" instantly).
- The platform design (CTMS-DOC-0023) already includes Qdrant as the retrieval store and Ollama as the local model host with no network egress.
- Only the LIBRARIAN role may create or change Knowledge Base content (the study access policy).
- The Data Standards page holds four regions as code: EU (EMA, CTIS), US (FDA, CDISC SDTM/ADaM, 21 CFR Part 11), UK (MHRA, ICH-GCP), Japan (PMDA, J-GCP).

## 3. Decisions to take

**Table 0054.1. Decisions to take**

| No. | # | Question | Recommendation |
| --- | --- | --- | --- |
| 1 | 1 | Where does country content live | In the Knowledge Base, one namespace per jurisdiction (`std-eu`, `std-us`, `std-uk`, `std-jp`), plus `std-ich` for the shared ICH base. The Data Standards page then reads its region list from the Knowledge Base, not from code. |
| 2 | 2 | How a country is tagged | Every document and every chunk carries `jurisdiction`, `regulator`, `standard_code`, `version`, `effective_from`, `effective_to`, `source_url`, `status`. Metadata is the filter; text search is only the second step. |
| 3 | 3 | Versions | Never overwrite. A new version closes the old one's `effective_to`. Queries take an "as at" date, defaulting to today. |
| 4 | 4 | Who adds content | LIBRARIAN only, through a registered ingestion feature. Each addition records source, retrieval date and reviewer. |
| 5 | 5 | Which sources | Official publications only (regulator sites, legislation, ICH). Licensed standards (for example CDISC, ISO) are held as references and our own summaries, not copied text, until the licence register (CTMS-DOC-0049) allows more. |
| 6 | 6 | Where the agent runs | Local only: Qdrant for retrieval, Ollama for the model, as for the Compliance Co-pilot. No standard text leaves the environment. |

## 4. Ingestion

1. LIBRARIAN selects a jurisdiction and registers a source (URL or file, standard code, version, effective dates).
2. The file is stored as sealed source with a hash, split into chunks by section (article, clause, paragraph), never by fixed size, so a citation can name the section.
3. Each chunk is embedded and written to Qdrant with the metadata in section 3, row 2, in that jurisdiction's namespace.
4. A register row records the document (a numbered CTMS asset), so `ctms.py check` and the data dictionary know it exists.
5. Superseding a version closes the old one and runs the cross-country map (section 6) for the affected clauses.

## 5. The agent

A retrieval agent, "Standards Agent", reachable from the Compliance Co-pilot and from each country card on the Data Standards page.

- **Input**: a question, the jurisdiction(s) (required, or "compare"), an as-at date.
- **Retrieval**: filter by jurisdiction and effective dates first, then vector search inside the filtered set. It never searches across countries unless asked to compare.
- **Answer**: only from retrieved text. Each claim cites the standard, version and section. If nothing relevant is found it says so and refuses to guess. It states the as-at date used.
- **Compare mode**: retrieves per country separately, then lays the answers side by side, flagging where the sources differ rather than blending them.
- **Audit**: every question, filter, chunks used and answer is written to the Compliance Co-pilot audit trail, as it is for current queries.
- **Safety**: answers are guidance for a qualified person, not regulatory advice; this is stated on every answer.

## 6. Cross-country map

A small table links equivalent requirements across countries (for example electronic records: 21 CFR Part 11, EU Annex 11, MHRA data integrity guidance, J-GCP). It is curated by the LIBRARIAN, not generated, so the agent's comparisons rest on a human-checked link.

## 7. Data Standards page

The four hard-coded regions become a read from the Knowledge Base: country name, regulator, headline standards, version in force, last reviewed. Adding a country (for example Canada, Australia) is then a LIBRARIAN task, not a code change.

## 8. Objects to create (all through `ctms.py new`)

- Feature `compliance/standards_ingest` (LIBRARIAN ingestion screen) and `compliance/standards_agent` (question screen and controller).
- Node API routes: list jurisdictions, ingest a source, query the agent.
- Register tables: jurisdiction, standard, standard_version, standard_source, cross_country_map (names set by the tool).
- Qdrant collection settings recorded as a numbered document.
- Revision of `core/data_standards` to read from the above.

## 9. Order of work

1. Approve this design and the jurisdiction list (EU, US, UK, JP plus ICH to start).
2. Register tables and the data dictionary entries.
3. Ingestion feature with one country (EU) end to end.
4. Standards Agent on that one country, with citations and refusal.
5. Add US, UK, Japan; add compare mode and the cross-country map.
6. Switch the Data Standards page to read from the Knowledge Base.

## 10. Risks

- **Wrong or stale answers**: mitigated by versions, as-at dates, citations and refusal when unsupported.
- **Licensed text**: summaries and references only until licences are confirmed.
- **Translation**: Japanese sources (PMDA, J-GCP) need an official English text or a reviewed translation; machine translation alone is not accepted.
- **Mock Knowledge Base**: the current Knowledge Base screen is a mock, so step 3 includes making ingestion real, not only adding a country.
- **Review**: all content starts as DRAFT until a qualified reviewer signs it off.

## 11. Needs your approval

- The jurisdiction list and the one-namespace-per-country approach.
- Starting with EU only.
- Official sources only, with summaries for licensed standards.

## 12. Versioning and machine-readable metadata (added on approval)

- **Versioning** is built: `compliance.standard_version` (CTMS-TBL-0007) holds each version with `effective_from`, `effective_to`, `status` (draft, approved, superseded) and `supersedes_version_id`, so the chain can be walked and any date answered "as it was".
- **Metadata schema** CTMS-DFL-0010 (`public/data/compliance/standards_metadata/standards_metadata.yaml`) defines every field of a standard version and of a chunk: name, type, whether required, allowed values, description and an example. Ingestion validates against it; the agent filters and cites by it.
- **Chunk register** `compliance.standard_chunk` (CTMS-TBL-0009) holds one row per citable section with a stable `chunk_ref`, `section_ref`, language, text hash, Qdrant `vector_id` and `embedding_model`. The Qdrant payload carries the same fields plus the version's jurisdiction, dates, status and licence status, so retrieval filters before the vector search.
- **Self-description**: every table and column carries a description in the database, and `register/data_dictionary_RDB8.yaml` is regenerated from it, so an agent can read the structure without guessing.
- Tables built so far: jurisdiction (CTMS-TBL-0005), standard (0006), standard_version (0007), standard_source (0008), standard_chunk (0009). Not yet built: the cross-country map, ingestion, the agent.
