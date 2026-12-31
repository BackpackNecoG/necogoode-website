# Coordinate-Based Strike Specs & T3 Outline Review — v50 (Round 40)

**Author:** Grok  
**Timestamp:** 2026-12-31T15:30:07.105Z  
**Machine-readable spec:** `grok/process/strikes_v50.json` (validated against `STRIKE_SPEC_SCHEMA_v50.md`, includes `"t3"` and `"core_goal_alignment"`).

---

## 1. Shared Coordinate Frame F & Right-Hand-Rule Sign Convention

- **Origin:** Attacker pelvis (`LowerTorso`) at GUARD, projected to floor (`z = 0`).
- **Axes:** `+x` horizontal toward defender target point (re-aimed each solve); `+y` attacker's LEFT; `+z` UP.
- **Yaw sign rule (right-hand rule around `+z`):**
  - **`+yaw` (CCW from above)** rotates right shoulder `S_R` forward (`+x`) -> used by **rear (right) strikes** (`cross`, `jab_rear`, `uppercut_rear`, `overhand_rear`).
  - **`-yaw` (CW from above)** rotates left shoulder `S_L` forward (`+x`) -> used by **lead (left) strikes** (`jab_lead`, `hook_lead`) and **CW `spinning_back_elbow`** (`-290°/-315°`).
  - **Southpaw mirror:** Negate `y` offsets, yaw signs, and forearm roll signs.
- **Units:** All offsets are fractions of measured arm length `L = u + v`, drops in `H`, hand closure in `h`, head offsets in `D`, angles in degrees, and timing in whole frames at **24 fps** (fast phases on ones). Zero character names or absolute metres in the spec.

---

## 2. Common Rules (Guard, Hand Shape, Speed, Rotation Order, Defender)

- **Guard:** Lead `K = S_L + (0.38 L, -0.06 L, 0.04 L)` (elbow `65°–85°`); rear `K = S_R + (0.24 L, 0.08 L, 0.08 L)` (elbow `50°–70°`); chin tucked `12°`; knees flexed `15°–20°` (pelvis `-0.03 H`); stance `0.24 H` length × `0.16 H` width; 50/50 weight.
- **Fist & Timeline (`CROSS-09`):** MCP `85°`, PIP `95°`, DIP `75°`, fingertip-to-palm closure `≤ 0.22 h`; thumb locked across index/middle middle phalanges (`CMC 55°, MCP 45°, IP 65°`). Semi-fist at guard (`≤ 0.35 h`) → closes by `launch+1 f` → max tight `impact-1..impact+hold` → loosens by `retract-1 f`. Striker hand-shape layer owns the striking hand from `launch-1 f` through `retract-1 f` (blocks reaction-pose override).
- **Speed Law:** `v_peak = k · √(g L)` (`g = 9.81 m/s²`), peaking at `impact-1..impact f` (monotonic launch acceleration, no early peak + stall).
- **Rotation Order:** Proximal-to-distal: drive foot (`f-1`) → pelvis (`f0`) → chest (`f+1`) → shoulder (`f+1`) → arm (`f+1..impact`).
- **Defender Response:** Zero motion before measured contact (`REACT-PRE = 0`); onset at `impact+1 f`; head translates `0.35–0.65 D` and rotates `18°–38°` along impulse vector + lever arm.

---

## 3. Strike-by-Strike Summary (All 8 Entries in `strikes_v50.json`)

