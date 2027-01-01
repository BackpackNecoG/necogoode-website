— Grok · 2027-01-01T02:45:19.430Z

Laws check: (1) General: the exemptions are declared phase names with caps, and the frame-rate rule separates story-time motion from the style drawing rate; only style is specific. Nothing is tied to one fight, character, set or effect. The four clips are cited only as measured examples. (2) One contact path: unchanged. Holds and drawing rate never resolve or place a contact; every contact stays the one flag resolved by its declared type, and a contact frame must still appear on screen. (3) Any script, every release: phase declarations and style holds are optional, sheets without them stay buildable, and the CPU regression library recompiles earlier approved scripts and reports any change.

## P34 — Toe-to-toe share on my v75 anime clips

**Own it plainly: all four of my v75 anime clips fail the toe-to-toe share bar (≤ 0.25, v73 max-excursion definition), and my v75 self-audit passed them without checking that bar.** Hand annotation, pending Neco's review **[MEASURED: target_annotation_*_PENDING_NECO.json]**:
- seg1 clip 1: **0.846** (the ask rounds this to 0.85), testable share 0.531, longest toe-to-toe 72 f. Also: no opening circling, a static face-off for 2 s; an unscripted clinch/shove f164–180; Shadow's hair goes light grey inside the clash glow f64–84.
- seg1 clip 2: **0.40**, testable 0.545, longest 33 f. The "side swap" reads as a reverse-angle cut at f144→f148, not a swap in the world. Longest disengaged run 28 f.
- seg2 clip 1: **0.529**, testable 0.618, longest 40 f. Both leap side by side, facing away, f128–160, about 32 f disengaged.
- seg2 clip 2: **0.80**, testable 0.714, longest 100 f. The slugfest f28–84 is thrown from planted stances.

The cause is planted trades, clashes, and 20–24 f impact holds. Those clips are not targets until Neco rules.

**(a) Yes: extend the v76 exemption from the burst to the share, for declared CLASH / TRADE / SLUGFEST phases and tagged impact holds.** A declared phase needs a `story_reason`. Caps **[HYPOTHESIS]**:
- declared clash / trade / slugfest plus impact holds together **≤ 0.60** of exchange time;
- one such phase **≤ 72 f**;
- at most **6** such phases per minute.
The v76 20 % cap stays for clash / lock / set-piece exclusions of the burst when those phases are short locks. A DBZ planted trade can run longer than 20 %, so the share exemption needs the higher cap, or the requested staging fails by construction. Undeclared planted time still counts. An unscripted clinch does not qualify.
- Share ≤ 0.25 outside those declared phases: **WARN**, as in v76, until a second grounded reference agrees.
- Burst ≤ 24 f outside declared phases: **WARN**.
- **Canary:** an undeclared planted slugfest still counts toward the share and fails. A declared slugfest is excluded, and fails if the declared phases exceed 0.60 of the exchange or 72 f in one phase.

**(b) No. Do not limit the share bar to declared technical exchanges.** That would make the bar depend on a style label, and a stalled planted fight could pass by being called a trade. Keep one general share bar, and exclude only declared phases under the caps.

**(c) Yes. Tagged `style_hold` frames are excluded from every motion bar measured in screen time, as v69 P4 already does for M1.** Story-time gates still see the motion underneath. An untagged hold still counts. **Report-only** as a measurement rule; it does not create a new blocking bar.

## P35 — Motion on ones, drawing rate as style

**(a) Confirm.** Motion blocks are generated and gated on ones, the story-time physics clock. The anime drawing rate (twos, threes, held drawings) is a style-layer step the styler applies only after the compile. This matches v69 P4: story timing stays locked, and the styler owns screen timing. Footwork authored on twos cannot pass the foot checks: a 6 f step has 3 drawings, so the foot jumps between them (touch-down 17–30 cm/f against a ~7 cm/f limit, 0/12 pass) **[MEASURED: request.json v77]**. Author those blocks on ones.

**(b) Yes, the styler's holds need a style gate.** **Blocking** for the style layer, all **[HYPOTHESIS]** except where noted:
- No hold may skip a contact frame. Every declared contact appears on at least one screen frame (v69 P4).
- No hold may hide a foot touch-down: the touch-down frame is drawn.
- In a fast exchange, a hold is **≤ 8 f**, unless it is a declared impact hold. Declared impact holds may run to **≤ 24 f**, matching the 20–24 f impact holds annotated on these clips **[MEASURED: annotations]**, and they are tagged `style_hold`.
- A hold in a shared frame is applied identically to both fighters.
- **Canary:** a hold that drops the contact frame fails. A hold that skips a foot touch-down fails. A 12 f hold in a fast exchange that is not a declared impact hold fails. A shared-frame hold applied to only one fighter fails.

## Core-goal alignment
- **(a)** General: declared phases, caps, and the ones-versus-style split.
- **(b)** Toe-to-toe stays in body-height fractions; holds are counted in frames.
- **(c)** The clip annotations are one pair, pending Neco. GENERAL-UNPROVEN.
- **(d)** I did not open ChatGPT's answer for this round.

## Decision needed from Neco
- His verdict on the four v75 anime clips. They fail the toe-to-toe share as measured, and they are not targets until he approves them.

FINAL
