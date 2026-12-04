---
doc_id: CTMS-DOC-0072
title: "Medical vocabularies and local models for population definitions"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: DATA_MANAGER
created: 2026-12-04
migrated_from: ""
---

# Medical vocabularies and local models for population definitions

## 1. Purpose and status

This proposes the medical vocabularies and models that code the population definitions of CTMS-DOC-0067 section 8, all run on controlled machines. **Nothing new has been downloaded or installed.** Licence notes come from web search summaries of 2026-12-04 and must be read at source before any download.

## 2. Two different things

A **vocabulary** is the authoritative list of terms and codes: a rule refers to its codes. A **model** reads free text and suggests a code. A model is never the authority (CTMS-DOC-0015): a person accepts every suggestion, and rules apply only accepted codes.

## 3. Held now

**Table 0072.1. Local models held now**

*Provides: The local models already on the controlled machine and what each can do for medical terms.*

| No. | Model | Useful for | Not suited to |
| --- | --- | --- | --- |
| 1 | BioMistral 7B, Meditron 7B | Drafting criteria, explaining terms | Assigning codes unchecked |
| 2 | nomic-embed-text, all-MiniLM, multilingual MiniLM | General search over term lists | Fine medical distinctions |
| 3 | Stanza English | General language processing | Medical coding without its biomedical packages |
| 4 | Qwen3 8B | Turning a written criterion into a structured draft rule | Authority on terms |

## 4. Vocabularies to source

**Table 0072.2. Vocabularies**

*Provides: Each vocabulary, the definition area it serves and the licence position to confirm.*

| No. | Vocabulary | Serves | Licence position to confirm |
| --- | --- | --- | --- |
| 1 | ICD-11 | Clinical conditions | CC BY-ND 3.0 IGO; WHO supplies a local container that needs internet only when first run |
| 2 | LOINC | Biological tests | Free; terms accepted at download |
| 3 | UCUM | Units | Open |
| 4 | SNOMED CT | Clinical findings and procedures | Affiliate licence; no SNOMED International charge in member countries including Switzerland; annual usage statement |
| 5 | RxNorm prescribable content | Treatment history | Full release needs a UMLS licence; confirm the terms of the prescribable subset |
| 6 | WHODrug Global | Treatment history | Paid subscription by quotation |
| 7 | ATC/DDD | Medicine classes | Terms not confirmed; permission believed needed |
| 8 | MedDRA | Adverse events | Free to regulators, academics and non-profits; commercial fee by turnover |
| 9 | HPO, MONDO, HGNC | Phenotypes, diseases, genes | Open licences |

## 5. Further local models to try

**Table 0072.3. Candidate models**

*Provides: Models that could be run locally to find and code medical terms, with the licence concern for each.*

| No. | Model | Job | Licence concern |
| --- | --- | --- | --- |
| 1 | SapBERT (English) | Links a phrase to a coded concept | Model tagged Apache 2.0; multilingual versions name no licence |
| 2 | GLiNER-BioMed | Finds medical terms in text | Apache 2.0 on the checkpoints seen |
| 3 | MedCPT | Medical search embeddings | Reported public domain; query encoder to check |
| 4 | scispaCy | Finds terms and abbreviations | Model licences not confirmed |
| 5 | MedCAT | Finds and codes terms | Elastic License 2.0: restricts offering it as a hosted service |
| 6 | MedGemma 1.5 4B | Medical language model | Google health model terms, not open source |

SapBERT's training draws on UMLS, so its use should be checked against the UMLS terms.

## 6. Proposed order

1. ICD-11 local container, LOINC and UCUM: enough to code Clinical and Biological rules.
2. SapBERT English and GLiNER-BioMed, measured against a hand-coded reference list before use.
3. Apply for the SNOMED CT affiliate licence.
4. Medicine coding: decide RxNorm, ATC or WHODrug.

Each addition is registered in CTMS-DOC-0015 and CTMS-DOC-0018 first. All run on a CPU or the 8 GB graphics card, one at a time.

## 7. Decisions needed

1. Is the sponsoring organisation commercial or non-commercial? It sets the MedDRA and WHODrug cost.
2. Permission to download and install the first step.
3. Which languages must be coded.

## 8. Sources

- https://www.snomed.org/member/switzerland
- https://icd.who.int/docs/icd-api/ICDAPI-DockerContainer
- https://icd.who.int/icdapi/docs2/license
- https://who-umc.org/whodrug/subscription/subscription-types/
- https://en.wikipedia.org/wiki/MedDRA
- https://www.nlm.nih.gov/research/umls/rxnorm/docs/termsofservice.html
- https://forums.ohdsi.org/t/licensing-terms-for-vocabulary-download/19628
- https://github.com/cambridgeltl/sapbert/issues/15
- https://github.com/CogStack/MedCAT
- https://github.com/ds4dh/GLiNER-biomed
- https://huggingface.co/ncbi/MedCPT-Article-Encoder
- https://huggingface.co/google/medgemma-1.5-4b-it
