---
doc_id: CTMS-DOC-0047
title: "Questionnaire design"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-20
migrated_from: ""
---

# Questionnaire design

## 1. Purpose

This document describes, at a high level, how questionnaires are defined in CTMS and why. All trial data is collected through questionnaires: a clinician, trial manager or other administrator completes them online, and the responses are the data that analysis runs on. The questionnaire definition is therefore the metadata of the trial, and the first layer of the CTMS ontology.

## 2. Principles

- **Questionnaire as metadata.** The questionnaire definition describes every item: its meaning, data type, scale and allowed values. It acts as the data dictionary for everything downstream.
- **Stable item identity.** Each questionnaire item carries a stable ID that never changes. An item may belong to more than one questionnaire or questionnaire version without changing its ID.
- **Link to a standard concept.** Each item can carry a link to a standard concept (for example LOINC, SNOMED CT or CDISC CDASH terms). The link is optional at first, so a trial can start with its own terms and align them to the standards later.
- **First layer of the ontology.** Because items carry stable IDs and concept links, formulas, mappings and exports refer to concepts, not to raw fields. Other trial documentation, not yet defined, will join the same ontology later.
- **Responses are tied to context.** A response is tied to the subject, the visit and the person who administered the questionnaire.

## 3. How analytics uses it

The Analytics Manager holds formulas as engine-neutral typed expression trees built from a governed dictionary of statistical symbols and functions. Each variable in a formula is mapped to a questionnaire item (or a score derived from items). Type checks use the item definition, for example a mean needs a numeric item.

A formula, together with its mapping, can be exported to any statistical package (R, SAS, Python, SPSS, Stata and others) along with the query that retrieves the responses for that package to analyse. No execution engine is assumed. Each package has an adapter that translates the same formula tree, and a symbol with no translation for a chosen package is flagged at export.

## 4. Dictionary of formula elements

The formula builder is made of formula elements, held in two layers in a governed dictionary (a CTMS data file, YAML, versioned and approved like other registered objects, CTMS-DFL-0009).

**Atoms** are single, indivisible symbols: one Unicode character each, such as a Greek letter, a Latin letter, a digit, an operator, a relation, a bracket or a combining mark, plus a small set of **layouts** that arrange things (superscript, subscript, fraction, root, over-mark, big operator with limits, stack). Every atom has a unique Unicode code point, a name and a LaTeX form. Operators, relations and logic atoms also carry the slots they take and their translation to each statistical package. The characters themselves are standard Unicode and cannot be owned.

**Compounds** are defined as an arrangement of atoms, slots, text and layouts. A normal distribution, for example, is the letter N, a bracket, a slot for the mean (default mu), a comma, a slot for the variance (default sigma squared, which is sigma with a superscript 2) and a closing bracket. Compounds can also refer to other compounds (the standard error is the sample standard deviation over the square root of the count). Every compound can therefore be taken apart into atoms, and the page shows what each is built from and, for every atom, which compounds use it. Compounds carry their meaning, the slots they take and type, the type they give, their LaTeX form and one translation per target package (R, SAS, Python, SPSS, Stata, SQL).

The build checks the dictionary: unique ids and code points, every atom a single character, every part of a compound pointing at something that exists, every layout given the children it needs, every slot used in a translation declared, and no compound containing itself.

**Methods** are the third layer: the common statistical tests, each built from compounds. A method names:

- its **inputs**, each with the kinds of measure it accepts (continuous, ordinal, yes or no, categories, count) and the **rules it commands** (for example exactly 2 groups, at least 5 subjects per group, the same subjects as another input, one row per subject, several rows per subject for repeated measures);
- its **assumptions** and when to use it;
- its **steps**, each a formula built from compounds where one exists (the Welch t statistic is the difference of two means over the square root of two variances over counts) and described in words where it is a procedure (ranking, fitting a model);
- its **outputs** and its **decision rule**, and, for model-based methods, the model;
- its **code for each package**, with the inputs as placeholders.

The first ten methods are the tests cited in the questionnaire cards: paired t-test, Wilcoxon signed-rank test, independent t-test, Mann-Whitney U test, ANCOVA, mixed model for repeated measures, chi-square test, Kruskal-Wallis test, Fisher's exact test and ordinal logistic regression. The build checks that every method input rule is a known rule, that every placeholder in a package's code is an input, and that every slot in a step formula is an input, a step or a named quantity.

### Data elements and assigning data

Each questionnaire in the questionnaire register lists its **data elements**: the scores and items an analysis can use, each with a stable id (for example Q_KCCQ12.SUMMARY), a kind of measure and a range. Elements that come from the design of the trial (arm, visit, subject) are listed beside them. This is the first form of the questionnaire-as-metadata idea in section 2.

The Assign Data page lets a person choose a method and assign a data element to each input. An element can only be assigned where its kind of measure is accepted. The rules each input commands are checked as far as the element's definition allows (for example the number of levels of a 0 to 10 ordinal score) and the rest are marked as checked when the data arrives. The page then shows the method's code for each package with the assigned columns filled in, and an illustrative query that gathers those elements for each subject and visit. The response table the query reads is not built yet, so the query is illustrative.

The dictionary is written entirely by us. No wording, layout or list from any third-party source is copied into it.

### Check-only rule

External references are used only to check that our entries are correct, never as a source to copy from. We read, compare and record that we checked; we write every entry ourselves.

