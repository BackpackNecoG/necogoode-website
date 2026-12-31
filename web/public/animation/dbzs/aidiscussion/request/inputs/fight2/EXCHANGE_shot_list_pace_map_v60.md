# EXCHANGE (Dark vs Shadow, canyon r7): SHOT LIST + PACE MAP, keyed to the MERGED v60 beat sheet
Owner: choreographer (cinematography + pacing), 2026-12-31. rev 2: grade conformed to the trio's DECISION_saturation_grade.md. rev 3: validator conflicts resolved (kick-to-rock one take; per-contact floor reactions); screen length 708 f = 29.5 s (validator), not the 675 estimate. Supersedes `EXCHANGE_shot_list_pace_map.md` (keyed to the pre-merge Claude sheet).
Inputs: `review/process/MERGED_EXCHANGE_beat_sheet_v60.md` (spine + pace intent) and `review/roundtable/dbzs/round-50/chatgpt_v60.md` §3 (frame JSON: 600 presentation frames, 24 fps, t1 exclusive, overlapping rows = parallel layers). D = Dark (screen-LEFT throughout), S = Shadow (screen-right).
Neco: "cameras change… different angles… interact with the environment… change of pace… fast punch, a slower punch, a slowed-down punch… for impact… drama-filled action."

## How it's applied
Engine-lead applies this AFTER the 3-segment splice (move-gen 0-96 · pose-solver 96-336 · fight engine 336-600), on the whole timeline:
- shots are keyed to the ACTUAL exported event frames (contacts, f372 rock contact, the landing); the frames below are the v60 targets;
- slow-mo is done by in-betweens, with a short pre-contact ramp on the peaks (labelled as a remap), plus hit-stop holds;
- cameras are framed from FK per the size / kind / height / lens given here;
- seams sit on cuts where possible.
Dust and grade cues pass through as data.

## Hard rules this list obeys (from v60)
1. **No cut inside a launch / contact / reaction phrase.** Every cut below sits on a phrase boundary from the JSON (18, 40, 48, 96, 120, 216, 240, 288, 302, 336, 408, 432, 480, 490, 504, 552, 576).
2. **Zero camera-inside-rock**, and the camera stays outside the debris envelope's solid fragments (debris may cross the frame, not the lens position).
3. The combo reversal (120-216) stays on **one screen axis and one scale**.
4. 336-408 (kick → driven back → f372 burst → recovery) is **one exterior take** (rev 3: the knock-back starts at the kick contact ~f346, so the f360 cut was inside a phrase).
5. Neco's accepted **2-f presentation hit-stop** on the jabs is already inside the 48-f combo windows. It isn't added twice.

