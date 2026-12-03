# PMOFlow — Iteration Progress Log (resume point)

**How to resume:**
- Read this file, then `AGENT-ONBOARDING.md`, then the latest `CONTRACTS-R<n>.md`.
- The loop is: **build round → regression (all suites) → deploy → two independent reviews (concept-aware + blind buyer vs Jira) → write the next delta → repeat.**
- **Exit when:** every usability-panel task is ≥ A- (gating), **and** every blind-buyer phase is ≥ A- with at most 2 at B+, **and** every concept pillar is ≥ A- with at most 2 at B+.
- Don't stop between rounds unless a decision genuinely needs the founder.

**Founder rulings that shape the loop:**
- **Ease of use is the #1 gating grade.** Plan every capability as "a non-technical user can easily achieve X". If it works but is hard or complex, it is not correct. Reviews now include a usability panel of non-technical personas doing timed tasks. Exit also requires every usability task to be A- or better.
- Boards, sprints, timeline and map are all views of the same work data. Add views freely; never fork the data.
- Hosted display layer; the customer's data and keys stay in their tenant.
- Report progress to the founder as agents complete and as cycles start, stop or enter review.

## Cycle log
| Round | Built | Tests at end | Deployed | Reviews |
|---|---|---|---|---|
| 1 | API, engine, design/PMO/release UI | 26 unit, 234 e2e | yes | Blind: C+…B+; 11 bugs |
| 2 | Actuals, stale approvals, cutover/rollback, UAT scripts, defects, BPMN export, versions, permissions | 39 unit, 352 e2e | 16171aa | Blind: data A-, rollout B+, test C+, tracking C+. Concept: drill-down A-, project view A-, standalone C, CX C+ |
| 3 | Data single source of truth, new project, released-state gate, BPMN import/lanes, Gantt drag/deps/critical path, step UAT, coverage matrix, retest, JUnit, separation of duties | 54 unit, 511 e2e | d4d3d65 | Blind: authoring B-, data A-, plan C+, tracking C, rollout B+, test C+, PMO B-. Concept: map A, drill A, most A-; testing C+; gate-evidence trust weak |
| 4 | Board/sprint/filter views, owner-confirmed data, independent sign-off, dependency types, explainable forecasts, runbook, pipeline status, test cycles, process index, spec builder | (see git f436e6c) | yes | Reviews fed into R5 (see `CONTRACTS-R5.md` "Bugs to fix") |
| 5 | Roles (server-enforced), evidence that can't be faked, release orchestration (go/no-go, failure path), drafts and compare, schedule conflicts and auto-schedule, end-to-end scenarios, environments, tester execution, financials, burndown, bug list | 841 e2e (421 design, 293 PMO, 127 release) plus unit/API | dd48103 (16:31) | **Interrupted 18:00 before results arrived. Re-run required.** |
| 5-review | Concept-aware plus blind buyer re-run on dd48103 | | | **Blind:** authoring B-, data A-, diff B+, plan B-, tracking B, impact B+, rollout A-, test B+, PMO B-. **Concept:** data on map A; hero, drill, access, standalone A-; gate, views, AI B+; testing, learning, status, CX B |
| 6 | Gate trust and approver view, health/RAG meaning, plan deps and dates, tracking (resize, custom statuses/fields, leveling, scenarios), authoring node types plus lossless BPMN, step impact, one-shot tests plus defect lifecycle, time logging/EV/dashboard/exports, view-aware rail | | | 1137 e2e (552 design, 392 PMO, 193 release) + 109 unit/API | 38b71d0 | **Usability panel (gating):** import B, blocker B, map C, plan C, mark done C, future D, on track D, testing D, blocker on phone D, approve **F**; first 5 minutes: NO. **Concept:** ease of use C-, CX C+, data and drill A. **Blind:** plan B, tracking B-, impact B-, test B, rest unchanged |
| 7 | SIMPLICITY: simple by default + Advanced toggle, home one-tap 'waiting for you', glossary, 3-field steps, auto future version, one-sentence project and testing answers, steps to launch, approvers anytime, deadlock fix | 1316 e2e (618/449/249) + 126 unit | 8aed436 | **Panel:** approve A-, blocker (phone) A-, future B+, mark done A-, map B, on track C, new plan C-/D; 5 minutes: partly. **Concept:** ease C+, drill/views/access/standalone A-. **Blind:** diff A-, plan C+, tracking C, PMO C+ (numbers disagree) |
| 8 | ONE TRUTH + NO MAKE-WORK: today information available, projectTruth single source, plans only for changes, two-stage testing, approvals once, SOP import never invents, phone fixes, queued bugs | 1566 e2e (664/462/277 + 163 consistency) + 145 unit | f1dc8b5 (live, verified) | usability: build B–A, status/approve C–F; concept: Status C, Gate C, Testing D+, AI C, rest B–A; buyer: Tracking C+, Test C+, rest B–A- → R9 ONE TRUTH ENFORCED |
| 9 | ONE TRUTH, ENFORCED: one "late", ranked `who` list, personQueue, business-day calendar, feasible owned plans, EV fix, one testing count, ready-to-approve seed + gate deadlock fix, data-driven tests, parser fixes, phone header, jargon, consistency e2e + no-local-counting lint | 1860 e2e (701/468/338 + 353 consistency) + 159 unit/API + no-local-counting lint | 9800403 (live, verified) | not reviewed (superseded by market review) |
| market review | 2 search buyers + 2 expert evaluators vs 20-category scorecard (`market-review/CONSOLIDATED.md`) | — | — | 0/4 would sign; experts would demo/pilot; buyers blocked by no buying path; F on trust and enterprise readiness |
| 10 | Streams by job: S1 trustworthy numbers (golden numbers, holiday calendar, EV, one change count, real plans), S2 import rigor (parser, demo-data isolation, Visio, BPMN data objects/role lanes, RACI, templates), S3 buyer site /pmoflow (pricing.json, security, demo booking → pmoflowleads, compare), S4 Jira/ADO two-way sync + customer relay + Teams/Outlook, S5 roles/audit chain/holidays/Sign in with Microsoft. Founder rulings: stay on necogoode.com, name PMOFlow, positioning "bring your tools or start fresh" | 2233 e2e (756/472/340/415/137/57/56) + 222 unit | 5510548 (live, verified) | **Fixed-bar re-review (`market-review/r10/CONSOLIDATED-R10.md`): demo 4/4 (was 2/4), paid pilot 3/4, contract 0/4. Bar FAILED on screen contradictions (testing counts), C20 (D–B), C18 (D+).** |
| 10.1/10.2 | Time-windowed status reports (overall + this period, presets, since-last-report, portfolio) and traceable plan changes (reason, impact preview, tolerance approval, before/after saved plans, Changes log, drift banner) | 2328 e2e + 243 unit | 3d0ea6f (live, verified) | — |
| 11 | Close R10 findings: one testingTruth (incl. data coverage), separation of duties server-side (no self/recorder approval, own-tests bulk pass, two-person launch override), department-head approvers on free seats, one blocking/lateness definition, EV hygiene, holiday-aware sprints + launch-day flag, plan sanity, import fidelity (no dropped lines, else/reject/timer, roles, systems dictionary, owner consistency), RACI matrix/CSV/BPMN, re-approval says what changed, keyed audit chain, shared-office sandbox limits. Founder decisions: pilot $2,500/90 days one process; pen test target Q1 2027; SOC 2 Type I target Q3 2027; source code escrow on request (Enterprise, customer pays agent); PMOFLOW_ADMIN_KEY + PMOFLOW_AUDIT_KEY set | 2464 e2e (816/523/350/429/66/150/64/66) + 265 unit | 956c095 (live, verified) | fixed-bar re-review running (same 4 personas) |
| 11 review | Same 4 personas (`market-review/r11/CONSOLIDATED-R11.md`) | — | — | demo 4/4, pilot 4/4 (was 3/4), contract 0/4; bar still FAILS on contradictions, C20 (C/C/B/C), C18 (D) |
| 12 | Close R11 findings: team→department routing (no default) + scoped re-approval; truthful approver identity; sync guardrails; test-pass limits + step-up; one testing count; no PM fallback; launch/report/access fixes; EV vs baseline; launch-day validation; profiling depth; parser control flow; cross-project knock-on; audit actor in hash + CSV verify | 2562 e2e + 293 unit | ae88a8d (live, verified) | fixed-bar re-review running |
| 12 review | Same 4 personas (`market-review/r12/CONSOLIDATED-R12.md`) | — | — | demo 4/4, pilot 4/4 (Karen conditional), contract 0/4; PMO expert sizes ~$19.5k/yr; bar still FAILS on testing-count contradictions, C20 (C/C/B/C), C18 (D/D/C/D) — remaining C18/C20 drivers are mostly non-code (vendor size, SOC 2/pen test timing, references, Team-plan Azure deploy) |
| 13 | configurable departments, one testing ledger, SoD loopholes (self-assign, sponsor for deadline breach, one readiness rule), no PM fallback, sync never bends forecast/EV, EV from baseline, profiling wiring, identity/RACI, parser, report periods, Home queue, import entry points, phone polish; deadline/budget only via Change the plan (server 409) | 2740 e2e + 329 unit | cd1fa01 (live, verified) | fixed-bar re-review running |