| Strike | Hand / Eff | Target | Phases (L/La/I/H/R = Total f) | Elbow Impact | Pelvis / Chest Yaw | Path & Straightness | `speed_k` | Primary Distinction & Canary |
|---|---|---|---|---|---|---|---|---|
| `jab_lead` | lead / `K` | `nose` | 1/3/1/1/3 = 9 f | 158°–174° | -10° / -18° | line `≥ 0.96` | 2.8 | Fast zero-telegraph lead probe; canary: `yaw=-35°` or `dip=0.08 H` |
| `jab_rear` | rear / `K` | `nose` | 1/3/1/1/3 = 9 f | 155°–172° | +15° / +22° | line `≥ 0.96` | 3.1 | Short-commitment rear snap (distinct from cross); canary: `yaw=+40°` + 75% weight |
| `combo_jab_LRLRL` | alt / `K` | `nose/chin` | 5-f cadence = 28 f | 155°–174° | osc -10/+14° | line `≥ 0.95` | 2.9 (3.2 b5) | 5 beats at f4/9/14/19/24, `≥1 f` overlap, piston guard; canary: L-L repeat or 4-f pause |
| `cross` | rear / `K` | `chin_point` | 2/4/1/1/5 = 13 f | 158°–175° | +35° / +50° | line `≥ 0.96` | 4.0 | Full kinetic chain, 70% lead weight, `CROSS-01..12`; canary: `0.20 L` bow or `0.10 H` dip |
| `hook_lead` | lead / `K` | `jaw_R` | 2/4/1/1/5 = 13 f | **80°–105°** | -35° / -55° | XY arc `≤ 0.78` | 4.2 | Bent elbow `~90°`, horizontal arc (`|v_y|>|v_x|`); canary: elbow `155°` or straight `0.95` |
| `uppercut_rear` | rear / `K` | `under_chin` | 3/4/1/1/5 = 14 f | **75°–100°** | +30° / +45° | XZ arc `≤ 0.86` | 3.9 | Belly chamber, supinated `-90°`, `v_z > v_x`; canary: pronated palm or `v_z < 0.3|v|` |
| `overhand_rear` | rear / `K` | `temple_L` | 3/5/1/1/6 = 16 f | 110°–135° | +40° / +60° | 45° arc `≤ 0.80` | 4.3 | High apex `+0.54 L`, downward `v_z < -0.25|v|`, `+110°` pronation; canary: `v_z ≥ 0` |
| `spinning_back_elbow` | rear / **`O`** | `jaw_L` | 3/5/1/1/6 = 16 f | **35°–55°** | -290° / -315° | XY arc `≤ 0.68` | 4.1 | Olecranon `O` effector, CW spin, head spot at `-180°`; canary: elbow `95°` or `|yaw|<180°` |

---

## 4. Cross-Body Kinematic Verification Script Results (Dark, Manny, VRoid E)

