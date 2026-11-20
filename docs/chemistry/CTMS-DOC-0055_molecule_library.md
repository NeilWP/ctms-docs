---
doc_id: CTMS-DOC-0055
title: "Molecule library, formulary and periodic table"
doc_type: design
channel: chemistry
version: "0.1"
status: DRAFT
owner: RESEARCHER
created: 2026-11-20
migrated_from: ""
---

# Molecule library, formulary and periodic table

# Molecule library, formulary and periodic table

## 1. Purpose

Scientists who design new drugs and formulations need three things in one place: the chemical elements and their symbols (the periodic table), a library of molecules they can search and draw, and a formulary, the list of existing products with what is in them. This design says what we build, which external components it depends on, and how each is used. It is approved to implement (the user asked for design and build together, 2026-11-20). All content is DRAFT until a qualified reviewer approves it.

## 2. Words used

- **Element**: one of the 118 chemical elements, with its symbol (C, H, O), atomic number and atomic mass.
- **Compound (molecule)**: a defined chemical structure, for example paracetamol (acetaminophen) or ibuprofen. It has a structure written as SMILES (a one-line text code), a molecular formula (for example C8H9NO2), a molecular weight and a standard identifier, the InChIKey.
- **Formulation (product)**: what is actually made and taken, for example a 500 mg paracetamol tablet or an aloe vera gel. It lists ingredients with amounts and roles (active or excipient). An ingredient is usually a compound, but not always: aloe vera gel contains a botanical extract that is a mixture, not one structure, so an ingredient can be a named substance with no structure.
- **Mole**: the amount of substance. Moles = mass in grams divided by molecular weight in g/mol. The molecule library calculates this from the stored molecular weight.

## 3. What we build

1. **Periodic Table**: all 118 elements as a clickable table, with symbol, name, atomic number, mass, group, period and category. Used wherever a scientist needs a symbol and as the reference for formula checks.
2. **Molecule Library**: search by name, formula or structure identifier; open a molecule to see its drawn structure, formula, weight and identifiers; add a new molecule by drawing it. A mole calculator (grams to moles and back) sits on each molecule.
3. **Molecule Designer**: a drawing editor in the browser. The scientist draws a structure; the page checks it, computes the formula, molecular weight and InChIKey, and saves it to the library as a DRAFT molecule owned by the author.
4. **Formulary**: the list of existing products with dosage form, ingredients, amounts and roles, each ingredient linked to a molecule where it has one. Seeded with paracetamol, ibuprofen and an aloe vera gel; scientists add their own.

## 4. External dependencies

Everything below is outside our control. Each is recorded in the Licence Register (CTMS-DFL-0008) as an external dependency with its licence, and each is called only in the way described. None is a licensed commercial standard; all are free to use for this purpose.

**Table 1. External components**

| No. | Component | Kind | Licence | What we use it for | How it is used |
| --- | --- | --- | --- | --- | --- |
| SW-037 | Ketcher (EPAM), packages `ketcher-react`, `ketcher-core`, `ketcher-standalone` | Software library, runs in the browser | Apache 2.0 | The drawing editor for the Molecule Designer | Bundled into the React app and run entirely in the browser, with its built-in standalone structure service so no structure leaves the browser. Notice file kept. |
| SW-038 | RDKit (`@rdkit/rdkit`, WebAssembly build) | Software library, runs in the browser | BSD 3-clause | Check a structure is valid, compute formula, molecular weight, exact mass, InChIKey and canonical SMILES; draw a molecule from SMILES | Loaded in the browser on demand when a chemistry page needs it, from our own copy under /vendor/rdkit. The same RDKit (Python `rdkit`) runs in the seed job. |
| DS-011 | PubChem (US National Library of Medicine, NCBI) | Public dataset, web service (PUG REST) | NCBI data policy: data freely usable; some depositor-contributed records carry their own terms | The source of structure, formula, weight and identifiers for the seed molecules | Called only by the seed job, never by the running site, at no more than 5 requests a second as the service requires. We keep the PubChem CID so every molecule can be traced to its record. |
| DS-012 | ChEMBL (EMBL-EBI) | Public dataset | CC BY-SA 3.0 | Candidate source for drug-like molecules in a later increment | Not used yet. If adopted, attribution is shown and any derived dataset is shared on the same terms; a decision is needed first. |