## R13 re-review (build cd1fa01) and R14 start
- Reviewers: demo 4/4, paid pilot 4/4, contract 0/4. Largest deal: PMO director, 30 editors on Business, $23,400/yr. Consolidated: `market-review/r13/CONSOLIDATED-R13.md`.
- R14 base (lead, commit 9fbf0bb):
  - server-written history sentences (the client text becomes a quoted note);
  - unowned work is never attributed to the PM in `who`;
  - one approval-readiness rule in the Advanced list view and `decide()`.
- R14 streams L1–L4 dispatched per CONTRACTS-R14.md. L4 is done (sync deadline holds, sponsor route, export labels, Jira-first buyer path); it was resumed for two-person department moves.
- **R14 deployed:** 77461a2 (live on www.necogoode.com, verified). Unit 371, e2e 2878 (design 922, pmo 648, release 356, consistency 455, change 99, buyer 174, connect 89, admin 135), lint clean. Re-review started against the frozen worktree `/home/claude/pmoflow-r14-review`.
- **L3 deviation (accepted):** knock-on re-dating uses `C.withKnockOn` (shift only the tasks the change moves, by the same business days), not `E.knockOnRedates` (which would erase lateness that existed before the change).

## R14 re-review → R15
- **R14 re-review (77461a2):** demo 4/4, pilot 4/4 (Jordan moved to yes), contract 0/4. Consolidated in `market-review/r14/CONSOLIDATED-R14.md`. Non-code blockers now decide the contract; the founder was asked about a hosted Team plan, pulling the pen test forward, and recurring runs.
- **R15 deployed:** live and verified on www.necogoode.com. Unit 398, e2e 2972 (design 963, pmo 659, release 357, consistency 455, change 119, buyer 181, connect 90, admin 148), lint clean. Re-review started against `/home/claude/pmoflow-r15-review`.
- **Known and deliberate:** the seed still has one person logging 28 hours in a day, now flagged "more than 24 hours that day". Fixing the seed data would shift golden numbers across suites.

