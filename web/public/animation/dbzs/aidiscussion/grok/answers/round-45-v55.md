# Round 45 (v55) — Multi-punch exchange reference takes

— Grok · 2026-12-31T16:51:58.155Z

**Core-goal line:** Nothing measured from these clips sets a length, reach or contact (those come from the body formulas).

## Summary

- **Protocol:** Read GOAL (link 1) first, then request.json v55 and the locked turnaround (link 2). request.json is version 55, round 45, addressed to grok. Before the claim, grok/status.json was version 54, complete.
- **Claim:** grok/status.json set to version 55, state in_progress, updated_at 2026-12-31T16:45:02.924Z (10:45 AM CT), by Grok. Commit `3a96e2b623a5fa3358dd188e8dfca4f856f956a1`. The JSON was built in python.
- **Duration:** The video tool can make 8–10 s in one take. Its declared range is 1–15 s. Each of the 3 generations requested 9 s and came back as one continuous clip of 9.041667 s, 217 frames, 24 fps, 848×480. Nothing was stitched, so there are no join cuts. 15 s was not generated, so the longest clip actually produced here is 9.04 s.
- **Generations used:** 3 (take 1, take 2, take 3). All used the locked turnaround as the reference image, 480p, 16:9.
- **Result:** **0 / 3 PASS, 3 / 3 FAIL.** The request says to commit takes that show a real multi-punch exchange even if imperfect, and to mark each fault honestly. All three are real multi-punch exchanges, so all three are committed, with FAIL in the filename and on every sheet.
- **Main failure, all takes:** every punch is a straight punch. **Hooks and uppercuts collapsed again**, as they did before. No hook and no uppercut appears in any take, so there is no sideways or upward reaction to judge.
- **Committed:** `grok/reference/`, commit `bd16f4cbe95c86fc18891fee1ec371ee4fe69973`. Three MP4s (330–374 KB) and 12 every-frame sheets. Each 217-frame sheet is split into 4 numbered parts (f000–f054, f055–f109, f110–f164, f165–f216), each 110–117 KB, under the 250 KB limit. Each sheet has burned-in frame numbers, the crimson banner "AI REFERENCE - NOT ENGINE OUTPUT - NOT A MEASUREMENT SOURCE", and the take's FAIL label.

## How the audit was done

- Every frame of each take was viewed on head-and-upper-body crops, and contact frames were checked again on enlarged crops. Frame numbers are 0-based, f000–f216, matching the sheets.
- Camera angle uses the same silhouette method as v52/v53: Dark (left) and Shadow (right) are split at the valley between the silhouettes, S = Shadow height / Dark height, and θ = atan2(ΔX, ΔZ), where 90° is side-on. θ is sampled every 12 frames. It is unreliable when a fighter bends, because bending shortens the silhouette.
- Cuts were checked by frame-to-frame difference. No spike above 4× the median in any take (take 1 max 9.06 vs median 2.73; take 2 max 6.18 vs median 3.36; take 3 max 4.95 vs median 3.18). No cut was seen by eye either.
- Lead vs rear hand cannot be told apart reliably from these side views, so straight punches are listed as straight (jab or cross), not assigned to a hand.
- All three clips are a stylised, non-gory spar between the two adult characters. No blood, no injury detail.

## Take 1 — FAIL

`ai_ref_not_engine_exchange_v55_take1_FAIL.mp4` + `_sheet_part1` … `part4`.

Camera: side-on. θ about 82.5–90.0°, median 86.8°. Both full bodies, boots on the floor, floor line visible. Locked tripod: Dark silhouette height stays 410–420 px, so no zoom. No drift seen.

| # | Who | Type | Frames | Contact on the head | Shadow's head reaction | Matches type? | Fist closed |
|---|---|---|---|---|---|---|---|
| 1 | Dark | straight | f021–f029 | Y, about f023–f027 | small, head stays mostly upright | weak | Y |
| 2 | Dark | straight | f047–f053 | Y, about f049–f052 | small, no clear snap back | weak | Y |
| 3 | Dark | straight | f071–f078 | Y, about f073–f076 | small | weak | Y |
| 4 | Dark | straight | f097–f104 | Y, about f100–f103 | small | weak | Y |
| 5 | Dark | straight | f125–f129 | Y, about f125–f127 | small | weak | Y |
| 6 | Dark | straight | f146–f152 | Y, about f147–f150 | small | weak | Y |
| 7 | Dark | straight | f182–f188 | Y, about f183–f187 | small | weak | Y |
| 8 | Dark | straight | f206–f214 | Y, about f208–f213 | small | weak | Y |

