# PMOFlow golden numbers (R10, stream S1; updated for R11 by G1)

This is the worked example. It gives the value of every number on every screen for two seeded projects on the day the sandbox is made (seed day 0):
- **Vendor Onboarding Modernization** (`vendor-modernization`);
- **ERP Upgrade Readiness** (`erp-upgrade-readiness`).

`tests/pmoflow/e2e-consistency.js` asserts these values on the screens, exactly as written here. An engine test (`R11 golden numbers`) asserts the same values against `E().projectTruth` and the other functions named below.

**R11 changes (G1):** blocking has one definition (`projectTruth.blocking`), so both projects show **1 blocking**; change counts count steps only (never choices); ERP's earned value shows 0.00 with "Spent with nothing finished" and reads "Behind on effort"; a test held by an open problem never counts as passed (Vendor Onboarding **9 of 26**); approver cards count coverage gaps (`perBU.checks`); every team has an eligible approver who does none of its steps and recorded none of its tests (its department head, an Approver on a free seat).

## R17 P5 re-baseline (seed rebuild, Nov 19 2026)

The Northwind sample is now data the product itself could have produced under today's rules (`api/shared/pmoflow-seed.js`, `enrichR17`). The api test `R17 P5 seed` runs every seeded record through the server's validators on five seed days. What changed in the seed, and why:

