---
doc_id: CTMS-DOC-0056
title: "Survey engine design"
doc_type: design
channel: survey
version: "0.1"
status: DRAFT
owner: GLOBALADMIN
created: 2026-11-23
migrated_from: ""
---

# Survey engine design

## 1. Purpose

A hypothesis-first survey engine, surfaced in the CTMS app and sold on AWS Marketplace as a metered, licensed service. The user states the hypothesis, the market sector and what the survey must prove or disprove. The engine then guides question design, population and sample size, respondent collection and results.

## 2. Method (quantitative design rules)

1. State H0 and H1 as testable statements before any question is drafted.
2. Declare the population, sampling frame and sampling method (probability or non-probability, with the bias disclosed).
3. Fix alpha, power and minimum effect size, then compute the required sample size. Show the calculation and the assumed response rate.
4. Every question maps to a construct and to a hypothesis. A question that maps to neither is flagged.
5. Declare the scale type per question (nominal, ordinal, interval-treated Likert). It governs which tests are valid.
6. Report reliability (Cronbach alpha) for multi-item scales and flag leading, double-barrelled or unbalanced items.

## 3. Objects

| Object | Content |
|---|---|
| Survey | hypothesis, sector, objective, population, sample size, status, version |
| Question | text, type (Likert, multiple choice, single choice, numeric, free text), construct, order |
| ValidValueSet / ValidValue | permitted answers per question (for example 5-point Likert labels and codes) |
| Respondent | pseudonymous id, population stratum, consent, status |
| Response | respondent, question, value, timestamp |
| TokenLedger | tenant, call, input tokens, output tokens, weighted cost, balance |
| Licence | tenant, plan, token allowance, expiry, Marketplace entitlement |

## 4. Token weighting

Output tokens cost more than input tokens. Each call is weighted: weighted_units = input_tokens x W_in + output_tokens x W_out, with W_in and W_out held in configuration per model. The ledger debits the tenant balance before the call (reserve) and settles after (actual). A call is refused when the balance is insufficient. Marketplace metering reports weighted units.

## 5. Architecture (all AWS)

Client (CTMS React channel `survey`) -> Amazon API Gateway (HTTP API, authoriser checks licence) -> AWS Lambda (.NET 8, Native AOT, compiled so no source ships) -> DynamoDB (surveys, questions, respondents, responses, ledger, licences) and S3 (exports, imports). Model calls go to the LLM provider from Lambda only. No customer-installable binary exists. The IP stays server-side.

Estimated cost at about 1M requests a month: about $25 a month, about $300 a year, excluding LLM tokens (passed through) and the Marketplace seller fee.

## 6. Decisions and open points

- The engine is not routed through nrgCore. Registration and auth follow the CTMS Node API and common-component pattern.
- Webland SQL Server (RDB8) is not in the Marketplace path. It may hold the CTMS-side register and a local development copy only.
- Open: DynamoDB single-table versus table-per-object; LLM provider and model list; W_in and W_out values; Marketplace pricing dimension; tenant isolation (partition key per tenant).
- Open: respondent privacy, consent wording and retention (GDPR) before respondents are collected.

## 7. Build order

1. This design (CTMS-DOC).
2. React feature `survey_engine` in channel `survey` (hypothesis wizard, question builder, sample-size calculator).
3. Data model as DynamoDB table definitions plus a SQL mirror for the register.
4. Lambda functions (create survey, add question, compute sample size, record response, ledger debit).
5. API Gateway, licence authoriser, Marketplace metering.
