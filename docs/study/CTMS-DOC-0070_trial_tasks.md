---
doc_id: CTMS-DOC-0070
title: "Trial Tasks and Project Plan"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-12-04
migrated_from: ""
---

# Trial Tasks and Project Plan

## 1. Purpose and status

One place that shows every task across a trial, who holds it and when it is due, the outstanding count on each trial card, and our own project plan in place of the present chart. **Everything here is Planned. Nothing is built.**

## 2. What a task is

**Table 0070.1. What a task is**

| No. | Field | Meaning |
| --- | --- | --- |
| 1 | Trial | The trial it belongs to |
| 2 | Activity | Protocol, regulatory, subjects, questionnaires, analysis, data, quality or other |
| 3 | Title and detail | What is to be done |
| 4 | Assignee | A named person, or a role until a person takes it |
| 5 | Planned start and due date | When it should happen |
| 6 | Finished date and note | When and how it ended |
| 7 | Status | Not started, in progress, waiting, done, not needed |
| 8 | Source | A regulatory milestone, something the system noticed, or added by hand |
| 9 | Depends on | Tasks that must finish first |

The present site task manager holds tasks by role with no trial, person or dates. It is extended, so that there is one task record and not two.

## 3. Where tasks come from

- Regulatory milestones of the trial type, as the present plan already lists them.
- Activities with something missing, for example a trial with no phase or code.
- A person adding a task.

## 4. Trial card

Each card shows the number of open tasks in a circle, up to three digits, the same as the top bar. When any is overdue the card also says how many, in words as well as colour. Choosing the number opens that trial's tasks.

## 5. Task view

- One list across all trials, or one trial.
- Filters on one line: trial, activity, assignee, status, overdue, and search.
- Each row: task, trial, activity, assignee, start, due, status.
- Assign, change dates and finish from the row's panel.
- On a phone, one card for each task.

## 6. Our own project plan

The plan is a second view of the same tasks, drawn by our own component in the site colours.

- Rows grouped by activity or phase, each group opening and closing.
- A bar for each task showing assignee and dates; a diamond for each milestone.
- A line for today; overdue work marked.
- The approved baseline shown behind the current dates, so slippage is visible.
- Choosing a bar fills the panel beside it, where dates and assignee are changed.
- Month, quarter and year scales; on a phone, a dated list.

## 7. Control

**Table 0070.2. Control**

| No. | Rule | Effect |
| --- | --- | --- |
| 1 | Every change is recorded | Who, when, old value, new value |
| 2 | Moving an agreed date needs a reason | Slippage can be explained to an auditor |
| 3 | Nothing is deleted | A task is marked not needed, with a reason |
| 4 | The server decides who may assign | The screen only hides what a person cannot do |

## 8. Delivery in phases

**Table 0070.3. Delivery in phases**

| No. | Phase | Delivers |
| --- | --- | --- |
| 1 | 1 | Task records, task view, assignees, dates, count on the trial card |
| 2 | 2 | Our own plan, replacing the present chart |
| 3 | 3 | Tasks raised automatically by activities, baseline comparison, reminders |

## 9. Decisions needed

1. May a task be assigned to a person, a role, or either? Proposed: either.
2. Should the card count all open tasks, or only those due? Proposed: all open, with overdue stated.
3. Are the regulatory milestone steps the first tasks of each trial? Proposed: yes.
4. What does the present plan fail to do, beyond the points in section 6?
