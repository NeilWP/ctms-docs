---
doc_id: CTMS-DOC-0048
title: "Slide Out Row control"
doc_type: design
channel: core
version: "0.1"
status: DRAFT
owner: GLOBALADMIN
created: 2026-11-20
migrated_from: ""
---

# Slide Out Row control

## 1. Purpose

The Slide Out Row is the standard CTMS table control for any list where a few columns are enough at a glance and the rest is detail. A master row has any number of columns. Any number of child rows slide out beneath it, each spanning every column, so long text can run across the whole table. It is built once, in the `core` channel, and used everywhere. Nobody builds another expand or collapse row.

Registered as CTMS-RFE-0010 (`core/slide_out_row`, owner GLOBALADMIN, sensitivity 1). Code: `src/channels/core/slide_out_row` in the code repo. Usage, props and styling are in the README in that folder; this document records the design.

## 2. Finding it (for people and agents)

- Tags in `feature.yaml`: ui-control, table, expandable-row, accordion-row, collapsible-row, master-detail, child-rows, zebra-striping, grid-lines, animated, accessible, reusable.
- Keywords: slide out row, expand row, collapse row, detail row, master row, row toggle, striped table, alternating rows, show more.
- Every source file carries a one-line `@ctms-control slide_out_row` tag with the same tags.
- Before building any expandable or detail row, search `src/channels/core/*/feature.yaml` for `kind: ui_control` and these tags.

## 3. Behaviour

- The icon, or a tap anywhere on the master row, opens and closes the row.
- A tap on a link, field, label or other button inside the row does not toggle it, and neither does selecting text to copy it.
- The toggle is a real button with `aria-expanded` and `aria-controls`, so the keyboard works. Closed child rows are `inert` and `aria-hidden`.
- It can keep its own state or be controlled from outside (`open`, `onToggle`).

## 4. Appearance

- Subtle alternating bands. A master row and its child rows share one band.
- Child rows alternate as well, a lighter shade then a darker shade of the band, so they differ from each other and from the master row.
- Optional faint grid lines, off by default.
- Animation: the height eases open, the content fades and drifts down with a small stagger per child row, and the chevron turns a quarter turn with a slight overshoot. All motion is switched off for people who prefer reduced motion.
- Colours come from the core/theme tokens (`--ctms-grape`, `--ctms-parchment`, `--bs-border-color`) and low-opacity overlays. Colour carries no meaning here; how colour will carry meaning is open (todo #520).

## 5. Interface

`SlideOutTable` takes `columns`, `rows`, `striped` (default on), `gridLines` (default off) and `className`. A row is `{ id, label, cells, details }`. `SlideOutRow` is one group, rendered as a `<tbody>` inside any table, with `cells`, `details`, `label`, and optionally `open`, `onToggle` and `defaultOpen`. The README holds the full table of props and the list of CSS classes.

## 6. Structure

MVC as for every CTMS feature: the model holds the toggle rule and child-row normalisation, the controller holds the open and closed state, the view renders. The sliding uses a CSS grid that goes from 0fr to 1fr, so row height animates without measuring it in code.

## 7. Where it is used

- License Manager (CTMS-RFE-0009): six visible columns, with Used for, Cost and Notes as three child rows.

## 8. Open points

- Animation has only been checked in headless-browser screenshots, which can catch transitions half-way. It needs a look in a real browser.
- Expand all and collapse all are not provided yet.
- Sorting, paging and column resizing are out of scope for this control.
