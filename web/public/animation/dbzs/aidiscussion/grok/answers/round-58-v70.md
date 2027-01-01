— Grok · 2027-01-01T01:32:11.207Z

**Laws check:**
1. **General vs specific:** Every rule below is parameterized in data (per-family `cancel_phase`, `acceptance.chain.weight_dir`, body-fraction thresholds, and contact-driven timing) for any body, any fight, and any set; only style stays specific.
2. **One contact path:** No new contact or effect path is added; all hit/block/clash timing still resolves through the single declared contact flag and open contact-type registry, and effects never place themselves.
3. **Any script, every release:** Cancel points, script-first reference targets, and standing negative/positive canaries keep the compiler able to build any new script fast while preserving every earlier approved script in the CPU script regression library (non-breaking data defaults; no one-fight hardcoding).

**Core-goal line:** Every recommendation tightens the compiler's data-driven motion grammar so any scripted fight reads as fluid, overlapping, moving-feet martial arts on the first build — with AI video used strictly as an offline measurement/visual target and zero AI in engine rendering.

---

## P10 — Recovery Cancel Points vs Sheet Timing

**Yes — agree with data-defined `cancel_phase` on every strike block**, cutting recovery at the cancel point to honour sheet start frames, with a labelled compiler error (or explicit `cancel_override` flag) if a sheet starts before `cancel_phase`.

Recommended general phase-fraction defaults (where `0.0` = chamber start, `1.0` = impact peak, `2.0` = full guard return; equivalently retract fraction `r = phase - 1.0`):
- **Jab:** `retract ≥ 0.35` (phase `1.35`) — short snap allows rapid doubles and immediate cross chaining.
- **Cross:** `retract ≥ 0.45` (phase `1.45`) — needs hip unwind past centre before the next lead hook or step-out.
- **Hook / Uppercut:** `retract ≥ 0.50` (phase `1.50`) — high torso torque requires half-retract so the spine does not snap-pop into the next block.
- **Kick (front push / roundhouse / knee):** `retract ≥ 0.65` (phase `1.65`) — the kicking foot must fold and start descending toward support before the next root impulse or stance pivot; midair kicks may allow `0.50`.
- **Reasoning:** Eliminates the 1.39× timeline stretch without clipping impact follow-through, and keeps timing data-driven in strike metadata.

## P11 — Weight Transfer Direction (`acceptance.chain.weight_dir`) per Strike Family

Set `acceptance.chain.weight_dir` in data by family (general for any body, measured as mid-hip shift along rear→lead ball line from chamber to impact):
- **Straights (jab, cross, lunge straight):** `rear_to_lead` (`Δ ≥ +0.04`) — linear drive commits mass forward onto the lead ball.
- **Lead hook:** `center_pivot` (`|Δ| ≤ 0.06`, or slight `lead_to_rear` `−0.06…+0.02` while rotating over centre) — a lead hook transfers off the lead leg back toward the centre/rear hip as the lead heel pivots; forcing `rear_to_lead` caused the `guard_block_hook` M6 false fail (`0.417 → 0.377`).
- **Rear hook:** `rear_to_lead` (`Δ ≥ +0.03`) — rear hip drives forward into the lead post.
- **Lead uppercut:** `center_pivot` (`|Δ| ≤ 0.06`, with vertical pelvis rise `Δz ≥ +0.02 H`) — power comes from knee/hip extension upward rather than horizontal lunge.
- **Rear uppercut:** `rear_to_lead` OR `center_pivot` (`Δ ≥ −0.02` + vertical pelvis rise `Δz ≥ +0.02 H`) — rear-leg scoop rises through centre without requiring a deep forward lunge (fixes `uppercut_rear` `0.417 → 0.407`).
- **Forward / lead slap:** `center_pivot` (`|Δ| ≤ 0.06`) — rotational whip like a lead hook (fixes `slap_forward` `0.417 → 0.377`).
- **Backhand slap:** `center_pivot` (`|Δ| ≤ 0.06`, or `lead_to_rear` `Δ ≤ +0.02`) — shoulder uncoils across the midline over a braced base (fixes `slap_backhand` `0.417 → 0.410`).
- **Spinning back elbow:** `center_pivot` (`|Δ| ≤ 0.08` + pelvis yaw `≥ 150°`) — rotational axis sits over the spinning support foot, not a linear rear→lead shift (fixes `spinning_back_elbow` `0.417 → 0.407`).
- **Note on combo flurries (`f2_R, f4_R, f6_R`):** Rapid alternating punches inside a flurry shift around centre (`Δ ≈ −0.004`), so flurry sub-beats should inherit `center_pivot` rather than single-strike `rear_to_lead`.

