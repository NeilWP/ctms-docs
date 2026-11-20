---
doc_id: CTMS-DOC-0050
title: "Standard manager landing area"
doc_type: design
channel: core
version: "0.1"
status: DRAFT
owner: GLOBALADMIN
created: 2026-11-20
migrated_from: ""
---

# Standard manager landing area

## 1. Purpose

Every CTMS manager (Trials, Analytics and the others to come) opens on the same kind of page, so a person who has learned one has learned them all, and a new manager is built from parts, not from scratch. Three reusable parts make it up, all in the `core` channel:

- CTMS-RFE-0013 `core/manage_menu`: how a person gets to a manager.
- CTMS-RFE-0015 `core/manager_landing`: the page layout every manager opens on.
- CTMS-RFE-0014 `core/card_row`: the paged row of cards inside it.

Usage, props and styling for each are in the README in its folder. Related control: CTMS-DOC-0048 (Slide Out Row).

## 2. The Manage menu

A single Manage item in the main menu. Clicking it slides a sub menu out under the nav bar listing the managers: Trials, Analytics, Data, Formulary, Chemistry, Materials, Physicals, Test, Quality Assurance. Escape, a click elsewhere or going to another page closes it.

Formulary (drugs: investigational products, dosing, supply and accountability) and Chemistry (composition, analysis, batch and quality data) are separate, because they differ in regulation, data and people. A person who needs both holds both divisions.

### Where the list comes from

Each manager is a division of the security matrix, as in Sportgramme and Sustina. Roles and capabilities are held inside a division. The menu works at the aggregated, top level: a manager shows when the person's matrix holds any row for that division. Division codes to seed in the CTMS Auth schema: TRIALS, ANALYTICS, DATA, FORMULARY, CHEMISTRY, MATERIALS, PHYSICALS, TEST, QA.

- Global admins see every manager.
- With no matrix loaded (signed out, or roles not yet seeded) every manager shows and the pages stay read only, so the navigation never breaks while roles are being set up.
- A manager with no pages yet shows as "soon".
- The menu only hides what a person cannot use. It is not access control: every page and API must check the same matrix on the server.

Not done yet: the divisions and the roles in them are not seeded in RDB8, so the filtering has no effect today.

## 3. The standard landing area

Top to bottom: title and a one-line introduction; the data (filters, then a Card Row of the existing items); then the action tiles. The first two tiles are always **Create {item}** and **Update {item}**, followed by the manager's own tiles (for Trials: Subjects Manager, Manage Questionnaires, Manage Formulas, Trial Plan). A hub that has no items of its own (Analytics Manager, Manage Formulas) shows tiles only. Tiles whose page is not built show "Coming soon". The Trials Manager and Questionnaires pages use it now; Analytics Manager and Manage Formulas use it for their tiles.

## 4. The Card Row

Data-driven cards, never more than five across. The width goes five, four, three, two, one as the window narrows. More than one page of cards is paged with a slide, with previous and next buttons, dots, the left and right arrow keys and a "Showing 1 to 5 of 23" count. Changing a filter returns to the first page. Closed pages are `inert` and hidden from screen readers. Motion is switched off for reduced-motion users. The card itself belongs to each manager (trial card, questionnaire card); the control only places and pages them.

## 5. Rules

1. A new manager's landing page is built with `ManagerLanding`.
2. A list of cards uses `CardRow`. No other scrolling or paging row.
3. Create and Update come first and are named for the item.
4. Colour carries no meaning yet (todo #520).

## 6. Open points

- Create and Update are not built for any manager yet.
- Further standard actions (import, export, archive) are not defined. Which belong in the standard set is open.
- Sorting the cards, and a way to switch between cards and a list, are not provided.
- Divisions and roles are not seeded in RDB8.
- Animation has been checked in headless-browser screenshots only; it needs a look in a real browser.
