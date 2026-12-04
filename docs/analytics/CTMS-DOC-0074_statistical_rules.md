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

## 9. Run service

### 9.1 Order of running

Lambda first; if it cannot be reached, a tunnel to a Node API on the local Ubuntu machine; otherwise the run is reported as not available. The Ubuntu machine sleeps from 20:00 to 00:01 Europe/Zurich, so there is no second runner then. This replaces the local fallback described in section 6.

### 9.2 What is built (not deployed)

The run function CTMS-LMB-0001 in Node.js. It runs one test or one family with the same code as the browser, with the rules built into the package, and returns their fingerprint with every answer. It is called directly, has no public address and no database access, and never logs values.

### 9.3 Size and delivery

| Size of the request | Delivery |
| --- | --- |
| Up to 5 MB | Values sent with the call (AWS allows 6 MB). |
| Up to 200 MB uncompressed | The data set is put in a private bucket, compressed; the call carries its key and fingerprint. The copy expires after 7 days. |
| Larger | Refused. Splitting a run is not designed. |

Every answer reports the bytes sent, the number of values, the time taken and the memory used.

### 9.4 Measurements

Measured on the development machine with the packaged function; figures in Lambda will differ.

| Test | Values per list | JSON | Compressed | Read and work | Peak memory |
| --- | --- | --- | --- | --- | --- |
| Sample standard deviation | 100,000 | 0.6 MB | 0.2 MB | 0.1 s | 65 MB |
| Sample standard deviation | 1,000,000 | 5.6 MB | 1.9 MB | 0.5 s | 135 MB |
| Sample standard deviation | 5,000,000 | 28 MB | 9.4 MB | 2.5 s | 388 MB |
| Sample standard deviation | 18,000,000 | 101 MB | 34 MB | 9.6 s | 1,241 MB |
| Wilcoxon signed-rank | 5,000,000 | 82 MB | 13 MB | 4.3 s | 943 MB |

The function is set to 2,048 MB and 300 seconds. The 200 MB limit has not been measured; ranking tests need the most memory.

### 9.5 The web SQL Server

Decided: requests are routed by the shared gateway (BFF), both to AWS and to the Node API. The Node API controls access to data. The run function reads its data directly from the web SQL Server, only through the dedicated views of section 10.

### 9.6 Still to build

Deployment of the function and its bucket; the Node API route that prepares, stores and calls; the Ubuntu runner and tunnel; run record, usage ledger and payment stub; data sets. The views, login and generator of section 10.

## 10. Data views for runs (designed, not built)

### 10.1 Rule

One view serves one trial and one test. A view never holds rows of another trial or another test. There is no shared view filtered by an identifier.

### 10.2 Route of a run

| Step | Who | What happens |
| --- | --- | --- |
| 1 | Browser, through the gateway | Asks the Node API to run a test for a trial. |
| 2 | Node API | Checks the person's right to the trial and that the test and its data bindings are approved, makes the view if it does not exist, records the run. |
| 3 | Gateway | Calls the run function with the run number, trial, test and view name issued by the Node API. No values are sent. |
| 4 | Run function | Confirms the view name belongs to that trial and test, reads the view, keeps an export of what it read (section 10.7), works the test and returns the results with the rules fingerprint. |
| 5 | Node API | Records the outcome and the usage. |

The Ubuntu fallback of section 9.1 reads the same views.

### 10.3 Objects

| Object | Purpose |
| --- | --- |
| Schema analytics_run | Holds the run views and nothing that people edit. |
| View analytics_run.vw_trial_<trial>_test_<test> | The data of one test in one trial. A second use of the same test in the same trial gets its own view with a running number. |
| Binding table | Which question, and which participant group, supplies each input of the test for the trial. Versioned and approved. |
| View register | One row per view: trial, test, binding version, fingerprint of the definition, who made it and when, whether it is in use. |
| Generator procedure | The only way a view is made. It accepts identifiers, never SQL text, and describes the view and its columns. |
| Reader login | May select from schema analytics_run and nothing else. |

### 10.4 What a view holds

| Column | Content |
| --- | --- |
| input_name | The input of the test, as named in the test rule. |
| observation_no | A number within this view that keeps paired values together. It is not the subject's identifier or code. |
| value_number | The value. |

Corrected answers appear only in their latest form. No name, subject code, site or date is shown. Subjects without consent in force are left out. Only synthetic subjects exist until the decisions of CTMS-DOC-0067 section 7 are made.

A view is not removed. A new binding version replaces its definition and the register keeps the history; a view no longer needed loses the reader's access.

### 10.5 What this design accepts

| Matter | Consequence | Possible reduction |
| --- | --- | --- |
| One reader login | Each view is separate, but the login can read every run view of every trial. | A login per trial, at the cost of a password per trial. |
| Direct connection from AWS | The web SQL Server must accept connections from any AWS address, protected by the login password and encryption only. | A fixed outgoing address in AWS, which carries a monthly charge. |
| Password in AWS | The reader password is held in AWS Secrets Manager. | None needed beyond rotation. |

### 10.6 To confirm before building

The host of the web SQL Server must allow the schema, the login and its connection from AWS; this has not been checked. Views made while the system runs cannot each be created by the register tool, so the standard needs an entry that registers the generator and treats the view register as the list of views.

### 10.7 Export of the data used

Each run keeps a copy of exactly what the function read, so a result can later be checked against its data.

One private bucket holds the exports. Each run has its own folder:

`trial-<trial>_<trial name>/phase-<phase>/test-<test>/iteration-<number>/`

| File | Content |
| --- | --- |
| data.json | The rows read from the view. |
| schema.json | A JSON Schema describing data.json. |
| results.json | The results returned. |
| manifest.json | Trial, phase, test, iteration, run number, view name, binding version, time, person who asked, rules fingerprint and the fingerprint of every other file. |

| Rule | Meaning |
| --- | --- |
| Iteration | Numbered by the Node API for each trial, phase and test. A repeated run is a new iteration. |
| No overwriting | A file already written is never replaced. The function may add files and may not delete them. Versioning is on. |
| One bucket | The folders identify trial, phase, test and iteration. A bucket for each would run into the AWS limit on buckets. |
| Separate from working copies | The 7-day expiry of section 9.3 does not apply here. |
| Failure | If the export cannot be written, the run is reported as failed and no result is given. |

Decided: exports are locked against removal. This also means that a locked export cannot be removed after a withdrawal of consent while its lock lasts.

To decide before building: how long exports are kept and locked; and how an answer is assigned to a phase, since answers do not yet record one.

