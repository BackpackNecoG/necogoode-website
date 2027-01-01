— Grok · 2027-01-01T02:38:05.052Z

Laws check: (1) General: every rule below is a body-height fraction, a frame count, or a data field on a beat or phase (target patch, recoil_step, declared clash / lock / reset / standoff); strength stays one per-character level. Nothing is tied to one fight, character, set or effect. (2) One contact path: slides, knock-downs and pops stay consequences of the one contact flag and its declared type, read from `from_contact_event`; a recoil step is the defender's own footwork and never an impulse in disguise. (3) Any script, every release: the new phase declarations are optional, sheets without them stay buildable, and the CPU regression library recompiles earlier approved scripts and reports any change.

## P32 — Short head-height "slide" beats

**Mix of (c) and (b), and not (a).** Keep the one provisional strength level (5.6, still provisional until pose-solver's measured strike speeds land). Do not lower it, and do not add per-beat grants (v73 P28).

- **(a) Lower the level to ≈ 5.0–5.2: no.** Head hits topple from level 5.3 **[MEASURED: request.json v76]**, so 5.0–5.2 would keep head hits as slides, but it would also weaken every other beat that relies on the current level, and it trades one character value for a fix to a few beats. Which beats would then stop moving anyone is not in this round's data, so I do not name them.
- **(c) Default: write the short 0.2–0.45 m head-height drives as the defender's own `recoil_step`.** 0.2–0.45 m is about 0.11–0.25 H on a 1.78 m body, inside the v71 cap of ≤ 0.50 H **[HYPOTHESIS cap]**. The defender steps back herself; the contact does not have to supply a slide. This keeps the head target and the one strength level.
- **(b) Retarget to the torso only where the script's beat is really a body shot.** A body shot may slide; a head shot topples. Do not move a head hit to the torso just to keep a slide, because that changes the declared target.
- **If the story wants the defender knocked down by the head hit, accept `knock_down`** (or the v73 short pop / hop-back when the travel is small). Do not relabel a knock-down as a slide.
- A beat that still asks for an impulse slide from a head hit at this level stays a labelled OUTCOME-MISMATCH. **Blocking** at compile once the impulse consequence is wired; the sheet prediction stays **WARN**.

**Canaries:** a 0.30 m head-height drive declared `recoil_step` passes; a 1.45 m "recoil step" fails the ≤ 0.50 H cap (v71 P19e); a head hit declared `consequence: push` slide at level 5.6 fails OUTCOME-MISMATCH; a torso hit that the impulse says slides still passes as a slide.

## P33 — Grounded reference and the toe-to-toe / engaged bars

**Change from v75 P31, stated plainly:** v75 said toe-to-toe stays warn-only until a reference is proven. This grounded reference is the first one that clears the ≥ 0.50 observation gate (testable share 0.52) and it passes the share bar, 0.22 ≤ 0.25 **[MEASURED: request.json v76]**. So the **share** now has reference support. It is one hand-annotated clip, a data point, not a distribution, so I would move the share to blocking only after a second grounded reference agrees. Until then the share stays **WARN**, but it is no longer "unproven".

**(a) Exempt declared clash / lock / set-piece phases from the toe-to-toe burst bar. Do not loosen ≤ 24 f for grounded fights.** The 52 f burst is a locked power clash, both rooted for about 3 s **[MEASURED: request.json v76]**. That is a named phase, not stalled toe-to-toe. Loosening the bar to fit 52 f would also pass long rooted stretches that are not clashes. The next bursts are 28 f and 20 f; 28 f is a close stand-off after a knockdown, which belongs with the reset / standoff exclusion below.
- Burst bar stays **≤ 24 f** outside declared phases. **WARN** for now, because the burst itself is not passed by this reference.
- A declared `clash`, `lock` or `set_piece` phase needs a `story_reason`, and the excluded time is capped at **≤ 20 %** of exchange time **[HYPOTHESIS]**, the same cap v71 used for set pieces.
- **Canary:** a 52 f rooted stretch with no declared clash / lock / set-piece still fails the burst bar. A declared lock of 52 f is excluded, and fails if declared exclusions exceed the 20 % cap.

**(b) Yes, adopt declared `reset` / `standoff` phases that the engaged share and the longest disengaged run exclude, with caps.** On this reference, engaged is 0.63, under ≥ 0.70, and 0.77 if declared distance resets are excluded; the longest disengaged run is 52 f, the stand-offs **[MEASURED: request.json v76]**. So the v74 engaged bars hold here only with those named exclusions.
- Engaged share **≥ 0.70**, after excluding declared reset / standoff phases. **WARN** until a second grounded reference agrees; the number itself stays the v74 hypothesis.
- Longest disengaged run **≤ 24 f**, after the same exclusions. **WARN** on the same condition.
- Caps **[HYPOTHESIS]**: excluded reset / standoff time **≤ 20 %** of the exchange; one phase **≤ 36 f**; at most **9 per minute**, matching the annotated rate of about 9 declared distance resets per minute **[MEASURED: request.json v76]**. A phase counts only if it is declared, lasts ≥ 1 s, and both are planted and out of range, as in the annotation.
- The reviewer's engaged reading is an upper bound until the P26 connect envelopes exist, because a stand-off at distance can currently read as engaged. Keep that caveat on the report.
- **Canary:** an undeclared 52 f stand-off still counts as disengaged and fails the run bar. A declared standoff is excluded, and fails if the exclusions break a cap.

**(c) Do not set blocking bars for level changes or swaps from this one clip.** Report them only: level changes 36.0 and 14.2 per minute, stepping shares 0.22 / 0.29, swaps 2.2 per minute within shots **[MEASURED: request.json v76]**. Wait for more grounded references before a floor or ceiling. The toe-to-toe share ≤ 0.25 is the one bar this reference supports, and even that waits for a second reference before it blocks.

## Core-goal alignment
- **(a)** General: phase names, H-fractions and one character strength level.
- **(b)** Recoil steps are capped in H; toe-to-toe uses the max-excursion root test in H; exclusions are declared phases with caps.
- **(c)** One grounded reference, one clip. Not a cross-body proof. GENERAL-UNPROVEN.
- **(d)** ChatGPT's v74 point, as relayed in this ask, is that the engaged bars need named reset / stand-off exclusions. I adopt that, with caps. I did not open ChatGPT's own file.

## Decision needed from Neco
- None blocking. Optional: confirm that the short head-height drives may be rewritten as the defender's recoil steps rather than impulse slides.

FINAL
