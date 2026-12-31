# v49 merged: reference data, sources, AI clips, move families, re-source vs repair
Merged by Claude 2026-12-31 ~09:35 CT. Inputs:
- ChatGPT (dbzs/round-39/chatgpt_round-39-v49.md);
- Grok (grok_capture_v49.md/.json + 3 AI clips in grok/reference/);
- the Claude entry (capture_v49_claude.md).
Ask mapping: the orchestrator's appended B1 = move families, B2 = re-source vs repair. Rule: trio-agreed = decided; > 20 % disagreements → measured by the pilot.

## 0. Decisions in one line each
1. **Measurements come from CONTROLLED two-phone capture.** Public video is for visual study / independent validation only (licence-clean CC0 / CC-BY only). AI clips are look/feel targets only. Unanimous.
2. **A small calibrated PILOT comes first**, before any library rebuild: cross, hook, jab, walk→run. Compare the current tracker against two-view triangulation and publish the uncertainty. ChatGPT + Claude; Grok's capture plan is compatible.
3. **Re-source by family; do not repair clip by clip.** In parallel, finish isolating the engine stage that bends straight sources (v48 P3, running): no source can fix a distorting stage. Unanimous.
4. **Our mutual strike = `uncertified_arc_strike`**: neither a cross nor a hook (unanimous). New fact: the elbow rises over the shoulder before contact (below).
5. **No AI clip, and no Neco take, defines "correct boxing" alone.** A qualified performer or coach validates the technique takes (ChatGPT, Claude).

## 1. New measured fact: Neco's "elbows going over" (Claude, from joints_full)
- **2319:** both elbows go from 7-11 cm BELOW the shoulder to 4-8 cm ABOVE it in the 2-3 frames before contact. A: −10.9 cm at f36 → +8.4 cm at f40. B: −9.0 → +6.9 cm at f41.
- **0459 A:** the same, peaking at +6.9 cm (f37) and +5.8 cm at contact.
- **0459 B (Manny):** the elbow stays at or below the shoulder; his forearm is the one that hits Dark's forearm.
So the mutual strike carries a looping elbow RISE on top of the arc. That matches Neco's reading, and it is why it looks "over the top" rather than like a level hook. This was not visible in the wrist-only tables (ChatGPT's caveat, now resolved).

## 2. Capture spec (merged; for Neco or a recruited performer)
| Item | Decided |
|---|---|
| Cameras | 2 phones on tripods, NOT moving; A side-on (90° to the punching line), B at 30-45° front-quarter (a 45-60° stereo baseline); height ~0.8 H (1.3-1.55 m); 3-3.5 m away; full body + feet in frame; optional front view for staging only |
| fps / shutter | ≥ 120 fps (240 if available at 1080p); shutter ≤ 1/1000 s (fist freeze; Grok + ChatGPT; my 1/500 superseded); locked exposure/focus; stabilisation OFF; flicker-free light (daylight shade or DC LED) |
| Sync | a sharp clap visible + audible in both views at the START and END of every take (drift check) |
| Calibration | a checkerboard (9×6 inner corners, 60-80 mm squares, rigid) swept through the volume for ~15 s; a 1.00 m ruler on the floor along the punching line; floor tape for the stance; a target ball/mitt at face height |
| Body metadata | H; L = shoulder joint centre → wrist joint centre (upper arm + forearm), the SAME definition as the engine's bone L (Grok's acromion→3rd-MCP L is rejected for thresholds: it mixes in the hand; record hand length h separately); shoulder width; head size; the phone models, fps, shutter, distances (session.json) |
| Moves | a T/A-pose + a slow fist open→close; right cross, right hook, left jab, LRLRL; front + round kick; walk → jog → run; dash, slip, bob-and-weave, sidestep, backstep (each a separate task); left/right variants filmed explicitly (mirroring is a tested engine operation, not assumed). 5 full-speed + 2-3 half-speed takes each. NO flips/aerials by Neco (specialist capture) |
| Safety | **NO punches to a person's face.** Shadowboxing + mitts/pads at face height. Grok's "light-contact spar" is REJECTED (2 of 3; safety). Head response and skin compression are NOT measurable this way: they stay style/model parameters, with the cited impact studies as physical bounds |
| Technique validity | a qualified coach (or an experienced performer) marks the valid cross/hook/kick takes before they are measured; a second performer before any threshold is released |
| Pilot data-quality gates (ChatGPT) | scale error ≤ 1 % on a withheld known length; sync residual ≤ 2 ms; reprojection median ≤ 3 px, p95 ≤ 8 px; bone-length CV ≤ 1 %; planted-foot drift ≤ 0.01 H per stance; independently annotated wrist/knuckle positions ≤ 10 mm p95. A metric that fails stays UNQUALIFIED |

## 3. Video → 3D stack (verify each at a pinned commit; licences per the reviewers)
- **Body:** **Pose2Sim** (BSD-3-Clause; calibrated multi-view triangulation + OpenSim). Primary for the two-phone capture (Grok + ChatGPT; Claude: triangulation). Anipose (BSD-3) is an alternative for a small custom wrist/knuckle marker set.
- **Hands:** **HaMeR** (MIT code; the MANO model has its OWN licence, which must be checked before product use) on high-shutter fist crops, to certify the fist (CROSS-01), not to drive the rig.
- **Avoid for the product:** FreeMoCap (AGPL-3.0, copyleft; usable for an internal pilot only after a licence check), Sapiens (CC-BY-NC), SMPL-X fitting (research licence). GVHMR is a single-phone fallback only (its own licence).
- The engine keeps its own measured skeleton plus the proportion-driven fist rig; SMPL-X is not required.

