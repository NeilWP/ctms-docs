---
doc_id: CTMS-DOC-0003
title: "Study Workbench data conventions (YAML and Markdown)"
doc_type: standard
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
migrated_from: "precsion-med-react/docs/STUDY_DATA_CONVENTIONS.md"
---

# Study Workbench data conventions (YAML and Markdown)

## Study Workbench: data conventions (for humans and agents)

Principle: **YAML and Markdown are the source of truth.** Everything the Study Workbench shows is a plain file under `public/data/study/`. No rebuild is needed to change content. Agents read and write these files directly; the React app is only a viewer/editor over them.

## Layout

```
public/data/study/
  access_policy.yaml            roles, sensitivity levels, per-object-type read/write rules, demo identities
  team.yaml                     flat people records (no accounts); referenced by id
  library/
    _index.yaml                 manifest: list of article ids (static hosting cannot list folders)
    KB-001.md ...               one article per file
  studies/
    _index.yaml                 manifest: list of study ids
    <STUDY-ID>/
      study.yaml                title, phase, compliance tier, stages + gates, current stage, object id list
      objects/<OBJ-ID>.md       one study object per file
```

## Markdown object format

YAML frontmatter, a blank line, then the Markdown body.

```markdown
---
id: OBJ-002
type: methodology        # must be a key under object_types in access_policy.yaml
stage: protocol          # must be a stage code in study.yaml
name: Design synopsis
---

Body text in Markdown.
```

## Rules an agent must follow

1. **Add a file, then add its id to the manifest** (`library/_index.yaml`, `studies/_index.yaml`, or the `objects:` list in `study.yaml`). A file not in a manifest is invisible.
2. `type` must exist in `access_policy.yaml`. The type decides sensitivity, who can read, who can write and whether a reason is required. Never invent a type without adding its rule.
3. **Library writes need the LIBRARIAN role.** An agent acting on the library must run as a Librarian identity.
4. Subject-level types (`subject_pseudonymised`, `subject_identifiable`, `unblinding_key`) are Restricted. Do not copy their content into any other file, log or prompt.
5. Ids are stable and never reused. Do not rename a file; supersede it with a new id and note the link in the body.
6. Every agent read/write of a sensitive object must be recorded with who, what, when and (where `purpose_required: true`) why. In the demo this is the hash-chained audit log in the app; in production it is server-side.
7. Dates are ISO 8601. Keep one fact per file where practical.

## Access model (summary)

Roles: LIBRARIAN, RESEARCHER, CLINICIAN, TRIAL_MANAGER, TRIAL_ADMIN, DATA_MANAGER; GLOBALADMIN holds all. Sensitivity: 1 Reference, 2 Internal, 3 Confidential, 4 Restricted. The workspace is desktop-only by design (data leakage and sovereignty).

## Deferred

The demo identity picker and audit store are client-side placeholders. Real sign-in, a server-side append-only audit store, and device-posture enforcement replace them later without changing these file formats.
