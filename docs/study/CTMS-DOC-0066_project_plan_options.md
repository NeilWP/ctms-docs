---
doc_id: CTMS-DOC-0066
title: "Trial project plan: React, Node and Rust options"
doc_type: design
channel: study
version: "0.1"
status: DRAFT
owner: TRIAL_MANAGER
created: 2026-11-27
migrated_from: ""
---

# Trial project plan: React, Node and Rust options

## 1. Recommendation

Keep the plan and its scheduling rules in CTMS (SQL Server and the Node API). Draw it with an MIT-licensed React Gantt. Write the date calculation (dependencies and critical path) ourselves in Node. Do not add Rust yet: trial plans are small, and a second language adds build and validation work without a present need.

## 2. React

**Table 0066.1. React Gantt components**

*Provides: The main choices for drawing the plan, with licence and fit.*

| No. | Component | Licence | Notes |
| --- | --- | --- | --- |
| 1 | SVAR React Gantt | MIT core; paid PRO | Written for React. Critical path, baselines, auto-scheduling, calendars and resources are PRO. First choice to try. |
| 2 | DHTMLX Gantt | MIT Community; paid PRO | Mature. The same advanced features are PRO. Sources do not date the move to MIT, so check the licence file. |
| 3 | Frappe Gantt | MIT | Small and simple. Good for a read-only timeline. |
| 4 | gantt-task-react | MIT | Light, with limited features. Check that it is still maintained. |
| 5 | Bryntum Gantt | Commercial | Often called the most complete; premium price. |
| 6 | Syncfusion Gantt | Commercial; free community tier for eligible small firms | Check eligibility terms. |

## 3. Node

No well-maintained open package for project scheduling was found in this search. `critical-path` on npm was last published about ten years ago. Job schedulers such as node-cron and agenda run timed jobs and do not plan projects. For reading or writing Microsoft Project files, MPXJ (Java, .NET and Python; not Node) is the known option; it was not checked in this search.

## 4. Rust

**Table 0066.2. Rust candidates**

*Provides: What was found for a Rust scheduling engine.*

| No. | Candidate | Finding |
| --- | --- | --- |
| 1 | cpm-rs | Critical path only. Its author called it far from production ready; it does not check for circular dependencies. |
| 2 | utf8proj | Listed as a scheduling engine with Gantt, critical path and WebAssembly. Maintenance not confirmed. |
| 3 | mkperth | Listed with similar tags. Maintenance not confirmed. |

## 5. What CTMS needs whichever is chosen

1. Planned, forecast and actual dates for each task and milestone, linked to the regulatory milestones already recorded.
2. Dependencies between tasks, with a check that refuses circles.
3. Approved baselines that are kept and compared, with a history of every change.
4. A list view for phones; a Gantt chart does not fit a narrow screen well.
5. Visit and questionnaire schedules, which are repeated for each subject and are not the same thing as the project timeline.

## 6. Before choosing

Licences, prices and features come from vendor pages and comparison articles found on 2026-11-27, some written by vendors. Nothing was installed or tested. Read the licence file of the chosen version, and try it with a real trial plan, including on a phone.

## 7. Sources

- <https://svar.dev/react/gantt/pricing/>
- <https://svar.dev/blog/top-react-gantt-charts/>
- <https://github.com/DHTMLX/gantt/blob/master/README.md>
- <https://blog.webix.com/best-free-javascript-gantt-chart-libraries/>
- <https://www.npmjs.com/package/critical-path>
- <https://docs.rs/cpm-rs/latest/cpm_rs/>
- <https://github.com/topics/critical-path-method?l=rust>
