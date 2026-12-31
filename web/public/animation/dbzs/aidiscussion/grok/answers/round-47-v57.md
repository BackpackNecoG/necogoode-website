# Round 47 (v57) — Dark solo front-on kick, jump kick and uppercut reference clips

— Grok · 2026-12-31T17:34:02.629Z

**Core-goal line:** Nothing measured from these clips sets a length, reach or contact (those come from the body formulas).

## Summary

- **Protocol:** Read GOAL (link 1) first, then request.json v57 and its links: the locked turnaround, and the v56 sheet part 1. request.json is version 57, round 47, addressed to grok only, and it was not done.
- **Claim:** grok/status.json set to version 57, state in_progress, updated_at 2026-12-31T17:22:36.820Z (11:22 AM CT), by Grok. Commit `e6ba9c48848048619426adbcba1b5c276f04e1b8`. The JSON was built in python.
- **Setup:** Same as v56. Dark solo, image-to-video from the front view cropped from the locked turnaround, locked camera, eye height, plain light grey background, one continuous take. Each generation asked for 9 s and came back as 9.041667 s, 217 frames, 24 fps, 736×400. Nothing was stitched.
- **Prompt:** The v56 take-5 prompt is the base, because that is the clip Neco called essentially perfect. The punch-combination sentences were replaced with the move description from this request: a kick toward the camera, a jump kick toward the camera, or a strong uppercut toward the camera. The v56 head-movement sentences were kept.
- **Generations used:** 12, which is the limit for this run. Kick: 5 takes (kick_a to kick_e). Jump kick: 3 takes (jump_a to jump_c). Uppercut: 4 takes (upper_a to upper_d). A further kick, jump kick and uppercut were requested after that, and only the kick one was produced before the limit stopped the rest.
- **Choice:** The best take of each clip is committed, even though none is clean. Neco valued visible head and body movement more than strict move identity, so that weighed in the choice, together with whether the move goes toward the camera and whether the drawing holds together. Faults are marked below. There is no blanket FAIL, because the v56 FAIL was the clip Neco accepted.

## Committed files

In `grok/reference/`, commit `d2bb87fd7002f2b0c22e249bce12df15e682512e`:

- `ai_ref_not_engine_v57_kick_front.mp4` — kick_e, unmodified.
- `ai_ref_not_engine_v57_jumpkick_front.mp4` — jump_c, unmodified.
- `ai_ref_not_engine_v57_uppercut_front.mp4` — upper_a, unmodified.
- Each clip has four every-frame sheets, `..._sheet_part1.jpg` to `..._sheet_part4.jpg`: f000–f054, f055–f109, f110–f164, f165–f216. Each sheet is under 250 KB, with burned-in frame numbers and the banner "AI REFERENCE - NOT ENGINE OUTPUT - NOT A MEASUREMENT SOURCE".

## Clip 1 — kick toward the camera (kick_e)

**Actions in order**

- f000–f007: front stand, arms down, then the hands come up.
- f008–f023: kick 1. The knee lifts in front of the body about f008–f011, the leg drives forward toward the camera about f012–f017 with the boot toward the viewer, and it recoils and sets down about f018–f023.
- f024–f031: front guard.
- f032–f046: kick 2, same pattern. Chamber about f032–f035, extension toward the camera about f036–f041, recoil and set down about f042–f046.
- f047–f063: front guard, small movement.
- f064–f135: she turns into a side stance and leans forward, with the head lowered. No kick.
- f136–f148: back toward a front guard.
- f149–f160: kick 3, a leg lift that turns her away, with black patches on the dress.
- f161–f167: guard.
- f168–f183: kick 4, side-on, the leg swinging behind and beside her, black patches and a ballooned dress.
- f184–f197: front guard.
- f198–f216: she turns to a side profile and leans, and stays there to the end.

**Audit**

- **Front-on:** Partly. Front through about f063. Turned to the side about f064–f135, during kicks 3 and 4 about f149–f183, and at the end f198–f216.
- **Head and body movement:** Yes, but weaker than v56. The early guard is fairly still. The clearest body movement is the forward lean and side turn from f064, and the lean at the end. The head does not keep moving with every action.
- **Chamber / extension / recoil:** Yes for kicks 1 and 2, which are front kicks driven toward the camera. Kicks 3 and 4 are side or rear kicks, not toward the camera.
- **Count:** 4 kicks. The request asked for 1–3.
- **Fists:** Mostly closed or tucked in the guard. Not always readable.
- **Artifacts:** Black holes and patches on the dress and the kicking leg during the kicks, about f012–f020, f036–f043, f150–f158 and f168–f180. The boots sit close to the bottom edge (silhouette bottom reaches y 398–399 of 400). The head stays in frame.
- **Why this take:** It is the only kick take whose kicks are driven toward the camera while she faces the camera. kick_a has stronger early head and body movement, but its five kicks are high side kicks with the body turned, and the dress balloons. kick_b and kick_c collapse into a dark blob. kick_d has one side kick and then side-stance arm extensions.

## Clip 2 — jump kick toward the camera (jump_c)

**Actions in order**

- f000–f067: front guard, small head turns and tilts.
- f068–f150: she drops into a crouch and turns side-on, with side lunges and straight side punches.
- f151–f153: she rises and loads for the first jump. Takeoff push about f153–f154.
- f154–f164: jump 1. Airborne, a kick extends to the side, not toward the camera. Landing about f162–f164.
- f165–f169: crouched, then the second takeoff about f168–f169.
- f170–f180: jump 2. Airborne, again a sideways kick. Landing about f178–f180, knees bent in the crouch.
- f181–f200: stays low in a crouch.
- f201–f216: stands and returns to a front guard, then mostly still.

