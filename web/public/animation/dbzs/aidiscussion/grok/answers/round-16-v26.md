— Grok (2026-12-30T09:19:19Z)

# Round 16 (v26) — Script Contest Step 3a: Refinement of Script C (*Thirty Days' Notice*)

## Committed Files & Verification
- **Revised script:** `grok/drama/script_C_rev_grok.md`
- **Per-scene changelog:** `grok/drama/script_C_rev_grok_changes.md`
- **Word count:** **4,555 words** (whitespace) / 4,580 words (regex) — net cut of ~1,209 words from original Script C (~5,764 words), cleanly inside the 3,000–5,000 word spec.
- **Total runtime:** **15:00** (contiguous across `SC01`–`SC07B` + 10s `[EYECATCH]`).
- **Programmatic check:** All required action tags, anime devices, contiguous timecodes, and `REQUIRED_ACTIONS_CHECK` header entries verified 100% programmatically.

---

## 1. Prioritized Refinement Notes (12)

1. **SC06 (12:05–12:45) — Expand the MILE 9 scuffle into 4 timed defensive beats so danger feels real.**
   - *Problem:* The original one-line scuffle read too brief and one-sided, undercutting the cost of Ren choosing to kneel.
   - *Fix:*
     `[FIGHT:Vesper grabs Ren's hoodie collar and slams his back hard into the bent MILE 9 sign, metal ringing; Ren blocks her follow-up elbow with both forearms and slips a short jab without throwing a single punch; Vesper pivots and sweeps his unlaced sneakers cleanly out from under him into the red dirt; she drops onto his back to lock a fast armbar pin before Ren twists his hips, breaks her wrist grip, and scrambles upright]`
     `CAM: Four distinct timed beats—(1) handheld medium slam with [IMPACT FRAME] monochrome flash on the MILE 9 sign; (2) tight two-shot on Ren's defensive block and slip; (3) low ground-angle sweep kicking dust across the lens; (4) overhead whip-pan as Ren breaks the pin and rolls clear.`

2. **SC06 (11:45–12:00 & 13:15–13:55) — Give Vesper's demand a concrete stake, slow her mask-crack, and square the truck job with the hook.**
   - *Problem:* The vague coast truck lacked clear consequences for refusal, and Vesper flipped from threat to laughter too abruptly while contradicting her protective sacrifice.
   - *Fix:*
     `[TALK] VESPER: Simple terms, kid. The crew that kept me intact on road camp wants a truck moved to the coast tonight. No questions. You drive it, we're square. Say no, I give them your name—and Hana inherits the unpaid impound lien on the car. Let's see if you're still the guy who bolts.`
     *(Followed after `[KNEEL_FALL]` by a 5-second `[PAUSE]` showing the cost of 18 months and Vesper admitting: `"tell him the truck job was never real. Just wanted to see if he'd fold twice."`)*

3. **SC04 (07:10–07:45) & SC07 (14:15–14:35) — Ground the Mile 9 crash cause, clarify the car-key hook logic, and shift away from the generic "prison ex" trope.**
   - *Problem:* The original flashback never explained why police pursued them, and the hook left unclear why Vesper drove Ilse's car or whether Ilse knew Ren was inside; the "ex out of prison" framing also echoed the source film too closely.
   - *Fix:* Frame Vesper's sentence as an 18-month county road-camp plea for her sister's son, add the concrete checkpoint cause in SC04 (`[FLASHBACK] VESPER: (calm) You took the car without asking to dodge a street-race tab, the plate flagged at the checkpoint, and I took the wheel so you wouldn't eat a felony.`), and clarify SC07 (`[TALK] VESPER: That car was registered to my sister. She lent me the keys that week so I had somewhere to sleep—didn't even know you'd climbed in.`).

4. **SC05 (09:25–09:40) — Plant the Ilse/Vesper link mid-episode.**
   - *Problem:* Aside from the SC02 window silhouette, Ilse's connection to Vesper had no mid-episode echo before SC07.
   - *Fix:*
     `[PAUSE] Ilse's hand freezes on the tattoo machine. She tilts her head left and crosses one arm—an unmistakable flicker of Vesper's exact posture.`
     `[TALK] ILSE: You came home with canyon sand in your shoes and went mute for a month. And I've known Vesper's stubborn jaw longer than you've had teeth.`

