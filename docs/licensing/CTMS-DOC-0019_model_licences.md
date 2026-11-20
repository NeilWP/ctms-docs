---
doc_id: CTMS-DOC-0019
title: "External model licences"
doc_type: design
channel: licensing
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# External model licences

## 1. Purpose

Register of external models, local and hosted, with licence and provider terms. Policy is CTMS-DOC-0017. Where each model may be used by data class is in CTMS-DOC-0015. At this version every entry is TO_VERIFY or RESTRICTED: none has yet been read against its licence text.

## 2. Local models (weights run on the controlled machine)

**Table 0019.1. Local models (weights run on the controlled machine)**

*Provides: Register of local model weights, with origin, licence, whether commercial use is allowed, obligations and verification status.*

| No. | Model | Origin | Licence | Commercial use | Key obligations | Status |
| --- | --- | --- | --- | --- | --- | --- |
| MD-001 | all-minilm | Sentence-transformers project | Apache 2.0 | Yes | Keep notices | TO_VERIFY |
| MD-002 | BioMistral 7B | BioMistral project, based on Mistral 7B | Apache 2.0 stated for the model; training used open-access biomedical text | Yes | Keep notices; review the training-data terms in the model card | TO_VERIFY |
| MD-003 | Llama 3 8B | Meta | Meta Llama 3 Community Licence | Yes, with conditions | Include licence and the required attribution; acceptable-use policy applies; very-large-scale user threshold; derived models must carry the name conditions | TO_VERIFY |
| MD-004 | Meditron 7B | EPFL, based on Llama 2 | Llama 2 Community Licence | Yes, with conditions | Llama 2 acceptable-use policy applies; attribution; research intent noted by the authors, so confirm fitness for a commercial trial platform | RESTRICTED |
| MD-005 | nomic-embed-text | Nomic AI | Apache 2.0 | Yes | Keep notices | TO_VERIFY |
| MD-006 | Qwen3 8B | Alibaba Cloud | Apache 2.0 | Yes | Keep notices | TO_VERIFY |

Models are pulled through Ollama. The Ollama model library entry and the model card are the source for each licence and are archived with the retrieval date.

## 3. Hosted models (called over a provider API)

**Table 0019.2. Hosted models (called over a provider API)**

*Provides: Register of hosted models called over a provider API, with terms, the data-handling points still to confirm and verification status.*

| No. | Provider and model | Terms | Data handling to confirm | Allowed data classes | Status |
| --- | --- | --- | --- | --- | --- |
| MD-007 | Anthropic Claude | Anthropic commercial terms and usage policy | Retention, whether prompts are used for training, regional processing | C, D (CTMS-DOC-0015) | TO_VERIFY |
| MD-008 | Google Gemini | Google API terms and generative AI additional terms | Retention, training use, regional processing | D only until approved | TO_VERIFY, not enabled |

Bring-your-own keys mean each user's own account terms apply to that user's calls. This is recorded so that a sponsor knows the platform does not hold a provider contract on the user's behalf.

## 4. Points an auditor will ask

1. Do any model licences restrict use for medical or clinical purposes? Several community licences carry acceptable-use limits on medical advice; CTMS models only draft and summarise and never make clinical decisions (CTMS-DOC-0015 principle 4).
2. Does the Meditron licence chain, through Llama 2, allow commercial pharmaceutical use? This is the reason for RESTRICTED.
3. Where outputs are derived from a model, are the output terms stated? Record per provider.
4. Are model versions pinned and licence changes tracked on upgrade?

## 5. Open items

- Read each licence and model card and mark VERIFIED with date and reviewer.
- Decide whether Meditron stays in a commercial context or is replaced.
- Obtain the data-processing terms from each hosted provider.