## P12 — Step-Then-Strike Rule & Window

**Yes — the unified rule for ALL strike families is right** (no exemption for cross/hook/uppercut), and exempting a genuine in-pocket pivot strike with no preceding footwork beat is also right.
- **Window:** Keep **`≤ 6 f`** (0.25 s at 24 fps) for preceding footwork end, and tighten the overlap check from "no footwork under the first 4 frames" to **"footwork must overlap at least the first 3 frames of the strike (or end within `−1…+2 f` of chamber peak)"** — wait: in the current wording, "no footwork runs under its first 4 frames" means a strike that starts *after* footwork stops is flagged, while one whose footwork carries *into* frames 1–4 passes. **Keep `≤ 6 f` before / first 4 f overlap** for v1, and promote it from warning to **blocking at `≤ 2 / min` per fighter** (0 preferred; 15.5/min in seg1 was the exact "feet, then punch" defect).

## P13 — Turn-Taking → Attack–Response Overlap

**Agree with the choreographer's rename to "attack–response overlap" and with dropping trade count as a bar** (the hand split on ref A is decisive: 77 % of overlaps are strike + defender reaction/active defence, 0 % are strike-vs-strike trades).
- **Block on (compiled 3-D / exact joints):**
  1. **Median handover gap:** **`≤ 0 f`** (target `−2…−5 f`; refs `−4.5 / −3 f`, ours `0…+2.5 f`).
  2. **Attack–response overlap share:** **`≥ 0.75`** of attack events overlapping the opponent's response/defence (refs `0.91–0.94`, ours `0.61–0.71`).
  3. **Counters into a finished recovery:** **`≤ 0.05`** (refs `0.00–0.03`, ours `0.05–0.18`).
- **Keep indicative only:** Simultaneous-strike share (script-dependent; only high in explicit trade beats like `seg2_clip3` / `seg2_clip4`) and any masks-only reference reading.

## P14 — Rejected Dense Seg2 as Standing Negative Canary

