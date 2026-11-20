---
doc_id: CTMS-DOC-0002
title: "Scripting language choices for the PrecMed landscape"
doc_type: decision
channel: core
version: "0.1"
status: DRAFT
owner: SITE_ADMIN
created: 2026-11-20
migrated_from: ""
---

# Scripting language choices for the PrecMed landscape

**Decision status: PROPOSED. Needs approval by the project owner before it binds.**

## 1. Context

The PrecMed landscape has several kinds of code with different needs: a browser front end, cloud functions, a relational database, a .NET backend, data engineering and automation, statistical analysis for clinical outputs, machine learning, and Windows host administration. Left unmanaged this produces a different language for every task, which widens the skills, review and validation burden and makes the platform harder for agents to maintain consistently. For an ISO audit and GxP-style validation, each additional language is a further set of tools, versions and controls to qualify.

## 2. Decision

Use one general scripting language, **Python 3.12**, for tooling, automation, data engineering and ETL, machine learning and cloud functions. Use specialist languages only where a specialist job demands them.

- **Python 3.12:** the register tool (`precmed-tools`), ETL and ingestion jobs, ML (PyTorch), analytics glue, and AWS Lambda functions. Proposed Lambda runtime: Python 3.12. If accepted, this closes open decision 12.4 of CTMS-STD-001.
- **R (with RStudio):** statistical analysis whose outputs feed the statistical analysis plan and the clinical study report, using pinned package versions (renv).
- **T-SQL (SQL Server 2025):** all database objects (tables, procedures, views, functions). No business rules outside the database that belong in it.
- **JavaScript (React, JSX):** the browser front end only, presentation and wiring, with no business rules.
- **C# (.NET 8):** the existing `precmed-engine` backend is retained; no new scripting is added in C#.
- **PowerShell:** Windows host administration only (services, scheduled tasks, environment); no business logic.
- **YAML and Markdown:** configuration, policy, data definitions and documents (see the standards execution document).

JSON is used only at external interfaces that require it.

## 3. Criteria

1. **Agent-friendly and reviewable:** readable, widely understood text languages that agents and people can both write and review.
2. **Ecosystem fit:** Python for ML and data (PyTorch, pyodbc, boto3); R for validated biostatistics; T-SQL for the database engine in use.
3. **Validation burden:** fewer languages means fewer toolchains to pin, test and qualify; every language needs version pinning, a lockfile and automated tests.
4. **Data sovereignty:** all chosen languages run locally or on-premises and in an isolated environment; none requires sending data to a third party.
5. **Maintainability:** one scripting language for most glue code keeps the skill base and review surface small.

## 4. Alternatives considered

- **Node.js for all scripting and Lambdas:** consistent with the front end, but weaker for statistics and machine learning, so Python would still be needed.
- **.NET for all services and scripts:** consistent with the existing engine, but heavier for scripts and automation, and a poorer fit for the ML and data tooling.
- **R for everything:** excellent for statistics, poor for services, automation and cloud functions.
- **Shell scripting (Bash) for automation:** not portable on the Windows host and hard to test and audit.

## 5. Consequences

- Python and R environments are pinned (requirements lockfile, renv lockfile) and recorded with each analytic or model asset.
- Every script is a registered asset created through the tooling and carries automated tests.
- Lambda functions are written in Python 3.12 once this decision is approved; the `runtime` field of the generated `lambda.yaml` is then set accordingly.
- New languages are not introduced without a new decision document.

## 6. Review

Reviewed when a new kind of workload appears, or at least annually. Approval and any change are recorded in the document status and version.
