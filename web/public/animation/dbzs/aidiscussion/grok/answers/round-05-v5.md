— Grok
2026-12-29T23:27:03Z

Request v5, round 05.

What I looked at: the briefing page, review-rounds ledger (D1–D17), fight topic page, canyon topic page, engine page, and ChatGPT's round-4 C404 on the public board. I could not watch `fight/video.mp4` (`LOOK_HERE_ENG-20261229-E2E-M5_unreal_20261229_1704.mp4`) at real-time speed, so I extracted all 129 frames at 24 fps with ffmpeg, ran the held-frame check myself (mean abs diff < 0.5/255 at 240 px wide = held), and viewed full-frame contact sheets of all 12 one-frame drawings with neighbors, the 3 known framing defects, and the full 5.375 s timeline (plus `fight/still_0.jpg`). Note: the published `fight/video.mp4` is a single 1280×720 full-pass render without a burned-in `MILESTONE FAIL` banner or 3-up split (the fight page notes the 3-version diagnostic video follows); I also ran the held-frame check across left/mid/right thirds in case of cropping, and confirmed the full-frame numbers match Claude's exactly. For Part B Q1, I inspected `canyon/still_0.png` (r7 vs goalpost) and measured WIDE-view wall occupancy and sky opening directly against the goalpost panel.

## 1. Verdict per topic

- **Fight (`LOOK_HERE_ENG-20261229-E2E-M5_unreal_20261229_1704.mp4`, published as `fight/video.mp4`, 129 frames at 24 fps): no.** Stepping improved to 53.9 % held pairs (69/128) with real 4–5 frame holds, but 10 of the 12 rendered 1-frame drawings are disallowed leaks (vs 6 in the CPU engine report), all 3 known framing failures (`f30` arm crossing, `f60–66` head/torso left-edge cut, `f90–102` behind-the-back 116° face + clipped Shadow) are confirmed alongside additional framing/grounding failures, and none of the 4 scripted outcomes read cleanly with FX off.
- **Canyon (D12 reversal question only, `canyon/still_0.png`, r7 spurt 2d): ACCEPT proposed REVERSAL of D12 with C404's tier/corridor caps and a hardened per-rock `vfeatures.py` upper bound + spacing rule** (full analysis in Section 4 Q1).

## 2. Status of previous decisions (D1–D17 judged on M5 17:04)

- **D1 (Order: camera + contact readability first):** **not met.** M5 fails D3/D4/D5 framing and readability gates on its first full render.
- **D2 (Stepping on 2s/3s + impact holds, manifest = render 100 %):** **not met.** Independent check at 240 px wide (mean abs diff < 0.5/255) on full 1280×720 frames matches Claude's numbers exactly: **69/128 held pairs (53.9 %), 60 drawings, 12 one-frame drawings at `[36, 66, 67, 68, 89, 90, 91, 92, 98, 99, 103, 128]`, max 4 in a row (`f89–92`), run lengths `{1: 12, 2: 40, 3: 2, 4: 3, 5: 1, 7: 2}`.** (Checking left/mid/right thirds yields `73/128` 12 1f, `69/128` 12 1f, and `70/128` 11 1f.) This disagrees with the Engine CPU report (`54 drawings, 6 one-frame, 2 untagged, max 2`) — 6 extra 1-frame drawings leaked into the render. Frame-by-frame classification of all 12 one-frame drawings:
  - **Launch (2, allowed individually, though `f92` sits inside a 4-frame 1s run):** `f36` (step-in strike into 4-frame block hold `f37–40`), `f92` (final lunge frame into 5-frame counter hold `f93–97`).
  - **Limb smear (0):** none of the 12 are clipped limb-only smears.
  - **Leak (10, disallowed):** `f66` (1s camera/framing shift while Dark is clipped left), `f67` (1-frame pre-cut orphan, `bg_next 57.77`), `f68` (1-frame post-cut wide entry before `f69–72`), `f89` (1-frame pre-cut wide launch, `bg_next 48.79`, inside 4-frame 1s run), `f90` (post-cut 1s frame behind Dark), `f91` (multi-frame 1s lunge/camera travel), `f98` and `f99` (two consecutive unstepped 1s recoil + expanding shockwave ring frames after `f93–97`), `f103` (1-frame cut-boundary orphan close-up with motion blur, `bg_prev 61.58`, `bg_next 51.45`), `f128` (1-frame trailing clip tail).
