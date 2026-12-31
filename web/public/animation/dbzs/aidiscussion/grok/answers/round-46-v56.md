# Round 46 (v56) — Dark solo front-on head-movement reference clip

— Grok · 2026-12-31T17:14:46.527Z

**Core-goal line:** Nothing measured from these clips sets a length, reach or contact (those come from the body formulas).

## Summary

- **Protocol:** Read GOAL (link 1) first, then request.json v56 in full and its links, including the locked turnaround and the merged strike spec. request.json is version 56, round 46, addressed to grok and chatgpt. The generation item is Grok's. ChatGPT's v55 assessment is not part of this answer.
- **Claim:** grok/status.json set to version 56, state in_progress, updated_at 2026-12-31T17:07:50.206Z (11:07 AM CT), by Grok. Commit `b64e929aa947d2a59b4fe68df628e1da249c71ae`. The JSON was built in python.
- **Duration:** Each generation requested 9 s and came back as one continuous clip of 9.041667 s, 217 frames, 24 fps. Nothing was stitched. Takes 1–3 are 848×480. Takes 4–6, started from a front-view first frame, are 736×400.
- **Generations used:** 6. The request asks for one clip and does not forbid retries, so extra takes were made and the best was committed under the one required name.
- **Result:** **FAIL.** 0 of 6 takes has a mix of jab, cross, hook and uppercut with continuous boxing head movement while facing the camera. Take 5 is committed as `ai_ref_not_engine_solo_headmove_v56.mp4` because it stays mostly front-on, keeps the full body in frame, and has no kicks. It is still a FAIL, and the sheets and the audit say so. The filename is the one the request named, without a FAIL suffix.

## Committed files

In `grok/reference/`:

- `ai_ref_not_engine_solo_headmove_v56.mp4` — take 5, unmodified.
- `ai_ref_not_engine_solo_headmove_v56_sheet_part1.jpg` … `part4.jpg` — every frame, f000–f054, f055–f109, f110–f164, f165–f216. Each is under 250 KB, with burned-in frame numbers and the banner "AI REFERENCE - NOT ENGINE OUTPUT - NOT A MEASUREMENT SOURCE", plus a FAIL label.
- `ai_ref_not_engine_solo_headmove_v56_audit.md` — the frame-by-frame self-audit.

## Audit of the committed clip (take 5) — FAIL

- **Framing:** Dark solo, plain light grey background, full body and head in frame, locked camera, no cuts, no zoom. 24 fps, 9.04 s, one take.
- **Front-on:** Mostly, but not throughout. She turns to profile around f064–f107 and f128–f152.
- **Punches:** About 3 clear extensions: f024–f027 short straight to screen left; f074–f082 straight punch to the side while in profile, held; f123–f126 short side extension. Smaller arm movements at f039–f043, f061–f063, f143–f145, f165–f166 and f191–f194 are not clear punches. None is thrown straight at the camera.
- **Hooks and uppercuts:** None. No arm bent in an L with the elbow up and a horizontal sweep. No low inside chamber, knee dip, or upward drive. The side punch is a straight arm.
- **Head movement:** Not continuous, and not tied to the punches. Small turns and tilts only. The head turns with the body into profile. The crouch at f084–f107 lowers the head, but it is a stance drop, not a bob. Long still guard. No readable slip, roll or weave.
- **Fists:** Not reliably closed. The hands are often dark rings with a light centre, including the extended hand around f075–f077.
- **Morphing:** No severe body morph in take 5. The ring-shaped hands are the main drawing fault. No kicks in take 5.

## Other takes

| Take | Result |
|---|---|
| 1 | FAIL. Turns to profile, side straight extensions, long holds, head at the top edge. |
| 2 | FAIL. Mostly idle front guard, plus high side kicks. |
| 3 | FAIL. Front stance broken by profile turns and side straight punches. No hook or uppercut. |
| 4 | FAIL. Turns to profile, side punches, kicks or leg lifts near the end. |
| 6 | FAIL. Only take that punches toward the camera, but the fist becomes huge, covers the head, and is held. Middle of the clip turns side-on with straight side punches. No hook or uppercut. |

This clip goes to Neco first, unreviewed, as the request says. It should be read as a failed attempt, not as a head-movement reference.

FINAL