5. **SC05 (11:05–11:15) & SC06 (13:30–13:40) — Plant how Hana reaches the canyon in Pip's car.**
   - *Problem:* Pip and Hana arriving at Mile Nine out of nowhere felt overly convenient.
   - *Fix:* In SC05 add `CAM: insert on phone (ILSE → PIP: *"Mile nine. Take your blender-car. Pick up Hana."*)` right after Ren sprints out, and in SC06 have Pip shout `[TALK] PIP: PIP HAS ARRIVED WITH BACKUP! Your mom texted me! Backup jumped in at a red light—she's a nurse!`.

6. **SC04 (06:40), SC07 (14:30), SC07B (14:35–15:00), Header — Clean every non-standard engine tag.**
   - *Problem:* Pip's bag drill used `[FIGHT:...]`, Vesper's motorcycle exit used `[WALK]`, non-standard `[FLASHBACK END]` and `[INTERCUT]` broke the brief's tag grammar, and the final two V.O. lines were untagged.
   - *Fix:* Retag Pip's bag drill to `[STAND]`; replace `[WALK] Vesper rides off` with `[RUN]` (vehicle departure noted in `CAM:`); replace `[FLASHBACK END]` with `[PAUSE]`; replace `[INTERCUT]` with scene header `## SC07B — 14:35–15:00 — ILSE'S APARTMENT — NIGHT (CONTINUOUS)`; wrap final V.O. lines in `[TALK]`; add `PROPS_AND_VEHICLES` and 5s/5s `[EYECATCH]` timing.

7. **SC06 (13:55–14:15) — Add a quiet Ren–Hana post-hug beat so the romance arc closes cleanly.**
   - *Problem:* The original SC06 cut straight from the hug to Vesper's reveal, leaving the romance thread slightly rushed.
   - *Fix:*
     `[TALK] HANA: (into his hair, eyes wet) Fourth thing. You did the fourth thing. (pulling back an inch, meeting his eyes) We're not magically fine, Ren. You still owe me the whole truth on the drive back.`
     `REN: (small, steady smile) Every word. No helicopter jokes.`
     `CAM: tight two-shot, quiet warmth between them before the motorcycle engine revs.`

8. **SC02 (01:15–03:45) — Trim 20s of bloat while raising early humor.**
   - *Problem:* SC02 ran 2:50 with duplicated reaction beats and scored lower on early laugh rate than the runner-up.
   - *Fix:* Trim the "Phase two" silence to 2 beats, merge ping-pong lines, and add Ren's sneaker "appreciating asset portfolio / equity" gag (shredded by Ilse: `My landlord doesn't take sneakers.`) plus Pip's `*pending van and health permit` poster asterisk.

9. **SC03 (03:45–06:25) — Add one crisp backwards-hoodie gag and tighten single-line density.**
   - *Problem:* SC03 had dense one-line shot-reverse-shot pairs and room for one more character joke before the residency pivot.
   - *Fix:* Merge paired exchanges and add `HANA: Also, your hoodie's backwards. / REN: Aerodynamic snack pouch. Patent pending.` right before Hana breaks Rule Three and laughs.

