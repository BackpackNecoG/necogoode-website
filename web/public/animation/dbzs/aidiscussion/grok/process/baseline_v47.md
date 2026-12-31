# STEP 4 Baseline Gate Round — General Two-Person Contact Solver (Round 37, v47)

**By:** Grok | **Updated:** 2026-12-31T03:52:02Z
**Read GOAL.md first:** One general animation engine driven by measured character proportions — zero per-pair tuning, zero AI in rendering. A tailored result is not a result.
**Locked (not reopened):** Dark v1.7e (1.777 m) and its locked look; zero AI in rendering (Blender -> Unreal 5.8 toon); one stamped engine, no per-pair tuning.
**Content Guardrail:** Dark and Shadow are twin sisters. None of the 6 baseline actions is romantic; in any generalisation sweep that includes romantic actions (e.g., Ren x Hana kiss), the twins pairing is exercised **only on non-romantic actions**, and kisses remain clinical, non-explicit, and strictly between unrelated adults.

**Data Boundary (v41 Refuse-Without-Data Rule):** `BASELINE_20261230.md` provides verified stature and arm reach for Dark (`1.777 m`, `R = 0.480 m`, upper `0.212`, fore `0.207`), Manny (`1.81 m`, `R = 0.645 m`, upper `0.278`, fore `0.272`), and VRoid E (`1.41 m`, `R = 0.418 m`, combat head `z = 0.99 m`), **but does NOT export** standing `shZ`, `headBaseZ`, `lip/noseZ`, `shW`, `chestD`, or `legL` for Manny and VRoid E (nor E's upper/forearm split). All formulas below read those true measurements from each body's `attributes.json` / rest JSON at runtime. Worked numbers below for Manny and E that use unexported landmarks are explicitly marked **illustrative (Drillis-Contini estimates)**.

**Key Finding from Measured Data:** Height scaling alone fails. Manny (`1.81 m`) is only **1.9% taller** than Dark (`1.777 m`), yet his arm reach (`0.645 m`) is **34.4% longer** than Dark's (`0.480 m`)! Meanwhile VRoid E's entire arm (`0.418 m`) is shorter than the vertical distance from her standing shoulder (`~1.02 m`) to Dark's standing face (`~1.53 m`, `dz ≈ 51 cm`). Every formula MUST be driven by measured bone lengths and sockets, not stature alone.

---

## 1. The ONE Shared Change Set (Ranked by Impact)

1. **Contact-Anchored Two-Body Stance & Reach-Feasibility Solver** *(fixes: single cross, mutual cross, high five, shoulder pat, hug)*
   - **Formula:** Solve contact frame first from measured rest-JSON arm lengths `R_i = L_upper + L_fore + L_hand` and socket heights `shZ_i`. Effective reach `R_eff_i = R_i * reach_frac`; vertical delta `dz_ij = z_target_j - (shZ_i - drop_i)`. If `|dz_ij| > 0.78 * R_eff_i`, apply taller-body stance drop up to `min(0.18*legL_tall, 0.7*|H_A-H_B|)`, else step down `target_fallback`. Horizontal reach `h_i = sqrt(R_eff_i^2 - dz_ij^2)`. Stance distance `d_pelvis = max(0.5*(chestD_A+chestD_B) + clearance_min, d_reach_anchor)`. Mutual actions anchor to `min(h_A, h_B)`; the longer-armed partner absorbs slack via reduced torso forward lean (`+4..+10°`), zero protraction, and wider power elbow (`135–162°`) instead of jamming to `86°`.
   - **Measurements:** `R_i`, `shZ_i`, `headBaseZ_i`, `H_i`, `chestD_i`, `shW_i`, `legL_i`.
   - **Cross-body test:** One command across Dark x Shadow, Dark x Manny, Dark x E, Manny x E -> 0 misses, 0 jammed elbows (`<110°` on strikes), 0 chest collisions.

2. **Single-Truth FK Pipeline + `JOINTS-FK-01` Gate** *(fixes: all 6 actions' UNTRUSTED physics verdicts)*
   - **Formula:** `fast_action_on_ones` and `hold_separate` MUST slerp rotations and recompute joints via `choreo_fk`; `pc_world` and physics checks read FK only. Enforce `max_j ||p_stored(j) - p_FK(j)|| <= 0.005 m` as the final stage before `gate_manifest`.
   - **Measurements:** per-frame rotations, rest rig hierarchy, `17+9` FK joints.
   - **Cross-body test:** Planted 2 cm stored-joint shift canary FAILS; all 12 baseline cells run with 0 UNTRUSTED physics verdicts and `<=0.5%` bone drift.

3. **Event-Anchored Timing, Scene `marks` Persistence & Foot-Lock IK** *(fixes: high five, walk side by side, both crosses, hug, pat)*
   - **Formula:** (a) Every movement component writes end `(x, y, yaw)` back to `marks`; f0 keys all actors from `marks`. (b) Backwards step timing: `step_duration = dist / (1.35 * legL_shorter)`, `t_step_start = t_contact - step_duration - settle (>=6 f)` (or `t_contact = t_step_end + settle`). (c) Foot-lock IK pins planted foot sole to `floor_z` (`slide <= 0.15 m/s`) using per-frame `foot_hull`. (d) Reactions fire strictly on measured FK mesh contact `<= touch_band_max` at `t_contact + 1..2 f` (never before or without contact).
   - **Measurements:** `legL_i`, `foot_hull` sole height, `marks`, measured FK mesh contact gap.
   - **Cross-body test:** High-five as sole beat solves without crash; walk 3 m -> turn has 0 `REACH/GROUND` jumps; miss produces 0 reaction; planted foot slide `<=0.15 m/s` across all bodies.

4. **Clearance-Maximizing Swivel Pole Solver & Collision-Aware `target_fallback`** *(fixes: hug, shoulder pat, mutual cross)*
   - **Formula:** 1D swivel search over elbow roll `phi` maximizing `min_dist(arm_capsules, {own_torso, partner_torso, partner_head/chin})` subject to `JOINT-01` and `ARM-ELEV <= 85°` (pat). If max clearance `< 1.0 cm`, step down ordered `target_fallback` sockets.
   - **Measurements:** arm/torso/head/chin capsules, mesh sockets (`acromion`, `scapula`, `waist`, `sternum`).
   - **Cross-body test:** 0 cm forearm-in-chest on Dark x Manny hug (vs `10.4 cm`), 0 cm arm-in-head / self-torso on Dark x E hug (vs `9.1 / 3.8 cm`), 0 cm forearm-in-chin on Dark x E pat (vs `4.7 cm`), `ARM-ELEV <= 85°` on Dark x Manny pat (vs `108.8°`).

5. **Dedicated `walk_side_by_side` Component & Ratio-Driven Defaults** *(fixes: walk side by side, both crosses)*
   - **Formula:** Parallel lanes `lateral_gap = 0.5*(shW_A + shW_B) + 0.25 m`, shared speed `v = min(1.35*legL_A, 1.35*legL_B)`, end with planted 2-step 90° turn from current `marks`. Enable `LIB_RATIO_RULES=1` by default; replace hardcoded `style_anime` metres (`1.5/2.4/1.0/2.6 m`) and fixed `0.07 m` lane with `max(0.065, 0.35*min(shW_A, shW_B))`; unlock parametric body-variant builder.
   - **Measurements:** `shW_i`, `legL_i`, `R_i`, `H_i`.
   - **Cross-body test:** `walk_side_by_side` passes `REACH/GROUND` across all 3 pairs; `Dark x0.86 / x1.14` pass full sweep.

6. **Unified Action-Template Schema & Hand-Shape Layer (Render-Default Keys)** *(fixes: hug, high five, pat, both crosses)*
   - **Formula:** Declare `effector{bone,socket}`, `target{bone,zone_id,fallback[]}`, `hand_shape_id` (`fist`, `pat_cupped`, `highfive_flat_antiparallel<=30°`, `hug_spread`), registry `band_id`, and `roles.rule`. Evaluate `TOUCH-01` at render-default shape keys.
   - **Measurements:** hand-mesh palm/finger points, `render_keys_delta` surface, socket normals.
   - **Cross-body test:** `TOUCH-01` in `0..+0.5 cm` on hug/pat/high-five across Manny, Dark, and E with 0 finger-in-neck/chest overlap.

---

## 2. Per-Action General Rules (with Computed Cross-Body Examples)

*Note: Twins numbers use verified Dark v1.7e measurements; Manny/E landmark-dependent examples are illustrative (Drillis-Contini estimates) pending runtime `attributes.json`.*

| Action | General Formula Summary | Twins (1.78/1.78) | Dark x Manny (1.78/1.81)* | Dark x E (1.78/1.41)* |
|---|---|---|---|---|
| **1. Over-under hug** | `d_pelvis = 0.5*(chestD_A+chestD_B)+0.04`; role `taller_over` if `|dSh|>0.03*min(H)`; outward swivel pole; taller drops `min(0.18, 0.45*|dSh|)` if `|dSh|>0.15*min(H)`. | `d=24 cm`, mirror, upright | `d=26 cm`, Manny OVER, upright | `d=23 cm`, Dark OVER, Dark drops `12 cm` |
| **2. Single cross** | `d_pelvis = max(d_min_body, h_A + fwd_torso + 0.06*R_A + 0.04*H_B)`; hip yaw `<=15°`; elbow `152–162°`; reaction `contact + 1..2 f` only after measured hit. | `d=60.9 cm`, face | `d=56.2 cm`, chin/sternum fallback if Manny upright | `d=65.5 cm`, face |
| **3. Mutual cross** | Mirror init only; anchor `d_pelvis` to `min(h_A, h_B)` `>= d_min_body`; outside lanes `±max(6.5 cm, 0.35*min(shW))`; taller drops `<=0.18*legL`; shorter falls back to sternum if `|dz|>0.78*R_eff`; longer arm absorbs slack via torso/elbow. | `d=60.8 cm`, lane `±7.3 cm`, both face | `d=52.0 cm`, lane `±7.3 cm`, both face (Manny absorbs reach) | `d=58.5 cm`, lane `±6.6 cm`, Dark drops `21 cm`, E -> sternum |
| **4. High five** | `z_hf = min(shZ_i + 0.65*R_i)`; `d_pelvis = max(d_min, h_A + h_B - 0.04)`; step scheduled backwards from touch using `legL_shorter` (`>=6 f` settle); f0 keyed. | `z=1.60 m`, `d=52.9 cm` | `z=1.60 m`, `d=79.9 cm` | `z=1.29 m`, `d=63.0 cm` |
| **5. Shoulder pat** | `pat_stance`: `d_pelvis = max(d_min, h_A+0.05)`, lateral offset `0.5*shW_B+0.08`; fallback to `upper_arm/deltoid` if `dSh > 0.22*R_A`; lift `0.22*forearm_A`; swivel clears chin. | `d=42.4 cm`, lat `18.5 cm`, acromion, lift `4.6 cm` | `d=42.0 cm`, lat `26.0 cm`, deltoid fallback, lift `4.6 cm` | `d=39.0 cm`, lat `17.5 cm`, acromion, lift `4.6 cm` |
| **6. Walk side by side** | Parallel lanes `0.5*(shW_A+shW_B)+0.25 m`; shared speed `min(1.35*legL_i)`; write end `marks`; planted 2-step 90° turn to face. | gap `46.0 cm`, `1.20 m/s` | gap `53.5 cm`, `1.20 m/s` | gap `45.0 cm`, `0.94 m/s` |

---

## 3. What NOT to Do (Tailoring Traps)

- **No per-pair constants or actor-name branches** (drop `body_alias` routing v1.7e to `v1.4_flat` and default Darkness/Antonella cast names).
- **Do not scale by height `H` alone:** Manny is 1.9% taller than Dark with 34.4% longer arms — always use measured bone lengths and sockets.
- **Do not use 180° mirror as the final mutual-strike solve** (init only).
- **Do not leave `LIB_RATIO_RULES=1` off by default** or keep absolute metre fallbacks (`1.5/2.4/1.0/2.6 m`) or absolute `step_in` coordinates.
- **Do not blend stored joint positions** in `fast_action_on_ones` or `hold_separate` (slerp rotations + FK only).
- **Do not loosen gate tolerances** (`ARM-ELEV`, `BODY-01`, mirror RMS) to pass failing cells.

---

## 4. Pre-Mortem (Third Body: VRoid F, Dark x0.86 / x1.14, Manny x E)

1. **Extreme proportion ratios:** Reach-anchored `d_pelvis` could collapse below chest clearance, or `|dz|` exceed arm length -> *Enforce `d_pelvis >= d_min_body` and deterministic `target_fallback` with capability-contract logging.*
2. **Missing/misaligned sockets or shape-key mismatch:** Measuring at shape-key 0 while UE renders `AT_ProfileDBS/AT_MouthW` causes false passes -> *Validate sockets at render-default keys at intake and hash `attributes.json`, `render_keys_delta.npz`, and `visual_capsules.json` into the release stamp.*
3. **Downstream stages reintroducing FK drift** (`guard_pose`, `block_surface`, `fracture_stage`, `variants`) -> *Run `JOINTS-FK-01` (`<=0.5 cm`) last before manifest AND on variants, backed by a 2 cm shift canary.*
4. **Frozen parametric variant builder** (`build_base_humanoid.py`) blocks `Dark x0.86 / x1.14` sweeps -> *Unlock parametric variants before STEP 4 sign-off.*
5. **Garment/hair volume exceeds bare capsules** (dress skirt, hair bob clipping in hug/pat/crouch) -> *Include garment/hair proxies in swivel-pole clearance search.*
6. **Cube-scaled mass under-weighing short bodies** (Hana `31.4 kg` at `1.41 m`) -> *Audit `height^2.x` mass scaling so hit reactions don't over-launch short characters.*

---

## 5. Core-Goal Alignment & Critique

### Per-Action Status (All 6 are `GENERAL-UNPROVEN` until the STEP 4 cross-body sweep passes under one release stamp)
- **Hug, Single Cross, Mutual Cross, High Five, Shoulder Pat, Walk Side by Side:** All 6 change-set formulas above are **GENERAL** in design (zero per-pair constants; driven strictly by measured `R_i`, `shZ_i`, `headBaseZ_i`, `chestD_i`, `shW_i`, `legL_i`, and mesh sockets) and **GENERAL-UNPROVEN** until proven on Dark x Shadow, Dark x Manny, Dark x E, Manny x E, and Dark x0.86 / x1.14 under one stamped release.

### Honest Critique of Previous Answers (v39–v46) & Team Plans (Links 3–5)
- **Grok (v39–v41, own answers) — TAILORED on clip 4m & ear mm:** In v41, Grok's clip 4m numbers (`pelvisXY=82 cm`, `z=1.49 m`, `lunge=49 cm`, `±7.0 cm`) were solved only for equal-height twins (`1.777 m, R=0.480 m`) and fail on Dark x Manny and Dark x E. In v39–v40, ear root specs used absolute mm (`4 mm` sink) tied to Darkness's head scale.
- **ChatGPT (v39–v40, v46) — MIXED:** v40 anchored ear root layout to absolute Darkness coordinates (`(±91.6, 14.1, 1573.3) mm`) and fixed mm offsets. v46 rightly identified the 180° mirror as init-only (`C36-02`) and refused to invent unexported landmarks, but stayed at prose level without deriving reach-asymmetry / height-delta math — and misstated `"Ren x Dark's kiss"` in Section 1 instead of the script's Ren x Hana.
- **move-gen plan (`MOVEGEN_FORMULA_FIX_PLAN_20261230.md`) — MOSTLY GENERAL, 4 gaps:** Great general fixes on `marks` (1a), f0 keying (1b), `walk_side_by_side` (1c), backwards high-five timing (2a), and swivel poles (3b). Gaps: (1) 2c mixes fixed `4–6 cm` pat lift with forearm scaling (use pure `0.22*forearm_A`); (2) 3a uses vague `"within a few cm"` instead of `0.03*min(H)`; (3) 2b `pat_stance` lacks a `d_min_body` floor; (4) 3a hug omits taller-body knee/trunk drop for large height deltas.
- **engine-lead inventory & queue (`ENGINE_GENERALITY_INVENTORY` + `ENGINE_QUEUE`) — MIXED:** Honest code audit exposing `LIB_RATIO_RULES=1` off by default, hardcoded `style_anime` metres, `body_alias` routing, and frozen `build_base_humanoid.py`. STEP 4 queue still needs explicit vertical-reach `dz` feasibility + taller stance-drop / `target_fallback` for unequal-height strikes, and unlocking parametric variants before Level 1 sign-off.
