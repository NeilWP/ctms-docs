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

## 8. Storage in S3 through the shared gateway

The owner proposed S3 storage reached through the shared gateway (BFF), with the existing credential facility. That facility is in the gateway, not in nrgCore: the gateway reads shared keys from the AWS secret store and signs short-lived upload addresses with its own cloud role. The site's podcast upload already works this way. The CTMS interface (Node) therefore needs no AWS credentials, and the signing does not need to be moved into it.

**Table 0073.6. Filing a document in S3**

*Provides: the order of calls between the browser, the gateway, the CTMS interface and the storage bucket when a file is added.*

| No. | Step | Who does it |
| --- | --- | --- |
| 1 | The browser asks to add a file of a given type and trial | Browser to gateway |
| 2 | The session and permission are checked, the number and name allocated and the item recorded as pending | CTMS interface, called by the gateway with a shared key |
| 3 | A signed upload address valid for a short time is returned | Gateway |
| 4 | The file is uploaded straight to the bucket | Browser |
| 5 | The stored file is checked and fingerprinted, and the item marked filed or refused | Gateway, then CTMS interface |

**Table 0073.7. What has to be set up**

*Provides: the items needed before filing in S3 can work, each of which needs the owner's approval.*

| No. | Item | Note |
| --- | --- | --- |
| 1 | A private bucket with versioning, in the Paris region | Optional object lock keeps approved versions unalterable; it cannot be shortened once set |
| 2 | Gateway role limited to that bucket | No access keys are created |
| 3 | One shared key in the secret store and in the CTMS interface settings | Proves a call comes from the gateway |
| 4 | Gateway routes for add, complete and download, and a gateway deployment | The gateway is shared with other sites |

The alternative, moving signing into the CTMS interface, would place long-lived AWS access keys on the web host. It is not recommended.

## 9. Bucket, trial division and folder tree

A PrecMed bucket already exists, `prec-med-ctis`, in the Paris region with public access blocked and versioning off. It holds the CTIS reference lists. A separate bucket for the document library, `prec-med-library`, was created on 4 December 2026 with the owner's approval, so that versioning, locking and permissions can be set for documents without affecting those lists. It is in the Paris region with all public access blocked, versioning on, encryption at rest, unencrypted connections refused and browser uploads allowed only from the PrecMed site. Object lock is not set. The gateway's role was given leave to add and read objects under the trial division of this bucket only; it cannot list or delete.

The librarian creates and names the folder tree for each trial. The tree is held in the database, not in the bucket: a bucket has no real folders, only object names. Object names are therefore built from permanent identifiers that never change.

**Table 0073.8. What the person sees and what the bucket holds**

*Provides: how the trial, folder and document names a person sees relate to the permanent identifiers used in storage.*

| No. | Level | Person sees | Bucket object name uses |
| --- | --- | --- | --- |
| 1 | Trial | Trial name and code | Trial identifier |
| 2 | Folders | The librarian's tree and names | Nothing |
| 3 | Document | Name built by the naming convention | Document identifier |
| 4 | Version | Version number and status | Version identifier and file extension |

### 9.1 Amending the tree later

Inserting, renaming or moving a branch changes only database records: no file is copied, links keep working and locked versions stay locked. Each change is kept with who, when and why, so the tree as it stood on any date can be shown. Packs already distributed keep the paths they were sent with. A branch that holds documents cannot be removed, only closed to new items. If the paths in storage copied the folder names, every amendment would mean copying and renaming files, which is why they do not.

A download or a distributed pack is given the readable folder path and file name at the moment it is produced.

## 10. Build record, 4 December 2026

The filing foundation is built and committed locally. The database structures and procedures were tested on a local scratch database, the interface refusals were tested locally and the gateway compiles. Nothing has been applied to the live database or deployed, so no file has yet been filed from end to end. There are no screens yet.

Everything below the trial division is driven by the librarian: object types, naming conventions, allowed extensions, size limits, sensitivity and the folder tree are data the librarian enters, not code.

**Table 0073.9. What was built**

*Provides: the parts of the document library built so far and what each one does.*

| No. | Part | What it does |
| --- | --- | --- |
| 1 | Five database tables and a role check (CTMS-TBL-0062 to 0066, CTMS-FNC-0002) | Types, folders, folder history, documents and versions; checked versions and history cannot be changed |
| 2 | Six procedures (CTMS-PRC-0070 to 0075) | Define a type, change the tree, list the library, begin a filing, record the check, find a download |
| 3 | CTMS interface (CTMS-API-0012) | Session and shared key checks; holds no storage credentials |
| 4 | Gateway service | Signs uploads for 15 minutes and downloads for 5, checks size and file signature, fingerprints the file |

Filing is by librarians and global administrators. A file is at most 100 MB. Approval by a second person, distribution packs and the screens are not built.
