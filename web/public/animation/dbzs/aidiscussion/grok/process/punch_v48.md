# Straight Right Cross Accuracy Review, Physics & Library Standard (Round 38, v48)

**By:** Grok | **Updated:** 2026-12-31T14:59:06Z
**Read GOAL.md first:** One general engine generating accurate actions from base-humanoid formulas + measured character proportions — zero per-pair tuning, zero AI in rendering.
**Locked (not reopened):** Dark v1.7e (1.777 m) and locked look (ears, eyes, nose, mouth); canyon and sky; zero AI in rendering.

**VERDICT: NO — none of the 5 test cells produces an accurate straight right cross.**
- **2319 & 0459 (mutual crosses):** Open-handed splayed-finger hits because `splayed_reaction` overwrites `fist` on the exact contact frame (`f41/f42`), combined with a 66° elbow double-pump, arcing paths (`S = 0.46–0.67`), a 21.0 cm up-down pelvis dip, and retreating pelvises on impact.
- **0438 & 0524 (single crosses):** A sidestepping 86° back-turned lateral whip (`pexels_7780185_right_fighter_0036_punch`) peaking 12 frames early (`f30`) onto pre-ducking defenders — keep as a separate move (`drunken_sidestep_whip`), never as a straight cross.
- **0536 (Dark x E mutual):** Complete miss (`16.97 / 28.14 cm`) with both characters frozen chest-to-chest, arms jammed against their own torsos for 7 frames (`f40–46`).

---

## 1. Frame-by-Frame Critique (f30–f50, Visual + Recomputed Kinetics)

| Cell (Clip) | Fist at Contact | Path & Chamber (f30–40) | Kinetic Chain & Body Drive | Elbow & Peak Speed | Target, Defender & Retraction |
|---|---|---|---|---|---|
| **2319** Dark x Shadow mutual (`0076`) | **OPEN SPLAYED FINGERS** (`punch_2319_side_f41_FULLRES.jpg`). `hand_layer_2319` proves `splayed_reaction` (f41–48) overwrites `fist` (f33–47) on `RightHand` at f41 (curl move drops `10.55 -> 3.51 cm`). | Zombie double-arm reach f30–35; no chin guard. Straightness **A=0.67** (27.3 cm dev), **B=0.57** (12.2 cm dev). Wrist rises +17.5 cm above shoulder at f40 then drops to +7.0 cm at f41. | **Up-down dip:** pelvises drop **21.0 cm** (f26–32: `1.013->0.803 m`) then rise **18.7 cm** by f40. **Retreat on hit:** f40->41 A retreats **-11.9 cm**, B **-1.4 cm** (gap widens **+12.3 cm**, `0.790->0.913 m`). | **Double-pump:** A `50°->177°(f34)->111°(f38)->177°(f40–44)`; B `50°->177°(f34–36)->128°(f41)`. Peak A `6.39 m/s` f41, B `3.95 m/s` f38 (3 f early). | `HeadBase` gap 0.39/0.50 cm, but spread fingers sink into Shadow's nose/eye; f45–50 arms flap wide sideways, no guard return. |
| **0438** Dark -> Manny single (`0036`) | **CLOSED FIST** at f42 (`10.55 cm` curl move, no incoming hit); opens after f48. Left off-hand `open_guard` hangs **-34.8 cm** below shoulder, **-26.1 cm** behind chest. | Advances `1.044 m` by f36, then **retreats 26.0 cm** (`0.784 m`) while **sidestepping 18.5 cm right** and pivoting **86° side-on** (`yaw -86°->0°`). Straightness **0.58** (20.0 cm dev; 28.0 cm lat at f40). | Zero hip-shoulder lead (`sep +1..+4°` throughout f26–46); whole-body back-turned evade, not a linear drive. | Peak `6.27 m/s` at **f30 (12 f early!)**, drops to `0.00 m/s` at f37, whips laterally at `3.93 m/s` with **121° bent elbow** at f42. | `HeadBase` 0.43 cm, but Manny **pre-ducks at f40–41 BEFORE contact f42**. Dark leaves right arm extended sideways f46–50. |
| **0459** Dark x Manny mutual (`0076`) | **OPEN AT CONTACT (f42):** `splayed_reaction` overwrites `fist` on both (A `3.51 cm`, B `4.68 cm`). | Manny **floats seated in mid-air f30–36** (`punch_0459_f30-39`). Straightness **A=0.54** (20.9 cm), **B=0.46** (14.8 cm). | Same `0076` dip/retreat; 7-frame frozen flash-burst f42–48 hides impact. | A `8.84 m/s` f42 (163°); B `6.60 m/s` f41, jammed at **86° elbow** at f42. | A hits `HeadBase` 0.0 cm; B hits Dark's **RightLowerArm** (0.42 cm); f49–50 inverted cut shows open hands. |
| **0524** Dark -> E single (`0036`) | **CLOSED FIST** at f41 (`10.55 cm`, no incoming hit). | Same `0036` sidestep/back-turn whip downward onto 1.41 m E. Straightness **0.77** (16.4 cm dev). | Same flat `sep`; E **pre-ducks f39–40 BEFORE contact f41**. | Peak `6.15 m/s` f41; **117° bent elbow** at contact. | `HeadBase` 0.37 cm, held f41–44; arm stays stiffly extended sideways f45–50. |
| **0536** Dark x E mutual (`0076`) | Fists survive (A `10.55`, B `8.86 cm`) **only because both missed** so no hit reaction fired. | E **floats seated f30–33**. By f40–46 both stand chest-to-chest with **arms folded/jammed against own torsos** for 7 frozen frames. | Zero forward drive; peak speeds 4 f early (f37: A `3.36`, B `5.14 m/s`). | A jammed at **60° elbow** at f41; B 151° into empty air. | Complete miss (**16.97 / 28.14 cm**); f47 Dark flings arm high over E's head into shockwave ring. |