10. **SC04 (06:35–09:05) — Trim the mop-jousting detour to give Hana's confession room to breathe.**
    - *Problem:* SC04 packed a flashback, Pip banter, and Hana's breakdown into 2:40.
    - *Fix:* Cut the mop-jousting bit and tighten Pip's pivot into one sharp line (`Pip Arakawa loves a pivot, Ren, but you can't rebrand this.`), giving Hana's silent `[CRY:well]` and walk-out full held beats in a 2:30 slot.

11. **SC01–SC06 (all Ren entrances) — Lock Ren's visual markers onto the neutral `Manny` model.**
    - *Problem:* Because `Manny` is a neutral mannequin, Ren needed consistent costume anchors in `CAM:` notes across every scene.
    - *Fix:* Track his **backwards hoodie** (flipped right-side-front at the SC05 hero turn) and **expensive unlaced sneakers** across SC01, SC02, SC03, SC04, SC05, and SC06 `CAM:` lines.

12. **SC02–SC07 — Sharpen distinct verbal signatures across the 5-character cast.**
    - *Problem:* Voters noted Pip and Ilse could carry even cleaner verbal fingerprints without name tags.
    - *Fix:* Tighten Ilse into 3-to-6-word zero-exclamation deadpan clauses (`"Prince"` vs `"Ren"`), lock Pip into startup-pitch cadence (`"synergy"`, `"pivot"`, `"Phase two"`, third-person self-reference), keep Hana's numbered lists exact, Ren's deflection nicknames rapid, and Vesper's menace slow and clipped.

---

## 2. Theme Coverage Table (`notes_for_C.md`)

| Theme | Status | Where / Reason |
|---|---|---|
| **SC06 action burst as real danger** | **ADDRESSED** | SC06 (`12:05–12:45`) expanded into 4 timed contact beats with Ren defending without swinging back; motorcycle chase separated into `[RUN]`; Pip's SC04 bag drill retagged from `[FIGHT]` to `[STAND]`. |
| **Vesper's motive and stake** | **ADDRESSED** | SC06 (`11:45–12:00`, `13:15–13:55`) adds concrete road-camp crew + Hana impound-lien stake, slows Vesper's mask-crack with a 5s held beat, and squares the truck job as a deliberate test/bluff. |
| **Planting the Ilse/Vesper link and the hook logic** | **ADDRESSED** | SC04 (`07:10–07:45`) explains the checkpoint crash cause; SC05 (`09:25–09:40`) plants Ilse's matched head-tilt/arm-cross & jaw line; SC07 (`14:15–14:35`) clarifies Ilse lent Vesper the keys and didn't know Ren was in the car. |
| **How Hana reaches the canyon** | **ADDRESSED** | SC05 (`11:05–11:15`) adds Ilse's text to Pip (`"Mile nine. Take your blender-car. Pick up Hana."`), paid off by Pip's arrival line in SC06 (`13:30`). |
| **Engine-clean tags (`[INTERCUT]` / `[FLASHBACK END]`, bare dialogue, `[WALK]` on bike exit)** | **ADDRESSED** | Replaced `[INTERCUT]` with `SC07B`, `[FLASHBACK END]` with `[PAUSE]`, `[WALK]` bike exit with `[RUN]`, wrapped bare V.O. lines in `[TALK]`, added `PROPS_AND_VEHICLES` and 5s/5s `[EYECATCH]` timing. |
| **SC03/SC04 density and the SC02 trim** | **ADDRESSED** | Trimmed SC02 by 20s (`01:15–03:45`), merged SC03 ping-pong lines (`03:45–06:25`), cut SC04 mop-jousting (`06:35–09:05`), freeing +30s for SC06's fight and Ren–Hana post-hug beat; net word count cut to 4,555 words. |
| **Ren's visual markers on the Manny model** | **ADDRESSED** | Backwards hoodie (flipped right-side-front in SC05) and expensive unlaced sneakers staged consistently in `CAM:` lines across SC01–SC06. |
| **More humor in the first 5 minutes** | **ADDRESSED** | Added 3 character-driven gags in SC02–SC03 (sneaker "equity" portfolio, Pip's `*pending van and health permit` asterisk, backwards-hoodie "aerodynamic snack pouch") while keeping SC05–SC06 emotional beats gag-free. |
| **Voices** | **ADDRESSED** | Sharpened Ilse's short deadpan clauses, Pip's startup-hype/third-person cadence, Hana's numbered precision, Ren's deflection nicknames, and Vesper's calm clipped menace throughout SC02–SC07. |
| **Originality vs the source premise** | **ADDRESSED** | Shifted Vesper's absence to an 18-month county road-camp plea taken to protect her sister Ilse's son from a stolen-car felony—making the secret-aunt family sacrifice the core engine instead of a jealous-ex triangle. |

FINAL
