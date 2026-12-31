— Grok 2026-12-31T14:59:06Z

# Round 38 (v48) — Straight Right Cross Accuracy Review, Physics & Library Standard

Full deliverables:
- Analysis, Fix Plan, Physics & Standard: `grok/process/punch_v48.md`
- Structured JSON: `grok/process/punch_v48.json`

Locked items respected (Dark v1.7e 1.777 m, look/ears/eyes/nose/mouth, canyon/sky, zero AI in rendering). Every contact sheet (all 15 images, f30–f50 across cells 2319, 0438, 0459, 0524, 0536 + full-res 2319 f41) was visually inspected alongside `PUNCH_KINETICS_v48.md`, all 5 `events_*.txt` files, and `hand_layer_0438/2319.txt`.

## Executive Summary

1. **Verdict: NO — none of the 5 cells produces a straight right cross.**
   - **2319 & 0459 (mutual, clip `0076`):** Open-handed splayed-finger hits because `splayed_reaction` (strike 1 hit reaction, f41–48) overwrites `fist` (strike 0 attacker, f33–47) on `RightHand` at the exact contact frame (curl move drops `10.55 -> 3.51 cm`, confirmed in `punch_2319_side_f41_FULLRES.jpg`). Plus a **21.0 cm up-down pelvis dip** (f26–32), **retreating pelvises on contact** (A `-11.9 cm`, gap widens `+12.3 cm` f40->41), a **66° elbow double-pump** (`177->111->177°`), and arcing paths (`S = 0.46–0.67`).
   - **0438 & 0524 (single, clip `0036`):** Closed fist on impact (`10.55 cm`), but **not a straight cross** — Dark retreats 26.0 cm while sidestepping 18.5 cm right, pivots 86° side-on, drops her off-arm `-34.8 cm` behind her chest, and whips her right arm laterally (`S = 0.58`, `121°` bent elbow, peak speed 12 f early at f30) onto pre-ducking defenders.
   - **0536 (Dark x E mutual):** Complete miss (`16.97 / 28.14 cm`) with both standing chest-to-chest, arms jammed against their own torsos for 7 frozen frames (f40–46).
2. **Top Pipeline Causes:** (1) Stock video clips `0076` / `0036` are not straight crosses and contact-snap warps them onto the face; (2) No fight hand-shape precedence (`splayed_reaction` overwrites `fist` at contact); (3) Targeting `HeadBase` instead of `face_front` surface sockets with no skin-push/head-turn coupling; (4) Un-anchored stance & ungated pre-ducking defender reactions.
3. **General Fix Plan:** (1) Enforce per-hand priority `strike_effector_fist > guard > hit_reaction_splayed` through `t_contact + hold + 2`; (2) Replace stock punch clips with a procedural base-humanoid straight-cross generator (chin guard -> 60/40 front-foot weight transfer -> pelvis-leads-shoulder chain -> straight `S >= 0.92` path on ONES -> monotonic `156°` elbow -> 2–3 f skin-push hold -> snap guard return); (3) Plug into v47's contact-anchored pair solver + foot-lock IK + contact-gated head-turn reaction; (4) Wire 7 body-scaled `PUNCH-*` identity checks + canaries into `gate_manifest`.
4. **Proposed Name for 0438:** **Drunken Sidestep Whip-Strike** (`drunken_sidestep_whip`, *Zui Quan* / *haishu-uraken* hybrid), re-tagged out of `straight_cross` with measurable identity criteria (sidestep `>= 0.08*H`, 70–100° side-on pivot, `S in [0.45, 0.75]`, low/rear off-arm counterbalance `<= -0.15*H`).
5. **Real Physics (opened sources only):** Walilko et al. (2005, PMC1725037: `9.14 ± 2.06 m/s` fist speed, `58 ± 13 g` / `6343 ± 1789 rad/s²` head response) and Dinu & Louis (2020, PubMed 33345181: `60.6% / 39.4%` front-vs-rear foot load in the cross) converted into body-scaled criteria; animation hitstop duration (1–3 f) and soft-tissue compliance (`[-0.8, +0.4] cm`) explicitly labelled as recommended estimates.
6. **Core-Goal Critique of v47:** Both Grok (v47) and ChatGPT (C37-1..5) solved only *where and when* the hand lands, completely missing *what a punch is* (clip trajectories + hand-precedence bug).

**Decision for Neco:** Approve retiring clips `0076` / `0036` from `straight_cross` (keeping `0036` re-tagged as `drunken_sidestep_whip`) and replacing `straight_cross` with a procedural base-humanoid generator checked by `PUNCH-FIST-01..RETRACT-01`, plus confirm whether `drunken_sidestep_whip` should default to an open-hand whip (`haishu/shuto`) or a loose backfist (`uraken`).

FINAL