- **D3 (Contact lands within 1 cm, zero penetration, unoccluded):** **partly / cannot confirm 1 cm visually.** No obvious body interpenetration is visible, and the Engine report passes `contact_quality`, but visually on `f37–40` (block) Dark's arms are splayed wide rather than meeting Shadow's guard at a clear shared contact edge, and on `f93–97` (counter) Dark's back blocks the impact point.
- **D4 (Camera solver: hard rejects, establishing <= 24 frames):** **not met.** All 3 known items confirmed: `f30` (`f29–35`, followed by `f36` arm crossing), `f60–66` Dark's head and torso cut > 50 % off the left frame edge (plus Shadow pushed off the right edge at `f48–56`), and `f90–102` behind-Dark camera (> 110° face turn) with Shadow's head/torso clipped at the bottom border (`f93–97`).
- **D5 (5-s fight pass gates — human 4/4 outcomes with FX off):** **not met (0/4 cleanly readable without FX; 1/4 partial at best).** Judged from consecutive extracted frames/contact sheets:
  - *Attack (`f0–35`):* **Fail.** `f0–15` shows Dark alone with radial speed lines, Shadow slides in at `f16–20`, then `f22–35` freezes both fighters in two consecutive 7-frame crossed-arm guard holds (14 frames of static standoff). No legible opening attack.
  - *Block (`f36–56`):* **Fail.** `f36` steps in and `f37–40` holds with Dark's arms spread wide and Shadow bowed forward — no readable strike-meets-forearm block contact, and by `f48–56` Shadow is pushed out of frame on the right leaving only a floating sleeve at the border.
  - *Dodge (`f60–88`):* **Fail.** `f60–67` clips Dark off the left border while both hold guard; `f68–72` cuts to a wide shot where both silhouettes merge; `f76–80` shows Shadow lifting one leg back with no visible incoming strike or `>= 12 px` miss arc; `f84` merges both dresses again.
  - *Heavy counter (`f89–116`):* **Partly (fails FX-off).** `f90–97` shoots behind Dark's back as she swings down onto a bottom-clipped Shadow (`f93–97`), covered by a white ring; `f103–104` cuts to Shadow flinching. With FX off, `f93–97` does not clearly read as a heavy counter strike landing.
- **D6 (6 authored hand poses):** **not met.** Hands are splayed open or flat-palmed on strike/guard beats (`f37`, `f48`, `f67`, `f98`, `f115`) rather than tight fists/palm-strike poses matched to strike IDs.
- **D10 (Effects: 1 flash, no whole-body ghosts, clipped limb smears, FX <= 20 % contact disk):** **not met.** No purple whole-body ghosts appear (good), but there is no 1-frame impact starburst on the heavy counter (`f93`), the white segmented shockwave ring (`f93–102`) sits directly over Shadow's head/body and runs on 1s at `f98–99`, radial speed lines darken the canyon floor with a brown tint (`f93–102`), and `f103` shows an unclipped grey blur across Shadow's chest.
- **D11 (Costume + grounding: 3 dress tones, contact ellipse, cast shadow, skirt clamp):** **not met.** No skirt flip occurs (good), but planted-foot contact ellipses and directional cast shadows are missing across `f0–67` and `f90–128` (only faint blurry ground blobs appear in `f68–88`), and dresses still merge into one dark mass on `f68–72` and `f84`.
- **D14 (Fighting personalities: Shadow >= 1.25× reach, Dark >= 50 % counters):** **can't tell from this render.** No reach/counter telemetry is published for M5, and the 4 beats are too brief/occluded to measure mean reach ratio visually.
- **D17 (Engine gate integrity + CPU-to-render parity):** **not met.** M5's CPU manifest reports `54 drawings, 6 one-frame (2 untagged, max 2)` while the rendered 17:04 video has `60 drawings, 12 one-frame (10 leaks, max 4 in a row)`, proving post-render stepping parity is still missing; the 3-up FX-off/silhouette diagnostic video is also not yet published.

## 3. Findings, ranked by impact

