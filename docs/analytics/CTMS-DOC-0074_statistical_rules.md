---
doc_id: CTMS-DOC-0074
title: "Statistical symbol rules, test rules and paid formula runs"
doc_type: design
channel: analytics
version: "0.1"
status: DRAFT
owner: DATA_MANAGER
created: 2026-12-04
migrated_from: ""
---

# Statistical symbol rules, test rules and paid formula runs

## 1. Purpose

Rules are attached to statistical symbols and to formulas, so that a formula can be checked, fed from data, run and charged for. A symbol or letter with no rule is reported and never guessed.

## 2. What is built

| Part | Content |
| --- | --- |
| Symbol dictionary (CTMS-DFL-0009) | 43 symbols added to the first 125, giving 168. |
| Symbol rules (CTMS-DFL-0011) | 173 rules: one for each symbol (the ten digits share one), and for layouts and named functions. |
| Test rules (CTMS-DFL-0011) | One for each of the 17 built-in formulas, with test cases that include a refusal. |
| Formula editor (CTMS-RFE-0071) | A rules panel: rules attached, letters and what they stand for, missing parts, values refused, values worked out from others. |
| Rules Manager (CTMS-DOC-0068) | Two kinds of rule, symbol and test, in area STATISTICS; a button loads them as drafts. |
| Saved formulas | What each letter stands for is saved with each version. |

## 3. Is the symbol list complete?

No, and no list can be. The first list lacked, among others, the partial derivative, set, implication, quantifier, floor and ceiling signs and the number sets; these are now included. A sign outside the list is shown as having no rule.

## 4. How a formula is judged

1. Every sign must have a symbol rule.
2. Every sign must have what its rule asks for beside it; empty boxes and unpaired brackets are named.
3. Every letter must have a meaning. A built-in formula, or a copy using the same letters, takes it from its test rule; otherwise the person chooses.
4. Values must meet the limits of each letter and the checks of the test. A value left empty is worked out where a rule says how (count, total, mean, sample standard deviation).
5. A formula is ready to run when all of this holds, it has a test rule and the calculator can work out every sign.

The same JavaScript decides this in the browser and in the Node API.

## 5. Status of the rules

All rules are drafts written by us and need review by a biostatistician. The editor uses the copy built into the site. The Rules Manager holds the copies that are approved; a second Rule Manager approves each. Using the approved copies in place of the built-in ones comes with the run service.

## 6. Not yet built

| Stage | Content |
| --- | --- |
| Run service | Node API prepares the values, builds a run request without subject identifiers and runs it; run record and usage ledger. |
| Payment stub | Two calls, entitled and meter, shaped for AWS Marketplace; AWS limits to be checked against its documentation when the real adapter is written. |
| Lambda | Node.js in eu-west-3 with the same code and test cases; if unavailable, the approved rules run locally, the result is marked local and is not metered. |
| Approved snapshot | The approved rules exported with a fingerprint for the run service and the local fallback. |
| Data sets | Subject answers (synthetic only), then file upload. |

Checks that need a record for each subject (one row for each subject, the same subjects twice) wait for data sets.

## 7. Languages

Rules are YAML, requests and rule copies JSON, documents Markdown, and the checker and calculator JavaScript. No Spark. P-values will need an open source JavaScript statistics library, to be entered in the licence register and tested against published reference values. ANCOVA, mixed models and ordinal regression fitting remain exported package code.

**Proposed amendment to the scripting decision (CTMS-DOC-0002), for approval:** JavaScript may also hold rules shared by the browser, the Node API and Node Lambdas; Python remains for the register tool, data jobs and machine learning.

## 8. Candidate tests and probability tools (proposed, not approved)

Agreed in discussion: add probabilities and Monte Carlo simulation (with a recorded seed, so a run can be repeated). Black-Scholes is left out.

| Batch | Area | Candidates | Runs in JavaScript |
| --- | --- | --- | --- |
| 1 | Probability | Normal, t, chi-square, F, binomial and Poisson distributions; Bayes' rule; p-values for the present tests | Yes, with the statistics library |
| 1 | Proportions and risk | One and two proportion tests, exact binomial, McNemar, risk difference, relative risk, number needed to treat | Yes |
| 1 | Means and ranks | One sample t, one-way ANOVA, Wilcoxon signed-rank, Friedman | Yes |
| 1 | Diagnostics and agreement | Sensitivity, specificity, predictive values, Cohen's kappa, Bland-Altman, Cronbach's alpha | Yes |
| 2 | Design | Sample size and power, equivalence and non-inferiority, Bonferroni, Holm and Hochberg corrections | Yes |
| 2 | Simulation | Monte Carlo power, probability of success, bootstrap intervals, permutation tests | Yes; large runs need the Lambda |
| 2 | Association and assumptions | Pearson and Spearman correlation, simple linear regression, Levene, Shapiro-Wilk | Yes; to be validated with care |
| 3 | Survival | Kaplan-Meier, log-rank, incidence rate ratio | Yes |
| 3 | Models | Cox, logistic and mixed models, ANCOVA | No: exported package code |

**Batch 1 built.** The tests are collated in six families: descriptive, probability, proportions and risk, means and ranks, diagnostics and agreement, and models (39 tests, each with its test rule). A family can be run as a whole: each value is entered once, every test that can answer does, and the others say what they still need or why they refuse. Distributions come from jStat 1.9.6 (MIT, in the licence register, still to be verified). Results are checked against published table values and hand-worked examples; they are not validated for trial analysis. Batches 2 and 3 are not built.

Each added test needs its formula, test rule, test cases against published reference values and a biostatistician's review.