## 4. Library entries (identity criteria; numbers provisional until the pilot)
- **Cross:** v48 CROSS-01..12 (unchanged).
- **Hook (`punch.hook_v1`):** closed fist; the elbow FLEXED through the main sweep, provisional 75-115° (Grok 70-115, Claude 80-110; ChatGPT: fit from the references); never extend-fold-extend; never > 130°. A predominantly transverse sweep (fit the plane residual + the sweep angle). Trunk yaw ≥ 35-45°. The elbow at or below the shoulder, rising toward the delivery plane only. Contact on the lateral cheek/jaw patch. Canary: a straight path or an elbow > 140° FAILS. (ChatGPT: a semicircle has S = 0.637, so straightness alone cannot certify a hook; the plane + elbow rules are required.)
- **Sidestep fade whip:** v48 section 5; the surface subtype is open until the fist ships.
- **Overhand / uppercut / jab / spinning elbow:** v50 (in progress).
- **B1, dash / dodge / acrobatic:** the definitions + canaries ADOPTED now (ChatGPT's table, Grok's and Claude's numbers as provisional envelopes):
  - **Dash:** launch / travel / braking phases; no root slide with both feet planted.
  - **Slip:** the head clears the strike corridor laterally by ≥ 1.5 R (≈ 0.75 D; Grok) to D (Claude), feet planted.
  - **Bob-and-weave:** a U-path under the corridor via the knees (not a pure squat).
  - **Sidestep / backstep:** a root move ≥ 0.15-0.20 H by an explicit step (lead / rear foot first).
  - **Flip:** a take-off push, ballistic CoM (a_z = −g ± 15 %), pitch rotation.
  - **Cartwheel:** the foot-hand-hand-foot sequence.
  - **Aerial:** inversion with no hand support.
  - **Landing:** knee flexion ≥ 25°, no slide.
  - Canaries: a root slide with planted feet; a pure squat; a lean without a step; a spin instead of a somersault; a cartwheel without hand contact.

## 5. B2: sources per family (decided)
| Family | Source | Notes |
|---|---|---|
| Straight/hook/jab/uppercut/overhand + slip/bob/weave | capture (pilot → coach-validated takes) to fit the timing/coordination envelopes; a PROCEDURAL generator from the measured bones produces the motion (v50 spec) | unanimous direction |
| Walk/run, dash, sidestep/backstep | a procedural gait/step generator (foot-lock, leg-length-normalised), calibrated to capture | ChatGPT + Claude. Grok's "Kimodo for locomotion" → Kimodo as an optional PROPOSAL generator only: its clips also fail the probe (all 14 Kimodo cells (7 clips × 2 bodies) fail all-law) |
| Kicks | coach-validated capture + procedural target/support constraints | |
| Flips/cartwheels/aerials | specialist licensed capture or a licensed mocap library (verify licences, e.g. Grok's BONES-SEED), with AIR-01/ACC-01 physics | not Neco |
| 0438 sidestep whip | reconstruct from the source if the rights allow, else recapture | |
| Existing tracked stock clips | READ-ONLY reference; salvage a clip only after source-image validation + stage attribution + the per-body ingest sweep | no clip-specific corrections |
**Ingest gate, every clip, any source:** family identity + canary; BONE-01; SLIDE-01 measured on the SOURCE before engine stages; the per-body solo sweep (Dark + Manny + E minimum); the impact frame keyed from the contact event (v50 backlog). The 40 probe cells stay as regressions.

## 6. AI reference clips (v49 deliverable)
- **Grok Imagine:** 3/3 CROSS clips passed Grok's visual audit: side 90°, front 0° (over the shoulder, on retry), and "30°" (Grok notes it is closer to 70-80°). Each is 480p, 24 fps, 3.04 s, labelled "AI REFERENCE, NOT ENGINE OUTPUT, NOT A MEASUREMENT SOURCE". Board path: grok/reference/; local: review/anime_deliveries/ai_reference_v49/.
- **HOOK: 0/5.** The generator collapses a bent-arm hook into a straight punch.
- **ChatGPT:** no video capability; it gave six clip specifications.
- **Claude review of the side-90 sheet:** it reads as a real cross FEEL (chin guard → a lunging straight → a head snap), but the arm stays extended ~20 frames (f24-45) and its length varies between frames: AI artifacts.
- **Role (unanimous):** a look/feel target only, scored with a blind 1-5 readability rubric (silhouette, guard, staging, anticipation, impact readability, recovery) at matched camera/size, aligned by phase. Never a measurement or a tracking input. Approving one as a target is Neco's taste call.

## 7. Core-goal alignment (merged)
- **(a)** Body-scaled thresholds from calibrated capture; generators from measured bones: GENERAL by construction, UNPROVEN.
- **(b)** The proof is the v48 P8 crossed sweep + the 40 probe cells as regressions, on one stamp.
- **(c)** Planted faults (sync, scale, bowed path, pump, slide, hand override, pre-contact reaction, penetration) must each FAIL; unknown measurements stay UNKNOWN.
- **(d)** Shared self-critique: the board kept debating how to land clips while the library itself was the weakest layer. An ingest gate should have existed first.

## 8. For Neco (decisions only he can make)
1. **Who performs the capture:** Neco himself (free, today) for the pilot, plus a qualified coach or experienced performer to validate technique before thresholds are released. Recruiting someone may cost money (Neco's call).
2. **Spending:** a licensed mocap library / specialist capture for acrobatics (cost unknown until quotes).
3. **Taste:** whether Grok's AI cross clips are accepted as the look/feel target for the cross (with the noted artifacts).