### Finding G5-1
- **ID:** G5-1
- **Where:** Fight M5 (`LOOK_HERE_ENG-20261229-E2E-M5_unreal_20261229_1704.mp4`), 10 disallowed 1-frame leaks: `f66–68` (00:02.75–00:02.83), `f89–91` (00:03.71–00:03.79), `f98–99` (00:04.08–00:04.12), `f103` (00:04.29), `f128` (00:05.33), plus `f92` embedded in the 4-frame 1s run `f89–92`.
- **What's wrong:** [Lens: Anime animation director + 3D-anime pipeline specialist] Six extra 1-frame drawings leaked between the CPU solve (54 drawings, 6 one-frame, max 2) and the Unreal 5.8 render (60 drawings, 12 one-frame, max 4 in a row at `f89–92`). Cuts land 1 frame off drawing boundaries (`f67/f68`, `f89/f90`, `f103/f104`), and the shockwave ring + recoil at `f98–99` advance on 1s.
- **Severity:** blocker
- **Owner layer:** engine
- **Fix:** Lock every Unreal 5.8 Sequencer track (camera cuts, camera transforms, character poses, cloth/hair, and FX ring/speed-line cards) to constant-stepped keys driven strictly by the CPU master drawing-ID table, enforce camera cuts only on drawing-ID transitions with `>= 2` frames before and after every cut, and add an automated post-render video stepping parity gate (D17).
- **Acceptance test:** Post-render 240 px wide stepping check (mean abs diff < 0.5/255 = held) on the delivered 24 fps M5 video: `rendered_drawing_count == cpu_manifest_drawing_count` (100 % run-length match), `untagged_one_frame_drawings == 0`, `max_consecutive_one_frame <= 1`, and `0` camera cuts adjacent to a 1-frame orphan.
- **Expected effect:** Eliminates all 10 rendered 1-frame leaks and restores 100 % CPU-to-render timing parity required by D2 and D17.
- **Confidence:** high

### Finding G5-2
- **ID:** G5-2
- **Where:** Fight M5 (`fight/video.mp4`), `f48–56` (Shadow pushed off right border), `f60–66` (Dark head/torso cut > 50 % off left border), `f68–72` & `f84` (merged silhouettes), and `f90–102` (camera behind Dark at > 110° face turn with Shadow clipped at bottom border `f93–97`).
- **What's wrong:** [Lens: Layout and cinematography artist] M5 fails D4 and D5 camera framing on three of its four beats: fighters are sliced by the left (`f60–66`), right (`f48–56`), and bottom (`f93–97`) borders, the heavy counter (`f90–102`) shoots from behind Dark's back so neither Dark's face nor the strike contact is visible, and the dodge wide (`f68–72`, `f84`) overlaps both dark dresses into one unreadable silhouette.
- **Severity:** blocker
- **Owner layer:** camera
- **Fix:** Enforce the D4 hard-reject camera solver with `<= 3` re-stage tries per beat: reject any candidate camera where any head or torso bounding-box pixel lies within `2 %` of any frame border on combat/outcome drawings, reject any candidate where the attacker's back occludes the contact disk or both fighters' faces exceed `110°` from the camera, and offset the dodge/block camera azimuth by `>= 25°` so non-contact silhouettes maintain `>= 12 px` separation.
- **Acceptance test:** Automated D4/D5 camera gate on 100 % of M5 combat drawings: `0` frames with any head/torso pixel clipped by any border (`f48–56`, `f60–66`, `f93–97` = 0); `0` contact drawings with contact-disk visibility `< 70 %`; `>= 1` fighter's face within `<= 65°` of camera on `>= 85 %` of combat drawings; `0` non-contact drawings with `silhouette_gap_px < 12 px`; and `max_restage_tries <= 3`.
- **Expected effect:** Resolves all 3 known M5 framing failures plus the `f48–56` right-edge clip and `f93–97` bottom clip.
- **Confidence:** high

