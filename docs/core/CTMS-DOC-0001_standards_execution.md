---
doc_id: CTMS-DOC-0001
title: "Standards execution: how every CTMS asset is created"
doc_type: execution
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
migrated_from: ""
---

# Standards execution: how every CTMS asset is created

## 1. Purpose

This document states the methodology by which the naming and structure standard (CTMS-STD-001) is executed in day-to-day work. It exists so that the standard is applied the same way by every person and every software agent, and so that an auditor can see both the rule and the evidence that it was followed.

## 2. The rule

**Every new CTMS object is created through the register-backed tooling (`ctms-tools`, command `ctms.py new`). No object is created by hand.**

An object is anything governed by CTMS-STD-001 section 4: a React feature, a Lambda function, a SQL table, procedure, view or function, an ETL job, a BI dataset or report, an R or Python analysis, a PyTorch model, a data-file set, or a controlled document. This applies equally to humans and to agents (including Claude and agents developed for the app). An agent that cannot use the tool does not create the object; it raises the need instead.

## 3. Format of the source of truth

YAML and Markdown are the source of truth for configuration, policy, content and documentation. Structured data is YAML. Narrative documents are Markdown with a YAML frontmatter block. JSON is used only where an external interface requires it. Reasons: both are plain text, diff cleanly in version control, are readable by people and agents alike, and need no special tooling to audit.

## 4. Procedure

1. **Plan the object.** Decide kind, channel, feature code and, where the kind needs them, verb or entity (document type for documents). Run `python ctms.py kinds` to see the kinds and what each requires.
2. **Dry run.** `python ctms.py new <kind> ... --dry-run` shows the derived name, the folder and the files that would be created. Nothing is written or numbered.
3. **Create.** Run the same command without `--dry-run`, with `--by` naming the actor (for example `agent:claude`) and `--reason` stating why. The tool validates the inputs, allocates the register number, writes the files with the number in their header, and appends a hash-chained register event.
4. **Complete the content.** Replace every `TODO` in the generated files. For database objects, describe every table, column and procedure (extended properties). Do not rename files or remove the register number.
5. **Check.** Run `python ctms.py check`. It must report no problems: every numbered file is registered, every active asset has a file, and every document in the documentation repository is at `docs/<channel>/CTMS-DOC-NNNN_<slug>.md`.
6. **Record.** Commit with a message that states what and why. Code is committed to local git only. Documents are committed and pushed to the documentation repository.

## 4a. Changing or removing an object

Objects are never renamed. To replace one, create the new object through the tool and retire the old one (`python ctms.py retire <number> --reason "..."`), which records who, when and why. A register reset or hard deletion is not part of normal operation and needs an approved change record.

## 5. Responsibilities

- **Authors (human or agent):** create objects only through the tool; supply an accurate reason; run the check before finishing.
- **Site admin:** owns the platform naming conventions and the tool configuration (`kinds.yaml`, `config.yaml`); approves changes to them.
- **Quality lead:** reviews the register and check output as audit evidence; moves documents to APPROVED.

## 6. Evidence

- The register database `ctms_registry` (numbers, kinds, names, paths, status) and its append-only, hash-chained event trail (`reg.usp_asset_verify_chain` must report zero broken links).
- The exported snapshots `register/assets.yaml` and `register/data_dictionary.yaml`.
- The output of `python ctms.py check`, retained per release.

## 7. Exceptions

Only these are outside the scheme: the root standard (`STANDARDS_NAMING_AND_STRUCTURE.md`), the repository `README.md` landing page, and the bootstrap scripts that create the register itself. Any other file that does not follow the scheme is a non-conformance.

## 8. Disclosure of the baseline

The register and the documentation repository were baselined once, on 2026-11-20, before any controlled use began. The register number prefix was changed to `CTMS` (clinical trial management system), all assets were re-created through the tool, and numbering restarted at 0001. The reset was done by direct database action, outside the tool, on the instruction of the project owner; a full copy of the earlier state was taken first. It is recorded here so that the start of the event trail is explained.

## 9. Standard commit comment

Every commit to the documentation repository (and every code commit) carries a comment in this fixed form, so the git history can be read against the register:

```text
<ASSET-NO>[, <ASSET-NO>...] <verb>: <summary, 72 characters or fewer>

Reason: <why the change was made>
Supersedes: <ASSET-NO>[, ...]      (only when an asset replaces another)
Retires: <ASSET-NO>[, ...]         (only when assets are retired)
Check: ctms.py check OK (<n> registered assets traced)
By: <human name or agent:name>
```

- **Asset numbers** are the register numbers of every asset the commit adds or changes (for example `CTMS-DOC-0012`). A commit that touches no governed asset uses `CTMS-STD-001` for the root standard, or `CTMS-README` for the landing page.
- **Verb** is one of `add`, `change`, `supersede`, `retire`.
- **Reason** is mandatory and should match the `--reason` given to the tool.
- **Check** records that `python ctms.py check` passed immediately before the commit. A commit is not made if it fails.
- Commit comments are never edited after pushing; a correction is a new commit.

Example:

```text
CTMS-DOC-0008, CTMS-DOC-0009 supersede: revise subject schedule design

Reason: protocol amendment 2 changes the visit windows
Supersedes: CTMS-DOC-0008
Retires: CTMS-DOC-0008
Check: ctms.py check OK (16 registered assets traced)
By: agent:claude
```
