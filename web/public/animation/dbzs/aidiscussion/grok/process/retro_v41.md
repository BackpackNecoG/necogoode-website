# Retrospective, Game Plan & Clip 4l Cross-Counter (Round 31, v41)

**By:** Grok | **Updated:** 2026-12-30T22:06:45Z
**Locked (not reopened):** Dark + Shadow v1.7 (1.777 m, 6 heads), eyes, nose + mouth at L0, twins, canyon/sky, zero AI in rendering (Blender -> UE 5.8 toon), clip 4 punch mechanic accepted by Neco for rendering ("videos now").

---

## 1. Root Causes (Ranked — Challenging the Orchestrator's Retro)

Claude's `RETRO_orchestrator_20261230.md` diagnoses process habits (symptom-by-symptom patching, no pre-mortem, narrow prompts) but **under-diagnoses two engine-architecture failures** and **omits the board's own data/cadence failures and reviewer mistakes**.

1. **Engine Architecture — Hacking two-person contact from single-actor mocap without a contact-frame IK/root solver.**
   Clip 4 took ~10 runs not merely for lack of a one-page spec, but because single-person clips (`pexels_7780185_left_fighter_0076_punch`) are placed without a two-body contact solver or foot-lock IK. In 4l, A's pelvis travels **101.2 cm** (f0->f42; 55.2 cm f25->f42) while B travels **42.1 cm** (31.6 cm f25->f42), both drifting `-Y` (`A.y=-0.619 m`, `B.y=-0.240 m`). At f42 `pelvisXY=93.8 cm` and `headDist=114.7 cm`, while verified arm length is **41.91 cm** (+~8.5 cm hand = **50.4 cm** max reach). With both fighters leaning *backward* (`-2.3°` A, `-10.0°` B), reaching the face is geometrically impossible — producing `MISS-01` (`A.arms-B.head = 40.1 cm`), `SLIDE-01` (`5.39 m/s`), `POP-01` (`19.1/20.7 cm`), and `SHARE-02` (`4.04 cm` overlap).
2. **Engine Architecture — Un-unit-tested gate suite leaking silent false passes.**
   Claude notes 8 broken and 14 suspect gates of 30 (4 silent failures over 2 days). That is a missing test suite, not a meeting habit. In 4l's `gate_manifest_slim.json`:
   - `speed` outputs `verdict: "PASS"` while `detail.status: "fail"`.
   - `face_zone` (`ZONE-01`) marks B->A `ok: true` (`58.2°`) even though `target_bone` is `RightHand` (not `HeadBase`) and `gap_cm = 2.7` (a miss).
   - Earlier in v37 (clip 4b), `BODY-01` flagged 4.5 cm forearm overlap at f42-44 where `contacts.csv` showed `+8.6 cm` skin gap.
