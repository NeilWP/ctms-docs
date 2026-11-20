---
doc_id: CTMS-DOC-0017
title: "Licence management policy"
doc_type: standard
channel: licensing
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
---

# Licence management policy

## 1. Purpose and scope

This standard governs how CTMS records, checks and complies with the licences of everything it uses that it did not write: external datasets (CTMS-DOC-0018), external models (CTMS-DOC-0019) and external software (CTMS-DOC-0020). An ISO audit or a sponsor due-diligence review will ask what was used, under which terms, and who checked. This set is the answer.

## 2. Rules

1. Nothing external is used until it has an entry in the matching register document, with its licence, version, source and owner.
2. Each entry states: licence name and version, commercial use allowed, redistribution allowed, modification allowed, obligations (attribution, notices, usage restrictions), cost, and the date and person who last verified it against the source.
3. Entries carry one status: VERIFIED (read against the licence text), TO_VERIFY (believed correct, not yet read against the source) or RESTRICTED (use limited by a condition that is recorded).
4. No dependency may go into production with status TO_VERIFY.
5. Licence text is kept as received (a copy or a pinned link with retrieval date). A summary never replaces it.
6. A version change that alters the licence is a controlled change and re-opens verification.
7. Licensed content (for example controlled medical vocabularies) is held in a controlled store and is not committed to any repository.
8. Terms that restrict use by purpose, field or user group are checked against the platform's intended use: clinical trial management, including commercial pharmaceutical sponsors.

## 3. Licence classes

**Table 0017.1. Licence classes**

*Provides: The licence classes (permissive, copyleft, community, commercial, public sector, provider terms), with what each means, examples and how each is handled.*

| No. | Class | Meaning | Examples | Handling |
| --- | --- | --- | --- | --- |
| 1 | Permissive | Use, modify, redistribute with notice | MIT, BSD, Apache 2.0 | Keep notices; record in register |
| 2 | Copyleft | Derived work carries the same terms | GPL, AGPL | Legal review before linking or distributing |
| 3 | Community licence with use terms | Free but with acceptable-use or scale conditions | Llama community licences | Record conditions; confirm intended use complies |
| 4 | Commercial or subscription | Paid or contract-based | SQL Server, MedDRA | Contract on file; seat and use limits tracked |
| 5 | Public sector reuse | Published for reuse with conditions | EMA, ICH | Acknowledge source; keep official wording |
| 6 | Provider API terms | Terms of service of a hosted model | Anthropic, Google | Data-use and retention terms checked against CTMS-DOC-0014 |

## 4. Roles

SITE_ADMIN owns this standard and the registers. The LIBRARIAN files licence texts in the knowledge base. TRIAL_MANAGER confirms that a dataset or model needed for a study is licensed for that use. A legal reviewer, named outside the platform, signs off copyleft and community-licence use.

## 5. Review cycle

Quarterly: confirm each active entry is current. On every addition: verify before use. On every release: regenerate the software bill of materials and compare with CTMS-DOC-0020.

## 6. Interaction with other controls

Where a licence restricts where data may go, or what a provider may do with prompts, the stricter of the licence and CTMS-DOC-0014 applies. Provider data-retention and training terms are recorded in CTMS-DOC-0019.

## 7. Open items

- Name the legal reviewer.
- Choose a tool to generate the software bill of materials for JavaScript, Python, .NET and R.
- Confirm the commercial or academic status of the sponsoring organisation, since MedDRA and other terms depend on it.