Excluded on licence grounds (reference only, not ingested): DrugBank (not free for commercial use), the WHO ATC/DDD index (copyright, permission needed), RxNorm (UMLS licence), ChemDraw and Marvin (commercial editors). If any of these is wanted it goes through the Licence Manager first, as for other licensed content (CTMS-DOC-0047).

**Dependency risks and how we limit them**

- **Ketcher** is a large front-end library; a version upgrade can change behaviour. We pin the exact version and upgrade deliberately.
- **RDKit WebAssembly** is a download of about 7 MB, loaded only when a chemistry page needs it and cached by the browser afterwards. Ketcher is also large (about 8 MB compressed), so all chemistry screens are loaded on demand and the rest of the site's start-up size is unchanged.
- **PubChem** can change or be unavailable. The running site never calls it: seed data is copied into our own tables with its CID and retrieval date, so an outage does not stop the site.

## 5. How it fits the platform

- **Channel and features.** A new channel `chemistry`. React features `chemistry_manager` (landing), `periodic_table`, `molecule_library` (library and designer) and `formulary`, each with model, view and controller (CTMS-STD-001). The Chemistry and Formulary entries of the Manage menu open them.
- **Data.** Four tables in the new schema `chemistry` on the application database: `element`, `compound`, `formulation`, `formulation_ingredient`. Each is registered, fully described with extended properties, soft-deleted only, and carries sensitivity level 1 (reference) except authored molecules and formulations, which are level 2 (internal) because a scientist's new design is the organisation's intellectual property.
- **Access.** Reading is open to any signed-in user. Creating or changing a molecule or formulation needs the RESEARCHER role; approving needs the LIBRARIAN role. Saves go through stored procedures only.
- **API.** One Node API route `chemistry.molecule_library` (list, get and save molecules; list elements; list and get formulations; save a formulation), registered like the other routes and session-checked.
- **Seed job.** An ETL job `etl_chemistry_molecule_library_import` loads the 118 elements (from RDKit's periodic table, BSD licensed) and the seed molecules and formulations (from PubChem), safe to repeat, writing as the named job.
- **Structure data kept.** For each molecule we keep the SMILES, molecular formula, weight, exact mass, InChIKey, and the drawn molfile for authored molecules, so a structure can be reopened and edited.

## 6. Rules for scientists' designs

- A drawn molecule is saved as DRAFT and shows its author and date. Nothing is deleted; a withdrawn molecule is soft-deleted.
- The InChIKey must be unique among live molecules, so the same structure is not entered twice; the page tells the user which molecule already has it.
- A formulation cannot be marked approved while any ingredient molecule is still DRAFT.
- The library is a design aid and a record. It does not give medical, dosing or regulatory advice, and a formulary entry is not a marketing authorisation.

## 7. Build status

Built and tested locally on 2026-11-21; not yet deployed.

- **Done.** The four tables, seven stored procedures and the seed job; the API route; the four screens. Tested: the seed loaded 118 elements, 7 molecules and 3 example formulations; the procedures refuse a duplicate structure and a bad ingredient role; the periodic table, library and formulary lists render from the live data; Ketcher renders and RDKit computes formula, weight and InChIKey in the browser (paracetamol C8H9NO2 and ibuprofen C13H18O2 checked).
- **Not yet.** Approving a molecule or formulation (needs the reviewer role to be seeded); a person who is signed in has not yet tried saving a drawn molecule end to end on the site; substructure search. The seed formulations are illustrative, not real products.
- **Extra dependencies recorded.** `ketcher-macromolecules` (a required part of Ketcher, Apache 2.0) is pinned at the same version as `ketcher-react`.

## 8. Build order

1. This design and the licence register entries.
2. Tables, procedures and the seed job (elements first, then molecules and formulations).
3. API route.
4. Periodic Table, then Molecule Library with the mole calculator, then Molecule Designer, then Formulary.
5. Deploy on the user's instruction.

## 9. Not in this increment

Reaction drawing, three-dimensional views, property prediction (solubility, toxicity), substructure and similarity search across the whole library (RDKit can do this later, server side), bulk import from ChEMBL, and any link from a formulation to a trial's investigational product. Each is a separate design.

## 10. Open items

- A named qualified reviewer for approving molecules and formulations.
- Whether the ChEMBL source is wanted; it carries a share-alike licence.
- Whether the formulary should hold marketed products by country, which would tie it to the country standards (CTMS-DOC-0054).