---

## 2. Measurable Straight-Cross Criteria (Body-Proportional, General)

1. **`PUNCH-FIST-01` (Fist closure & precedence):** Finger curl `>= 0.75 * d_curl_fist_ref` on `[t_contact-4, t_contact+2]` and active pose == `fist` (0 `splayed_reaction` frames on striking hand). *Canary:* plant `splayed_reaction` at `t_contact` (2319 f41) -> FAIL.
2. **`PUNCH-PATH-01` (Straight-line path):** Over `[t_ext_start, t_contact]`, chord/arc straightness `S >= 0.90` AND max lateral deviation `<= 0.15 * R_i` (`<= 7.2 cm` Dark, `9.7 cm` Manny, `6.3 cm` E). *Canary:* 0438 (`S=0.58`) or 2319 A (`S=0.67`) -> FAIL.
3. **`PUNCH-CHAIN-01` (Kinetic chain & drive):** Peak angular velocity order `t_pelvis <= t_shoulder <= t_wrist`; peak hip-shoulder separation `|sep| >= 12°`; pelvis forward velocity `>= 0` on `[t_contact-3, t_contact]` (retreat `<= 0.01*H_i`); vertical pelvis dip `<= 0.08 * H_i`. *Canary:* 2319 A (21 cm dip, 11.9 cm retreat) or 0438 (`sep <= 4°`) -> FAIL.
4. **`PUNCH-SPEED-01` (Peak speed & timing):** `v_peak >= 3.8 * H_i / s` (`6.75 m/s` Dark, `6.88 m/s` Manny, `5.36 m/s` E) peaking in `[t_contact - 1, t_contact]`. *Canary:* 0438 (peak 12 f early) or 0536 A (`3.36 m/s`) -> FAIL.
5. **`PUNCH-EXT-01` (Monotonic extension):** Elbow opens monotonically from chamber (`55–85°`) to `152–168°` (single) or `135–168°` (longer-armed mutual) with `<= 10°` pre-contact bend-back. *Canary:* 2319 A (66° pump) or 0438 (121°) -> FAIL.
6. **`PUNCH-WRIST-01` (Wrist & face-front contact):** Wrist flex/dev `[-15°, +15°]`, knuckles 2/3 leading onto `face_front` socket (`<= 35°` cone), gap `[-0.5, +0.5] cm`, 0 deep skull penetration `> 1.0 cm`. *Canary:* `HeadBase` center target or forearm hit (0459 B) -> FAIL.
7. **`PUNCH-RETRACT-01` (Guard return & no pre-duck):** Striking wrist returns within `0.35 * R_i` of chin guard in `<= 8 f` post-hold; defender pre-contact head drop `<= 0.03 * H_def`. *Canary:* 0438 (extended arm at f50, Manny pre-duck f40–41) -> FAIL.

---

## 3. Ranked Pipeline Causes

1. **Stock pose-tracked clips (`0076` / `0036`) are NOT straight crosses, and contact-snap warps them onto the face:** `0076` has a 21 cm pelvis dip, 66° elbow double-pump, and retreating pelvis; `0036` is an 86° back-turned sidestep whip peaking 12 f early.
2. **No fight hand-shape precedence:** `hand_layer_2319.txt` proves `splayed_reaction` (strike 1 hit reaction, f41–48) overwrites `fist` (strike 0 attacker, f33–47) on `RightHand` at f41, opening both hands on impact in 2319 and 0459.
3. **Targeting `HeadBase` instead of `face_front` surface sockets + no skin-push/head-turn coupling:** Pulls hands into the skull/face instead of pushing the turning cheek surface.
4. **Un-anchored stance / mirror-as-solution & ungated defender reactions:** Causes pre-ducking (0438, 0524), mid-air seated poses (0459, 0536), forearm hits (0459 B), and chest-jammed misses (0536).