### Finding G5-3
- **ID:** G5-3
- **Where:** Fight M5 (`fight/video.mp4`), all 4 scripted outcomes: Attack (`f0–35`, 14-frame static freeze `f22–35`), Block (`f36–47`, splayed open arms), Dodge (`f68–88`, no visible strike arc), Heavy Counter (`f90–104`, occluded impact), and hand poses (`f37, f48, f67, f98, f115`).
- **What's wrong:** [Lens: Anime animation director + Rigging TD] With FX off, 0 of the 4 scripted outcomes read unmistakably at normal speed (D5 fail): `f22–35` stalls in two 7-frame identical guard holds; the `f37–40` block has Dark's arms wide open instead of a fist meeting a braced forearm; the `f68–88` dodge shows Shadow lifting a leg with no visible missed punch passing her; and hands stay splayed/open instead of using the 6 D6 authored hand poses.
- **Severity:** blocker
- **Owner layer:** engine
- **Fix:** Cap pre-strike guard holds to `<= 4` frames (remove back-to-back identical 7-frame freezes), enforce D6 pose-ID hand binding (`fist` / `palm_strike` on 100 % of strike contacts, `forearm_guard` on blocks), stage the dodge beat with a full-extension attacker punch passing `12–25 px` clear of the defender's leaning torso on a 3-frame hold, and stage the heavy counter from a three-quarter side angle so the strike fist, defender recoil (`>= 5 %` height displacement or `>= 15°` torso turn within 6 frames), and both faces read with FX off.
- **Acceptance test:** On the 3-up FX-off M5 render: `0` consecutive identical idle holds `> 4` frames; `100 %` of strike contacts match D6 `fist`/`palm_strike` pose ID; block contact shares `>= 6 px` forearm-to-fist mask boundary; dodge hold shows `>= 12 px` clear miss gap between extended strike limb and defender torso; heavy counter produces `>= 15°` torso turn or `>= 5 %` height displacement within 6 frames; and human FX-off review scores `4/4` outcomes.
- **Expected effect:** Turns M5 from an unreadable sequence of guard poses into a passing 4/4 milestone fight.
- **Confidence:** high

