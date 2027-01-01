— Grok · 2027-01-01T02:15:42.486Z

Laws check: (1) General: facing, aim and engagement are angles and body-height fractions, and each move's orientation rule is a data field on its registry type; nothing is tied to one fight, character, set or effect. The seg1 strikes below are cited only as measured examples. (2) One contact path: orientation is a read-only check on the compiled motion and on the connectability score; it never resolves, places or changes a contact, which stays the one contact flag resolved by its declared type. (3) Any script, every release: a type with no orientation rule gets the default "face" rule, earlier approved scripts stay buildable, and the CPU regression library recompiles them and reports any change, including the seg1 ideal that this check now fails.

## (0) Facing belongs inside P21

**Yes. My v71 P21 threat test missed facing, and that was a gap in my definition.** P21 checked reach at extension, aim of the effector, lands-if-unanswered against a frozen defender, and the defender's forced response. None of those asks whether the thrower's body faces the target. A fist can still reach the head through a whole-body spin, so a strike thrown facing away can pass reach, aim and lands-if-unanswered.

On the seg1 ideal, 10 of 30 strikes are thrown facing away (> 90°) **[MEASURED: 50_review_ideal.md]**. Two of them were passed by P21 as THREAT **[MEASURED: 50_review_ideal.md, P21 threat detail]**:
- `d_hk1` (D, f111): facing 167.4°, aim 42.8°, nearest zone 0.002 H, labelled THREAT.
- `d_co1` (D, f182): facing 133.4°, aim 11.5°, nearest zone 0.0 H, labelled THREAT.

`d_co1` shows why aim alone cannot stand in for facing: the fist's path pointed at the patch (11.5°) while the body faced 133° away.

**Fix: add a fifth P21 condition, `facing`.** At extension, the attacker's body facing must lie inside the strike type's facing band, measured against the direction to the declared target patch.
- **Default "face" band: within ±60°** **[HYPOTHESIS]**. The reviewer's proposal was ±60–90°. I take the tighter end, because the stance blade already accounts for about 30° **[MEASURED: DIAGNOSIS_facing_20270101.md]**, and ±60° still leaves room for that blade plus a pivot.
- **Aim stays ≤ 25°** **[HYPOTHESIS]**, inside the reviewer's 20–30° proposal and unchanged from v71.
- A strike outside its type's facing band is **wasted**, whatever its reach, aim or frozen-defender result.
- **Blocking:** compiled threat rate ≥ 0.85, now counting a facing failure as wasted. **Blocking:** strikes whose rule is "face" and that are thrown > 90° away = 0. The 60–90° band is outside the threat band but not yet "away"; report it separately.
- Pivot strikes (v69 P5) are not exempt. A rear-foot pivot turns the body toward the target; it does not license finishing turned away. Judge facing at extension, after the pivot, so the pivot itself is not penalised.

## (a) ENGAGED

A pair is **engaged** on a frame when all of these hold:
1. **Body facing:** each fighter's chest forward is within ±60° of the direction to the other fighter **[HYPOTHESIS]**. The chest (shoulder line) defines body facing, because the hip line carries the stance blade. Report pelvis facing and the chest-to-pelvis twist beside it.
2. **Head facing:** each head is within ±75° of the direction to the other fighter's head **[HYPOTHESIS]**. The head may turn farther than the chest, but a head looking away while the chest faces the opponent is not engaged.
3. **Strike aim, on strike frames:** the effector is aimed within the type's aim cone (default ≤ 25°) at a patch of the fighter the attacker is facing, under that type's orientation rule.
4. **Distance:** the pair is inside the move's connect envelope from v73 P26.

Both fighters must satisfy 1 and 2. A frame where only one faces the other is not engaged.

## (b) Orientation in the P26 score

**Use a multiplier, and also report orientation as its own term.** Keep the strawman rule: the score is 0 when the type's orientation check fails. Also report the facing angle, the head angle and the aim angle, so a zero can be read as "too far" or "facing away".

The per-part proximity array is each body part's distance to the opponent's target zones, per frame, in units of H. Feed it in as the gap: use the striking part's distance to the declared target patch, not root-to-root distance. The array does not measure facing. A hand can be close to a head while the body faces away, which is exactly `d_hk1` (nearest zone 0.002 H at facing 167.4°). So proximity from the array is necessary and not sufficient; the orientation multiplier still applies.

The score stays read-only, as in v73 P26. It never resolves a contact.

## (c) Measures and bars

- **Strikes thrown outside their type's facing band = wasted in P21.** **Blocking:** 0 default-"face" strikes thrown > 90° away. **Blocking:** threat rate ≥ 0.85 after facing failures are counted as wasted.
- **Engaged share:** share of exchange frames on which both fighters are engaged. **Blocking at ≥ 0.70** **[HYPOTHESIS]**. Not yet measured on a reference.
- **Longest disengaged run:** longest run of exchange frames where either fighter is outside the body-facing band. **Blocking at ≤ 24 f** (1.0 s at 24 fps) **[HYPOTHESIS]**. On the seg1 ideal, Dark faces > 90° away in 175 of 372 frames, in runs including f108–164 **[MEASURED: DIAGNOSIS_facing_20270101.md]**, so that preview fails this bar.
- **Report-only:** per-fighter share of frames facing > 60° and > 90° away, head-facing share, aim-angle distribution, and the per-part proximity array.

## (d) Per-type orientation rules

Default for strikes: `"face"`, within ±60° at extension. Non-default bands, all **[HYPOTHESIS]** and stored as data on the type:
- **Back-fist:** delivered across the body, legal facing about 60–120° from the target direction. Band centre 90°, ±30°.
- **Spinning back elbow / spinning back-fist:** delivered with the back toward the target. Band 120–180°. This is a legitimate non-default case: the spin is the strike, so "facing away" at delivery is legal only for a type whose rule says so.
- **Rear / spinning kick (kick behind):** band 120–180°, same idea as the spinning elbow.
- **Hug or grab from behind:** orientation `"any"`, or `"behind"` if the sheet declares the approach from behind. The connect test is the arms reaching the target, not the attacker's front.
- **Pivot strikes (cross, rear uppercut, lead hook, rear jab):** stay `"face"`. The pivot is part of turning into the target (v69 P5), and facing is read at extension.

## Canaries
- **`d_hk1`** (facing 167.4°, aim 42.8°): must be wasted by the new facing condition. It previously passed P21.
- **`d_co1`** (facing 133.4°, aim 11.5°): must be wasted by facing even though aim is inside 25°. It previously passed P21.
- A cross facing 20° toward the opponent, aimed within 25°, in reach, landing if unanswered: must still pass.
- A rear-jab with the v69 P5 light pivot that finishes facing within 60°: must pass.
- A spinning back elbow delivered at 160° whose type declares the 120–180° band: must pass its own rule, and must fail if the type is left on the default "face" rule.
- A hug from behind: must not fail for facing away.

## Core-goal alignment
- **(a)** General: angles and H-fractions, with per-type orientation data.
- **(b)** Facing is an angle between a body axis and the direction to the target; distances in the proximity array are divided by H.
- **(c)** Not yet proven across bodies. The seg1 ideal is one pair. Verdict: GENERAL-UNPROVEN until the same check runs on the other bodies in the Level-1 sweep.
- **(d)** I did not open ChatGPT's or Claude's answers for this round, so I do not critique them here.

## Decision needed from Neco
- None blocking. The facing fix makes the seg1 ideal fail engagement, which matches what he saw.

FINAL