---

## 4. General Fix Plan (Plugs Directly into v47 Pair Solver)

1. **Hand-shape precedence:** Per-hand priority `strike_effector_fist (P1) > guard/off_hand (P2) > hit_reaction_splayed (P3)`, holding `fist` through `[t_ext_start, t_contact + hold + 2]` on the striking hand even during mutual hits.
2. **Procedural straight-cross generator on base-humanoid frames (zero per-character clips):** Chin guard (`0.25*R_i` from chin) -> 60/40 weight transfer onto planted lead foot -> proximal-to-distal rotation (pelvis leads shoulder by 1–2 f, `sep 15–25°`) -> straight shoulder->`face_front` chord (`S >= 0.92`, forearm pronation) -> monotonic elbow opening (`156°` single; `135–162°` longer-armed mutual) on **ONES** (4–5 f) -> 2–3 f impact hold tracking turning cheek -> 5–7 f snap retraction to chin guard.
3. **Plug into v47 Contact-Anchored Pair Solver:** Solve `d_pelvis` from measured `R_i`, `shZ_i`, and `d_min_body`; lock planted feet via foot-IK; swivel-clear elbows; gate defender head/trunk reaction strictly on measured FK contact (`t_contact + 1 f`, zero pre-duck).
4. **Face-front sockets & skin-push turn:** Replace `HeadBase` with `cheek_L / cheek_R / jaw_center` at render-default shape keys; rotate defender's head immediately on contact so the fist pushes skin rather than penetrating it.
5. **Gate & re-tag:** Wire `PUNCH-FIST-01..RETRACT-01` with canaries into `gate_manifest`; move clip `0036` out of `straight_cross` into `drunken_sidestep_whip`.

---

## 5. Naming the 0438 Move (`drunken_sidestep_whip`)