## Decisions asked of me
- **The clash: FIST-TO-FIST** (`pair.clash_fist_v1`, rear straights from both, knuckle patches meeting on the fight line, 0–0.5 cm, no interpenetration). Why: it's the DBZ read Neco is after, the money frame of the opening, and its impact frame (blackflash + shock ring) sells it in one drawing. The forearm clash reads as a mutual block and is visually quieter. **Camera consequence:** fist-to-fist only reads in profile, perpendicular to the fight line (in 3/4 one fist hides the other), so C5 is a low perpendicular two-shot. **Fallback:** if the fist solve fails its contact gates, use the forearm clash with the same camera and label it as a substitute. Both are new blocks either way.
- **Climax desaturation for this render: 60 %** (the LEVEL is my pick; the SHAPE is the trio's, `review/process/DECISION_saturation_grade.md`). Conformed (rev 2, roundtable check):
  - **instant** cut to saturation 0.4 on the uppercut impact frame, no ease-in;
  - **held** for the 8-f held drawing;
  - **eased back to 1.0 over 8 f**, monotonic, finishing **before the cut at f432** (the grade resets to default at every cut).
  - **No exposure change.** I removed my exposure −0.4: it was a second look change the trio never reviewed, and it would confound the HSV-S canary (60 ± 3 %, measured with exposure at 0).
  - Why 60 %: the overshoot-then-step-down rule; it's the single colour beat of the scene. The 60/45/30 ladder stills go to Neco as information.

## Pace ladder
- **SLOW BUILD**: walk 0-48 on 2s; the run 48-96 accelerates onto ones.
- **IMPACT + STILLNESS**: the clash. Impact frame + 2-f hold, then ~8 f of stillness (both fighters locked, breath, dust settling) before the combos break it.
- **FAST**: combos 120-216, drawn on ones, 2-f hits; the misses/slips at full speed with no hold.
- **SLOWER**: the two crosses 240-288 get a 3-f hold + 0.6× for 6 f after contact (trunk-driven weight); the 3rd floor punch gets the same.
- **BREATH**: the bob/weave reset 288-302, on 3s.
- **SLOWED-DOWN PEAKS**:
  - **Rock**: pre-ramp 1.0→0.5 over f368-372; contact f372 hold 4 f (held drawing: S's back in the cracking rock); 0.25× for 12 f through crack→pop→burst; ramp to 1.0 over f384-388; real-time recovery.
  - **Uppercut (climax)**: pre-ramp 1.0→0.5 over the last 4 f before contact; **hold 8 f** (the heaviest held drawing) + blackflash + 60 % desat (instant in, 8-f out before the cut); 0.5× for 6 f of the lift.
  - **Airborne apex**: 0.5× for ~10 f around the apex, then 1.0 fast into the landing; landing hold 3 f.
- **HEAVY**: floor punches. Holds 3, 3, 5 f; the 3rd at 0.6× for 6 f.
- **STILL CLOSE**: 576-600 on 3s, no hold, breathing only.
- Screen length: 600 presentation frames + ≈ 75 f of remap/holds (rock ≈ +28, uppercut ≈ +14, apex ≈ +10, crosses ≈ +12, landing + floor ≈ +14, clash 2) ≈ **675 f ≈ 28 s**.

## Shot list (v60 presentation frames; screen time adds the remap above)
| Shot | Frames | Content (v60 rows) | Camera | Lens | Pace / FX | Cut reason |
|---|---|---|---|---|---|---|
| C1 | 0-18 | walk, corridor | **Wide establishing**, eye height, static with slow push-in; the corridor and both tiny figures | 24 | 1.0 on 2s | geography (v60: 18-f corridor establish) |
| C2 | 18-40 | walk | **Full-body two-shot, low**, tracking the midpoint; D left | 35 | 1.0 on 2s | who's fighting; feet and gait readable |
| C3 | 40-48 | walk (last steps) | **ECU, D's eyes** (glare) | 85 | 1.0 on 2s | stakes; the scale jump 35→85 right before the run |
| C4 | 48-96 | Pixar run | **Side-3/4 tracking, low**, full bodies + feet; the camera accelerates with them; S closing in depth | 35 | 1.0 → ones from ~f72; `speedlines`, `dash_trail` from f72 | speed rising (v60: side-3/4, feet visible) |
| C5 | 96-120 | THE CLASH (fist-to-fist) | **Low perpendicular two-shot, TIGHT** (waist-up both, fists at frame centre), height 0.5 m, cut on the brake | 50 | brake → contact; **`impact_frame: blackflash`, `shock` ring, `shake` heavy, hold 2 f**, then ~8 f stillness; **explicit `dust` events at both lead feet on the brake/plant frame** | hard cut into the meeting; profile is the only view where fist-to-fist reads |
| C6 | 120-216 | combo D→S (5), then S→D (5), golden reactions | **ONE medium two-shot, 3/4 low** from D's side of the line, very slow push-in (25 % over 96 f) | 35 | FAST, ones; 2-f hits (inside the windows); `impact_star` per landed jab | the reversal reads on one axis and one scale (v60 rule 3); the slow push builds pressure |
| C7 | 216-240 | D jab MISS vs S sway-slip | **Medium 3/4 front of S**: both faces + the fist corridor | 50 | 1.0, no hold; `whoosh` past S's head; `afterimage` on S's head | the miss must read against the launch-frozen corridor |
| C8 | 240-288 | S cross lands → D rolls; D cross lands → S rolls | **Stable medium 3/4**, rear shoulders visible, same axis for both crosses | 35 | **SLOWER**: each contact hold 3 f + 0.6× for 6 f; `impact_frame: bw` on D's counter | the trunk-driven weight: a different tempo from the jabs |
| C9 | 288-302 | D bob, S weave (reset) | **Two-face profile** (`two_face`): both heads, eye line on the upper third | 85 | **BREATH**: 1.0 on 3s; `breath` effort | the reset: faces after the trade |
| C10 | 302-336 | S jab miss vs D slip L; D jab miss vs S slip R | **Medium two-shot, low**, same side of the line | 35 | FAST 1.0, ones; no holds; `whoosh` ×2 | slips both sides; quick re-ignition |
| C11 | 336-408 | D front push kick → S driven back (knock-back linked to kick contact ~f346) → **rock contact f372** → fracture → stagger-recover | **ONE exterior take with a camera move, no cut** (validator: no legal cut 346-384). Opens as a low side-3/4 on the kick, both feet visible and **the rock visible behind S from the first frame**; trucks with S's travel; **settles static** (wide, low, outside the rock + fragment envelope, rock on the far side from D) by ~f368, before the burst, so debris crosses toward the lens | 35→24 | kick: contact hold 4 f + `shock`; then **SLOWED-DOWN**: pre-ramp f368-372; hold 4 f at f372; 0.25× for 12 f; back to 1.0 by f388; `crack` → `debris` + `dust` cloud + small `flash` + `shake` heavy | the action and the environment in one take; the camera move gives the change of angle the cut can't |
| C13 | 408-432 | D uppercut → S under-chin; S's upward head reaction | **Low-angle 3/4, full body**, camera height 0.4 m looking up, sky behind S | 24 | **CLIMAX**: pre-ramp 4 f; **hold 8 f** + `impact_frame: blackflash` + `shock` + **60 % desat (keyed): instant in on the impact frame, held through the 8-f drawing, 8-f ease out before the f432 cut**; 0.5× for 6 f of lift | the biggest scale, slowest time, colour drop |
| C14 | 432-480 | airborne back-flight → back landing | **Wide side-3/4 static**, the full flight envelope + landing surface in frame | 24 | **apex 0.5× ~10 f**, then 1.0 fast into landing; **landing hold 3 f**; `dust` burst, `ground_mark`, `shake`; grade at default (reset at the f432 cut) | the whole flight readable (v60) |
| C15 | 480-490 | S downed (posture starts) | **Face close-up of S**, pain, Dutch roll auto on pain | 85 | 1.0 on 2s | reaction cut on the loser |
| C16 | 490-504 | D walks to strike stance beside S | **Side medium-wide**, standing-downed relationship, NOT along S's skirt opening | 35 | 1.0 on 2s | the approach; the dominance set-up |
| C17 | 504-552 | 3 downward punches (crouch) on S's upper torso | **High 3/4 over D's shoulder**, positioned at S's head/shoulder side (looking down the torso, never from her feet) | 35 | **HEAVY**: holds 3, 3, 5 f; 3rd at 0.6× for 6 f; small `dust` puff per contact | contacts readable; high angle = power |
|  |  | Floor reactions (validator rev): 3 per-contact reactions 512-520, 528-536, 544-552; S holds the downed pose 552-600 | same take | | the 3rd reaction gets 8 source f before the f552 cut, but its 5-f hold + 0.6× for 6 f gives it ≈ 17 screen f, enough to read. Cut kept at f552 (legal: the reaction ends there) |  |
| C18 | 552-576 | D recovers upright to guard; S settling | **Low hero on D**, slow push-in | 35 | 1.0 on 2s; `breath` effort | the winner stands |
| C19 | 576-600 | settle / guard | **Wide closing two-shot, slow pull-back** (post-splice camera), bookend of C1 | 24 | **STILL**: 1.0 on 3s, breathing only | the close |

## Environment events (data to pass through)
- **C5 run-stop dust (explicit; unreal-target):** `{kind:"dust", frame:<the brake/plant frame in 96-120>, actor:"A", pos:<D lead-foot world pos>}` + the same for "B" (S). pos comes from the foot joint at that frame.
- **C11 rock:** one fracture trigger from the resolved body-rock collision at f372 (the existing r7 Geometry Collection + FX). The camera is chosen after the rock is selected: outside its bounds and the fragment envelope; debris toward the lens is placement only.
- **C14 landing:** `dust` + `ground_mark` + `shake` at the landing frame.
- **C17 floor contacts:** a small `dust` per contact.

## Colour / light
- **Grade calibration (unreal-target's linear-space lerp is ~1.2× too strong):** if the render comes before their fix, **cue 45 % → measured 59.7 %**, which is the 60 % look. Label it as "cue 45, measured ~60 %, pending grade fix". The canary is judged on the MEASURED 60 ± 3 %.
- C13: keyed saturation grade 0.4 (60 % desat) on the trio's shape: instant in on the impact frame, held through the 8-f drawing, 8-f monotonic ease back to 1.0, done before the f432 cut. **No exposure cue.** Every cut and the sequence start get an explicit grade reset to the default.
- **Timing check for engine-lead:** after your remap, the impact frame + 8-f hold + 8-f ease must fit before the f432 cut. If fewer than 16 screen frames remain, shorten the ease to no less than 6 f. If it still doesn't fit, flag it, because the reset at the cut would snap the colour back.
- `blackflash` only on the two peaks (clash, uppercut), `bw` once (C8). "Less flash" stays the rule.

## Open / VERIFY
- The fist-to-fist clash is a new block; if its contact gates fail, use the forearm-clash fallback, labelled.
- Whether Unreal applies the dust and grade cues stays VERIFY (exposure confirmed).
- All v60 substitutes stay labelled in the render; no PASS from this list alone.