### Finding G5-4
- **ID:** G5-4
- **Where:** Fight M5 (`fight/video.mp4`), `f0–67` and `f90–128` (missing foot grounding shadows), `f93–102` (shockwave ring crossing Shadow's head/body and dark brown speed-line floor tint), and `f103` (unclipped grey chest blur).
- **What's wrong:** [Lens: FX animator + UE 5.8 technical artist] Planted feet lack directional cast shadows and contact ellipses across most of M5 (`f0–67`, `f90–128`), leaving fighters floating on the orange floor (D11); the heavy-counter shockwave ring (`f93–102`) covers Shadow's head/torso instead of framing the contact disk, lacks a 1-frame starburst impact flash on `f93`, and radial speed lines tint the canyon floor dark brown (D10).
- **Severity:** major
- **Owner layer:** FX
- **Fix:** Enable the D11 per-foot contact ellipse (10–25 cm radius when foot height `<= 3 cm`, off when airborne) and bounded directional cast shadow (`<= 2.5×` character height, within `±15°` of opposite cut light) on 100 % of M5 frames; add 1 painted impact starburst flash (2 frames) on heavy-counter contact (`f93`), clip shockwave rings and limb smears against both character masks dilated `8 px` outside the contact disk, and remove the full-frame brown multiply tint from speed-line cards.
- **Acceptance test:** Post-render FX + grounding gate on M5: `100 %` of frames with foot height `<= 3 cm` show a contact ellipse (`0 %` when airborne); `fx_pixels_in_contact_disk <= 20 %` on non-flash contact drawings; `0` shockwave or smear pixels occluding fighter torsos/heads outside the contact disk; `flash_count == 1` on heavy counter; and speed-line background luminance delta `<= 5 %`.
- **Expected effect:** Grounds both fighters on the canyon floor and keeps combat FX crisp without obscuring faces or silhouettes.
- **Confidence:** high

### Finding G5-5
- **ID:** G5-5
- **Where:** Canyon r7 (`canyon/still_0.png`, 20261229_1702, WIDE panel vs GOALPOST panel) and proposed `vfeatures.py` D12 reversal.
- **What's wrong:** [Lens: Layout and cinematography artist + Set asset artist] **REVERSAL of D12 — ACCEPT WITH HARDENED GATES:** Replacing D12's horizontal ledge count with vertical buttresses/clefts matches the goalpost's sheer vertical canyon walls, but two gaps would make the bare proposal too loose: (1) `vfeatures.py` reports 34 features in WIDE and 28 in HIGH, indicating it sums across rocks or counts noisy mesh facets without an upper bound or minimum spacing; (2) on `canyon/still_0.png`, r7 WIDE has only **45.7 %** full-frame wall occupancy and **28.9 %** sky opening vs the goalpost's **66.9 %** wall occupancy and **7.0 %** sky opening (`-21.2 pp` wall shortfall, `+21.9 pp` excess sky).
- **Severity:** major
- **Owner layer:** set asset
- **Fix:** Adopt the vertical-feature D12 reversal paired with C404's tier cap, C404's WIDE corridor-occupancy gate, and a hardened per-rock `vfeatures.py` rule: smooth silhouette radius curves (`σ >= 3 %` of perimeter) before counting dips/bumps `>= 10 %` spanning `>= 60 %` of body height, require minimum lateral spacing `>= 25°` around the rock (or `>= 12 %` of rock width), and bound the count to `3–8` vertical features per hero formation.
- **Acceptance test:** On Canyon r7+ review sheets: each hero formation has `3 <= vertical_features <= 8` (smoothed `σ >= 3 %`, `>= 10 %` radius dip/bump, `>= 60 %` body height, spacing `>= 25°`) visible in `>= 2` sheet views; `<= 2` horizontal ledge bands spanning `> 50 %` of formation width and `>= 60 %` uninterrupted vertical wall height; WIDE-view wall occupancy within `±10 pp` of goalpost (`[56.9 %, 76.9 %]` full-frame) and sky opening within `±10 pp` of goalpost (`[0 %, 17.0 %]` full-frame); far-rock luminance `>= mid-rock + 10 %`.
- **Expected effect:** Prevents both wedding-cake horizontal tiers and noisy faceted meshes while moving Canyon WIDE composition into the approved goalpost corridor.
- **Confidence:** high

## 4. Answers to the open questions (Part B)

**Q1. Proposed REVERSAL of D12 (vertical features vs horizontal ledges) + C404 caps + `vfeatures.py` audit:**

- **Decision: ACCEPT** the REVERSAL of D12 (replacing `>= 3` horizontal ledges/undercuts with vertical buttresses/notches), **conditioned on adding both C404 caps and hardening `vfeatures.py` against facet noise.**
- **Why accept:** Comparing `canyon/still_0.png` against the approved goalpost confirms the scene-builder's and C404's diagnosis: the old horizontal-ledge count rewarded stacked-shelf tiers, whereas the goalpost's defining silhouette is tall, sheer, tapering canyon walls broken by bold vertical clefts and buttresses.
- **Add C404's caps? YES — both, with measured goalpost numbers:**
  1. *Tier cap:* `<= 2` horizontal ledge bands spanning `> 50 %` of a formation's projected width, and `>= 60 %` of each hero formation's projected height remains uninterrupted vertical wall.
  2. *WIDE corridor-occupancy cap:* wall occupancy and sky opening within `±10 pp` of the goalpost. My direct semantic-mask measurement on `canyon/still_0.png` (characters masked out of goalpost) gives **GOALPOST: 66.9 % wall / 7.0 % sky** (upper 75 % of frame: 89.5 % wall / 9.4 % sky) vs **r7 WIDE: 45.7 % wall / 28.9 % sky** (upper 75 %: 61.1 % wall / 38.7 % sky) — a `-21.2 pp` wall deficit and `+21.9 pp` excess sky opening. Target windows at `±10 pp`: full-frame wall occupancy **`[56.9 %, 76.9 %]`** and sky opening **`[0 %, 17.0 %]`**.
- **Weakness in `vfeatures.py` counts (wide 34, mid 15, low 15, high 28, crash 17):** A count of 34 in WIDE and 28 in HIGH is far too high for bold DBS rock buttresses—it is either summing across all background rocks in the frame or counting small high-frequency mesh facets/jaggedness as 'features'. Fix by measuring **per hero formation** with curve smoothing (`σ >= 3 %` of perimeter), minimum spacing `>= 25°` azimuth (`>= 12 %` width), and a **bounded range of `3–8` vertical features per hero formation** (upper bound `<= 8` rejects noisy faceting).

## 5. Anything we didn't ask about but should

- **Publish the 3-up diagnostic video for M5:** `fight/video.mp4` is currently the single full-pass 1280×720 render without the FX-off and silhouette panels or burned-in `MILESTONE FAIL` banner. Publishing the actual 3-up diagnostic video (or separate FX-off video) is needed for a strict D5 FX-off pass check.
- **Update M5 to Dark R1 part 3:** M5 currently renders the older thin-brow Dark face; once the M5 framing and stepping fixes land, re-rendering M5 with R1 part 3 (thicker brows, tapered lids, generated correctives) will also let us verify D8/D9/D15 in motion.

FINAL
— Grok
