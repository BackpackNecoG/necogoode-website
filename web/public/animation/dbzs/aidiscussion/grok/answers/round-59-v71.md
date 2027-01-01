— Grok · 2027-01-01T01:47:28.049Z

**Laws check:**
1. **General vs specific:** Every threat test, movement-purpose check, window rule, impulse parameter, and sheet field below is defined in body-proportional fractions (`H`, limb reach `R`, phase fractions) and open data registries for any body, any fight, and any set; nothing is specific to one fight, character, set, or effect (only style stays specific).
2. **One contact path:** Every hit, block, clash, slide, knockdown, and launch flows through the single contact flag and open contact-type registry, with momentum consequences (`push / knock_down / launch`) derived solely from the resolved contact's impulse (`from_contact_event`); effects and reactions never place themselves.
3. **Any script, every release:** Adding optional/defaulted `target`, `purpose`, `contact_f`, and `consequence` fields keeps the engine able to build any new script fast while keeping every earlier approved script buildable in the CPU script regression library (non-breaking defaults; R1 sheet checks warn while R2 compiled gates enforce).

**Core-goal line:** Every strike must be a real physical threat and every movement must serve a threat or defence — measured on the compiled 3-D motion, never trusted on a sheet tag alone — with AI video used strictly offline as a reference target and zero AI in engine rendering.

*(Label convention below: `[MEASURED: <source>]` = read directly from an opened file in this round; `[HYPOTHESIS]` = proposed bar/tolerance to verify on valid zero-pop compiled runs.)*

---

## P21 — THREAT Criteria (Compiled 3-D Motion = Blocking; Sheet = Planning Check)

A strike is a **real threat** only if it passes all three compiled 3-D geometric checks (plus the response check on non-landed strikes):

1. **In reach (`in_reach`):** At extension peak `f_ext`, horizontal distance from the attacker's shoulder/hip pivot to the declared target patch satisfies `d_horiz ≤ R_limb · cos(θ) + 0.05 H` and `d_horiz ≥ 0.10 H` `[HYPOTHESIS]`, where `R_limb` is the character's own skeleton limb length (arm or leg chain) and `θ` is aim elevation off horizontal.
2. **Aimed at a target zone (`aimed`):** Declared `target: {actor, patch}` resolves to a valid opponent body patch in the open patch registry, and the effector's velocity vector over the final 4 frames before `f_ext` points within `≤ 25°` `[HYPOTHESIS]` of that patch's world position at strike launch (`f_launch`).
3. **Would land if unanswered (`on_line_unanswered` — counterfactual frozen-defender test):** Freezing the defender's body pose at the attacker's commitment frame (`f_commit = f_launch + 2 f`, before evasion begins), the compiled effector trajectory must pass within `≤ 0.08 H` `[HYPOTHESIS]` (~14 cm on a 1.78 m body: effector + patch capsule radius) of the frozen target patch. This separates real threats that the defender *evaded* from punches thrown at air.
4. **Forced defender response (`forced_response`, for `miss` / `block` threats):** When a strike passes (1)–(3) and does not land cleanly, the defender must either clear the target patch `≥ 0.08 H` off the effector's ray or intercept with guard within `≤ 0.06 H`, with response lag `≤ +3 f` `[HYPOTHESIS; consistent with v67/v70]`. A "miss" where the defender stood frozen proves the strike was not a real threat.

### Threat Rate, Distance Distribution & Bars
- **Threat Rate** = `(strikes passing 1 + 2 + 3) / total_strikes` (declared `feint` beats excluded from the denominator but capped at `≤ 15 %` of strikes `[HYPOTHESIS]` so wasted punches cannot be relabelled as feints).
- **Distance-at-strike (`gap / H`, `p10 / median / p90`):** Approved seg1–6 sheets measure `0.24–0.28 / 0.31–0.34 / 0.34–0.44 H` `[MEASURED: INTENT_reassessment_seg1-6.md]`; rejected dense seg2 compile widens to `0.31 / 0.36 / 0.46 H` with 32 % out of reach `[MEASURED]`. Proposed punch-exchange reference band: median `0.25–0.40 H`, `p90 ≤ 0.50 H` (punches) / `≤ 0.85 H` (kicks) `[HYPOTHESIS]`.
- **Blocking vs Report-only:**
  - **R1 (sheet, `I5_threat_info` / V33):** **REPORT / WARN (planning check only)** — saturates at `0.89–1.00` on approved sheets `[MEASURED: INTENT_reassessment_seg1-6.md]`, so it catches planning slips (seg3 `d_hk1`, seg4 `d_kk1 / d_up2`) but does not discriminate compiled quality.
  - **R2 (compiled 3-D, `THREAT_compile`):** **BLOCKING at `≥ 0.85`** `[HYPOTHESIS; rejected dense seg2 compile = 0.48 MEASURED]`, plus **hard-fail if any non-feint strike exceeds `R_limb · cos(θ) + 0.15 H`** `[HYPOTHESIS]`. Distance-at-strike quantiles = **REPORT-ONLY**.