- **Proposed Name:** **Drunken Sidestep Whip-Strike** (*Zui Quan* sidestepping backhand / open-hand whip — *haishu uchi* / *uraken* hybrid; library id: `drunken_sidestep_whip`).
- **Opened Sources:** Wikipedia [*Drunken boxing (Zui quan)*](https://en.wikipedia.org/wiki/Zui_quan) (off-axis stepping, leaning, deceptive body/arm mechanics) & [*Open-hand strikes*](https://en.wikipedia.org/wiki/Open-hand_strikes) (*haishu uchi* back-hand / *shuto uchi* lateral-arc whip).
- **Measurable Identity Criteria:** (a) Footwork: lateral sidestep `>= 0.08 * H_i` (`18.5 cm = 0.104*H`) + backward root pull `>= 0.10 * H_i` (`26.0 cm`) with 70–100° side-on torso pivot; (b) Path: wide lateral whip `S in [0.45, 0.75]`, lateral offset `>= 0.30 * R_i` (`28.0 cm = 0.58*R`), elbow `105–135°` (`121°`); (c) Off-arm counterbalance: off-wrist `<= -0.15 * H_i` below shoulder (`-34.8 cm`) and `<= -0.10 * H_i` behind chest (`-26.1 cm`); (d) Hand shape: explicit `open_whip` or `backfist` (never a pronated straight cross); (e) Body rotation: `|sep| <= 8°` (whole-body evade).

---

## 6. Real Physics of Throwing & Taking a Punch (Opened Sources Only)

| Physics Fact | Source | Measured / Estimate | Body-Scaled Criterion (24 fps) |
|---|---|---|---|
| Olympic straight jaw punch: **9.14 ± 2.06 m/s** hand velocity, **3427 ± 811 N** force, **2.9 ± 2.0 kg** effective mass, **876 ± 288 N** jaw load. | Walilko, Viano & Bir (2005), *Br J Sports Med*, [PMC1725037](https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037/) | **Measured** | `v_peak >= 3.8 * H_i / s` (target `4.0–5.8 * H_i / s`), peaking in `[t_contact - 1, t_contact]`. |
| Jaw impact head response: **58 ± 13 g** translational accel, **6343 ± 1789 rad/s²** rotational accel, **994 ± 318 N** neck shear. | Walilko, Viano & Bir (2005), [PMC1725037](https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037/) | **Measured** | Defender head turns at `t_contact + 1 f` (never before), `25–35°` yaw/extension over 3–5 f (`>= 15°` inside `+/-50°` limit), `0.08–0.14 * H_def` recoil. |
| Front-foot weight transfer in cross ONLY: **60.6 ± 24.9% front vs 39.4 ± 24.9% rear** (Elite), **54.1 ± 7.1% vs 45.9 ± 7.1%** (Junior, `p <= 0.05`); multi-segment sync > isolated shoulder. | Dinu & Louis (2020), [PubMed 33345181](https://pubmed.ncbi.nlm.nih.gov/33345181/) | **Measured** | 55–65% load on planted lead foot, zero pelvis retreat on `[t_contact-3, t_contact]`, dip `<= 0.08 * H_i`, `t_pelvis <= t_shoulder <= t_wrist`. |
| Rear hand straight from chin; rear shoulder protects outside of chin; lead hand protects inside of chin. | Wikipedia: [Cross (boxing)](https://en.wikipedia.org/wiki/Cross_(boxing)) | **Measured** (coaching canon) | `S >= 0.90`, dev `<= 0.15 * R_i`, off-hand `<= 0.30 * R_i` from chin, retract `<= 8 f` post-hold. |
| Real impact duration ~14–18 ms (`<0.5 f` at 24 fps where 1 f = 41.67 ms); anime hitstop 1–3 f tracking turning skin. | Recommended animation target | **Estimate** | Exact 1-frame contact + 1–3 f hitstop tracking turning cheek (never 7 frozen frames like 0459). |
| Soft-tissue cheek/jaw compliance ~5–12 mm (never deep skull/eye penetration). | Recommended animation target | **Estimate** | Gap `[-0.04*head_depth, +0.02*head_depth]` (`~[-0.8, +0.4] cm`), hard FAIL `> 1.0 cm` inside skull. |

**Answering Neco's 2319 Points Numerically:** (1) *Up-and-down dip:* both pelvises and heads drop **21.0 cm** (f26->32) then bob up **18.7 cm** (f32->40); (2) *Bodies not going into punch:* A retreats **-11.9 cm** and B **-1.4 cm** on f40->41 (gap widens **+12.3 cm**); (3) *Hands going inside:* `splayed_reaction` opens both hands on f41 while targeting `HeadBase` pulls spread fingers into Shadow's face mesh.

---

## 7. Library Accuracy Standard (v1)

Every library move MUST carry: `id`, `definition`, measurable **identity criteria** (body-scaled), **cited references**, and a **planted-fault canary**.
- **Entry 1 — `straight_right_cross`:** Defined in Sections 2 & 6 (`PUNCH-FIST-01..RETRACT-01`).
- **Entry 2 — `drunken_sidestep_whip`:** Defined in Section 5 (re-tagged from clip `0036`).
- **Next 3 Outlines:**
  - **Front / Roundhouse Kick:** Knee chamber `>= 0.45*H` before snap; support-foot pivot (`0–15°` front, `90–135°` roundhouse, slide `<= 0.15 m/s`); hip leads peak ankle speed (`>= 4.5*H/s`); re-chamber before set-down. *Sources:* Estevan / Falco kick kinematics (PMC). *Canary:* straight-leg swing without chamber -> FAIL.
  - **Walk:** Double-support every cycle (0 flight frames); heel-flat-toe rocker; contralateral arm swing; stride `0.65–0.85*H` at `1.1–1.5*legL/s`; slide `<= 0.10 m/s`; CoM bob `0.02–0.04*H`. *Sources:* Perry & Burnfield; Winter. *Canary:* flight phase or ipsilateral swing -> FAIL.
  - **Run:** Flight phase `>= 15%` of cycle; trunk lean `6–14°`; elbows `80–100°`; foot strike under CoM; speed `>= 2.2*legL/s`. *Sources:* Novacheck (1998, *Gait & Posture*); Winter. *Canary:* zero flight phase -> FAIL.

---

## 8. Core-Goal Alignment & Critique of v47

- **(a) Current punch:** **TAILORED AND BROKEN** — two pose-tracked stock clips (`0076`, `0036`) that aren't straight crosses, snapped onto `HeadBase` without hand-shape precedence.
- **(b) General formula basis:** All 7 `PUNCH-*` gates and the procedural generator scale strictly from measured `H_i`, `R_i`, `legL_i`, `head_depth`, and `face_front / chin_guard` sockets.
- **(c) Cross-body proof:** One stamped command across Dark x Shadow, Dark x Manny, Dark x E, Manny x E, and Dark x0.86 / x1.14 passing all 7 `PUNCH-*` gates + 0 `BODY-01/SLIDE-01/JOINTS-FK-01` fails.
- **(d) Critique of v47 answers (Grok & ChatGPT):** **BOTH Grok's 6 changes AND ChatGPT's C37-1..5 missed what a punch actually IS.** We both solved only *where and when* the hand lands (pelvis spacing, reach feasibility, elbow swivel, FK truth, reaction timing) while assuming the underlying clip was already a punch. Neither of us audited `0076/0036` trajectories or caught the `splayed_reaction` hand-precedence bug. v48 fixes that blind spot: geometric contact accuracy without move-identity criteria still ships non-punches.