- ISO 3534-1 (Statistics, vocabulary and symbols): copyrighted by ISO. Read for checking only. Nothing is copied.
- OpenMath content dictionaries s_data1 and s_dist1: copying or deriving from them is allowed only on conditions (credit, a statement that the work is derived, a different name, and onward terms that keep those conditions). Copying would therefore create a licence obligation, so they are check-only.
- NIST/SEMATECH e-Handbook of Statistical Methods and NIST Statistical Reference Datasets: NIST states that material on its sites, unless marked as copyrighted, is public information that may be copied (credit requested). Used for checking definitions and for certified test results our calculations are compared against. The notices on these specific pages are still to be confirmed. The position is a US one.

### Fonts

The glyph artwork is separate from the symbol. Only open-licensed maths fonts are used (for example STIX Two or Latin Modern, SIL Open Font Licence, to be verified) or the fonts bundled with the editor.

## 5. Formula editor

The editor is how a person builds a formula. The working proposal is the open source MathLive web component (virtual keyboard, equation display, MathJSON output) with a palette generated from the element dictionary, so a person picks elements from a list and sees the equation as it is written in a textbook. MathQuill, KaTeX-only input and commercial editors have not been compared yet.

## 6. Proprietary engine, deployment and IP

The formula engine (expression tree, validation, mapping and the export adapters to R, SAS, Python, SPSS, Stata and others, plus query generation) is proprietary and written in Rust. It is a standalone compiled application (a service with its own API), called by the CTMS Node API and never by the browser directly. The browser hosts only the editor.

CTMS is designed to run locally inside the network of the organisation that uses it. It is not designed to be hosted on a public website under any circumstances. This keeps customer data and any licensed content inside the customer's own network.

Because the compiled binary is installed on the customer's own servers, it can be copied by them. IP protection therefore rests on compilation, licence keys and contract terms, and not on keeping the code off their machines.

Rust is not among the languages permitted by decision CTMS-DOC-0002 (Python, R, T-SQL, JS for UI only, PowerShell for host admin only). A new decision document is needed to add it before any Rust is written.

## 7. Licensed statistical content and the License Manager

Customers may import a full set of standard statistical tests from sources they hold a licence for. A section called the License Manager records, for each imported set:

- the licence holder, the source and version;
- the date the licence was issued, its permitted use and its expiry;
- an optional copy of the proof of licence;
- who attested to it and when, with the wording that the licence covers loading the content into CTMS on their own network.

The attestation is taken on trust, with a record kept so an audit shows we asked and who confirmed. The licence is the customer's, not ours. Imported content is stored only in that customer's installation and is never shared with, or visible to, another customer, and is never shipped with CTMS.

On import, each test is broken down and matched against the dictionary of formula elements (section 4), so licensed tests are built from our own elements.

The live proof-of-concept site (precmed.nrgpix.com) is publicly hosted. No licensed content may ever be loaded on it.

## 8. Public demonstration

The public version uses only formulas that are in the public domain, strung together to show how elements combine into a very complex formula. It does not reproduce any existing formula that is subject to licence terms. The aim is that a person can see how the builder is used and how powerful it is.

## 9. Licensing

Governed by CTMS-DOC-0017 (licence policy) and registered in CTMS-DOC-0020 (software licences). Nothing below may be used in production until it is entered there and verified against the licence text. All statuses are TO_VERIFY at the date of this document unless stated.

**Table 0047.1. Licensing**

| No. | Item | Believed terms | Use here | Status |
| --- | --- | --- | --- | --- |
| 1 | Unicode characters | Standard character set; characters are not owned | Element code points | TO_VERIFY (check Unicode data file terms if data files are used) |
| 2 | MathLive | MIT | Editor | TO_VERIFY |
| 3 | MathLive Compute Engine (if used) | MIT | Optional | TO_VERIFY |
| 4 | Open maths fonts (STIX Two, Latin Modern) | SIL Open Font Licence | Display | TO_VERIFY |
| 5 | ISO 3534-1 | Copyrighted ISO standard, paid | Check-only, nothing copied | RESTRICTED |
| 6 | OpenMath s_data1, s_dist1 | Derived works allowed on conditions | Check-only, nothing copied | RESTRICTED |
| 7 | NIST e-Handbook, NIST StRD | NIST public information, credit requested | Check-only; test reference values | TO_VERIFY |
| 8 | Rust and its libraries | Rust is MIT/Apache-2.0; each crate has its own licence | Engine | TO_VERIFY (audit every crate; avoid strong copyleft) |
| 9 | Output for third-party packages (R, SAS, SPSS, Stata) | Generated text only | Export | TO_VERIFY |
| 10 | Customer-supplied licensed test sets | The customer's own licence | Imported on their network | Attested by customer (section 7) |

The licence of our own engine, and what we may grant to customers, is a separate decision. This is not legal advice and the position needs confirming with a lawyer before any marketplace listing.

## 10. Open points

- Whether the stable item ID is shared across questionnaires or versions (proposed: yes).
- Which standard concept systems are supported first.
- Whether to add Rust as a permitted language (new decision document).
- The editor choice after comparing alternatives to MathLive.
- Confirming the NIST notices for the e-Handbook and StRD.
- Entering the items above in CTMS-DOC-0020.
- The data shapes for items, concepts, responses, formulas, mappings and elements, to be detailed in later versions of this document.
