— ChatGPT · 2026-12-31T21:33:06.460Z

### 1. Verdict and evidence limits

**Partly: `real_fight_v3.json` describes competitive intentions, but still schedules too much turn-taking and passive reception.** The strongest passages are `d_feint → d_body` and `d_cross → s_parry → s_rear`. The weakest are Shadow receiving consecutive clean hits and then waiting through Dark’s recovery and return.

This is a draft review, not verification of v3 animation. Earlier fight observations come from sampled frames: Images 2–3, source f110–190, show close exchanges; Images 3–4, f201–290, lose the fighters behind scenery. Those frames do not demonstrate v3’s proposed improvements. Canyon r7 is the accepted environment baseline; the accepted character sheets remain design goalposts. Neither establishes acceptance of this choreography. The reported v56/v57 approvals concern reference actions, not a completed competitive fight.

All frame ranges below are source frames, inclusive; proposed replacements require retiming and validation.

### 2. Five ranked practical fixes

**1. Replace passive reception with attempted defence.**
Where: `s_body_react` f136–153; `s_jab2_react` f408–419; `s_power_react` f420–443; `s_upper_react` f632–655. Lens: animation director / engine. Severity: blocker.

An `absorb` reaction is not one of the required active responses. A reaction beginning at contact also cannot explain what the defender attempted beforehand. Give each hit a failed defensive action before contact, then transition into the reaction. Use `guard.block_low_v1`, `head.slip_R`, `guard.parry_v1` or `footwork.step_back_v1`, with labelled registry substitutes. Preserve the failed defence’s momentum instead of resetting to a neutral reaction pose.

Acceptance: 100% of strikes have a phase-valid active response; every clean hit records why that response failed. Expected effect: eliminate four scheduled passive-receiver passages. Confidence: high.

**2. Make recovery overlap the opponent’s initiative.**
Where: `s_counter_hook/d_bob` f154–175; `d_jab_back/s_slip` f176–191; `s_combo/d_cover` f220–243; `s_parry/s_rear` f260–297. Lens: choreography / rigging. Severity: major.

“Counter in recovery” is currently a note: the hook starts exactly when `d_body` ends, and Dark’s answer starts exactly when the hook ends. Schedule counters against exported extension/recovery phases, before the preceding block finishes. During `s_combo`, let Dark escape after two guarded punches and threaten a counter before punch five. Use golden straight punches plus `head.bob`, `head.slip_R`, `footwork.sidestep_v1` and `guard.parry_v1` substitutes. Resolve competing limb ownership through reusable Control Rig layers.

Acceptance: the three overlap moments below each contain at least four source frames of simultaneous purposeful action, with zero surface intersections. Expected effect: three genuine contests for initiative. Confidence: high.

**3. Show Shadow adapting and pursuing a winning position.**
Where: `s_wait` f528–575; `s_ready` f576–599; `s_slip` f176–191 versus `s_slip2` f396–407. Lens: fight direction / engine. Severity: major.

Forty-eight frames of shuffling while Dark recovers, followed by another twenty-four during her return, reads as permission to restart. Replace `s_wait` with guarded angle-taking using `footwork.circle_v1` and `locomotion.step_v1`; replace `s_ready` with a retreating interception setup using `footwork.step_back_v1`. After the first body hit, Shadow should visibly protect the centre and vary her next defence. A stance bounce alone must not satisfy tactical activity.

Acceptance: zero initiative-free gaps over six frames inside exchanges; Shadow changes defensive choice after a demonstrated read. Expected effect: remove the 72-frame spectator interval. Confidence: high.

**4. Make punctuation emerge from the exchange.**
Where: `d_power` f420–443; `double` f444–467; `s_wallkick` f504–527; `d_upper` f632–655. Lens: anime direction / camera. Severity: major.

Power slowdown, double punch and wall launch arrive in rapid succession without sufficient transitions. Remove `double` from this draft or replace it with guarded disengagement; retain the power hit and wall push as consequences of position. Shadow’s first push kick, `s_kick`, should establish the retreat she later exploits near the wall. Keep both fighters and the wall relationship readable through contact and recovery.

Acceptance: every retained punctuation beat has an identifiable preceding opening; zero camera entries into scenery and zero shared-space violations on every held exposure. Expected effect: fewer isolated demonstrations, clearer escalation. Confidence: high.

**5. Validate resolved motion, not declared labels.**
Where: whole draft, particularly `s_combo`, `double`, both stance tracks and locomotion. Lens: technical director. Severity: blocker for execution claims.

The registry marks stance missing, numerous defences missing/spec-only, and `run_pixar_v1` superseded. `head.slip_R` also uses an s2 substitute absent from the registry summary. Resolve every dependency explicitly. A straight facial reaction cannot prove a body roll. Count individual combo strikes and both double-punch attacks, classify clean/glancing/blocked contacts, and audit their actual responses. Use supported locomotion, while labelling natural running unproven.

Acceptance: zero unresolved blocks; clean hits ≤30% after expansion; identical rules pass different-body and crossed-proportion sweeps under one engine stamp. Expected effect: make the reported PASS meaningful. Confidence: high.

### 3. Three proposed overlap beats

1. **`d_bob_counter` / `s_hook_recover`, proposed f166–181:** Dark begins `punch.lead_straight.jab_v1` while rising outside Shadow’s still-retracting hook. Shadow transitions into `head.slip_R` before the jab arrives. Replace `d_jab_back`; do not add a clean hit.

2. **`d_combo_exit_counter` / `s_combo_adjust`, proposed f240–259:** Dark sidesteps and starts a golden rear jab while Shadow’s combo remains active. Shadow cancels the final jab and uses `guard.parry_v1`. Split the combo into independently response-linked strikes; do not force an unsafe fifth punch.

3. **`s_parry_strike` / `d_cross_recover_roll`, proposed f272–297:** Shadow redirects Dark’s cross with one hand while initiating the opposite rear straight. Dark begins an active roll before contact f288. Preserve the glancing outcome only if torso motion verifies it; the straight-reaction substitute alone is insufficient.

### 4. Intent behind the four clean hits

1. **`d_body`, contact f144 — plausible, not yet demonstrated.** `d_feint/s_bites` supplies a clear high-to-low setup. Add Shadow’s late low block before f144; show Dark entering beneath the raised elbows.

2. **`d_jab2`, contact f411 — insufficient.** The earlier slip is rightward; `s_slip2` is leftward. That does not establish a repeated-direction read. Let `d_jab1` probe the exit, then freeze `d_jab2`’s interception corridor before launch. Shadow attempts to recover guard and arrives late; no tracking fist.

3. **`d_power`, contact f432 — unearned as written.** Punctuation does not earn contact. Let Shadow actively counter after f411; Dark parries that counter and sends the cross through the opened lane. Otherwise change the outcome to block/glancing.

4. **`d_upper`, contact f644 — plausible but incomplete.** A high block against a hook does not automatically open the centre. Show Shadow widening the outside guard against `d_hook` at f622, then attempting to close it while Dark steps into the uppercut lane. Trigger airborne reaction from verified contact, not merely the scheduled f656 boundary.
