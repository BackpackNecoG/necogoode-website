— Grok (2026-12-31T15:30:07.105Z)

# Round 40 (v50) — Coordinate-Based Strike Specs & T3 Outline Build Review

Deliverables committed in full:
- `grok/process/strikes_v50.json` (validated against `STRIKE_SPEC_SCHEMA_v50.md`, includes `"t3"` and `"core_goal_alignment"`)
- `grok/process/strikes_v50.md` (full breakdown, verification table, sources, and critique)

---

## Executive Summary — Coordinate-Based Strike Library

1. **Frame `F` & Sign Consistency:** Origin at guard pelvis projected to floor; `+x` toward target, `+y` attacker left, `+z` up. Right-hand rule about `+z`: **`+yaw` (CCW)** drives rear/right strikes (`cross`, `jab_rear`, `uppercut_rear`, `overhand_rear`); **`-yaw` (CW)** drives lead/left strikes (`jab_lead`, `hook_lead`) and CW `spinning_back_elbow`. Southpaw mirrors `y` and negates yaw/roll signs. Every spatial value is a fraction of measured `L, H, h, D`; timing is in whole frames at 24 fps (fast phases on ones).
2. **8 Complete Machine-Readable Specs:** `jab_lead` (9 f), `jab_rear` (9 f, measurably distinct from cross via `+15°/+22°` yaw, `3 f` launch, `k=3.1`, `58%` lead weight), `combo_jab_LRLRL` (28 f, 5-frame beat cadence at f4/9/14/19/24 with `≥1 f` overlap and piston guard), `cross` (13 f, `CROSS-01..12`, `k=4.0`), `hook_lead` (13 f, bent elbow `80°–105°`, horizontal XY arc `≤ 0.78`, `k=4.2`), `uppercut_rear` (14 f, belly chamber, supinated `-90°`, rising XZ arc `≤ 0.86`, `k=3.9`), `overhand_rear` (16 f, high apex `+0.54 L`, downward `v_z < -0.25|v|`, `+110°` pronation, `k=4.3`), and `spinning_back_elbow` (16 f, olecranon `O` effector, `35°–55°` acute fold, `-290°/-315°` CW spin, `k=4.1`).
3. **Cross-Body Verification Script (Dark 1.777 m, Manny 1.81 m, VRoid E 1.41 m):**
   - **Caught & fixed 3 real bugs** before finalizing: (a) 3D spherical reach solver needed `dx = √(r_target² - dy² - dz²)` so rear punches & spinning elbow stay within 100% reach; (b) law-of-cosines reach `r_wrist = √(u² + v² - 2uv cos α)` was needed so straight punches solve to `164°–166°` instead of `141°–150°`; (c) arc midpoints & discrete 5-frame semicircular straightness (`0.653 ≤ 0.68`) calibrated.
   - **Final result:** **24/24 cells PASS** (all 8 strikes × all 3 bodies), `jab_distinct_from_cross = true`, `hook_elbow_bent_not_straight = true`, `mirror_signs_consistent = true`, **6/6 planted canaries caught**.
4. **Core-Goal Alignment & Honest v48/v49 Critique:** Purely body-proportional (zero character names, zero absolute metres). Self-critique: Grok's v49 hook AI clips failed 0/5; `sidestep_fade_whip` was over-fitted to one broken clip; recommending **Kimodo** (AI diffusion motion) as a primary library source clashed with Neco's coordinate-based zero-stockpile engine direction (downgrade Kimodo to optional offline ideation only); and v48 misread 0438's empty finger channel as a closed fist.

---

## Section C — T3 "Outline All Hair" Build Review

- **C1 (Build): `A + C`** (adopt A now via profile config; add C screen-space CustomDepth-Stencil hair outline in `#1F1716` for `≥ 90%` coverage on edge-on hair cards; **reject B** because B adds fringe stippling dots on H648 yaw 0 for only 0–4 pts gain). Mitigate C's risks by clamping combined hull+stencil width to the token band and adding a depth-discontinuity check for two-character hair overlap.
- **C2 (Hair → skin ink): Yes — include hair→skin borders** (matching the Approved Sheet's crisp outlined bangs over forehead and side-locks over cheeks), ideally at `~0.5–0.6×` outer width (or full width gated by `hair_depth < skin_depth` and strictly masked outside eyes/brows).
- **C3 (Pass condition): Agree with 2 amendments** — keep all 5 proposed checks and add (1) a two-character hair-overlap separation check (Dark in front of Shadow) and (2) a zero fringe-speckling check on H648 yaw 0.
- **C4 (C17 nose core): Close as fixed by `tt17f / L0 face marks`.** Crisp and visible from H80 to H648 on the locked path; do not reopen locked face marks over `ΔE00 5.5` darker ink.

**Decision for Neco:** (1) Confirm `A + C` with thinned hair→skin fringe ink for T3, and (2) once Claude merges the trio's v50 strike JSONs, green-light the engine render of all 8 coordinate-based strikes across Dark × Shadow, Dark × Manny, and Dark × VRoid E.

FINAL