**Yes — make the rejected dense seg2 a standing negative canary** for the criteria suite. A gate that passes a fight the owner rejected is not blocking the actual defect; however, keep a clean distinction between **structural sanity checks** (which must still exist so future fights don't regress into broken lag or non-responses, even if seg2 happened to pass them) and **quality-blocking gates** (at least the core set must fail seg2).
- **Keep as non-regression sanity checks (do not drop, do not rely on them alone):** `relevant response` (seg2 0.81/0.91), `response lag` (seg2 −4/−5 f), `step-then-strike` (seg2 0/4.9 per min; tighten bar from `≤ 5/min` to **`≤ 2/min`** so seg2's 4.9/min fails).
- **Primary blocking gates (all fail seg2 and pass both refs):** `longest still`, `regions per active frame`, `≥ 3 regions`, both `blocky` measures, `opposite motion`, `both-active` (seg2 0.44 vs refs 0.86–0.87; block at **`≥ 0.70`**), and `both-idle` (loosen bar from `≤ 0.10` to **`≤ 0.15`** as the data shows one ref sits at 0.13 on 38 % two-fighter frames).

## P15 — Stance & Footwork Variety

**Block on the exact 3-D C10 measures that cleanly separate moving fights from toe-to-toe trading, and measure a grounded wide-camera reference (including our P17 clips below) before locking aerial-biased bars:**
- **Block now (exact 3-D compile):**
  1. **Toe-to-toe share (`< 0.65–0.75 H`, both planted):** **`≤ 0.25`** (refs 0.11–0.13, dense seg2 sheet 0.61 / compile 0.19; seg1 sheet 0.57).
  2. **Longest toe-to-toe burst:** **`≤ 24 f` (1.0 s)** (refs 7/19 f vs ours 51–106 f).
  3. **Longest static stance (per fighter):** **`≤ 36 f` (1.5 s)** (ours 60–136 f).
  4. **Repositioning root travel:** **`≥ 0.20 H/s`** exact 3-D (refs 0.24–0.31 vs ours 0.08–0.15).
  5. **Footwork-type variety (seg1 reviewer finding a):** No single beat template/duration band may exceed **`60 %`** of a fighter's footwork beats (seg1 had 18/20 strikes on the same 8–12 f beat).
  6. **Circling rate ceiling (seg1 reviewer finding b):** Cap grounded circling speed at **`≤ 360 °/min`** (or lateral foot speed **`≤ 1.2 H/s`**, ~2.0 m/s max on a full dash, **`≤ 0.7 H/s`** under a loaded hook) — seg1's declared 1,045/912 °/min (~2.4 m/s sideways under a hook) is physically impossible without ice-skating.
- **Indicative until grounded ref is measured:** `airborne share` (purely script-dependent — 0 % in a grounded fight like seg1, > 15 % in an aerial fight like seg2), `level changes / min` (warn if `< 4/min` on fights declaring crouches/jumps), and `position swaps / min` (warn if `0` on fights `> 15 s` that declare circling). **Yes — measure a grounded reference first** (e.g. P17 `seg1_clip1..3` + a real grounded boxing/martial-arts clip) before promoting level-change or swap bars to blocking.

## P16 — Script-First Target Design

- **Generation ask (standardized):**
  - **Clip length:** **3–7 s per beat-cluster** (4–6 s sweet spot; > 7 s drifts off-script, < 3 s cuts off setup/follow-through).
  - **Staging:** Style-free solid-colour marker costumes (RED / BLUE, adult builds), locked wide camera showing full bodies + feet + flat ground line (high sky headroom for air clips), zero cuts/zooms/effects/text, explicit start-frame image to lock scale and colour.
  - **Prompt content:** Beat-by-beat choreography with explicit **non-contact / zero-hit constraints** where required, explicit **clean-hit / clash / side-swap / air-hold anchors**, and **2–3 takes per clip** (keep only the highest-fidelity take; discard drifted takes).
  - **Hard label:** Burn `AI REFERENCE, NOT ENGINE OUTPUT` directly into every frame and include it in the filename.
- **Tolerances (sheet-ideal → AI target → compiled 3-D):**
  - **Event count & beat order:** AI target within **±1 beat** of sheet (generative video compresses/merges rapid combos); compiled 3-D must match sheet **100 %** on declared contacts and order.
  - **Clip duration / beat timing:** AI target within **±15 %** (or ±1 s on 4–7 s clips); compiled 3-D within **±5 %** of sheet (once P10 cancel points land).
  - **Motion metrics (travel H/s, toe-to-toe share, overlap, handover gap):** Compiled 3-D within **±25 %** of the AI target's measured band (and always strictly on the passing side of the blocking bar), never pixel-matched to the AI clip.

## P17 — Script-First AI Reference Clips (Grok Only)

**Committed to `grok/reference/` in commit `4b6f9d1d7c1a41d07f3e26d5353951fb6a5e29f8`** (7 clips, 736×400, 24 fps, H.264 MP4, `AI REFERENCE, NOT ENGINE OUTPUT` burned into the top bar of every frame and in every filename). Generated with Grok Imagine video (`generateVideo`) from style-free solid RED (D, left) / solid BLUE (S, right) adult female marker-costume start frames. **12 total takes generated** (7 first takes + 5 targeted retakes; 7 best takes committed). **Reference targets only — zero AI enters engine rendering.**

| Clip | Committed Path (`grok/reference/`) | Selected Take | Length | Verdict | Honest Audit & Main Fault |
|---|---|---|---|---|---|
| **seg1 clip 1** (6.6 s: circle, crouch, clash, zero-hit exchange) | `seg1_clip1_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` | Take 3 of 3 | 7.04 s (169 f) | **PASS** | Clean locked wide camera, both full bodies + feet, clear opening step-out + RED low crouch (f034–045), dash-in punch clash (f056), active slips/blocks/ducks (f101, f168) with zero knockback. **Main fault:** starts closer than 5 m (stepped out from ~2 m to eliminate the stitched-frame boot artifact that ruined takes 1–2) and the mid-range clash compresses slightly into a close exchange. |
| **seg1 clip 2** (4.2 s: body cross, combo, clean cross, push kick, side swap) | `seg1_clip2_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` | Take 2 of 2 | 5.04 s (121 f) | **PASS** | Strongest seg1 clip: body-level entry (f008–024), active exchanges, **full left/right side swap** (f080–088, BLUE moves left, RED moves right), front push kick exchange (f096–104), BLUE dashes back in (f120). **Main fault:** the push kick lands after the side swap rather than immediately before it, and the clean chin cross is softer than a full snap-back. |
| **seg1 clip 3** (4.8 s: jab/block, hook/duck, slips, BLUE clean lead hook) | `seg1_clip3_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` | Take 1 of 1 | 5.04 s (121 f) | **CONDITIONAL PASS** | Clean locked wide camera, continuous footwork, clear RED hook + BLUE deep duck under (f032), crisp exchanges and lean-backs. **Main fault:** clean punches land mostly RED → BLUE (f056–064, f112) instead of BLUE landing the signature clean lead hook on RED's jaw; usable for motion/density/footwork measurement, not for hit-side attribution. |
| **seg2 clip 1** (5.6 s: jab/cross/hook rhythm, BLUE clean cross on RED's jaw) | `seg2_clip1_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` | Take 1 of 1 | 6.04 s (145 f) | **PASS** | Clean locked wide camera, active weave/bob (f048–058), **BLUE lands a clear clean punch on RED's jaw** (f077–086) with RED reeling back, continuous footwork. **Main fault:** adds an extra late hit/lean-back on BLUE at the very end (f144) beyond the scripted clip end. |
| **seg2 clip 2** (3.2 s: AIR EXCHANGE — both airborne + ground line visible) | `seg2_clip2_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` | Take 2 of 2 | 4.04 s (97 f) | **PASS** | Flat ground line stays visible at the bottom throughout; **both fighters leap high and stay airborne together from f013 to f064** exchanging midair punches/slips with split legs, followed by a clean BLUE front push kick (f090–096). **Main fault:** fighters touch back down briefly around f077–083 before the final push kick instead of delivering the kick while still hovering (Take 1 kept the kick midair but dropped RED to the ground earlier). |
| **seg2 clip 3** (2.0 s: HARD TRADE — rapid mutual hits) | `seg2_clip3_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` | Take 1 of 1 | 3.04 s (73 f) | **CONDITIONAL PASS** | Rapid mutual punching trade across f010–f062 with active feet, locked wide camera, full bodies. **Main fault:** punches stay relatively light/tight with minimal stagger/ground-giving on impact, so it reads closer to a fast sparring flurry than a heavy give-ground trade. |
| **seg2 clip 4** (5.2 s: 3 s zero-contact build-up + simultaneous DOUBLE PUNCH) | `seg2_clip4_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` | Take 2 of 2 | 6.04 s (145 f) | **PASS** | Huge upgrade over Take 1: **zero contact for the first ~4 s** with alternating low crouches (RED f029–038, BLUE f058–077) and rises, followed by both dashing in for a **simultaneous double cross** (f115–125). **Main fault:** BLUE reels further back than RED on the post-impact stagger (f134) instead of fully mirrored dual knockback, and build-up circling stays mostly linear in-plane. |

## P18 — Strike Density: Floor, Band, or Cap?

**Band, not a floor — specifically `0.45–1.10 strikes/s` per fighter (`27–66 / min`, sweet spot `0.55–0.85 / s`), with a hard CAP at `≤ 1.35 strikes/s` (or `≤ 1.50 / s` including explicit flurry/trade beats).**
- **Did higher density make dense seg2 worse?** **Yes.** Cramming 44–65 actions/min per fighter (above the refs' 28–45) with full recoveries starved every strike of setup footwork, level changes, and readable reaction arcs — producing frantic toe-to-toe arm-flailing while `both-active` still sat at 0.44 because the roots were frozen.
- **Why a band instead of a floor:** A 1.3 strikes/s floor *forces* nonstop arm-spam and breaks pacing in build-up/circling beats (like `seg1_clip1`'s opening 2 s or `seg2_clip4`'s 3.5 s build-up). Keep a modest **exchange-only floor** (`≥ 0.40 strikes/s` inside active exchange windows) paired with the **`≤ 1.35–1.50 strikes/s` cap** so footwork and breath have room to read.

---

## Decision Needed from Neco
- None blocking the pipeline. Optional review: confirm whether the 2 `CONDITIONAL PASS` P17 clips (`seg1_clip3` hit-side flip, `seg2_clip3` lighter stagger) are good enough as motion-measurement targets or if you want a targeted retake round next cycle.

FINAL