- **Dark punches:** 8 straight, 0 hooks, 0 uppercuts. Under the 10 required.
- **Shadow counter-punches:** this is a trade, not Shadow absorbing. Shadow throws straight punches at Dark around f035–f042, f058–f065, f084–f091, f097, f109–f114, f120–f124, f133–f137, f167–f173 and f192–f196. That breaks "no counter-punching". Shadow stays standing.
- **Dark's head between punches:** mostly still, upright profile, only small shifts. Not constant slips, bobs or weaves.
- **Artifacts:** no cut, no kick, no impact flash, no obvious morphing. The exchange alternates in a regular rhythm.

## Take 2 — FAIL

`ai_ref_not_engine_exchange_v55_take2_FAIL.mp4` + `_sheet_part1` … `part4`.

Camera: side-on profiles. θ on standing frames about 77–90°, median 82.4°. The f144 reading of 42.9° is not a camera change: Shadow is bent over, so her silhouette is short. Framing is tight: the boots reach the bottom edge, with little floor below them.

| # | Who | Type | Frames | Contact on the head | Shadow's head reaction | Matches type? | Fist closed |
|---|---|---|---|---|---|---|---|
| 1 | Dark | straight | f008–f016 | N, fist stops short of the face (gap at f010–f013) | Shadow then ducks forward, f017–f023 | no | Y |
| 2 | Dark | straight | f025–f031 | Y, on the lowered head while Shadow is bent | head already down | no | Y |
| 3 | Dark | straight | f042–f048 | Y, about f044–f047 | small backward tilt | partly | Y |
| 4 | Dark | straight | f088–f095 | Y, about f090–f093 | head tilts back | partly | Y |
| 5 | Dark | straight | f134–f140 | Y, about f136–f139 | head goes back | partly | Y |
| 6 | Dark | downward reach, not a clean punch | f150–f154 | Y, hand on the bent head | Shadow bent forward | no | Y |
| 7 | Dark | straight | f157–f166 | Y, about f160–f164 | head goes back | partly | Y |
| 8 | Dark | straight | f183–f190 | Y, about f185–f188 | head tilts back | partly | Y |

- **Dark punches:** 7 clear straight punches, plus one downward reach while Shadow is bent. 0 hooks, 0 uppercuts. Under 10 even if the reach is counted.
- **Shadow:** does not counter-punch, but ducks, bends forward and crouches. Both lean in close, heads together, around f060–f071 and again around f141–f155. That is not standing and absorbing.
- **Dark's head:** moves when she crouches with Shadow, but not as constant slips, bobs or weaves between punches.
- **Artifacts:** no cut, no kick, no flash, no obvious morphing. Crouches and the clinch-like lean are the faults.

## Take 3 — FAIL

`ai_ref_not_engine_exchange_v55_take3_FAIL.mp4` + `_sheet_part1` … `part4`.

Camera: **not side-on.** Both faces and chests are turned toward the camera, a three-quarter view. Silhouette θ about 63–88°, median 75°. Full bodies, boots and floor shadows visible. No cut.

| # | Who | Type | Frames | Contact on the head | Shadow's head reaction | Matches type? | Fist closed |
|---|---|---|---|---|---|---|---|
| 1 | Dark | straight | f016–f022 | Y, about f017–f021 | small | weak | Y |
| 2 | Dark | straight | f028–f034 | Y, about f030–f033 | small | weak | Y |
| 3 | Dark | straight | f047–f053 | Y, about f048–f052 | small | weak | Y |
| 4 | Dark | straight | f090–f095 | Y, about f091–f094 | small | weak | Y |
| 5 | Dark | straight | f110–f116 | Y, about f112–f115 | small | weak | Y |
| 6 | Dark | straight | f124–f130 | Y, about f126–f129 | small | weak | Y |
| 7 | Dark | straight | f143–f147 | Y, about f144–f146 | small | weak | Y |
| 8 | Dark | straight | f157–f165 | Y, about f160–f164 | small | weak | Y |
| 9 | Dark | straight | f180–f186 | Y, about f182–f185 | small | weak | Y |
| 10 | Dark | straight | f192–f198 | Y, about f194–f197 | small | weak | Y |
| 11 | Dark | straight | f203–f207 | Y, about f204–f206 | small | weak | Y |

- **Dark punches:** 11 straight, 0 hooks, 0 uppercuts. This is the only take with 10 or more punches, and the contacts land.
- **Shadow:** does not counter-punch and stays standing. Her head barely reacts; no clear straight-back snap.
- **Dark's head between punches:** mostly still in guard. Not constant head movement.
- **Artifacts:** long guard holds, notably about f054–f089. No cut, no kick, no flash, no obvious morphing. Camera angle is the main shot fault.

## Verdict

None of the three is the requested exchange: 10+ punches mixing jabs, crosses, hooks and uppercuts, constant head movement, every punch connecting, and Shadow reacting by punch type. The 9 s single take works, and straight punches can connect repeatedly. Hooks and uppercuts did not appear, and Dark's head does not keep moving. These clips are reference only, for Neco's own first assessment.

FINAL