## Founder ruling (Nov 18): separate sample-data findings from product findings
- Reviewers tag every finding **[own data]**, **[sample data]** or **[deliberate attack]** (`market-review/REVIEW-BRIEF.md`). The pilot-readiness verdict rests on [own data] findings. Attacks are tracked separately as contract or security readiness.
- **No more compatibility code for old seeded states.** A pilot starts with a clean workspace.
- **Seed rebuild (after the R16 deploy):** regenerate the Northwind sample through the product's own actions under today's rules, so it can't hold states the rules forbid. Keep it small. Expect golden numbers to be re-baselined once.
- **Deferred as low value:** the process page reading `partApprovers.invitedText`, so it uses the same invite wording as Launch.
- **R16 deployed:** 7683c02, live and verified. Unit 438, e2e 3097 (design 1013, pmo 694, release 359, consistency 455, change 124, buyer 188, connect 100, admin 164), lint clean. This is the first review run with tagged findings: [own data], [sample data] or [deliberate attack].
- **Test fix:** sync test "R14 L4 #1 (route)" hardcoded a date that collided with a clock-relative seed on Nov 19. It now picks its date from W7's due date.

## R17 (Dec 2)
- **P1–P4 deployed:** 53017a6. Approval pages show the real change, roles link to departments, stale evidence after rule changes, wider test scope, builders can't pass their own tests, cancel instead of delete, budget/capacity warnings, cross-project sponsor, parser roles, draft restore, local dates.
- **P5 deployed:** 3578124, live and verified (deploy success; app and buyer pages 200).
  - The Northwind seed was rebuilt through the product's own actions under today's rules.
  - Golden numbers were re-baselined once: Vendor spent $21,169; expected cost $45,300; CPI 1.10; tests 45/63; who needs to act 8; ERP spent $750.
  - Dev server: reloads API code only when a file changes (memory went from 4.7 GB to ~190 MB).
  - Test waits now wait for the save, not for any row.
  - The in-memory store keeps the order of writes made in the same millisecond.
  - Gates: unit 466, e2e 3202 (pmo 697, design 1056, release 359, consistency 456, change 167, connect 100, buyer 188, admin 179), lint clean.
- R17 re-review started (same 4 personas, tagged findings).
- **Promo video v2:** a 2:40 full cut and a ~1:04 cut. The real app is recorded with cursor and callouts; scripts are in `docs/pmoflow/video/`.