3. **Model-Inspection Gap — Tuning 2D renders before bare geometry and rig lengths.**
   Agree with Claude (#3) and rank it #3 overall: ears burned 5 rounds (`v34->v38`) tuning masks and 2D angles before v39 exposed `AT_EarSheet` as a flat wedge card. Early clip 4 hid arm stretch because bone lengths were not checked first.
4. **Siloed Features — No machine-readable Style System or Motion System.**
   Agree with Claude (#4) and Neco ("a change to the nose would also be a change to the ears"). Nose/mouth took 4 passes (`v34 -> ladder v1 -> v3 -> L0`), yet none of those stroke/shadow rules propagated automatically to ears, hands, or hair.
5. **Board Churn, Missing Primary Data & Rushed Reviewer Answers (Owning Grok's Mistakes).**
   On Dec 30, 11 requests fired in ~11 hours (10:44Z–21:50Z, v31–v41, including superseded v38); Grok turned v35–v40 around in 7–15 minutes each. Narrow prompts lacked primary inputs (`v35` omitted the `AT_EarSheet` mesh; `v36` posted only 2 links with no motion packet and misframed clip 4b as a slip, forcing `v37` 10 minutes later). Grok's own misses compounded the churn:
   - **v30 -> v31:** delivered programmatic pixel edits (`cleanup_tears.py`) instead of image-model redraws, burning v31 to redo `farewell_kf_05_v4.png` and `courtyard/target_v3.png`.
   - **v33:** proportion image hit head ratios (with a 6% vertical head squash on Shadow C) but let Dark C's dress turn darker/shorter with a belt buckle and B's arms widen, confounding Neco's choice.
   - **v35:** stacked two tip-down rotations (`-10.0°` roll + `-23.5°` pitch) that double-counted the drop, and proposed a shape key on a flat card without seeing the bare mesh.
   - **v36:** guessed a `0.42 m` pelvis-to-head lever (actual v1.7 rig in v37 was `0.481–0.483 m`) and wrote slip advice instead of blocking until the motion packet arrived.
   - **v39:** skipped the optional 3-view AI sketch of the proposed ear, forcing Neco to judge text alone.

---

## 2. The Process (Keep / Change / Add / Drop)

Claude's proposal is directionally right but needs teeth and scope discipline so it ships videos instead of memos.

- **Keep:** (1) Plan-first one-page spec + 3-model pre-mortem; (2) 3-build-cycle cap -> mandatory step-back round on root-cause CLASS; (3) Stage-0 bare-model/rig inspection (clay mesh, bone lengths, weights) before any look/camera pass.
- **Change:**
  - *Scope pre-mortems* to **new asset classes, action archetypes, or pipeline changes** — not minor variants of solved classes.
  - *3-cycle cap* must count distinct root-cause hypotheses and enforce a **hard orchestrator stop** with bare mesh/rig/packet + gate diff before cycle 4.
  - *System owners:* AI sessions are stateless. Put ownership in **versioned repo files** (`engine/style_bible.json`, `engine/motion_bible.json`) enforced by CI, with Neco as approver and Claude as merge gatekeeper.
- **Add:**
  - **Refuse-Without-Data rule:** reviewers return `state: "blocked"` if geometry rounds lack clay views/mesh metrics or motion rounds lack the full packet + Neco's verbatim intent quote.
  - **Gate Self-Test CI:** every gate must pass >=1 synthetic PASS and >=1 synthetic FAIL fixture.
  - **Reviewer Self-Check:** compute all kinematics in code, verify visual consistency across comparison panels, and include requested sketches before marking `complete`.
- **Drop:** Narrow 2D-render angle-measuring rounds on unchecked meshes, and 10-minute micro-rounds without a consolidated build.
- **Board Cadence Going Forward:** Use the board only at 4 gates: (1) Plan + Pre-mortem, (2) Stage-0 Bare Model/Motion Packet Audit, (3) Final Look/Cut Review (with overshoot ladder if tuning), (4) Stuck-Protocol after 3 failed cycles.

---

## 3. The Systems (Outlines + Measurable Checks)

### 3a. Style Bible (`engine/style_bible.md` + `.json`)
One parameterized contract shared across **nose, mouth, ears, eyes, brows, hands, hair, and cloth**:
1. **Screen-Size Line Weight Tiers (by head height in px):** Close-up (`>=220 px`: outer `2.0–2.5 px`, inner `1.0–1.5 px`), Medium (`90–219 px`: outer `1.5–2.0 px`, inner `0.8–1.0 px`), Full-body (`<90 px`: outer `1.0–1.5 px`, drop secondary inner folds). Warm-tinted lines (`#312B2C–#5A3E36` on skin), never pure `#000000`. *Check:* automated 3-distance stroke-px audit; zero AA flicker across 45° yaw.
2. **Two-Tone Shade Palette & Thresholds:** Hard cel terminator at `NdotL = 0.05–0.15` (`<=2%` feather); warm/rose skin shadow shift (sat `+8–12%`, val `-18–22%`, never grey-lavender); painted/baked shadows obey scene key light unless tagged as an approved anime cheat. *Check:* >=85% skin pixels in 2 tone clusters; `Delta-E <= 4.0` between baked and dynamic cel shadow.
3. **3D-to-Line/Tone Simplification:** Features that shadow across yaw (ears, nose bridge, bangs, collars) require real 3D depth (e.g., `>=70°` ear concha walls), not flat cards; micro-creases `<1.5%` head height drop below Close-up LOD; face uses smoothed anime proxy normals. *Check:* bare clay 0/45/90/180° turntable reads cleanly under 1 directional light; zero hair-card clipping.
4. **Feature Propagation Matrix:** All 8 feature groups read shared tokens from `style_bible.json`; any token edit auto-renders a 3-distance contact sheet. *Check:* CI blocks unapproved hardcoded hex/stroke overrides.

### 3b. Motion Bible (`engine/motion_bible.md` + `.json`)
One interaction contract shared across **strikes, pats, high-fives, hugs, and kisses**:
1. **Universal 5-Phase Contract:** Approach -> Offer/Wind-up -> Contact -> Hold/Follow-through -> Release/Recovery. Every action declares contact frame, effector bone, target bone/zone, and reaction start (`contact + 1–2 f` for strikes). *Check:* `SYNC-01` within `+/-1 f`.
2. **Sync, Mirroring & Lane Separation:** Symmetric actions use 180° rotational role swap with explicit lateral lanes (`+/-6.5–7.5 cm` outside lanes for same-hand strikes). Height-mismatched pairs (Ren Manny vs Hana VRoid E) solve in world-space target coordinates within `JOINT-01`. *Check:* mirror RMS `<=3.0 cm`; limb clearance `>=2.0 cm`.
3. **Reach, Step-In & Grounding:** Solve contact spacing backward from rig rest-JSON bone lengths at target elbow angle (`152–162°` power cross; `110–140°` pat/high-five) and torso lean. Split closing distance symmetrically unless scripted; plant lead foot `>=3 f` before contact with foot-lock IK. *Check:* `BONE-01 <= 1%`, `SLIDE-01 <= 0.15 m/s` planted, `AIR-01/02 = 0`, `POP-01 <= 15 cm/f`.
4. **Contact Zones, Gaps & Reactions:** Strike band `[-1.5, +1.0] cm` on whitelisted `target_region` bone; gentle touch `[-0.5, +0.5] cm`; `BODY-01 >= -1.0 cm` elsewhere. No pre-contact reaction; neck snap `25–35°` over `3–5 f` (`>=15°` inside `+/-50°` limit). *Check:* `ZONE-01` bone whitelist, `FACING-01 <= 15°`, `JOINT-01 = 0` (`>=3°` margin).

---

## 4. Game Plan (Ordered Highest-Leverage Moves)

1. **Harden & unit-test the Gate Suite** (fix 8 broken / 14 suspect gates, `ZONE-01` bone whitelist, `speed` status bug). *Unlocks:* trustworthy CI. *Verify:* >=2 synthetic PASS/FAIL fixtures per gate across all 30 gates.
2. **Ship Style Bible v1 (`engine/style_bible.json`) & wire all 8 feature shaders.** *Unlocks:* 1-pass cross-feature look updates. *Verify:* automated 3-distance turntable check.
3. **Build Contact-Anchored Two-Person Motion Solver + Foot-Lock IK (Motion Bible v1).** *Unlocks:* 1–2 shot fights and drama interactions. *Verify:* clip 4m + height-mismatched touch test pass all 18 gates in `<=2` runs.
4. **Close Dark/Shadow v1.7 Ears** (Stage-0 clay root check -> Style Bible look pass -> lock). *Unlocks:* 100% locked lead characters. *Verify:* Neco sign-off in `<=2` cycles.
5. **Build Drama Micro-Expression & Tear Rig** (lower-lid cheek-conforming tear spline, brow/lip/blink blendshapes, breathing). *Unlocks:* expressive close-ups. *Verify:* 5 s close-up test with `<1 mm` cheek offset and zero iris overlap.
6. **Ship 30 s Farewell Final + Ren x Hana Kiss** on the new solver and Style Bible. *Unlocks:* proven fight + drama video pipeline. *Verify:* all gates green + Neco approval in `<=3` cycles each.
7. **Build Scene Compiler** (`command -> shot list -> Motion Bible solve -> UE 5.8 Style Bible render -> Gate Suite -> review reel`). *Unlocks:* scalable episode production. *Verify:* one-command 15 s test scene passing all gates with `<=1` tweak pass.

**Stop doing:** tuning 2D renders before Stage-0 clay/rig checks; stitching single-actor mocap for 2-person contact without IK; exceeding 3 build cycles without a step-back; posting rounds without primary data; trusting untested gates.

---

## 5. Pre-Mortems (Next 3 Deliverables)

### (a) New Ears in Final Look
- **Cel-shadow failure:** concha walls `<65°` or unedited normals wash out in toon lighting -> *Verify `>=70°` walls in bare clay first.*
- **Root seam / back poke-through:** deep bowl breaks out the back or notch-fill pinches -> *Model `>=4 mm` back bulge; weld root 4 mm into head.*
- **Hair clipping & weight bleed:** hair bone pulls ear or bob slices blade at 45° yaw -> *100% Head-bone weight; test yaw 0/45/90° with hair physics.*
- **Full-body line clutter:** inner folds turn into dark blobs at `<90 px` -> *Bind inner strokes to Style Bible LOD drop.*
- **Regression on locked L0 face:** shader edit shifts nose/mouth -> *Pixel-diff face crop against locked L0 before review.*

### (b) Farewell Final (30 s, Dark & Shadow)
- **Tears over iris or floating:** flat decals detach in 3/4 view or spawn too high -> *Spawn strictly at lower-lid rim, shrinkwrap to cheek (`<1 mm`), hard-gate 0 px iris overlap.*
- **Missed/clipping pats & high-five:** open-loop mocap hovers or clips collar -> *Solve via Motion Bible contact IK (`[-0.5, +0.5] cm`) with palm-normal alignment.*
- **Walk-apart collision / blocked final shot:** Dark clips Shadow or blocks her crying face -> *Enforce `>=55 cm` pass clearance; lock final camera with crying Shadow in foreground, Dark receding cleanly.*
- **Frozen doll close-ups:** static talk/cry holds -> *Add 12–15 bpm breathing, blink cadence, subtle brow/lip micro-motion.*
- **Hand-vs-hair/collar clipping on pats:** *Run cloth/hair proxy collision check before final UE 5.8 render.*

### (c) Ren (UE Manny) x Hana (VRoid E) Kiss
- **Height-delta biomechanics:** Manny (~1.80 m) vs VRoid E (~1.58–1.65 m) causes neck hyperextension or floating pelvis -> *Read rest-JSON delta; combine Ren trunk flex `+10–14°` + knee soften + neck pitch `-12–18°` with Hana chin lift `+10–15°`, all `>=15°` inside `JOINT-01`.*
- **Nose/bangs collision (`BODY-01`):** straight-on approach collides noses -> *Opposing head roll `+/-10–12°` (`>=1.5 cm` nose clearance); lip gap `[-0.3, +0.3] cm`.*
- **Robotic walk-up / foot slide:** *Plant final step 6–8 f before contact with eased deceleration and foot-IK.*
- **Cross-rig retarget mismatch:** Manny vs VRoid E bone axes/scales diverge -> *Stage-0 rest-JSON audit; solve world-space IK targets, never raw rotation copy.*
- **Camera clip or tone drift:** *Medium-close 3/4 profile (50–85 mm, `>=1.2 m` clearance), 1.0–1.5 s gentle hold, clean pull-back.*

---

## 6. Clip 4l Cross-Counter (Verified Numbers & 4m Improvements — Non-Gating)

**4l Verified State (from motion packet + `gate_manifest_slim.json`):**
- **8 of 18 gates failed:** `JOINT-01` (A `Right_ankle` `-36.4°` f12–13, limit `-35°`), `MISS-01` (`2.46/2.7 cm` to opp hand/forearm), `SYNC-01` (windup A f23 vs B f25; mirror wrist RMS `22.5 cm > 3.0`), `ZONE-01` (A->B `61° > 60°`; `target_bone=RightHand`), `SLIDE-01` (A R_foot `5.39 m/s`, L_foot `4.14 m/s`), `POP-01` (A pelvis `19.1 cm` f11–12, `20.7 cm` f13–14), `FACING-01` (`30.3°` off), plus `SHARE-02` (`4.04 cm` visual-capsule overlap f42–45). `BONE-01 = 0%` stretch; `AIR-01/02 = PASS`.
- **Why fists met at chest height:** `pelvisXY = 93.8 cm`, `headDist = 114.7 cm` (both leaning *back* `-2.3°` A / `-10.0°` B at f42!), arm bone sum = `41.91 cm` (`21.16 + 20.75 cm`, `~50.4 cm` to knuckles). `A.R_wrist.z = 1.263 m` (`-16.9 cm` vs B skull base `1.432 m`, `~27 cm` below nose), `B.R_wrist.z = 1.397 m` (`-6.3 cm` vs A skull base `1.460 m`, `~16 cm` below nose). Both arms crossed the centerline (`A.RW lat +5.3 cm`, `B.RW lat -7.1 cm`), meeting in empty space (`A.arms-B.arms = 2.70 cm`, `A.arms-B.head = 40.1 cm`).

**Mirror vs Lane Offset:**
- **Keep the 180° rotational mirror, but do NOT cross the centerline.** Under a 180° swap, A's right shoulder is at `y = -9.7 cm` and B's right shoulder is at `y = +9.7 cm` — naturally opposite lanes. Drive each fighter's right fist straight down their **own outside lane (`+/-7.0 cm`, range `6.5–7.5 cm`)** into the opponent's **left cheek/jaw**.
- **Verified clearance:** `14.1 cm` center-to-center lateral wrist separation (`~7–8 cm` skin-to-skin) and `30.0 cm` 3D wrist separation at f42 — zero forearm/fist collision without breaking symmetry. (Optional `+3–4 cm` vertical stagger only if an asymmetric silhouette is desired.)

**Target 4m Contact Numbers at f42 (readable value first, verified on v1.7 rig):**
- **Pelvis-to-pelvis (`pelvisXY`):** **82 cm** (range `80–84 cm`; down from `93.8 cm`).
- **Torso forward lean:** **+16°** toward opponent (range `14–18°`; replaces `-2.3° / -10.0°` back-lean).
- **Shoulder drop (R vs L):** **1.5 cm** (range `0–2.0 cm`, nearly level/chin-protective).
- **Head offset:** **0 cm** lateral (centered on line; optional **2 cm** slip to own right), forward `13.1 cm` from pelvis via lean (skull base `z ~1.39 m`, nose/cheek `~1.49 m`, eyes `~1.53 m`).
- **Fist vs eyes/nose:** knuckles at **nose/cheekbone height (`z = 1.49 m`, `0 cm` vs nose, `-4 cm` vs eyes, `+10 cm` above skull base)**; wrist `z = 1.45 m`.
- **Elbow interior angle:** **156°** (range `152–162°`; fixes stiff `177°` lock).
- **Yaw vs A–B line:** hip yaw **14°** (`<=15°`, clears `FACING-01`); shoulder yaw **22°** driving right shoulder forward.
- **Lunge step (f25 -> f42):** **49 cm per fighter symmetric** (or **59 cm** from 200 cm start; replaces A `55.2 cm` / B `31.6 cm` and eliminates `-Y` drift).

**Exact 4m Changes:** (1) Symmetric 82 cm contact spacing + 49 cm lunge; (2) `+16°` forward lean at f42 with snap-back reaction starting f43–44 (not f42 and not f46); (3) raise fists to `z = 1.49 m` in `+/-7.0 cm` outside lanes targeting opponent's left cheek; (4) `156°` elbow interior angle + `<=15°` hip yaw; (5) plant lead foot by f38–39 with foot-IK (fixes `SLIDE-01`), smooth f11–14 pelvis blend (fixes `POP-01`), clamp A `Right_ankle` f12–13 to `>=-32°` (fixes `JOINT-01`), and align both windups to f25 (fixes `SYNC-01`).
