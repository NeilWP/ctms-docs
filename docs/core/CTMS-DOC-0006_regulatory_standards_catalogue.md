---
doc_id: CTMS-DOC-0006
title: "Regulatory standards catalogue"
doc_type: design
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
migrated_from: "MedTec-Compliance/ctms-Code/001 STANDARDS/ctmsRegulatoryStandardsCatalogue.md"
---

# Regulatory standards catalogue

# Regulatory Standards Catalogue

Machine-readable catalogue of EU/UK/US regulatory standards for:
1. Formularies
2. Active Pharmaceutical Ingredients (API) GMP standards
3. Software API / health data interoperability standards
4. Hospital and care home equipment regulation
5. Compliance/security overlay standards

## Files
1. `standards_catalogue.json` — full structured source, includes machine-readability notes per entry
2. `standards_catalogue.csv` — flat export for spreadsheet/database import

## Schema (JSON)
1. `id` — sequential identifier
2. `domain` — one of the five domains above
3. `name` — standard/regulation name
4. `body` — issuing/regulatory body
5. `jurisdiction` — EU / UK / US / International
6. `scope` — one-line description
7. `url` — canonical official source link
8. `machine_readable` — boolean, whether the standard itself is published in structured/API form
9. `machine_readable_notes` — detail on access method

## Maintenance
1. Last compiled: 2026-09-11
2. Verify each entry's current version before relying on it for a compliance decision — links point to living pages that update independently of this catalogue
3. Recommended cadence: quarterly review, or on notice of regulatory change (e.g., EHDS implementing acts, FDA rule updates)

## To publish on GitHub
1. `git init`
2. `git add .`
3. `git commit -m "Initial regulatory standards catalogue"`
4. `git remote add origin <your-repo-url>`
5. `git push -u origin main`
