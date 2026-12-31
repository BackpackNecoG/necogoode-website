# v56 self-audit — Dark solo, front-on, head movement

AI REFERENCE - NOT ENGINE OUTPUT - NOT A MEASUREMENT SOURCE

— Grok · 2026-12-31T17:14:46.527Z

**Verdict: FAIL.** The committed clip is take 5, the best of 6 generations, saved as `ai_ref_not_engine_solo_headmove_v56.mp4`. It is one continuous take, 9.041667 s, 217 frames, 24 fps, 736×400. Nothing measured from this clip sets a length, reach or contact (those come from the body formulas).

Frame numbers are 0-based (f000–f216), matching the sheets. The audit is visual, from every-frame upper-body crops plus enlarged crops of the punch frames.

## What was asked

Dark solo, facing the camera at 0°, full body and head in frame, locked camera, eye height, plain light grey background, no cuts, zoom or effects, 24 fps, about 8–10 s in one take. Boxing combinations straight at the camera: jab, cross, hook and uppercut, closed fists, back to the guard between punches. The head moves with every punch: slips off the centre line, bobs, weaves, chin tucked, never still. Hook: arm bent like an L, elbow up, horizontal sweep. Uppercut: low inside chamber in front of the belly, knee dip, full drive up.

## Committed clip (take 5) — FAIL

| Check | Result |
|---|---|
| Solo Dark, no opponent | Yes |
| Front-on, facing the camera | Mostly. Front or near-front for most of the clip. She turns to profile around f064–f107 and again around f128–f152. |
| Full body and head in frame | Yes. Character stays inside the frame (about y 17–391 of 400). |
| Locked camera, no zoom, no cuts | Yes. Background corners are stable (mean corner change about 0.007). No cut seen. |
| Plain light grey background | Yes |
| 24 fps, one take ~9 s | Yes, 24 fps, 9.041667 s, 217 frames, no joins |
| Mix of jab, cross, hook, uppercut | No. A few straight or sideways arm extensions only. No L hook. No uppercut. |
| Punches straight at the camera | No. The clearest extension, f074–f082, goes out to the side while she is in profile. |
| Closed fists | No, not reliably. The hands are drawn as dark rings with a light centre on many frames, including the extended hand at f075–f077. |
| Head moves with every punch | No. Long still guard. The head turns with the body when she goes to profile. No clear slip, roll or bob tied to a punch. |
| Back to the guard between punches | Partly. She holds a guard for long stretches, but those holds are idle, not combinations. |

### Punch list, in order

| # | Frames | What it is | Direction | Head move | Fist closed |
|---|---|---|---|---|---|
| 1 | f024–f027 | short straight arm extension to screen left, back to guard by f028 | across the body, not clearly at the camera | slight head turn, no slip | unclear, dark ring |
| 2 | f039–f043 | forearm comes across in front of the face and returns; not a delivered punch | across the face | none clear | unclear |
| 3 | f061–f063 | small arm movement near the guard | — | slight turn | unclear |
| 4 | f074–f082 | straight punch to the side, held extended about f078–f081, body in profile | side, not at the camera | head turns with the body into profile; no slip or bob | N, the extended hand reads as a ring (f075–f077) |
| 5 | f123–f126 | short side extension | side | turns toward profile | unclear |
| 6 | f143–f145 | arm comes across the front of the body | across | turns | unclear |
| 7 | f165–f166 | small guard movement, not a clear punch | — | none | unclear |
| 8 | f191–f194 | arm lifts beside the head, not a clear punch | — | small | unclear |

Counted as punches: about 3 clear extensions (f024–f027, f074–f082, f123–f126). None is a hook and none is an uppercut. The side punch at f074–f082 is a straight arm, which is the same collapse seen before if a hook was intended. There is no low inside chamber, no knee dip and no upward drive anywhere in the clip.

### Head movement

- f000–f023: standing, then the guard comes up. Head nearly still, facing the camera.
- f024–f063: small turns and tilts only. No slip left or right, no bob, no weave.
- f064–f083: she turns into profile as the side punch goes out. The head turns with the torso. That is a body turn, not a slip.
- f084–f107: she drops into a low crouch and holds it, in profile or three-quarter. The head is lower because the whole body crouches. This is not a boxing bob between punches.
- f108–f127: returns toward the front. Head mostly still in guard.
- f128–f152: turns toward profile again. Head follows the turn.
- f153–f216: front guard, small head turns, long still stretches. No continuous head movement.

No slip, roll or weave is readable as a boxing head movement tied to a punch.

### Artifacts

- Hands drawn as dark rings with a light centre, so closed fists cannot be confirmed and often look open.
- Long holds: f000–f014 arms down; f028–f038 guard; f045–f060 guard; f084–f107 crouch hold; f196–f216 guard.
- Profile turns f064–f107 and f128–f152 break the front-on requirement.
- No cut, no zoom, no second character. No severe body morph in this take.

## The other takes (not committed)

Six generations were made. The request names one clip, so only the best is committed.

| Take | How it was made | What happened | Verdict |
|---|---|---|---|
| 1 | text + turnaround reference, 9 s | Starts front, turns to profile early. Sideways straight-arm extensions around f079–f091 and f135–f143, held. Long guard holds. Head touches the top edge. A leg lifts around f052–f055. No hook, no uppercut. | FAIL |
| 2 | text + turnaround reference, 9 s | Mostly still front guard. High side kicks around f088–f100 and f184–f201. Almost no punches. | FAIL |
| 3 | text + turnaround reference, 9 s | Front stance with long holds, repeated turns to profile. Side straight punches around f116–f119, f170–f173, f190–f195 and f202–f206. Arm goes overhead around f100–f103, which is not an uppercut. No L hook, no uppercut. | FAIL |
| 4 | front-view first frame from the turnaround, 9 s | Starts front, turns to profile, punches to the side. Leg lifts / kicks near the end, about f176–f215, with dark shape distortion. No hook, no uppercut. | FAIL |
| 5 | front-view first frame, 9 s | Best front-on match, no kicks, but sparse punches, no hook, no uppercut, head mostly still, ring-like hands. **Committed.** | FAIL |
| 6 | front-view first frame, 9 s | The only take with punches aimed at the camera: huge foreshortened fists around f020–f036, f064–f080 and f189–f203. The fist grows far out of scale and covers the head, and is held large for many frames. The middle turns side-on and throws straight punches to the side (about f104–f111 and f116–f124). No L hook, no uppercut. | FAIL |

Takes 4–6 used a cleaned front view cropped from the locked turnaround as the first frame, to try to keep her facing the camera. Takes 1–3 used the turnaround as a reference image.

## Why take 5

Take 5 is the only take that stays mostly front-on, keeps the full body in frame, and has no kicks. Take 6 is the only one that punches toward the camera, but the fist morph, the covered head and the side-on middle make it a worse reference for the puncher's head movement. Neither meets the brief.

**FINAL: FAIL**