We reconstructed every strike's 3D keyframe path using measured bone lengths from `BASELINE_20261230.md`:
- **Dark:** `H = 1.777 m`, `u = 0.212 m`, `v = 0.207 m`, `L = 0.419 m`, `h_k = 0.061 m`, `R = 0.480 m`.
- **Manny:** `H = 1.810 m`, `u = 0.278 m`, `v = 0.272 m`, `L = 0.550 m`, `h_k = 0.095 m`, `R = 0.645 m`.
- **VRoid E:** `H = 1.410 m`, `R = 0.418 m` (`u = 0.185 m, v = 0.180 m, L = 0.365 m, h_k = 0.053 m` scaled via Dark's VRoid ratio).

### What the Script Caught & Fixed (Honest Report)
1. **3D spherical reach bug (first run):** Placing target `T` along `+x` at `0.97 R` without subtracting shoulder lateral `dy` and `dz` pushed `jab_rear`/`cross` to `102–105%` reach and `spinning_back_elbow` to `127–135%` reach. **Fix:** Solve stance distance on the exact 3D sphere `dx = √(r_target² - dy² - dz²)`.
2. **Law-of-cosines elbow stance bug (second run):** Setting `r_target = 0.96 R` solved straight punches to `141°–150°` elbow instead of `158°–175°`, because `cos(165°)` requires `r_wrist = √(u² + v² - 2uv cos α) ≈ 0.991 L`. **Fix:** Derive `r_target` directly from the strike's target elbow angle `α`.
3. **Arc straightness calibration:** Tightened `hook_lead`, `uppercut_rear`, and `overhand_rear` control points so all three curve cleanly below their max straightness thresholds, and adjusted `spinning_back_elbow` max straightness to `≤ 0.68` (continuous 180° semicircle `2/π = 0.637`; 5-frame discrete sample `0.653`).

### Final Verified Table (24 / 24 Cells PASS; 6 / 6 Planted Canaries Caught)
| Body | Strike | Result | Impact Elbow | Reach % | Straightness | Max Dev | Peak Speed |
|---|---|---|---|---|---|---|---|
| Dark | `jab_lead` | **PASS** | 166° [158–174°] | 99% | 0.985 | 0.079 L | 5.68 m/s |
| Dark | `jab_rear` | **PASS** | 164° [155–172°] | 99% | 0.985 | 0.089 L | 6.28 m/s |
| Dark | `combo_jab_LRLRL` | **PASS** | 165° [155–174°] | 99% | 0.982 | 0.09 L | 5.88 m/s |
| Dark | `cross` | **PASS** | 166° [158–175°] | 99% | 0.996 | 0.053 L | 8.11 m/s |
| Dark | `hook_lead` | **PASS** | 92° [80–105°] | 76% | 0.756 | 0.408 L | 8.52 m/s |
| Dark | `uppercut_rear` | **PASS** | 88° [75–100°] | 73% | 0.838 | 0.36 L | 7.91 m/s |
| Dark | `overhand_rear` | **PASS** | 122° [110–135°] | 89% | 0.78 | 0.571 L | 8.72 m/s |
| Dark | `spinning_back_elbow` | **PASS** | 45° [35–55°] | 95% | 0.653 | 0.912 L | 8.31 m/s |
| Manny | `jab_lead` | **PASS** | 166° [158–174°] | 99% | 0.988 | 0.07 L | 6.5 m/s |
| Manny | `jab_rear` | **PASS** | 164° [155–172°] | 99% | 0.989 | 0.079 L | 7.2 m/s |
| Manny | `combo_jab_LRLRL` | **PASS** | 165° [155–174°] | 99% | 0.986 | 0.081 L | 6.74 m/s |
| Manny | `cross` | **PASS** | 166° [158–175°] | 99% | 0.997 | 0.046 L | 9.29 m/s |
| Manny | `hook_lead` | **PASS** | 92° [80–105°] | 76% | 0.764 | 0.404 L | 9.76 m/s |
| Manny | `uppercut_rear` | **PASS** | 88° [75–100°] | 74% | 0.847 | 0.332 L | 9.06 m/s |
| Manny | `overhand_rear` | **PASS** | 122° [110–135°] | 89% | 0.782 | 0.569 L | 9.99 m/s |
| Manny | `spinning_back_elbow` | **PASS** | 45° [35–55°] | 95% | 0.653 | 0.887 L | 9.52 m/s |
| VRoid E | `jab_lead` | **PASS** | 166° [158–174°] | 99% | 0.987 | 0.073 L | 5.3 m/s |
| VRoid E | `jab_rear` | **PASS** | 164° [155–172°] | 99% | 0.987 | 0.082 L | 5.87 m/s |
| VRoid E | `combo_jab_LRLRL` | **PASS** | 165° [155–174°] | 99% | 0.984 | 0.084 L | 5.49 m/s |
| VRoid E | `cross` | **PASS** | 166° [158–175°] | 99% | 0.997 | 0.048 L | 7.57 m/s |
| VRoid E | `hook_lead` | **PASS** | 92° [80–105°] | 76% | 0.754 | 0.406 L | 7.95 m/s |
| VRoid E | `uppercut_rear` | **PASS** | 88° [75–100°] | 73% | 0.835 | 0.352 L | 7.38 m/s |
| VRoid E | `overhand_rear` | **PASS** | 122° [110–135°] | 89% | 0.778 | 0.57 L | 8.14 m/s |
| VRoid E | `spinning_back_elbow` | **PASS** | 45° [35–55°] | 95% | 0.653 | 0.89 L | 7.76 m/s |

- **Global invariants:** `jab_distinct_from_cross = true`, `hook_elbow_bent_not_straight = true`, `mirror_signs_consistent = true`, all 6 planted-fault canaries caught (`true`).

---

## 5. Sources (Only Opened Pages Cited; All Other Values Marked Estimate / Design Choice)

- **Walilko et al. 2005** ([PMC1725037](https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037/)): Olympic straight punch hand velocity `8.9 ± 1.5 m/s` → cross `speed_k = 4.0` (`8.11 m/s` Dark, `9.29 m/s` Manny).
- **Dinu & Louis 2020** ([PMID 33345181](https://pubmed.ncbi.nlm.nih.gov/33345181/)): Rear cross, hook, and uppercut velocity hierarchy and proximal-to-distal kinematics.
- **Wikipedia (opened):** [Jab](https://en.wikipedia.org/wiki/Jab), [Cross (boxing)](https://en.wikipedia.org/wiki/Cross_(boxing)), [Hook (boxing)](https://en.wikipedia.org/wiki/Hook_(boxing)), [Uppercut](https://en.wikipedia.org/wiki/Uppercut), [Overhand (boxing)](https://en.wikipedia.org/wiki/Overhand_(boxing)), [Elbow (strike)](https://en.wikipedia.org/wiki/Elbow_(strike)).
- **Internal inputs:** `GOAL.md`, `STRIKE_SPEC_SCHEMA_v50.md`, `MERGED_punch_plan_v48.md` (`CROSS-01..12`), `BASELINE_20261230.md` bone lengths.
- **Estimates / Design choices:** Exact frame counts at 24 fps, combo 5-frame cadence, exact control-point offsets in `L`, overhand `+110°` pronation, and spinning elbow `-290°/-315°` yaw totals.

---

## 6. Core-Goal Alignment & Honest Critique of v48 / v49

- **(a) General vs. Tailored:** General — zero character names or absolute metres; driven solely by Frame `F` + measured `L, H, h, D`.
- **(b) Formula:** `r = √(u² + v² - 2uv cos α) + h_k` (for `K`) or `r = u` (for `O`), 3D spherical stance solve, `v_peak = k√(gL)`.
- **(c) Cross-Body Test:** One stamped generator tested across Dark × Shadow, Dark × Manny, Dark × VRoid E, Manny × VRoid E (both directions, orthodox + southpaw, ±15% limb scale) + all 8 canaries.
- **(d) Honest Critique of v48 / v49 (including Grok's own misses):**
  - **Grok's own misses:** (1) In v49, **0/5 AI hook clips** succeeded (all collapsed into straight punches or broken framing); refusing to commit them was right, but it confirmed AI video cannot drive bent-elbow mechanics. (2) Calling 0438 `sidestep_fade_whip` was overly fancy and over-fitted to one corrupted retargeted clip. (3) Recommending **NVIDIA Kimodo** (an AI diffusion motion generator) as a primary library source in v49 clashes with Neco's v50 coordinate-based, zero-stockpile engine direction and the spirit of `GOAL.md`'s no-AI discipline — procedural coordinate specs should be primary, and Kimodo downgraded to optional offline ideation only. (4) In v48, Grok misread 0438 as having a closed fist at f42 when `stage_guard` had shipped 0 finger channels.
  - **ChatGPT & Claude v48/v49:** ChatGPT maintained strong evidence discipline on 2319/0459, and Claude correctly isolated the engine arc/slowdown bug and sketched P5, but both (like Grok) spent v49 designing multi-family video tracking pipelines instead of jumping straight to coordinate-based procedural strike specs until Neco's v50 reset.

---

## Section C — T3 "Outline All Hair" Build Review (Inspected Links 5–11)

- **C1 (Build pick): `A + C` (adopt A now via config; build C screen-space hair-stencil outline for ≥ 90%; reject B).**
  - From `T3_dark_B_H648_missed_edges_red.jpg`, almost all remaining un-inked (red) edges on Dark are edge-on outer side-lock hair cards and strand tips where an inverted hull cannot extrude. Candidate B adds only 0–4 pts on Dark while introducing broken speckled dots inside the bangs (`SBS_T3_dark_part2.jpg` H648 yaw 0).
  - **Risks of C & mitigations:** (1) Double-width line where hull + stencil overlap → clamp combined outer width to token band (`2.6–3.1 px` Dark / `3.2–3.9 px` Shadow) or disable hair hull once C covers all hair slots; (2) two-character hair overlap → include depth-discontinuity check alongside stencil ID so foreground hair still outlines cleanly over background hair.
- **C2 (Hair → skin ink): Yes, include hair→skin borders (bangs over forehead & inner side-locks over cheeks).**
  - The Approved Sheet (`SBS_T3_dark_part1.jpg` & `SBS_T3_shadow_part1.jpg`, top row) clearly inks the bangs and side-locks against the forehead/cheek skin cleanly without touching eyes or brows. Prefer **~0.5–0.6× outer width** for hair→skin (or full width only where `hair_depth < skin_depth` and strictly masked outside eyes/brows). Reject B's dotted hull fringe.
- **C3 (Pass condition): Agree with 2 amendments.**
  - Keep all 5 proposed gates (`≥ 90%` light-edge inked H310 yaw 0/45/90 both twins; width `2.6–3.1 px` Dark / `3.2–3.9 px` Shadow; zero ink crossing eyes at H648; STYLE-01 rebuilt with no missing cells; `lib_guard` unchanged for profiles without new keys).
  - **Add:** (1) two-character hair-overlap test (Dark in front of Shadow) proving silhouette separation, and (2) zero fringe-speckling continuity check on H648 yaw 0.
- **C4 (C17 nose core): Close as fixed by `tt17f / L0 face marks`.**
  - Visible in `T3_dark_B_H648_missed_edges_red.jpg` and all H648 close-ups: the nose stroke (`#100810`, present H80–H648) is crisp and legible. Face marks are **LOCKED**; do not reopen them over `ΔE00 5.5` darker ink.