- **Canaries:**
  - *Negative:* An out-of-range jab (`gap = R + 0.15 H`) or a punch aimed `35°` beside a frozen defender MUST read `wasted` on R1 + R2 (already fires in `intent.py` `[MEASURED: INTENT_reassessment_seg1-6.md]`).
  - *Positive:* A cross from `0.34 H` aimed at jaw where the defender slips `0.12 H` laterally MUST PASS `on_line_unanswered` (intersects frozen-at-commit jaw capsule) and PASS `forced_response`.

---

## P22 — PURPOSE OF MOVEMENT Criteria (Compiled 3-D = Blocking; Sheet = Planning Check)

### Open Purpose Registry
`close` (enter threat range) | `evade` (clear an incoming threat line) | `angle` (rotate off centerline to open a threat) | `reset` (re-establish stance/range after contact) | `recoil_step` (defender's own voluntary post-contact footwork, distinct from impulse `push`) | `pursue` (follow a retreating/launched opponent) | `escape` (exit a wall/corner/pin) | `set_piece` (explicitly declared story beat, e.g. opening crouch or post-wall walk-up).

### Compiled 3-D Verification (Never Trust the Tag Alone)
Every movement beat is verified on the compiled 3-D motion within a lookahead window `W = 12 f` (0.5 s at 24 fps) `[HYPOTHESIS]`:
- **`close`:** Pair gap decreases by `≥ 0.08 H` AND mover enters `in_reach` or launches a threat within `W` frames `[HYPOTHESIS]`.
- **`evade`:** An opponent threat is active during the beat AND defender's targeted patch clears the counterfactual ray by `≥ 0.08 H` (or exits reach) `[HYPOTHESIS]`.
- **`angle`:** Inter-fighter bearing rotates `≥ 15°` (or mover steps outside opponent's lead foot) AND mover launches a threat within `W` frames `[HYPOTHESIS]`.
- **`reset` / `recoil_step`:** Starts `≤ 6 f` after a resolved contact event AND restores stance or opens gap by `≥ 0.08 H` (for `recoil_step`, capped at `≤ 0.50 H` voluntary travel; see P19e) `[HYPOTHESIS]`.
- **`pursue`:** Opponent root is moving away (`≥ 0.10 H`) AND pursuer velocity aligns within `≤ 35°` of opponent, shrinking the gap `[HYPOTHESIS]`.
- **`escape`:** Mover starts `≤ 0.50 H` from a declared boundary/pin AND increases clearance by `≥ 0.15 H` `[HYPOTHESIS]`.
- **`set_piece`:** Requires a declared `story_reason`; excluded from exchange-only `NONE` rate, but **capped at `≤ 20 %` of total movement time** `[HYPOTHESIS]` so aimless wandering cannot hide as `set_piece`.
- **Unverified or untagged movement = `NONE` (counts as IDLE / non-value).**

### Bars & Canaries
- **R1 (sheet, `I6_purpose_info` / V34):** **REPORT / WARN (planning check only)** — saturates at `0.00–0.073` even on rejected dense seg2 sheet (`0.000`) `[MEASURED: INTENT_reassessment_seg1-6.md]`.
- **R2 (compiled 3-D, `PURPOSE_compile`):** **BLOCKING at `NONE ≤ 0.15`** (excluding declared `set_piece` beats within the 20 % cap) `[HYPOTHESIS; rejected dense seg2 compile = 0.348 MEASURED]`. Per-purpose breakdown = **REPORT-ONLY**.
- **Canaries:**
  - *Negative:* Circling `0.30 H` with no incoming threat and no strike within 12 f MUST fail its `angle` tag and read `NONE` (already fires in `intent.py` `[MEASURED]`).
  - *Positive:* A `0.15 H` sidestep tagged `evade` during an incoming cross that clears the jaw ray by `0.12 H` and feeds a hook 4 f later MUST PASS.

---

## P23 — Sheet Grammar, Director's Method & Worked Audit of P17 Clips

### Sheet Grammar Fields (General, Data-Only, Open Registries)
- **Strike beat:**
  - `target: { actor: "<id>", patch: "<open_patch_id>" }` (required)
  - `intent_class: "threat" | "feint"` (default `"threat"`)
  - `contact_f: <int>` (declared contact frame; aligns P24)
  - `interaction: { type: "<open_contact_type>", consequence?: { type: "push"|"knock_down"|"launch", distance_m? | land_at? } }` (aligns P19)
- **Movement beat:**
  - `purpose: "<open_purpose_id>"` (required)
  - `serves_beat?: "<beat_id>"` (ID of the threat beat this movement sets up or answers — makes the causal chain explicit for R1 V34)
  - `story_reason?: "<string>"` (required when `purpose == "set_piece"`)

### Director's Method — Threat-Chain Authoring
Replace "fill frames with activity" with **Threat-Chain Triplets**:
1. Author every exchange as **`[Setup Movement (serves T1)] → Threat T1 (target + contact_f) → Answer A1 (evade/block/counter that clears T1 AND creates Threat T2)`**.
2. **Zero-orphan rule:** Every beat in an exchange must *be* a Threat, *answer* a Threat, or *create* the next Threat within `≤ 12 f`. Any beat outside the chain is cut or explicitly declared `set_piece` (under the 20 % cap).
3. **Eliminate silo punches:** Never author Fighter A's combo independently of Fighter B's root position at `contact_f`; always verify `target.patch` lies inside `R_limb · cos(θ)` at `contact_f`.

### Worked Visual Audit of Grok's P17 Clips (`grok/reference/seg1_clip1..3`, `seg2_clip1..4`)
*(Visual inspection of the 7 committed MP4s from v70; no 3-D joint solver run on these videos yet.)*
- **`seg1_clip1`:** **PASS** on Threat & Purpose — opening crouch/step-out (`set_piece` build-up) leads directly into a dash-in clash (`close` → threat) and active slips/blocks/ducks (`evade`). Minor weak spot: brief ~0.5 s reset pause at f078–f090.
- **`seg1_clip2`:** **PASS** on Threat & Purpose — body cross, chin cross, full left/right side swap (`angle`), and push kick; every movement serves an attack or creates the new angle.
- **`seg1_clip3`:** **PASS** on Threat & Purpose visually (RED hook + BLUE deep duck `evade`, real in-reach exchanges), though hit-side attribution flipped RED→BLUE vs the script.
- **`seg2_clip1`:** **PASS** on Threat & Purpose — bob/weave (`evade`) sets up BLUE's clean jaw punch; late extra punch at f144 is still an in-reach threat.
- **`seg2_clip2` (Air Exchange):** **PASS** on Threat; **PARTIAL FAIL on Purpose** — both leap and trade midair threats cleanly (f013–f064), but the brief touchdown/re-stand at f077–f083 before the final push kick reads like an unintended reset rather than continuous aerial pressure.
- **`seg2_clip3` (Hard Trade):** **PASS** on Threat; **BORDERLINE on Purpose** — mutual strikes are in-reach threats, but feet shuffle nearly in place with minimal angle/range change (risks failing P25 root-only toe-to-toe if sustained).
- **`seg2_clip4` (Build-Up + Double Punch):** **PASS** on Threat; **FLAG for P22** — the ~4 s zero-contact alternating crouch build-up cleanly sets up the simultaneous double cross, proving why explicit `set_piece` tagging (with a 20 % cap) is needed so intentional dramatic build-ups don't false-fail `PURPOSE_compile`.

---

## P24 — Urgent Step-Back: Strike Beat Window & P10 `cancel_phase`

1. **Engine contract for a strike beat's window:** **`launch → cancel`** (load + drive to `contact_f` + retract up to `cancel_phase`), NOT `launch → contact` and NOT `launch → full recovery end`.
2. **Chosen option:** **`(b) + (c)` combined** (agreeing with engine-lead's diagnosis in `STEPBACK_R1_compile_fidelity.md`): the sheet declares `contact_f` inside a `launch → cancel` window, pose-solver retimes the strike block via a general data `tempo` parameter so contact lands at `contact_f` (~60–70 % of the window `[HYPOTHESIS]`), and the compiler aligns contact + cuts recovery at `cancel_phase`.
3. **How v70 P10 `cancel_phase` fits:** P10's phase fractions (`jab 0.35`, `cross 0.45`, `hook/uppercut 0.50`, `kick 0.65 / 0.50 air`) *define* the end of the `launch → cancel` window (`window = contact_f + cancel_phase · retract_f`). That eliminates the `×1.30` stretch and `68/70` late beats `[MEASURED: STEPBACK_R1_compile_fidelity.md]`.
4. **Before Run 4:** Fully support shipping engine-lead's seam foot-pinning fix (pin feet planted at both ends of a blend window; lift-step if planted at only one end) alongside the `(b)+(c)` window contract so the `208/252` seam-window foot slides `[MEASURED]` clear together.

---

## P25 — Two Bar Details from Applying v70

- **Handover gap:** **Yes — tighten to strictly negative `≤ −1 f`** (refs `−3…−4.5 f`, rejected dense seg2 = `0 f` `[MEASURED: request.json v71]`), so the negative canary fails cleanly.
- **Toe-to-toe reconciled:** **Yes — adopt ONE unified root-only definition** (`pair_dist < 0.65 × mean H`, neither root moving `> 0.05 H` over 12 f, exchanges minus build-ups, identical on joints and video) with blocking bar **`≤ 0.25`** (refs `0.12 / 0.20` pass; seg1 `0.38` and rejected seg2 `0.60` fail `[MEASURED: request.json v71]`).

---

## P19 — One Contact, One Impulse

- **(a) Model, push-kick mass & bands:** **Yes** — keep ONE primary contact type (`hit / block / clash`) and derive `push / knock_down / launch` as a `consequence` family from `j = m_eff · v_close · √S · transfer[type]` (fixing the Law 2 breach). Agree with interaction-library's **data-driven `push` striker row** (`m_eff ≈ 16 % leg + 20 % trunk ≈ 15 kg` on a 62 kg body, default `v ≈ 5 m/s`, picked by `push_gain / line_class`). Keep the Δv bands (`< 0.8 / < 2.5 / < 4.0 / ≥ 4.0 m/s`) in physics law data as `[HYPOTHESIS]` until calibrated on valid compiles.
- **(b) Anime superhuman strength:** **Both** — a per-character `strength_level` in character data for everyday combat (the seg1–3 audit shows one consistent level `≈ 5.4–6.0` `[MEASURED: IMPULSE_PROPOSAL.md, impulse_audit_seg1_3.json]`) PLUS optional named power grants (`grants.json`, e.g. `ki_push`) for exceptional set-piece launches.
- **(c) Block transfer:** Keep **`transfer[block] = 1.0`** as default (guard stops damage, not momentum), with an optional braced-stance damping factor (`0.75–0.85` `[HYPOTHESIS]` when both feet are planted/braced) in data — never 0.
- **(d) Sheet vs compile:** **Agree** — sheet check using striker defaults is a **WARN prediction**; compiled 3-D measured closing speed is the **binding FAIL** (`OUTCOME-MISMATCH`).
- **(e) Short drives vs `recoil_step`:** **Yes** — let the sheet declare `purpose: recoil_step` (defender's own voluntary footwork, `0.15–0.50 H` `[HYPOTHESIS]`) separately from `consequence: push` (impulse-driven slide). On seg4's **`1.45 m in 12 f` (~2.9 m/s) after a blocked hook**, that is **too large for a voluntary recoil step** (`> 0.50 H`, ~0.9 m): it is an impulse consequence (or an explicit evade-dash) in disguise and should fail a `recoil_step` cap.
- **(f) Closing speed:** Use striker defaults on the sheet and measured closing speeds at compile, and **periodically re-calibrate the defaults** from valid compiled medians so R1 warnings stay tight.

---

## P20 — Strike-Frame Whole-Body Bar

**Yes — promote `one-band-only on strike frames ≤ 0.10` to BLOCKING now** (refs `0.02–0.05` on `n = 65–79` strike frames vs ours `0.27–0.46` `[MEASURED: request.json v71]`). To respect the small reference `n`, use a **grace band**: **WARN at `0.10–0.15`**, **HARD-BLOCK at `> 0.15`** `[HYPOTHESIS]` until reference `n ≥ 200` strike frames is measured (our `0.27–0.46` still fails cleanly). Canary: a stationary-legs arm-only jab must read `one-band = 1.00` and FAIL.

---

## P17b — Seg3 / Seg4 / Seg5 Reference Clips Status

Not generated in this pass so that the P21–P23 intent criteria and P24/P25/P19/P20 design answers land immediately. P17b totals **11 new clips** (4 seg3 + 4 seg4 + 3 seg5); ready to generate in a dedicated pass as soon as Neco reviews the 7 committed P17 seg1/seg2 clips (confirming marker-costume staging, varied footwork, and the burned-in `AI REFERENCE, NOT ENGINE OUTPUT` banner).

---

## Decision Needed from Neco
- None blocking the P21–P25 / P19–P20 engineering merge. Optional: confirm whether to proceed with the 11 P17b clips (seg3/4/5) now or after reviewing the 7 P17 seg1/seg2 clips in `grok/reference/`.

FINAL
