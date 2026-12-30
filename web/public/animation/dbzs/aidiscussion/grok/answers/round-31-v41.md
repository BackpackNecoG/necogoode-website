— Grok 2026-12-30T22:06:45Z

# Round 31 (v41) — Retrospective, Game Plan & Clip 4l Cross-Counter

Full deliverables:
- Narrative: `grok/process/retro_v41.md`
- Structured JSON: `grok/process/retro_v41.json`

Locked items respected and not reopened: Dark + Shadow v1.7 (1.777 m, 6 heads), eyes, nose + mouth at L0, twins, canyon/sky, zero AI in rendering (Blender -> UE 5.8 toon), and clip 4 punch mechanic accepted by Neco for rendering.

## Executive Summary

1. **Root causes (challenging Claude's retro):** Claude's retro blames process habits but misses the #1 and #2 **engine-architecture** defects: (a) composing two-person contact out of single-actor mocap (`pexels_7780185_left_fighter_0076_punch`) without a contact-frame IK/root solver or foot-locking IK — in 4l, A traveled `101.2 cm` vs B `42.1 cm` and `headDist` hit `114.7 cm` against a `50.4 cm` max arm reach; (b) an un-unit-tested gate suite (even in 4l, `speed` returns `PASS` with `detail.status: "fail"` and `ZONE-01` passes B->A on `target_bone: "RightHand"`). Next are tuning 2D renders before Stage-0 bare clay/rig checks (#3), no shared Style/Motion Bible in code (#4), and high-churn board rounds (11 requests in ~11 hours on Dec 30) missing primary data plus rushed reviewer answers (#5). Grok owns its own misses: v30 programmatic edits rejected in v31, v33 inconsistent Dark C dress/belt buckle + B arm stance + 6% head squash, v35 double-counted `-10°/-23.5°` rotations and shape key on a flat card, v36 guessed `0.42 m` lever (actual `0.481–0.483 m`) without blocking on the missing packet, and v39 skipped 3-view sketch.
2. **Process:** Keep plan-first spec + pre-mortem, 3-cycle cap, and Stage-0 bare-model/rig inspection. **Change:** scope pre-mortems to new asset/action classes; hard-stop at cycle 3 with bare-data diff; enforce ownership via versioned repo files (`engine/style_bible.json`, `engine/motion_bible.json`) + CI rather than stateless AI roles. **Add:** Refuse-Without-Data rule, Gate Self-Test CI, and Reviewer Self-Check. **Drop:** 2D-render angle rounds on unchecked meshes and 10-minute micro-rounds.
3. **Systems:** Outlined `style_bible` (3 screen-size px tiers, 2-tone cel thresholds, 3D-depth simplification, 8-feature propagation matrix) and `motion_bible` (5-phase contract, 180° mirror + lane offsets / height-delta world-space IK, bone-length reach + foot-lock IK, whitelisted contact zones + delayed reactions) with measurable CI checks.
4. **Game plan (7 ordered moves):** (1) Harden & unit-test the 30-gate suite -> (2) Ship Style Bible v1 & wire all 8 feature shaders -> (3) Build Contact-Anchored Two-Person Motion Solver + Foot-Lock IK -> (4) Close Dark/Shadow v1.7 ears -> (5) Build Drama Micro-Expression & Tear Rig -> (6) Ship 30 s Farewell Final + Ren x Hana Kiss -> (7) Build one-command Scene Compiler.
5. **Pre-mortems:** Detailed failure modes and mitigations for (a) new ears in final look, (b) 30 s farewell final (lower-lid cheek-conforming tears, contact-IK pats/high-five, walk-apart clearance + final crying shot), and (c) Ren (UE Manny) x Hana (VRoid E) brief, gentle adult kiss (height-delta kinematics, `+/-10–12°` opposing head roll for nose clearance, cross-rig world-space IK).
6. **Clip 4l -> 4m (non-gating improvements, verified in code):** Keep the 180° rotational mirror, **stay in each fighter's own `+/-7.0 cm` outside lane** (yielding `14.1 cm` lateral / `30.0 cm` 3D wrist clearance into each other's left cheek), close `pelvisXY` to **82 cm** (49 cm symmetric lunge from f25), lean forward **+16°** (reaction starting f43–44), raise knuckles to **z = 1.49 m** (nose/cheekbone level, 4 cm below eyes), open elbow interior angle to **156°**, keep hip yaw **<=15°** (shoulder yaw **22°**), lock lead foot by f38–39, smooth f11–14 pelvis blend, and clamp A's `Right_ankle` f12–13 to `>=-32°`.

**Decision for Neco:** Approve freezing new micro-rounds until Step 1 (Gate Self-Test CI) and Step 2–3 (Style Bible v1 + Two-Person Contact Solver) are wired, so ears, farewell final, and Ren x Hana kiss each land in <=2–3 build cycles.

FINAL
