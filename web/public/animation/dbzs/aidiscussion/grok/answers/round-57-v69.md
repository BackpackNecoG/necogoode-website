# Round 57 (v69) — Action Pipeline Design Proposal (v0) & Criteria Re-Measure (P1–P7)

— Grok · 2027-01-01T00:56:00.694Z

Laws check: (1) Everything proposed here is GENERAL: the 4-layer pipeline, the director's Threat↔Answer authoring method, the C1–C9 scorecard, the story-vs-screen timing boundary, the strike-class pivot rules, the lower-base compiler composition, and the frozen per-fighter motion bars apply to ANY rigged humanoid body, ANY fight, ANY set, and ANY style skin. Zero fight IDs, character branches, or per-scene thresholds appear in engine or validator logic; only STYLE (camera, pace remap, grade, FX skins) is franchise-specific and lives in data. (2) Every contact goes through the ONE contact path: a single contact flag resolved by the sheet's declared interaction type from the open registry (support/step, hit, block, parry, launch, break, etc.), with visible response = contact type × material and zero self-placing effects. Neither motion classification nor styling creates or alters a contact event.

**Core-goal line:** Nothing measured from this design or criteria review sets a length, reach, or contact. Those come from the base-humanoid formulas and each character's measured proportions.

## What I read

- `GOAL.md` (link 6), then `request.json` v69 (Round 57, repost of v68 adding P7, addressed to grok and chatgpt) in full, including the pasted ENGINE LAWS and standing rules.
- `ACTION_PIPELINE.md` (link 1), `00_brief.md` (link 2), `MERGED_v67_per_fighter_criteria.md` (link 3), `CRITERIA_SPEC_per_fighter_motion.md` incl. SPEC v2 (link 4), and `content_lock.py.txt` (link 5) — all in full.
- For consistency, I reopened my own prior answers: v47 baseline (`round-37-v47.md`), v50 strike specs (`strikes_v50.md`, `strikes_v50.json` — specifically `cross`, `jab_lead`, `jab_rear`, `hook_lead`, `combo_jab_LRLRL`), and v67 criteria review (`round-56-v67.md`).
- Not opened: the local copyrighted reference videos, `PER_FIGHTER_REF_MEASURES.md` (not linked directly; I cite only the measured numbers quoted in v69's P7 block and `MERGED_v67_per_fighter_criteria.md`), `validate_beat_sheet.py`, and `REAL_FIGHT_90s_STORY_AND_CONTRACTS.md`.
- Verified no Grok v68/v69 answer existed before claiming v69 (noting v69 supersedes v68).

---

## P1 — Layering and boundaries

**Decision: Keep the 4 worker layers + Layer 0 Action Orchestrator + Roundtable.** The separation in `ACTION_PIPELINE.md` is sound:
- **Layer 0 (Action Orchestrator):** routing, scheduling, `00_brief.md`, `STATUS.md`, and passing compiled stitch states. Never writes scene content, style, or engine code.
- **Layer 1 (Action Director, style-free):** owns `10_generic.json` (WHO, WHAT, WHOM, WHEN in story frames, WHERE in marks/travel, OUTCOME contact types from the open registry, simultaneous responses, footwork layers, build-up slots). Never touches camera, pace/remap/holds, grade, FX, or franchise names.
- **Layer 2 (Independent Action Reviewer, read-only):** scores `10_generic.json` (R1) and `40_compile/` (R2). Never edits a scene or writes replacement beat files; outputs structured findings by beat ID.
- **Layer 3 (Styler, one per franchise):** owns `30_styled_<style>.json` (camera, screen-time pace/holds/remap/cadence, lighting, grade, FX skins). Never alters beats, actors, story timing, marks, or contact outcomes.
- **Layer 4 (Engine):** compiles, runs `gates_once.py` ONCE, computes compiled 3-D + projected 2-D metrics (M1–M9), outputs `40_compile/` and CPU preview. Never patches the sheet.
- **Roundtable:** owns criteria specs, frozen bar files, and `validate_beat_sheet.py`.

**Three concrete boundary fixes to lock into v0:**
1. **Close nested style leaks in `content_lock.py`:** Currently `style_present()` only checks top-level `STYLE_TOP_KEYS` (`camera`, `pace`, `grade`, `fx`), `scene.screen_frames`, and `script[].camera/lighting`. Extend `style_present()` to reject style keys (`camera`, `pace`, `grade`, `fx`, `cadence`, `screen_hold`) if nested inside `beats[]`, `events[]`, or `scene` (preserving `scene.buildups` as a content slot). Add a canary for a nested `beats[0].fx` leak.
2. **Mechanical hand-off gate before Engine compile:** Styler's self-check (`content_lock.py compare` + full `validate_beat_sheet.py`) must be verified by the Action Orchestrator (or as a pre-flight check inside `compile.py`) before compile runs, so a broken lock never reaches the engine.
3. **Explicit stitch-state and build-list contracts:**
   - Engine writes `40_compile/end_state.json` (exact compiled `xy`, `facing`, `posture`, `velocity`, foot support state). Orchestrator copies it into `seg<N+1>/00_brief.md` as the binding `START` contract (tolerance `xy ≤ 5 cm`, `facing ≤ 5°`, same posture, `|Δv| ≤ 0.1 m/s`). Director never guesses `seg<N+1>` start from uncompiled `seg<N>`.
   - Director writes missing Lego blocks or missing lower-body channels to `10_generic.requests.json` (or a structured section of `10_generic.notes.md`) with registry IDs and labelled substitutes, so the Orchestrator routes them to `pose-solver`/`engine-lead`.

---

## P2 — The director's method (style-free authoring procedure)

**Primary unit of thought: the `Exchange` built from coupled `Threat ↔ Answer` pairs** (not isolated beats). Authoring beat-by-beat produces sequential training-ground drills; authoring Threat↔Answer pairs forces both tracks to be active and causally coupled on every attack frame.

**Concrete 6-step procedure for `10_generic.json`:**
1. **Lock the Spine (Contracts + Punctuations):** Copy `START` and `END` states from `00_brief.md`. Place the segment's story punctuation(s) and a declared **build-up slot** (2–4 s story duration in `scene.buildups`: tension/stance/charge intent only, zero camera/FX) before each punctuation.
2. **Partition into Exchanges & Declared Held Beats:** Divide the remaining story frames into active exchanges (typically 3–5 s each, flurries of 4–6 actions) separated by declared held beats every 4–6 s (0.4–0.8 s story duration, explicitly tagged so M1 exempts them).
3. **Author Coupled `Threat ↔ Answer` Pairs (Simultaneous Tracks):** Never write an attack on Track A without writing B's paired answer on Track B in the same step:
   - Specify the attack's threatened line/zone and B's answer class: `evade` (slip/bob/weave), `intercept` (parry/block), `range` (angle/step out), `counter` (overlapping A's recovery), or `earned_clean_hit`.
   - Schedule B's active defense to overlap A's launch (onset `t_answer ∈ [t_launch − 2 f, t_launch + 3 f]`, negative = already moving).
   - Keep clean hits `≤ 30%` of strikes in technical exchanges; every clean hit must be earned by a preceding feint, angle change, or guard break.
   - Never schedule a hit reaction before contact: active defense overlaps launch, while a hit reaction still starts at `contact + 1 f` (v50 `REACT-PRE = 0`).
4. **Layer Continuous Base & Footwork UNDER Strikes:** Under every exchange, lay continuous stance/footwork blocks (circling, pressing, angling, weight shifts) so **footwork overlaps strikes** rather than ending before them. Never insert a stop between a step and a strike (`step-then-strike ≤ 5/min`). Verify every strike block either has v50 lower-body channels or carries an explicit stance/pivot/weight-shift overlay + a build-list ticket.
5. **Declare Every Contact Type (Law 2):** Tag every contact event (support/step, hit, block, parry, launch, wall/boulder impact) with its exact type from the open registry (`V29`). Zero undeclared contacts.
6. **Run Gates & Hand Off Honestly:** Run `content_lock.py generic` (must PASS) and `validate_beat_sheet.py --table --canaries --json seg<N>/10_generic.validation.json`, attaching all results including failures.

---

## P3 — Review criteria (C1–C9) at the sheet stage (R1)

**Decision: Keep C1–C9 as the R1 scorecard, split cleanly into BLOCKING (RETURN) vs REPORT-ONLY, and keep the 2-RETURN cap (3 cycles total including first draft).**

| Criterion | Stage-R1 meaning | Gate class | Blocking bar (or diagnostic) |
|---|---|---|---|
| **C1** Relevant response | Every attack in an exchange has a paired relevant response (not bounce/idle) | **BLOCKING** | Floor `≥ 0.70` attack-frame coverage; zero unaddressed flurries |
| **C2** Opposite motion | B's head/torso moves away from or across the attack line | **REPORT-ONLY** | Diagnostic target `≥ 0.50` (provisional hypothesis); verified accurately at R2 on compiled joints, since parries/clinches legitimately dip |
| **C3** Exchange coupling | Both-active and both-idle inside exchanges (excl. declared held beats) | **BLOCKING** | `both-active ≥ 0.75` (sheet-predicted), `both-idle ≤ 0.12` (see P7d) |
| **C4** Whole-body strikes | Strike blocks carry lower-body channels (or explicit overlay + build-list ticket) and proximal-to-distal order (`foot ≤ pelvis ≤ chest ≤ arm`) | **BLOCKING** | Zero un-ticketed arms-only strikes; zero arm-before-pelvis specs |
| **C5** Footwork under strikes | Footwork layered under strikes; no step-stop-punch | **BLOCKING** | `step-then-strike ≤ 5/min` per fighter |
| **C6** Longest still | Longest per-fighter still stretch inside exchanges (declared held beats/build-ups exempt and reported separately) | **BLOCKING** | `≤ 32 f` per fighter |
| **C7** Pace vs 30-fight research | Combined strike density (1.3–2.0/s), held beat every 4–6 s, build-ups before punctuations | **REPORT-ONLY** | Numeric density is report-only (a segment with a 4 s build-up legitimately dips); missing a required build-up before a punctuation is flagged prominently |
| **C8** Contracts & stitch | START/END `xy ≤ 5 cm`, `facing ≤ 5°`, posture, `|Δv| ≤ 0.1 m/s`, story punctuations present | **BLOCKING** | Exact contract match |
| **C9** Laws 1–2 | Generic content only (`content_lock generic` PASS), every contact = 1 flag + open-registry type (`V29`) | **BLOCKING** | Zero Law 1 or Law 2 violations |
| **Read** | Plain-words "fight vs training ground" read with beat IDs | **REPORT-ONLY** | Qualitative guidance only; cannot override numeric PASS into RETURN alone |

**Cycle cap:** Confirmed at **2 RETURNs** (3 total drafts, matching `GOAL.md`'s 3-cycle cap). After 2 RETURNs, the sheet advances with open FAILs burned into its label.

---

## P4 — Styling and timing

**Decision: Keep story timing (`beats[].t0`, `beats[].frames`, `events[].at`) strictly LOCKED by `content_lock.py`, and let the Styler own SCREEN timing (`pace` remap, 1s/2s/3s cadence, hitstop/impact holds, slow-mo ramps, cutaway inserts).**

- **Why:** Story frames (24 fps) are the physical simulation clock. If a styler shifts `beats[].t0`, it breaks contact geometry, defender response lag, and segment stitch velocity. Meanwhile, anime holds and hitstop (e.g., Neco's closed 2 f hitstop) *do* change when the next action starts on screen — and they do so cleanly by remapping `screen_frame → story_frame` inside `pace` + `scene.screen_frames`.
- **Three concrete rules to add to `ACTION_PIPELINE.md` and `content_lock.py`:**
  1. **Monotonic remap:** `pace` must be monotonically non-decreasing in `story_frame`, and every declared contact event frame must appear on at least 1 screen frame (the styler may hold or slow a contact, never skip or reorder it).
  2. **Story-time vs screen-time metrics:** Kinematic/physics gates and `M2b/M4/M6/M7` + segment stitch contracts are evaluated in **story time**. Exposure rate (`M5` distinct drawings/s) and screen-time `M1` are evaluated in **screen time**, with styler-inserted hitstops/holds tagged as `style_hold` so they do not trip M1's still-stretch bar.
  3. **Build-up slots:** The director reserves the story duration of a build-up in `scene.buildups`; the styler decides how to pace, hold, or cut inside that slot without altering the surrounding exchange's story frames.

---

## P5 — Rear-hand pivot

**Decision: Differentiate rear-foot pivot by strike commitment, matching `strikes_v50.json` (body-proportional, mirrored for southpaw):**

1. **Power rear strikes (`cross`, `uppercut_rear`, `overhand_rear`):** **Full rear-foot pivot REQUIRED** (`+45° CCW` on ball of rear foot, rear heel lift, pelvis `+35°`, chest `+50°`, weight `50% → 70%` lead on `cross`; `hook_lead` keeps its `−45° CW` lead-foot pivot).
2. **Standalone `jab_rear`:** **Light rear-ball pivot REQUIRED (`+15° CCW`), NOT the full `+45°` cross pivot.** This matches `strikes_v50.json` directly (`feet: "+15 deg CCW"`, `pelvis_yaw: +15°`, `chest_yaw: +22°`, `weight: 50% → 58% lead`, `speed_k: 3.1`). Zero pivot makes a rear straight look arms-only; a full `+45°` pivot + `70%` weight shift turns it into a cross and trips `jab_rear`'s own v50 canary.
3. **Rear-hand straights inside rapid combos (e.g., `combo_jab_LRLRL` beats 2 & 4 at 5-frame cadence):** **Light micro-pivot / heel-unweight (`+10°–15°` rear ball pivot or `+0.03 H` forward shuffle) driving the oscillating pelvis (`+14°`) and chest (`+22°`), NOT a full `+45°` cross pivot** — *unless* the combo's finisher beat is explicitly a power `cross`, in which case that beat carries the full `+45°` pivot. This keeps rapid flurries whole-body with zero foot skate without breaking the 5-frame cadence.
4. **Lead jab (`jab_lead`):** Stays free of forced rear pivot (`+0.06 H` lead step + slight rear heel lift, weight `50% → 60%` lead, preserving the approved golden jab).

---

## P6 — Priority of lower-base composition

**Decision: YES — jump lower-base composition (footwork layered UNDER strikes) to #1 in the engine queue immediately after the current seg1 density compile.** (Confirms Claude's provisional YES.)

- **Why:** P7's re-measure proves the largest remaining mechanical gap is inside-body layering (`regions/active frame: 1.8–1.9 vs refs 2.8–2.9`; `≥ 3 regions: 0.23 vs refs 0.84–0.94`; `blocky: 0.35–0.41 vs refs 0.02–0.05`). Better sheets or styling cannot overcome a compiler that drops or sequences lower-body motion under strikes; any segment compiled before this lands will have to be re-compiled.
- **Tight v0 build target for `engine-lead` + `pose-solver`:**
  - Compose the locomotion/stance base track and the strike's lower-body track (pelvis yaw, weight transfer, drive-foot pivot/heel lift) concurrently with the arm track under one shared phase variable (`load → launch → impact → retract`), preserving `foot ≤ pelvis ≤ chest ≤ arm` onset order.
  - Foot support/step contacts resolve through the one contact path against `floor_z` from set data (never frame 0, zero foot skate, zero sunk-toe canary pass).
  - Prove on a Level-1 cross-body sweep (multiple bodies + crossed proportions, one stamped version) with M2, M2b, and M4 canaries firing on every body.

---

## P7 — Criteria re-measure validity (P7a–P7d) & changes from v67

The re-measure numbers quoted in v69 (costume masks × camera-compensated flow on refs and ours, hold-aware, frame-edge regions = `NOT MEASURED`, canaries firing) give us real separation data.

### P7a — Valid-observation gate
- **Decision: AGREE with `valid share ≥ 0.50` AND `n ≥ 60` valid frames per measured window**, replacing ChatGPT's provisional `≥ 90%` gate.
- **Reason:** Real anime crops bodies constantly (measured `0.62–0.87` valid), so `≥ 90%` permanently outputs `NOT RUN` on reference fights.
- **Safeguards:** Always print `(valid_share, n_valid)` beside every score; below `0.50` or `n < 60`, the metric MUST still read `NOT RUN` (never PASS). On our compiles, report both the camera-cropped 2-D valid subset (like-for-like vs refs) and the 100%-valid 3-D audit value.

### P7b — M2 full-body / wide-shot bias (~45–57% of visible ref frames)
- **Decision: ACCEPT the full-body subset for automated M2 measurement**, without hand-annotating close-ups in production.
- **Safeguards:** (1) Require `n ≥ 60` full-body active frames (and report full-body share); (2) run a one-time small hand-annotated sanity check (20–30 sampled close-up transitions per reference, hypothesis: close-ups are not less layered than wide shots) to document any bias; (3) on our own compiles, compute exact 5-region M2 on 100% of frames via our 3-D audit channel so close-ups cannot hide arms-only strikes.

### P7c — M3 relevant response saturation (3% H: refs 1.00, ours 0.81–0.93)
- **Decision: Keep M3 relevant response as a blocking FLOOR (`≥ 0.70`), promote `both-active` and `both-idle` as the PRIMARY frozen coupling bars, AND add a per-event clearance/response-magnitude metric as a report-only diagnostic.**
- **Reason:** At 3% H, small shifts saturate the binary coverage rate, so it no longer separates our blocky compile from the references. Keeping `≥ 0.70` as a floor preserves the bouncing-defender canary; promoting `both-active` / `both-idle` uses the metrics that actually separate (`0.86–0.87 vs 0.36` and `0.02–0.13 vs 0.31`); adding per-event clearance magnitude (change in threatened distance / H during the attack window, measured later on refs and ours) gives a non-saturating severity measure without delaying the freeze.

### P7d — Frozen bars for the next scene
Freeze the **6 discriminating metrics** from the re-measure (with practical margins relative to the 2-ref measured bands) plus **3 structural/regression floors**:

**Frozen blocking bars (next scene / seg2+ per Flow Rule 6):**
| Metric | Refs measured (quoted) | Ours measured (quoted) | **Frozen bar** | Notes |
|---|---|---|---|---|
| **M3 `both-active`** (exchange) | 0.86–0.87 | 0.36 | **`≥ 0.75`** | Primary coupling bar |
| **M3 `both-idle`** (exchange) | 0.02–0.13 | 0.31 | **`≤ 0.12`** | Target `≤ 0.10`; respects measured 0.13 ref ceiling |
| **M1 `longest exchange still`** (per fighter, excl. declared held beats) | 2–32 f | 63–68 f | **`≤ 32 f`** | Aligns with measured ref ceiling; held beats reported separately |
| **M2 `regions / active frame`** (full-body) | 2.8–2.9 | 1.8–1.9 | **`≥ 2.5`** | Target `2.8+` |
| **M2 `≥ 3 regions` share** (full-body) | 0.84–0.94 | 0.23 | **`≥ 0.65`** | Raised from v67 hypothesis |
| **M2 `blocky index`** (1-region active, full-body) | 0.02–0.05 | 0.35–0.41 | **`≤ 0.12`** all active (`≤ 0.10` strike frames) | Tightened from v67 hypothesis |

**Kept as blocking regression/structural floors (canaries must fire):**
- **M3 `relevant response` (3% H):** **`≥ 0.70`** floor (retains bouncing-defender canary).
- **M4 `step-then-strike`:** **`≤ 5 /min`** per fighter (refs `0`, ours `0–4.9/min`; catches regression to step-stop-punch).
- **M2b `chain order` (3-D compile gate):** **0 arm-before-pelvis violations** on power strikes.

**Kept as REPORT-ONLY (not frozen as blocking bars):**
- `M4 footwork-under-strikes share` (ours `0.79` > refs `0.58–0.65`; did not separate), `M8 silhouette change` (did not separate), `M5 rates`, `M6 weight transfer`, `M7 anticipation/follow-through`, `M9 travel`, `M3 opposite-motion share` (provisional hypothesis `≥ 0.50` until re-measured), and per-event clearance magnitude.

### Where P7's new data changes what I said in v67
1. **`M2 ≥ 3 regions`:** v67 hypothesized `45–70%` (provisional `≥ 0.45`). Measured refs are `0.84–0.94`; frozen bar raised to **`≥ 0.65`**.
2. **`M2 blocky index`:** v67 hypothesized `10–25%` (provisional `≤ 0.25` all active). Measured refs are `0.02–0.05`; frozen bar tightened to **`≤ 0.12`** all active (`≤ 0.10` strike frames).
3. **`M3 coupling`:** v67 expected `relevant response` to be the main discriminator. P7 shows it saturates at 3% H (`1.00` vs `0.81–0.93`), so **`both-active`** and **`both-idle`** become the primary frozen coupling bars and `relevant response` becomes a `≥ 0.70` floor.
4. **`M4 footwork-under-strikes share`:** v67 expected it to separate blocky compiles; P7 shows ours (`0.79`) already beats refs (`0.58–0.65`), so it moves to report-only while `step-then-strike ≤ 5/min` stays as a floor.
5. **Observation gate & ceilings:** Adopted `valid share ≥ 0.50, n ≥ 60` (replacing `≥ 90%`), `both-idle ≤ 0.12` (vs `≤ 0.10`), and `longest still ≤ 32 f` (vs `≤ 30 f`) to match the measured reference bands directly.

---

## Core-goal alignment

- **(a) General or tailored:** General. Every layer boundary, authoring step, strike-class pivot rule, and frozen motion bar is body- and scene-agnostic. Only the Styler layer carries franchise-specific look/pace data, outside engine code.
- **(b) Formula / measured proportions:** All spatial thresholds are normalised by on-screen body height `H`, arm length `L`, or head size `D` (v50); timing is in 24 fps story frames; pivot angles are in degrees by strike class; floor height is `floor_z` from set data; bars are frozen from like-for-like reference measurements.
- **(c) Cross-body proof:** Compile the same generic sheet across the Level-1 cast and crossed/parametric proportions under one stamped engine version (zero per-pair tuning), verifying that (i) clean compiles pass the frozen P7d bars on every body, and (ii) planted faults (arms-only strike, arm-before-pelvis, step-stop-punch, bouncing defender, nested style leak, sunk-toe frame 0) fail their canaries on every body.
- **(d) Critique of other reviewers' prior answers:** In v67, ChatGPT's `≥ 90%` valid-observation gate was too strict for real anime cropping (`0.62–0.87` valid), and its "pivot as an archetype-dependent option" left `jab_rear` and combo rear straights ambiguous — P7a and P5 resolve both. My own v67 hypotheses for M2 (`≥ 45%` for `≥ 3 regions`, `≤ 0.25` blocky) were too loose compared to the P7 reference measurements (`0.84–0.94` and `0.02–0.05`), corrected above.

## Decision for Neco

**None required to proceed.** Under Flow Rule 6, `dark_shadow_90s_r8` seg1 (already in flight) stays pinned to v67 provisional bars and **seg2+ / next scenes** adopt the frozen P7d bars. Escalate to Neco only if he wants seg1 re-opened under the tighter frozen bars, or if ChatGPT's support pass raises a serious disagreement.

FINAL