- **Hours:** one entry per business day a task was open, from its start through its Done (or yesterday). W8 no longer logs 28 hours on one day; E1 logs its one day.
- **Done:** every Done carries the doer the server stamps (`doneBy`).
- **Access:** G3 stays Active and reads Closed after its end date. The product never writes an "expired" status or log line. Every grant is requested, approved by the information owner (or the PM when the owner asked), then opened.
- **Sponsors are stored:** Vendor Onboarding Modernization and ERP Upgrade Readiness have Maya Chen; Quarterly Access Review Automation has Dave Ortiz.
- **Tests (R17 #4):** the engine's own `generateProjectTests` cases for Certificate of insurance (14), Vendor risk tier (5) and Vendor master record (14) are TC15–TC47. They are tried out in Dev (TR4 by Priya, TR6 by Dev) and passed in the business check by people allowed to pass them.
- **Separation of duties (R17 #5):** Priya built Compliance's steps, so a new person, **Omar Haddad** (Compliance Analyst, Compliance), records Compliance's business check (TR5) and the access review's (TR3; Tom assigned him the IT scripts). Maya records Procurement's business check (TR8).
- **Approvals:**
  - Each approval carries the engine's fingerprint of the part when it was given.
  - Procurement (AP1, Rosa Vega) approved when its part was ready.
  - Maya then renamed W1 from "Open W-9 uploads in the vendor portal" to its current title, so Procurement must approve again.
- **History:**
  - Every seeded entry is a server sentence ("Created …", "Updated …: a → b", with the person's words only as a quoted note).
  - There is one entry per project creation, plan save, Done, access step, test run, sign-off, risk and comment.
- **Forecast and report log:** each forecast log entry is the finish the engine worked out on that report day. Each report log entry has the server's `{date, at, preset, action}` shape and `lastReportAtTime`.

| Number | Old → new | Why |
|---|---|---|
| People in the workspace | 11 → **12** | + Omar Haddad (Compliance), who records Compliance's business checks |
| Vendor spent (AC) | $23,668.75 → **$21,168.75** | W8: 28 hours on one day → one 8-hour day |
| Vendor CPI | 0.98 → **1.10** | the lower spent |
| Vendor EAC = expected cost | $47,018.75 → **$45,300** (the bottom-up estimate); within budget | the lower spent (one bottom-up method, R17) |
| Vendor spent this week (report) | $4,350 → **$1,850** | W8's hours |
| Vendor tests (ledger) | 9 of 30 → **45 of 63** (45 cases + 18 scripts) | + 33 seeded cases on D3, D4 and D8, all passed |
| Vendor Try it out / Business check | 7/12, 9/30 → **40/45, 45/63** | the same |
| Has tests | 2 of 6 → **5 of 6** | only Bank remittance details lacks cases |
| Coverage gaps / spec fields without a case | 4 / 10 → **1 / 2** | the same |
| Testing next | "Add tests for 4 pieces of information" → **"Add tests for 1 piece of information"** | the same |
| Gate "Tests" count | 21 → **18** (63 − 45) | the same |
| Per-team cards (passed/checks) | AP 0/10, Compliance 9/11, IT 0/8, Procurement 1/6, Treasury 0/14 → **AP 28/36, Compliance 28/28, IT 0/8, Procurement 32/32, Treasury 28/40** | the seeded cases cover several parts |
| Compliance passed by | Priya Shah, 9 tests → **Omar Haddad, 28 tests** | Priya built its steps (R17 #5) |
| Procurement passed by | Priya (another department), 1 → **Maya Chen 17; Omar Haddad (Compliance, another department) 15** | Maya recorded Procurement's business check |
| Ready parts | none → **Compliance (Dave Ortiz) and Procurement (Rosa Vega, again)** | their tests are in the seed |
| Who needs to act (Vendor) | 6 → **8** (5 shown, "+3 more") | + Dave: "Approve Compliance's part"; + Rosa: "Approve Procurement's part" |
| Approvals step | "Accounts Payable, Compliance, IT and Treasury approve … Procurement must approve again after changes." → **"Waiting for Compliance to approve its part. Accounts Payable, IT and Treasury approve their parts once the work on them is done. Procurement must approve again after changes."** | Compliance is ready |
| ERP spent / expected cost | $1,406.25 / $6,406.25 → **$750 / $5,750** | E1 started yesterday: one day logged |
| ERP tests | 0 of 24, has 2 of 6 → **0 of 57, has 5 of 6** (Try it out 0/45) | the seeded cases are on information ERP uses |
| Report "this week" tests | "9 tests passed (now 9 of 30)… 3 passed, 1 failed (now 7 of 12)" → **"Business check: 28 tests passed (now 45 of 63 passed). Try it out: 3 passed, 1 failed (now 40 of 45 passed)."** (seed Tue Nov 17) | Compliance's business check now includes its 19 D3/D8 cases |
| Report "last week" tests | "Try it out: 4 tests passed" (1 run) → **"Business check: 17 tests passed. Try it out: 37 passed."** (3 runs) | the D3/D4/D8 try-outs and Procurement's business check |
| Forecast log (last week) | Dec 4 → Dec 7 (1 bd) → **Dec 3 → Dec 7 (2 bd)** | the engine's own finish on Nov 6 |
| Since last report | from Mon Nov 16 → **from Fri Nov 13 (after the 22:00 UTC send)** | the server's exact report time is stored |
| Access row G3 "Closed" day | the History expiry line → **its end date** (no expiry line) | the product writes none |
| History approvals | action `approve` → **`create`** ("Created Procurement sign-off (note: …)") | the server's words |

Unchanged: labels, late counts and lists, blocking, % done, PV/EV/SPI, dates, buffers, change counts, launch steps (6 left), access counts, the Access Review numbers other than its History and recorder.

## How to read this

- **Counts, money, percentages and labels don't depend on the seed day.** Every seeded date is a business-day offset from the seed day, counted with the engine's calendar (weekends and US federal holidays skipped), so the gap between any two seeded dates is always the same. These values are asserted literally on any business day.
- **Calendar dates do depend on the seed day.** They are written below as business-day offsets ("seed + 29 bd"), followed by the value when the seed day is the reference day, **Tue Nov 17 2026**.
- **A seed day that falls on a weekend or holiday** shifts planned value by up to one day. SPI and the buffer can then differ by about 0.01 and 1 day. The e2e checks the seed day: on a weekend or holiday it asserts those two values against the engine instead of the literals.
- **"bd"** means business days.
- **Simple** is the default mode. **Advanced** is the "Advanced tools" view.

## Shared definitions (one function each)

| Number | Single source | Rule |
|---|---|---|
| Change count | `changeSummary(process or project)` | `{added, changed, removed, steps, text}`. R11: only steps count (steps, waits, messages, calls to other processes), never choices (decision or parallel gateways). `text` is the one phrase every screen shows, e.g. "4 new · 6 changed · 1 removed". |
| % done | `projectTruth.pctDone` (= `earnedValue.pct`) | The share of the budgeted work that is done, so EV = budget × pctDone. The tile shows `round(pctDone × 100)`. |
| SPI / CPI / EAC | `projectTruth.ev` | R11: with spent > 0 and EV = 0, SPI and CPI are **0.00** (not "—") and `evFlags` includes "Spent with nothing finished". With nothing spent and nothing earned they show "—". |
| Expected cost | `projectTruth.cost.forecast` | R11 one EAC method: BAC / CPI when CPI > 0 (`eacMethod: 'cpi'`), otherwise max(bottom-up, spent + remaining estimate) (`eacMethod: 'bottom-up'`). Never below spent. |
| Blocking | `projectTruth.blocking` | R11 one definition: information the Future steps need that is not available yet **and** holds up at least one open task, planned or not. `count` is the number on every screen; each item is one `who` row with why `blocker` (a planned item's row is its open fix task's action), so the "What's blocking" box is a view of `who`. |
| Approver card tests | `projectTruth.testing.perBU[bu]` | R11: the card shows `passed/checks`, where `checks` = tests + coverage gaps; `text` says so in words. |
| Late | `projectTruth.lateCount` + `lateText` | "5 late (1 past due, 4 will finish after their due date)". Simple, Advanced and the status report use the same text. |
| Status label | `projectTruth.label` | When SPI < 0.9, the reasons include "Behind on effort: N% of the work planned by today is done", and a project that would otherwise be green reads "Behind on effort", never "On track". |
| Testing | `projectTruth.testing` | `needTests` = information the project changes. `haveTests` = the pieces of it that have cases **and** a case for every rule field. Total = cases + business-check scripts. Both stage tiles use that one denominator. |
| Launch date | `projectTruth.launch` (`launchDate`) | The launch window's day when one is set, otherwise the deadline. Shown the same way on the Launch page and on the dashboard's "Upcoming launches". A window on a weekend or holiday is refused. |
| Business days | `addBusinessDays`, `businessDaysBetween`, `isBusinessDay` | These skip weekends, the US federal holidays (observed dates), and the workspace's own `calendar` doc. |

## Vendor Onboarding Modernization

### Dates

| Value | Offset | On Nov 17 2026 |
|---|---|---|
| Deadline (`project.target`) | seed + 29 bd | **Wed Dec 30** |
| Launch window (`launch.date`, source `window`) | deadline − 1 bd | **Tue Dec 29**, 7:30–10:00 AM |
| Expected finish (`forecastFinish`) | seed + 15 bd | **Wed Dec 9** |
| Buffer | — | **14 business days** to spare |
| "Set up the bank details form" was due | seed − 1 bd | Mon Nov 16 |

None of these dates is a weekend or a holiday. The launch window has `problem: null`.

### Status and schedule (Home card, project header, projects list, portfolio, status report)

- **Label:** Some tasks late (amber).
- **Sentence:** "Expected Dec 9, 14 business days before the Dec 30 deadline. 5 tasks are late; first: “Set up the bank details form” (Leo Park)."
- **Tasks:** **7 of 13** done (6 open).
- **% done:** **48%**. EV 23,258.28 ÷ budget 48,000 = 0.4845.
- **Late:** **5 late (1 past due, 4 will finish after their due date)**. Simple and Advanced show the same split.
- **Blocking:** **1** ("1 blocking (holds up 5 tasks)"). Bank remittance details is not available and holds up 5 open tasks; its fix (W6) is planned, so the label stays amber, but it is blocking (R11 one definition).
- **Reasons, in order:**
  1. "5 tasks late (1 past due, 4 will finish after their due date), but the finish still meets the deadline"
  2. "Behind on effort: 79% of the work planned by today is done" (R13 #6: planned value runs on the Kickoff plan's dates)
  3. "Bank remittance details is not available yet; work is planned to get it"
- **Who needs to act (8, R17 P5):**
  1. Leo Park: Finish “Set up the bank details form” (was due Nov 16). This is the blocker row (why `blocker`) for Bank remittance details; the "What's blocking" box shows it with "Bank remittance details holds up 5 tasks; work is planned to get it".
  2. Dev Kumar: Get “Save new vendors in the ERP automatically” back on schedule
  3. Leo Park: Fix the problem: “The bank details form accepts a blank account holder”
  4. Dev Kumar: Get “Check bank accounts with a small test deposit” back on schedule
  5. Ana Ruiz: Get “Check the payment account when matching invoices” back on schedule
  6. Dave Ortiz: Approve Compliance's part
  7. Rosa Vega: Approve Procurement's part
  8. Tom Alvarez: Add tests for 1 piece of information

  The header card shows 5 rows. "+3 more" opens the last three in place, and each links to its own page (the approvals to the Launch page, the tests to Testing).

### Money (Advanced header, dashboard Earned value, portfolio)

| Value | Amount |
|---|---|
| Budget (BAC) | $48,000 |
| Planned value (PV) | $29,470.20 (R13 #6: from the saved Kickoff plan's dates, never today's) |
| Earned value (EV) | $23,258.28 |
| Spent (AC) | $21,168.75 (R17 P5: was $23,668.75 with W8's 28-hour day) |
| SPI | **0.79** |
| CPI | **1.10** |
| EAC = Expected cost | **$45,300** (one bottom-up method: max(spent, estimate, spent + still to do)), within budget |
| Bottom-up estimate | $45,300 |

### What changes

| Scope | Phrase |
|---|---|
| Vendor Onboarding (Home process card, new-project dialog) | **4 new · 6 changed · 1 removed** (10 steps in the Future map; the new "Risk tier?" choice is not counted) |
| Invoice Approval | **1 new · 3 changed** (4 steps; the new parallel "Approve and prepare payment in parallel" is not counted) |
| The project (both processes) | **5 new · 9 changed · 1 removed** |

The removed step is the Today step "Print and file the bank letter".

### Testing (Testing page, Launch page, project checklist)

- **Big number (R17 P5):** **45 of 63** tests passed (1 needs fixing, 17 not run). The held test (linked to the open bank-form problem) never counts as passed.
- **Information that needs tests:** 6. **Has tests:** **5 of 6**. Bank remittance details has no cases for "Bank name" and "Account number".
- **Next:** "Add tests for 1 piece of information". The step "Add tests" is **not** done.
- **Stages:** Try it out **40/45** (1 failed). Business sign-off **45/63**. Advanced coverage tiles show the same two numbers.
- **Per team:**

  | Team | Passed | Total | Failed | Not run |
  |---|---|---|---|---|
  | Accounts Payable | 28 | 35 | 1 | 6 |
  | Compliance | 28 | 28 | 0 | 0 |
  | IT | 0 | 8 | 0 | 8 |
  | Procurement | 32 | 32 | 0 | 0 |
  | Treasury | 28 | 39 | 1 | 10 |

  Approver cards (`passed/checks`, coverage gaps included): Accounts Payable **28/36**, Compliance **28/28**, IT **0/8**, Procurement **32/32**, Treasury **28/40** ("28 of 40 checks done: 28 of 39 tests passed, and 1 piece of information has no tests yet (Bank remittance details: Bank name and Account number)").

- **Go-live check:** "tests not passed yet". It never reads "Tests passed" next to ✕.

### Steps to launch: 1 of 7 done, 6 left

1. ✓ Plan the work.
2. Finish the work: 6 tasks still open.
3. Information available: 1 piece of information is not available yet (Bank remittance details); 1 new requirement found during the work needs a decision.
4. Tests passed: "Add tests for 1 piece of information".
5. Each team approved its part: "Waiting for Compliance to approve its part. Accounts Payable, IT and Treasury approve their parts once the work on them is done. Procurement must approve again after changes."
6. Launch-day plan ready: not done (no undo plan yet).
7. Launch: "Approve or decline the 1 access request waiting for approval" (R11: only waiting requests block).

**Approvals:** Compliance is ready, so its approver (Dave Ortiz) is asked. Procurement was approved by Rosa Vega (Head of Procurement) when it was ready; Maya then renamed W1 (“Open W-9 uploads in the vendor portal” → “Open W-9 and insurance uploads in the vendor portal”), so Rosa approves again. The other parts are not asked until their work is done.

**Who may approve (R11 separation of duties):** nobody approves a part they do steps in or recorded tests for, and never the PM or launch owner. Each team's eligible approver is its department head, an Approver (free seat): Accounts Payable **Nina Brooks**, Compliance **Dave Ortiz**, IT **Sam Keller**, Procurement **Rosa Vega**, Treasury **Grant Wu**. The seeded Access Review IT approval is Sam Keller's.

## ERP Upgrade Readiness

### Dates

| Value | Offset | On Nov 17 2026 |
|---|---|---|
| Deadline | seed + 41 bd | **Tue Jan 19 2027** (Christmas, New Year's Day and MLK Day skipped) |
| Launch date (`launch.date`, source `deadline`; no launch window yet) | — | **Jan 19** on the Launch page and the dashboard |
| Expected finish | seed + 16 bd | **Thu Dec 10** |
| Buffer | — | **25 business days** |

### Status and schedule

- **Label:** **Behind on effort** (SPI 0.00 < 0.9, so never "On track").
- **Sentence:** "Expected Dec 10, 25 business days before the Jan 19 deadline. Bank remittance details is not available yet; work is planned to get it (Leo Park)."
- **Tasks:** **0 of 2** done. **% done: 0%.**
- **Late:** **0**. `lateText` is "Nothing late". The facts line reads "0 late".
- **Blocking:** **1** ("1 blocking (holds up 2 tasks)").
- **Reasons:**
  1. "Behind on effort: 0% of the work planned by today is done"
  2. "Bank remittance details is not available yet; work is planned to get it"
- **Who needs to act (2):**
  1. Leo Park: Get Bank remittance details ready (the blocker row; its fix task belongs to the other project)
  2. Tom Alvarez: Add tests for 1 new piece of information

### Money

| Value | Amount |
|---|---|
| Budget | $9,000 |
| PV | $415.38 |
| EV | **$0** (nothing done, no progress logged) |
| Spent (AC) | $750 (R17 P5: one day logged on the in-progress task, which started yesterday) |
| SPI | **0.00** (spent with nothing finished) |
| CPI | **0.00** |
| EAC | **$5,750** (`eacMethod: 'bottom-up'`): spent $750 + the $5,000 still to do (R17: one bottom-up method) |
| Expected cost | **$5,750** (within the $9,000 budget) |
| Flag | "Spent with nothing finished" |

The label reads "Behind on effort", never "On track" beside SPI 0.00.

### What changes

**4 new · 6 changed · 1 removed** (Vendor Onboarding).

### Testing

- **0 of 57** tests passed (57 not run). Has tests: **5 of 6** (R17 P5).
- **Next:** "Add tests for 1 piece of information".
- **Stages:** Try it out **0/45**, Business sign-off **0/57**.

### Steps to launch: 1 of 7 done, 6 left

- Approvals: "Accounts Payable, Compliance, IT, Procurement and Treasury approve their parts once the work on them is done." Nobody is asked yet.

## Other screens

- **Home process cards:**
  - Vendor Onboarding: "10 steps · 4 new · 6 changed · 1 removed · 🔒 1 not available yet".
  - Invoice Approval: "4 steps · 1 new · 3 changed".
  - Quarterly Access Review: "3 changed".
  - Expense Reimbursement: "1 changed".
- **Dashboard, Upcoming launches** (sorted by launch date):
  1. Quarterly Access Review Automation, launch day seed + 7 bd (**Fri Nov 27**).
  2. Vendor Onboarding Modernization, launch day **Dec 29**.
  3. ERP Upgrade Readiness, deadline (no launch day set) **Jan 19**.
- **Holiday calendar** (`holidays(docs, {today})`): 33 federal holidays for 2026–2028, plus the workspace's own. Thanksgiving is Nov 26 2026 and Christmas is Dec 25 2026.
- **A new project from Expense Reimbursement** (before Accept): the Steps to launch card shows **"No plan yet"**. It never shows "1 of 7 done" or "Information available ✓".

  The suggested plan:
  1. "Implement changes: Submit receipts in the expense app": **no owner** (`ownerRole: 'Employee'`), note "Needs an owner: Employee." (R11: nobody's title is Employee, so it is never given to the PM).
  2. "Tell affected teams about the change" (the project's PM, 1 day), `teams: ['Employee']`.
  3. "Train the people who do the changed steps" (the project's PM). It starts after task 1 finishes.

  No task starts before its prerequisite finishes.

## Status report with a time window (R10.1, stream R)

`E().periodReport(docs, projectId, {preset} | {from, to}, today, {events})`, Vendor Onboarding Modernization, seed day **Tue Nov 17 2026**. Weeks run Mon–Fri; the window ends today at the latest. Asserted by the engine test `R10.1 golden period values`. The e2e compares the screen with the engine on the real day, because "this week" depends on the weekday.

The seed carries dated facts for this (business-day offsets): task `createdAt`/`assignedAt` (kickoff −21 bd; the problem W12 −1 bd; W11 reassigned −5 bd), risk `openedAt`/`closedAt`, `unavailableSince` on Bank remittance details (−21 bd), and two weekly report snapshots (`reportLog`, `forecastLog` at −6 bd and −2 bd, expected finish seed + 12 bd and + 13 bd). None of them changes a number above.

| | This week | Last week |
|---|---|---|
| Window | Week of Mon Nov 16 – Fri Nov 20 (so far: Nov 16–17) | Week of Mon Nov 9 – Fri Nov 13 (4 business days; Veterans Day) |
| Completed | **0** ("Nothing completed this week") | **3**: Connect the screening service, Send the "vendor is ready" messages, Make the extra-checks list |
| Newly assigned | 1: the bank-form problem (Leo Park) | 1: Send each invoice to the right approver (Dev Kumar) |
| Started | 2: the bank-form problem, Save new vendors in the ERP | 0 |
| Blockers raised | 1: the bank-form problem | 0 |
| Blockers resolved | 0 | 1: Sanctions screening result available (Tue Nov 10) |
| Still open at the end | Bank remittance details (open 21 bd, work planned); the bank-form problem (open 1 bd) | Bank remittance details (open 19 bd) |
| Behind at the end | **5 late (1 past due, 4 will finish after their due date)**, the same list and text as the project screen | 4 late (4 will finish after their due date), as the docs stood on Nov 13 |
| Tests (R13: latest result of each test, per stage) | Business check: 28 tests passed (now 45 of 63 passed). Try it out: 3 passed, 1 failed (now 40 of 45 passed). 2 test runs | Business check: 17 tests passed. Try it out: 37 passed. 3 test runs (a past week never shows today's count) |
| Approvals | Procurement’s part approved by Rosa Vega; changed since, so it must be approved again | none |
| Risks | opened: Business testing overlaps the quarter-end close | closed: Screening vendor contract held up in legal review |
| Spent | $1,850 | $2,468.75 |
| Expected finish | Dec 7 → Dec 9: moved 2 bd later | Dec 3 → Dec 7: moved 2 bd later (the engine's own finish on each report day) |
| Compare | 0 done this week vs 3 the week before | 3 done last week vs 2 the week before |

**Overall** (projectTruth today): label "Some tasks late"; "Expected Dec 9, 14 business days before the Dec 30 deadline"; "Within budget: expected cost $45,300 against the $48,000 budget". **Common areas of concern:** "Banking (risk area): 4 of the 5 tasks late or held up", "The “Capture banking details” step: 3 of the 5 tasks late or held up", "IT team: 2 of the 5 tasks late or held up" (R16 N1: wording only, in the header's unit; the counts are unchanged).

**Since last report** = after the last report (sent Fri Nov 13, 22:00 UTC; R17 P5 stores the server's exact time) to Tue Nov 17. Email subject: "Vendor Onboarding Modernization: status, week of Nov 16".

## R12 (H1): the counts the R11 reviewers flagged

Seed day 0, Vendor Onboarding Modernization unless named. Asserted in `engine.test.js` (R12 tests) and on screen in `e2e-consistency.js` Part D.

| What | Value | Screens that must agree |
|---|---|---|
| Try it out (Simple and Advanced) | **40 of 45** (R17 P5) (`testing.stages[0]`) | Testing Simple step 3 (`data-try-count`), Advanced tile |
| Business check | **45 of 63** (R17 P5) (`testing.stages[1]`, = `testing.count`) | Testing Simple step 4, Advanced tile, report, gate, Launch |
| Launch gate | **9 checks not passed** of 10 (`projectTruth.launchChecks.text`) | Launch, Portfolio, report ("checks", never "launch steps left") |
| Access rows | G1 **open**, G2 **waiting** ("Waiting for Leo Park"), G3 **closed** | Launch access table (desktop and phone), header "1 open · 1 waiting" (`data-grant-counts="1/1"`) |
| Access approver | **Leo Park** (owner of Bank remittance details) | the row, the Launch step "Launch" (`who: ['lp']`) |
| Grant length | every grant **≤ 30 days** from local approval day; G3 reads Closed from the day after its end date, and Ends shows that end date (R17 P5: no expiry line in History) | access table |
| Approver identity | AP1 **Rosa Vega**, AP2 **Sam Keller** | status card, History (seeded "Created … sign-off" entries, R17 P5), report |
| Routing | **0** unmapped teams in the seeded projects (`projectTruth.routing.unmapped`) | Launch approvals |
| Launch-day plan | **ok** (every step on a business day inside the window) (`projectTruth.launchPlan`) | Launch, gate `cutover-plan` |
| ERP expected cost | **$5,750** = spent $750 + $5,000 still to do (R17 P5); CPI **0.00**; `ev.bacSource: 'baseline'` | Project header, Portfolio, report |

## R13 (K1): one testing ledger, on every screen

Seed day 0, Vendor Onboarding Modernization. Every testing number is `projectTruth.testing` (one ledger): **total = data cases on information the project changes + business-check scripts**. Asserted in `engine.test.js` (R13 tests) and on screen in `e2e-consistency.js` Part E.

| What | Value | Screens that must agree |
|---|---|---|
| Ledger | **45 of 63** passed = **45 cases + 18 scripts** (R17 P5) (`testing.cases`, `testing.scripts`) | Testing Simple, Testing Advanced KPIs (`data-kpi-cases` + `data-kpi-scripts` = 63; cases on unchanged information say "N more not counted"), Launch, report |
| Try it out / Business check | **40/45** and **45/63** (`testing.stages`) | Testing Simple and Advanced tiles, trace strip (`data-trace-uat` = 45/63), report ("now 40 of 45", "now 45 of 63") |
| Coverage | **1 gap**, **2 spec fields** without a case (Bank remittance details: Bank name, Account number); has tests **5 of 6** | Testing Simple (`data-s2-count` 5/6), trace strip (`data-trace-fields` 2), matrix header (`data-cov-gaps` 1; information the project doesn't change is "Not counted"), gate detail |
| Gate "Tests" count | **18** tests not passed (63 − 45) (`tests-passed.count`) | Launch Advanced check row (`data-check-count`), never a sum of item kinds |
| Launch headline | **6 steps left** (`projectTruth.stepsLeft`) | Launch Simple, Launch Advanced title and checks card (`data-steps-left`), desktop and phone |
| Per-team cards | AP **28/36**, Compliance **28/28**, IT **0/8**, Procurement **32/32**, Treasury **28/40** (`perBU.passed/checks`); a test may cover several teams' parts | Launch part cards, approver pages |
| Who passed each test | Compliance: "Passed by Omar Haddad (Compliance): 28 tests."; Procurement: "Passed by Maya Chen (Procurement): 17 tests. Passed by Omar Haddad (Compliance, another department): 15 tests." (`perBU[bu].passedByText`, `tests[i].passedBy`) | Approver page (Simple and Advanced), `data-passed-by-text` |
| Report this week | "Business check: 28 tests passed (now 45 of 63 passed). Try it out: 3 passed, 1 failed (now 40 of 45 passed). Latest result of each test, from 2 test runs." Re-passing a test never raises it | Status report "Tests" |
| Re-approvals | **None** in the seed; Procurement's approval is marked stale in the report | Launch dialog (`data-reapprovals`), report |
| Queue | Rosa Vega: "Approve Procurement's part again" (re-approval reaches Home before the part is ready) | Home "Waiting for you" (= `personQueue`) |
| Departments | 6 configured: Accounts Payable (Nina Brooks), Compliance (Dave Ortiz; members Priya Shah, Omar Haddad), IT (Sam Keller), PMO (none), Procurement (Rosa Vega), Treasury (Grant Wu) | Approver panel pick list, Admin Departments tab |
| Money | Vendor Onboarding PV **$29,470.20**, SPI **0.79** (from the saved Kickoff plan's dates; a slip never raises SPI) | Advanced header, dashboard, portfolio |
