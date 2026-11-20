---
doc_id: CTMS-DOC-0018
title: "External dataset licences"
doc_type: design
channel: licensing
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# External dataset licences

## 1. Purpose

Register of external datasets, vocabularies and reference sources, with licence status. Policy is CTMS-DOC-0017. Data classes and handling are in CTMS-DOC-0014. Status values: VERIFIED, TO_VERIFY, RESTRICTED. At this version every entry other than the synthetic data is not yet read against the source: the terms below are the working understanding and must be verified before production use.

## 2. Register

**Table 0018.1. Register**

*Provides: Register of external reference datasets (EMA, ICH, EUR-Lex, MedDRA, WHO-DD, CDISC, LOINC, PubMed, synthetic data), with use, licence or terms, cost, obligations and verification status.*

| No. | Dataset | Used for | Licence or terms | Cost | Key obligations | Status |
| --- | --- | --- | --- | --- | --- | --- |
| DS-001 | CDISC CDASH and SDTM standards | Data capture and tabulation alignment | CDISC copyright licence for standards | Free to use per CDISC terms | Attribution; do not republish modified standards as CDISC | TO_VERIFY |
| DS-002 | CDISC controlled terminology | Coded values | Published through NCI EVS | Free | Version tracked | TO_VERIFY |
| DS-003 | EMA and CTIS public reference material | Dossier structure, regulatory catalogue | EMA legal notice and reuse policy | Free | Acknowledge source; do not alter official wording | TO_VERIFY |
| DS-004 | EU regulations and directives (EUR-Lex) | Regulatory catalogue | EU reuse decision, free reuse with source | Free | Cite source | TO_VERIFY |
| DS-005 | ICH guidelines (E6(R3) and others) | Regulatory catalogue, standards references | ICH copyright, reproduction permitted with acknowledgement and no modification | Free | Acknowledge ICH; keep text unmodified; link to the official source | TO_VERIFY |
| DS-006 | LOINC (if used for measurements) | Observation codes | Regenstrief LOINC licence | Free | Include required copyright notice | TO_VERIFY |
| DS-007 | MedDRA | Coding of adverse events | MSSO subscription; fee depends on organisation type | Paid for commercial users | Subscription in force; licensed content held in a controlled store; no redistribution; version tracked | RESTRICTED |
| DS-008 | PubMed abstracts and PubMed Central articles | Hypothesis and methodology support | Varies by record; open-access subset has per-article licences | Free | Check each article's licence before reproducing text; keep citations | RESTRICTED |
| DS-009 | Synthetic subject data generated in CTMS | Demonstration | Own work | None | Contains no real subjects | VERIFIED |
| DS-010 | WHO Drug Dictionary | Coding of concomitant medication | Uppsala Monitoring Centre licence | Paid | Licence in force; controlled store; no redistribution | RESTRICTED |

## 3. Notes for the sponsor review

- MedDRA and the WHO Drug Dictionary are required for real safety and medication coding. They are not needed for the demonstration, which uses synthetic data and placeholder coding.
- Retrieval stores that embed ICH, EMA or literature text must keep the source and licence with each chunk so that any generated passage can be traced and its reuse terms known.
- No licensed vocabulary content is committed to any repository.

## 4. Open items

- Confirm organisation type for MedDRA subscription fees and obtain the subscription.
- Obtain the Uppsala Monitoring Centre licence if concomitant medication coding is required.
- Decide whether LOINC is used at all.
- Record the retrieval date and source link for each licence text.
