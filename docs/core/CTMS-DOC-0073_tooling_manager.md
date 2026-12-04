---
doc_id: CTMS-DOC-0073
title: "Tooling Manager and document library: proposal"
doc_type: design
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-12-04
migrated_from: ""
---

# Tooling Manager and document library: proposal

## 1. Purpose

A light Tooling Manager under Administration. It names every file that is not a database object, puts it in the right place, records it, and builds the document library that is distributed.

## 2. What exists

The command line tool already allocates numbers, derives names and creates files from `kinds.yaml`, and records them in a register on the development computer. The site cannot see it and no screen manages it. The proposal puts a screen over the same rules rather than adding a second set. Database objects stay with the command line tool.

## 3. What the tooling manager defines

**Table 0073.1. What the tooling manager defines**

| No. | Definition | What it holds | Example |
| --- | --- | --- | --- |
| 1 | Object type | Name, file extensions, sensitivity, who may create it | Protocol, form, report, diagram, data file |
| 2 | Naming convention | Pattern built from parts (prefix, trial, type, number, short title, version), with a live example | `CTMS-PRO-0001_dose_finding_v1.0.docx` |
| 3 | Location | Folder chosen with a folder picker, with an optional sub-folder pattern | Library / Trials / trial code / Protocols |
| 4 | Distribution | Which locations receive a published copy, and who may read it | Sponsor pack, site pack |

## 4. How a document is filed

**Table 0073.2. How a document is filed**

| No. | Step | What happens |
| --- | --- | --- |
| 1 | Add | A person chooses the object type and trial and adds the file |
| 2 | Name | The system allocates the number and builds the name; nobody types it |
| 3 | Store | The file goes to the location of its type, with a content fingerprint |
| 4 | Approve | A second person approves; the version is then fixed |
| 5 | Distribute | Approved versions are copied to their distribution locations and the copy is recorded |

Nothing is overwritten or deleted: a change is a new version and a withdrawn item is marked withdrawn. A change to a naming convention applies to new items only.

## 5. Folder picker

A web page cannot read or write folders on a person's computer or network by their full path, and phones offer even less. The picker therefore browses folders that the system itself can reach.

**Table 0073.3. Folder picker**

| No. | Where the library lives | Effect |
| --- | --- | --- |
| 1 | Storage held by the site (recommended first) | Works from any device; people download copies |
| 2 | Cloud storage, such as an S3 bucket | Scales and can keep records unalterable; needs an account and a cost decision |
| 3 | Network or local folders through a small agent on one computer | Files appear in your own folders; the agent must be installed and running |

## 6. Phases

**Table 0073.4. Phases**

| No. | Phase | Delivers |
| --- | --- | --- |
| 1 | Definitions | Object types, naming conventions and locations, with the folder picker |
| 2 | Filing | Add, name, store, version and approve |
| 3 | Distribution | Packs, published copies and the record of who received what |
| 4 | Agent | Network or local folders, and one shared register with the command line tool |

## 7. Decisions needed

**Table 0073.5. Decisions needed**

| No. | Decision | Proposal |
| --- | --- | --- |
| 1 | Where the library lives first | Site storage |
| 2 | What distributed means | Packs of approved versions that named people download |
| 3 | Numbering | One number sequence per object type, never reused |
| 4 | Who is the tooling manager | A new role, Tooling Manager, with global administrators included |