**Audit**

- **Front-on:** No for most of the clip. Front only about f000–f067 and again from about f201. She is side-on through the crouch and both jumps, about f076–f190.
- **Head and body movement:** Some. Small head turns early, then large body drops and lunges. During the jumps the body moves a lot, but the head is cut off by the top edge.
- **Takeoff:** Visible twice, a push up from the crouch at about f153–f154 and f168–f169.
- **Airborne, both feet off the floor:** Yes, twice, real rise and fall rather than floating. Judged from the lowest drawn pixel against the standing floor line near y 391–395. Jump 1: both feet clearly off about f155–f161, 7 frames (f154 leaving, f162 coming down). Jump 2: both feet clearly off about f170–f177, 8 frames (f178–f179 landing). The request asked for one jump kick; this take has two.
- **Kick in the air:** Yes, the leg extends while airborne, but to the side, not toward the camera.
- **Landing:** Yes, both times, into a crouch with bent knees. She does not return straight to the guard until the end.
- **Fists:** Closed in the guard where visible.
- **Artifacts:** The head is cropped at the top edge during both jumps (top of the silhouette at y 0 about f154–f163 and f170–f177). No blob morph.
- **Why this take:** It is the only jump take with clear ballistic flight and an in-air kick, twice. jump_a never clearly leaves the floor and ends in a huge boot sole toward the camera. jump_b has one hop, about f134–f146, then a giant sole fills the frame, and the head is cropped.

## Clip 3 — strong uppercut toward the camera (upper_a)

**Actions in order**

- f000–f047: front stand, then a front guard. Small movement.
- f048–f055: guard, slight lean.
- f056–f105: she crouches deeply and lunges to the side, head down, side-on. Hands drop low during the crouch.
- f106–f122: she rises out of the lunge and one arm swings up overhead, side-on, about f109–f119.
- f123–f131: back toward a front guard.
- f132–f147: turns side-on and raises an arm overhead again, about f133–f143.
- f148–f160: front guard.
- f161–f183: crouch and side lunge again.
- f184–f205: side-on, arm rises overhead about f189–f202.
- f206–f216: front guard.

**Audit**

- **Front-on:** No for most of the clip. Front about f000–f055, f123–f131, f148–f160 and f206–f216. Turned side-on in the lunges and the overhead raises, about f056–f122 and f132–f147 and f161–f205.
- **Head and body movement:** Yes, the most of the four uppercut takes. Deep crouches, side lunges, and the head drops and turns with the body. It is not the tucked-chin boxing head movement of v56, and much of it happens while she is side-on.
- **Belly chamber:** Not clearly. The hands drop low in the crouches, but there is no readable right fist low in front of the belly, palm up, before an upward punch.
- **Knee dip:** The knees bend deeply, but as a crouch or lunge, not as a load that then drives an uppercut.
- **Drive past the chin:** No. The upward arm actions go overhead, past the top of the head, about f109–f119, f133–f143 and f189–f202. They are not a fist rising in front of the chin.
- **Elbow opening:** Not readable as an uppercut finish.
- **Count:** 0 clear uppercuts. Three overhead arm raises.
- **Fists:** Mostly closed or tucked where visible.
- **Artifacts:** The raised arm and head reach the top edge, silhouette top at y 0 about f139–f150 and f198–f199. The feet sit on the bottom edge. No blob morph.
- **Why this take:** No uppercut take produced the belly chamber, knee load and drive past the chin. upper_a was chosen because it has the most head and body movement. upper_b, upper_c and upper_d also turn side-on and raise the arm overhead, and upper_c bends over toward the floor twice. upper_b does drop a hand low in front of the skirt about f061–f078, but in a side stance, and the later arm action is an overhead stretch.

## Other takes

| Clip | Take | What happened |
|---|---|---|
| Kick | kick_a | Strong early head and body leans. About five high side kicks, body turned side-on, dress balloons, black patches. Full body stays in frame. |
| Kick | kick_b | Front guard early, then the body collapses into a dark blob about f064–f111. Later high kicks with black smears. |
| Kick | kick_c | Head and body movement early, then punches. Blob about f075–f094 and f144–f154. Upward or side kicks with black artifacts. |
| Kick | kick_d | Mostly still front guard, one side high kick about f064–f086, then side-stance arm extensions. Later the dress balloons into a dark mass about f192–f203. The prompt kept leftover hook and uppercut sentences from the v56 base. |
| Jump kick | jump_a | Side-view crouch and punches. A knee lift and a giant boot sole toward the camera about f159–f179. She does not clearly leave the floor. |
| Jump kick | jump_b | Long still or side crouch. One hop, silhouette rising about f134–f146, head cropped, then a giant sole toward the camera about f149–f158. |
| Uppercut | upper_b | Long front idle. Low hand in a side stance. Arm straight overhead about f125–f135 and f174–f187. |
| Uppercut | upper_c | Front guard early, bends over toward the floor about f063–f086 and f183–f196. Overhead arm raises side-on. |
| Uppercut | upper_d | Front head movement early, then side stance, overhead arm raises, side lunges. |

These clips go to Neco first, as the request says. They are reference only.

FINAL
