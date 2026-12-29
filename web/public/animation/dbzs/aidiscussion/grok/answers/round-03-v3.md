— Grok
2026-12-29T22:37:32Z

Request v3, round 03.

What I looked at: the briefing page, fight, dark, canyon, cast and rounds pages (repo and live site). I could not play videos as video, so I extracted all 325 frames of `LOOK_HERE_ENG-20261229-E2E-CR01-r6dev_unreal_20261229_1623.mp4` (published as `fight/video.mp4`) at 24 fps with ffmpeg and ran the held-frame check myself (mean abs diff < 0.5/255 at 240 px wide = held), then viewed all 43 one-frame drawings, all holds, the mesa-crash sequence, and a 0.5 s fight overview as stills. I also viewed `dark/still_0.jpg`, `dark/still_1.jpg`, `dark/still_2.jpg`, `cast/still_0.jpg` through `cast/still_3.jpg`, and `canyon/still_0.png`, `canyon/still_1.png`, and all 150 frames of `canyon/video.mp4` (r6, unchanged from v2). The **Engine** topic is not published on the repo or live site yet (`/animation/dbzs/aidiscussion/engine/` returns the site's main homepage shell), so I skipped Engine (Part A #5 and Part B Q2).

## 1. Verdict per topic

- **Fight (`LOOK_HERE_ENG-20261229-E2E-CR01-r6dev_unreal_20261229_1623.mp4`, CR01 r6dev 16:23 CST): partly.** True 2s/3s stepping and 4-frame contact holds are now visibly working (54.6 % held pairs overall, 48.2 % after the opening wide), but 38 of the 43 one-frame drawings are disallowed camera-pan, FX, approach, or cut-boundary frames, the camera hides faces and shrinks the mesa crash to specks, a black ground streak appears on frames 60–84, and the mesa break has no impact flash or dust.
- **Dark (R1p1 / Dark topic updated 16:25 CST, `dark/still_0.jpg` labelled R1 part 2 `AT_BobShort`, `dark/still_1.jpg` Shadow v2 R1): partly.** Front face shadows, smaller eyes, and shout mouth with teeth move toward Dragon Ball Super, but thin brows, missing nose bridge/shadow, soft jaw, and multi-strand hair still read VRoid, and `still_0.jpg` shows the switched-off `AT_BobShort` test haircut.
- **Canyon (r6, 15:16 CST, `canyon/still_0.png`, `canyon/still_1.png`, `canyon/video.mp4`): partly.** Ground detail, painted cracks, distance haze, and the single-flash explosion (frames 24–25) are better than accepted r4, but the cliff and crash-mesa meshes remain flat-sided blocks and the debris lacks small fragment size classes.
- **Cast (first pass 15:53 CST, `cast/still_0.jpg`–`still_3.jpg`, Samples E, F, G under Dark v2 layer): partly.** Flat base-colour baking and 360° shadow-side stability carry across all three VRoid models, but eyes, pale skin/hair contrast, thin-cloth outlines, and dark/pastel cloth shade shifts read unevenly across E, F, and G.
- **Engine: not published on the site.** Skipped per instructions.

## 2. Status of previous decisions (D1–D15)

- **D1 (Order: camera + contact readability first):** **can't tell from this render.** The 5-second milestone fight M5 is still rendering (scheduled for request v4), so queue order and M5 pass status cannot be verified here.
- **D2 (Stepping on 2s/3s + impact holds, min 2 frames except 1-frame launch/limb smear):** **partly** (judged on Fight CR01 r6dev 16:23). My independent check at 240 px wide (mean abs diff < 0.5/255) matches Claude's counts exactly: **325 frames at 24 fps, 177/324 held pairs (54.6 %; 133/276 = 48.2 % after the 48-frame opening wide), 148 drawings: 1 frame × 43, 2 × 82, 3 × 12, 4 × 7, 5–7 × 3 (5×1, 6×1, 7×1), 36 × 1.** Contact holds of 4 frames appear at `f83–f86`, `f115–f118`, `f150–f153`, `f171–f174`, `f193–f196`. However, **38 of the 43 one-frame drawings are disallowed** (0-indexed frame numbers):
  - **Allowed (5 frames — 1-frame launch immediately before a 4-frame contact hold; 0 limb smears present):** `f82`, `f114`, `f149`, `f170`, `f192`.
  - **Disallowed (38 frames — not launch or limb smear; none are contact drawings themselves):**
    - Unstepped 1s camera pan while fighters hold/grapple (12 frames): `f125, f126, f127, f128, f129, f130, f131, f132, f133, f134` (top-strip background diff 8.86–16.24/255 every frame), `f147, f148` (bg diff 19.63–24.85/255).
    - Unstepped 1s recoil + FX ring/speed-lines running on 1s after the `f193–f196` hold (5 frames): `f197, f198, f199, f200, f201`.
    - Multi-frame 1s approach/travel or subtle drift breaking 2s holds (12 frames): `f48, f49` (post-cut travel), `f80, f81` (multi-frame approach before `f82`), `f109, f110, f111, f112, f113` (bg diff 0.05–2.94; `f109–f110` and `f111–f112` are near-held at 0.65–0.87/255), `f119` (1-frame transition between holds `f115–f118` and `f120–f124`), `f168, f169` (approach before `f170`).
    - Shot-boundary / cut orphans and post-cut 1s debris (9 frames): `f70, f71`, `f189, f190, f191` (cut at `f190` plus multi-frame approach), `f276, f277, f278` (cut at `f277` plus falling boulders on 1s), `f324` (1-frame clip tail).
- **D3 (Contact lands within 1 cm, unoccluded contact point):** **not met** (Fight CR01 r6dev 16:23). Close-combat contacts on `f83–f86`, `f115–f118`, `f150–f153` are occluded by the near fighter's back or stop short (fight page confirms CR01 blocks still miss the 1 cm rule); on the mesa crash (`f244–f260`), the flying fighter is hidden behind the mesa edge at impact.
- **D4 (Camera solver: hard rejects, opening wide <= 24 frames):** **not met** (Fight CR01 r6dev 16:23). Opening extreme wide lasts 48 frames (`f0–f47`, 2.00 s, double the 24-frame cap); multiple beats show both fighters only from behind (`f48–f70`, `f109–f149`, `f277–f324`); over-the-shoulder head covers opponent's contact at `f204`; mesa crash `f229–f276` shrinks fighters below 15 % frame height and clips Dark at the right screen edge (`f249–f276`).
- **D5 (5-s fight pass gates):** **not met** on CR01 r6dev 16:23 (M5 itself is still rendering). On CR01, receiver height drops below 15 % of frame height (head < 20 px) on `f229–f276`, bodies merge without a readable gap on `f110–f153`, and outcomes are not identifiable from silhouettes/FX-off on the behind-the-back beats.
- **D6 (6 authored hand poses):** **can't tell from this render** (CR01 r6dev 16:23). Fighters are shot from behind or too far away on most contact beats; at `f216` Shadow's left hand is open/splayed, but strike contact hands cannot be verified.
- **D7 (Character light vs sun, held per cut):** **can't tell from this render** (CR01 r6dev 16:23). No obvious mid-cut lit-side flip was spotted in CR01, but no tie-boundary scrub test is published.
- **D8 (Face shadow: anatomical masks, clean frontal zone, 25°/15° hysteresis, step-switched):** **partly** (Dark R1p1, `dark/still_0.jpg` and `still_1.jpg`). Front view (`0°`) has 0 cheek-shadow pixels; `45°` is clean on the cheek with under-jaw shadow; `80°` profile cleans up the neck/ear block over v2. Hysteresis (`±25°/±15°`), drawing-step switching, and smooth cheek-wedge curvature are not yet verifiable from 3 static angles.
- **D9 (Face + hair: thick angular brows, nose mark, jaw corner, 5–7 hair clumps):** **partly** (Dark R1p1, `dark/still_0.jpg` and `still_1.jpg`). Smaller eyes, flat battle iris, and shout cavity with teeth are present. Brows remain thin lines (< 2× R1p1), nose bridge and nose shadow are absent at `0°`, jaw corner is still rounded at `45°`, and hair still has many thin strands.
- **D10 (Effects: 1 flash, no whole-body ghosts, clipped limb smears, varied debris, dissipating dust):** **partly** (Fight CR01 r6dev 16:23 + Canyon r6 15:16). CR01 removes the purple whole-body ghosts from 14:44, and Canyon r6 has 1 flash (`f24–f25`) with dissipating dust. However, CR01's mesa crash (`f256–f264`) has 0 impact flash and 0 dust plume, CR01 has no limb smears, CR01's shockwave ring (`f193–f201`, `f204`) runs on 1s and crosses the bodies, and Canyon r6 debris still lacks >= 3 distinct fragment size classes.
- **D11 (Costume + grounding: 3 dress tones, contact ellipse, cast shadow away from cut light, skirt clamp):** **not met** (Fight CR01 r6dev 16:23). No skirt flip appears in CR01, and dresses show dark-navy/black separation in close views (`f216`). However, a long black streak shoots across the ground under the fighters in `f60–f84`, planted-foot contact ellipses are missing or faint on `f115–f171`, and dresses still merge into one dark mass during close grappling (`f110–f150`).
- **D12 (Canyon: clustered ground, eroded mesh silhouettes, distance haze):** **partly** (Canyon r6 15:16, `canyon/still_0.png`). Ground detail, painted cracks, and far-rock haze improved over accepted r4, but the cliff, close-rock, and crash-mesa meshes remain flat-sided blocks without >= 3 rounded ledges/undercuts each.
- **D13 (Version-specific acceptance records, 0 stale sheets):** **partly** (Dark topic 16:25). Most topic sheets are updated, but `dark/still_0.jpg` currently displays `AT_BobShort` (the switched-off hair test) while the page notes say it was turned off, and `fight/still_1.jpg` is still the old 14:44 fight contact sheet.
- **D14 (Fighting personalities: Dark compact counters, Shadow committed lunges):** **can't tell from this render** (CR01 r6dev 16:23). No choreography reach/counter log is published, and close-up behind-the-back framing obscures attack reach.
- **D15 (Inner-line expression gate >= 64 px face, >= 2 of 3 measures):** **partly** (Dark R1p1, `dark/still_0.jpg`). Front (`0°`) and 3/4 (`45°`) visually pass neutral vs shout and neutral vs pain on >= 2 of 3 measures, but the sheet still displays the dropped silhouette-XOR readout instead of the D15 inner-line gate, and profile (`80°`) eye/brow readability is still partly blocked by the side hair lock (N1).

## 3. Findings, ranked by impact

### Finding G1
- **ID:** G1
- **Where:** Fight CR01 r6dev 16:23 (`LOOK_HERE_ENG-20261229-E2E-CR01-r6dev_unreal_20261229_1623.mp4`), 38 disallowed 1-frame drawings: `f48–f49` (00:02.00–00:02.04), `f70–f71` (00:02.92–00:02.96), `f80–f81` (00:03.33–00:03.38), `f109–f113` (00:04.54–00:04.71), `f119` (00:04.96), `f125–f134` (00:05.21–00:05.58), `f147–f148` (00:06.12–00:06.17), `f168–f169` (00:07.00–00:07.04), `f189–f191` (00:07.88–00:07.96), `f197–f201` (00:08.21–00:08.38), `f276–f278` (00:11.50–00:11.58), `f324` (00:13.50).
- **What's wrong:** [Lens: Anime animation director + 3D-anime pipeline specialist] Although CR01 r6dev 16:23 reaches 54.6 % held frame pairs overall, 38 of its 43 one-frame drawings are not allowed launch or limb-smear frames under D2: 12 are unstepped 1s camera pans (`f125–f134`, `f147–f148`), 5 are unstepped 1s recoil and FX shockwave/speed-line frames (`f197–f201`), 12 are multi-frame 1s approach or subtle sub-pixel drift frames breaking 2s holds, and 9 are 1-frame cut-boundary orphans or 1s falling-debris frames. Only 5 one-frame drawings (`f82, f114, f149, f170, f192`) are valid 1-frame launches directly before 4-frame contact holds.
- **Severity:** blocker
- **Owner layer:** engine
- **Fix:** Lock the camera transform, cloth/hair simulation evaluation, Niagara/FX card clocks, and Chaos debris substeps to the single master drawing-ID schedule in Unreal Engine 5.8 Sequencer (stepped constant interpolation on all channels), snap camera cuts strictly to drawing boundaries so no cut leaves a 1-frame orphan before or after it, and allow 1-frame drawing IDs only when tagged `launch` (at most 1 frame immediately preceding a contact hold) or `limb_smear`.
- **Acceptance test:** Run the CPU video stepping gate at 240 px wide (mean abs diff < 0.5/255 = held) on the rendered 24 fps video and cross-check against the drawing-ID schedule: 0 rendered 1-frame drawings lack a `launch` or `limb_smear` tag, 0 consecutive 1-frame drawings occur in a row (max run of 1-frame drawings = 1), 0 camera cuts occur mid-drawing, and rendered drawing-run lengths match the schedule on 100 % of drawings.
- **Expected effect:** Eliminates 100 % of the 38 disallowed 1-frame drawings and removes the 3D-camera-glide and 1s-FX stutter, making the stepped 2s/3s timing hold cleanly across every shot.
- **Confidence:** high

### Finding G2
- **ID:** G2
- **Where:** Fight CR01 r6dev 16:23 (`fight/video.mp4`), opening wide `f0–f47` (00:00.00–00:01.96), behind-the-back beats `f48–f70` (00:02.00–00:02.92), `f109–f149` (00:04.54–00:06.21), `f277–f324` (00:11.54–00:13.50), over-the-shoulder occlusion `f204` (00:08.50), and mesa crash `f229–f276` (00:09.54–00:11.50).
- **What's wrong:** [Lens: Layout and cinematography artist] The camera violates D4 and D5 across CR01 r6dev 16:23: the opening extreme wide holds for 48 frames (2.00 s) with fighters as tiny specks; long combat beats shoot both fighters from behind so neither face nor contact point is visible; at `f204` the near fighter's head blocks the opponent's chest; and during the mesa crash (`f229–f276`) the camera pulls so wide that fighters are < 15 % of frame height, Dark is clipped at the right border (`f249–f276`), and Shadow disappears behind the mesa before impact (`f256–f260`).
- **Severity:** blocker
- **Owner layer:** camera
- **Fix:** Enforce the D4 hard-reject camera solver on every beat including environmental crash beats: cap establishing wide shots at <= 24 frames (1.00 s); reject any candidate camera where both fighters' head forward vectors point > 110° away from the camera for > 1 drawing; reject any candidate where the near fighter's projected head or torso mask overlaps the contact disk; and add a dedicated crash-beat two-shot/side-angle camera rule that keeps the flying fighter and the impact face of the mesa inside the middle 80 % of the frame at >= 25 % fighter height (or cuts to a side-on impact angle on the crash drawing).
- **Acceptance test:** Automated camera-gate check on 100 % of rendered beats: establishing wide duration <= 24 frames; 0 contact drawings with contact-disk visibility < 70 %; 0 outcome or crash-impact drawings with receiver height < 30 % of frame height (head < 48 px at 1080p) or any torso/head pixel clipped by the frame border; and >= 1 fighter's face forward vector within 110° of the camera on >= 85 % of non-establishing combat drawings.
- **Expected effect:** Makes every strike, block, and mesa crash legible with FX off and brings CR01 into compliance with D4 and D5.
- **Confidence:** high

### Finding G3
- **ID:** G3
- **Where:** Fight CR01 r6dev 16:23 (`fight/video.mp4`), `f60–f84` (00:02.50–00:03.50) black ground streak; `f115–f171` (00:04.79–00:07.12) missing/weak foot shadows.
- **What's wrong:** [Lens: Unreal Engine 5.8 technical artist + Rigging TD] A long, solid black streak stretches diagonally across the canyon floor from the fighters' feet across `f60–f84`, reading as a broken projected cast-shadow mesh or degenerate decal. Outside those frames (`f115–f171`), planted feet lack consistent dark contact ellipses, so the fighters float on the orange ground.
- **Severity:** major
- **Owner layer:** lighting
- **Fix:** Replace the stretched cast-shadow projection with a bounded ground-projected shadow proxy (capsule/silhouette proxy clamped to a maximum ground projection length of 2.5× character height and fading to 0 when the light elevation is < 10° above horizontal), oriented strictly opposite the per-cut character light direction (D11), and attach a deterministic contact-ellipse decal/mesh under each foot bone when foot height above ground <= 3 cm (hidden when airborne > 3 cm), stepped with the master drawing ID.
- **Acceptance test:** Automated grounding check on 100 % of frames: 0 shadow-proxy polygons or dark shadow pixels extending > 2.5× character height from the character's root projection; 100 % of frames with foot height <= 3 cm show a contact ellipse of radius 10–25 cm under the planted foot; 0 % of frames with foot height > 3 cm show a contact ellipse; cast shadow azimuth within ±15° of the opposite of the cut's chosen light direction.
- **Expected effect:** Removes the black ground streak completely and grounds every footstep consistently across all camera angles.
- **Confidence:** high

### Finding G4
- **ID:** G4
- **Where:** Fight CR01 r6dev 16:23 (`fight/video.mp4`), mesa crash `f248–f268` (00:10.33–00:11.17) and strike clash `f193–f204` (00:08.04–00:08.50).
- **What's wrong:** [Lens: FX animator] When the fighter crashes through the mesa in CR01 (`f256–f264`), the rock fractures with zero impact flash, zero shockwave ring, and zero dust plume, so the crash reads as raw 3D physics debris popping apart. Conversely, on the `f193–f204` beat, the white shockwave ring runs on 1s and crosses directly over the fighters' torsos.
- **Severity:** major
- **Owner layer:** FX
- **Fix:** Bind every environmental fracture event to the shared single-clock explosion FX rule (1 painted starburst flash for 2 frames on the fracture drawing, 1 thick hard-edged shockwave ring for 3–4 frames, and layered hard-edged dust clouds that linger and fade to alpha 0), all stepped to the master drawing-ID clock; and clip combat shockwave rings by both fighters' foreground depth/masks (dilated 8 px) outside the contact disk so rings frame the impact without crossing bodies.
- **Acceptance test:** Automated FX gate on 100 % of fracture and strike events: fracture events emit exactly 1 flash (2 frames), >= 1 shockwave (3–4 frames), and dust reaching alpha = 0 without pop-out; 100 % of FX cards advance only on master drawing-ID boundaries; FX pixels covering the contact disk <= 20 % (single flash drawing exempt); and 0 shockwave pixels occluding fighter torsos outside the contact disk.
- **Expected effect:** Turns the mesa crash from a silent 3D physics break into a readable Dragon Ball Super impact beat and stops combat rings from cutting across characters.
- **Confidence:** high

### Finding G5
- **ID:** G5
- **Where:** Cast (`cast/still_0.jpg`–`still_3.jpg`, Samples E, F, G, 15:53 CST): thin-cloth outlines on Sample F's coat sleeves/cuffs/tails (`still_0.jpg` row 2, `still_2.jpg`), skirt hems on Samples E and G (`still_1.jpg`, `still_3.jpg`), and missing outer hair silhouette on Samples F and G against the sky (`still_0.jpg` rows 2–3).
- **What's wrong:** [Lens: 3D-anime pipeline specialist + UE 5.8 technical artist] The shared inverted-hull outline rule uses a uniform world-space extrusion that floods thin double-sided cloth (Sample F's coat sleeves, cuff rings, and tails collapse into thick black blobs) and underside skirt hems, while excluding hair cards leaves light hair (Sample F white, Sample G cream) with no readable edge against the bright sky.
- **Severity:** major
- **Owner layer:** character asset
- **Fix:** Replace uniform inverted-hull extrusion with a general vertex/thickness-aware outline rule authored automatically at VRoid import: clamp inverted-hull extrusion distance to `min(base_width_cm, 0.35 * local_mesh_thickness_cm)` (computed once via inward raycast per vertex at import and baked into vertex colour alpha), disable inverted-hull backfaces on open single-sided cloth shells (`local_mesh_thickness < 0.8 cm`) in favour of a screen-space depth/normal edge line of 1.5–2.0 px at 1080p, and apply a 1.5 px outer-silhouette-only depth contour on hair meshes (external boundary only, no internal hair-card lines) tinted to 35 % luminance of the hair shade colour.
- **Acceptance test:** Automated outline check across all cast models (Dark, Shadow, E, F, G) on 36-angle turntables at 1080p: 0 black outline pixels forming a contiguous blob thicker than 6 px on any cloth region (measured via morphological erosion of the outline mask); and >= 90 % of the outer hair-to-sky boundary pixels have a contrast ratio >= 2.5:1 against the sky colour.
- **Expected effect:** Removes the black outline blobs on Sample F's sleeves and skirt hems across every future VRoid character while keeping light-haired characters separated from the sky.
- **Confidence:** high

### Finding G6
- **ID:** G6
- **Where:** Cast (`cast/still_0.jpg`, rows 1–3, all 5 face panels) and Dark R1p1 (`dark/still_0.jpg`, `still_1.jpg`).
- **What's wrong:** [Lens: Anime animation director + 3D-anime pipeline specialist] Samples E, F, and G still render with unmodified VRoid moe eyes (oversized vertical height, multi-stop glossy iris gradients, specular bubbles) and thin pale brows, because Dark's round-1 face rules are still Dark-only morphs; meanwhile Dark R1p1 itself still lacks >= 2× thicker angular brows, a nose bridge/shadow mark at `0°`, a squared jaw corner at `45°`, and simplified `<= 7` clump hair (D9).
- **Severity:** major
- **Owner layer:** character asset
- **Fix:** Promote the D9 face rules into a general VRoid-import asset pipeline rule: automatically flatten iris textures to 2-tone flat cel (base iris + dark pupil + 1 hard small highlight, zero vertical gradient), apply a standard eye-socket bone/blendshape rescale (eye height -22 %, width -7 %, iris scale -12 %) with a bold tapered upper lash strip, thicken brow textures to >= 2.0× default width with an angular arch, bake a small triangular nose-shadow mask driven by head yaw (active at `0°/45°/90°`), and add a subtle jaw-corner vertex/morph rule. Apply the same hair-clump simplification rule (`<= 7` front fringe clumps) during asset authoring.
- **Acceptance test:** Automated character-import checklist on Dark, Shadow, E, F, and G at 1080p close-up (`head >= 250 px`): iris pixel luminance histogram has <= 3 discrete bands (no smooth gradient); eye height / head height <= 0.14; brow stroke thickness >= 2.0× stock VRoid brow; nose shadow mark >= 8 px² visible at `0°`, `45°`, and `80°`; and D15 inner-line expression gate passes on >= 2 of 3 measures at `0°` and `45°`.
- **Expected effect:** Makes every VRoid character brought into the engine read as part of the same Dragon Ball Super cast without per-character manual tweaking.
- **Confidence:** high

### Finding G7
- **ID:** G7
- **Where:** Cast (`cast/still_0.jpg`–`still_3.jpg`), Samples E, F, and G: skin contrast on Sample G (`still_0.jpg` row 3), white/cream hair shading on Samples F and G (`still_0.jpg` rows 2–3), dark coat shadow on Sample F (`still_2.jpg`), and pastel pink dress shadow on Sample G (`still_3.jpg`).
- **What's wrong:** [Lens: UE 5.8 technical artist + 3D-anime pipeline specialist] A single uncalibrated hue-shift shade formula produces uneven contrast across very light and very dark VRoid base textures: Sample G's near-white skin and cream hair lose lit-vs-shadow separation, Sample F's white hair blows out while her dark coat collapses to flat black (no 2-tone split), and Sample G's pale pink dress shifts too aggressively into saturated salmon-orange on the shadow side.
- **Severity:** major
- **Owner layer:** character asset
- **Fix:** Replace the fixed multiplicative/additive hue-shift with a luminance-clamped, perceptual (OKLab/HSV-bounded) 2-tone cel shade rule in the shared UE 5.8 material: clamp lit-albedo luminance to `[0.12, 0.88]` at texture import so pure black cloth stays above 0.12 (allowing a visible darker shadow tone at 0.05) and pure white/cream hair/skin stays <= 0.88 (allowing a visible crisp highlight at 0.96 and a cool/warm shadow step of `ΔL = -0.14` to `-0.22`); cap shadow hue shift to `<= 18°` and saturation boost to `<= +0.15` so pastels do not turn neon or muddy.
- **Acceptance test:** Automated turntable palette audit across Dark, Shadow, E, F, and G: for every material slot (skin, hair, primary cloth), measured lit-vs-shadow luminance difference `ΔL` is within `[0.10, 0.30]` (0 slots collapsed to `< 0.06`, 0 slots clipped to `> 0.95` on lit base), and shadow-vs-lit hue shift is `<= 20°`.
- **Expected effect:** Gives every character—whether dark-dressed, pale-skinned, white-haired, or pastel-clad—the same crisp 2-tone Dragon Ball Super cel readability under one shared material.
- **Confidence:** high

### Finding G8
- **ID:** G8
- **Where:** Canyon r6 (`canyon/still_0.png`, `canyon/still_1.png`, `canyon/video.mp4`, 15:16 CST): cliff silhouettes, close rock, crash mesa, and explosion debris (`f31–f52`) and dust (`f44–f130`).
- **What's wrong:** [Lens: Set asset artist + FX animator] Canyon r6 improves painted cracks, ground streaks, and haze over accepted r4, but the mesa, close rock, and crash-mesa meshes still have flat geometric silhouettes that read as 3D blocks next to the goalpost's rounded, striated cliffs (D12), and the explosion breaks into large, similar-sized 3D shards with thin-outline shockwave rings and rounded-blob dust (D10).
- **Severity:** major
- **Owner layer:** set asset
- **Fix:** Re-author the breakable rock base meshes once with rounded layered shoulders, >= 3 stepped horizontal ledges/undercuts per mesa and boulder, and vertical striation grooves baked into the painted 4-tone material; and configure the Chaos fracture + Niagara debris rule to emit 3 distinct fragment size classes (15 % large chunks, 35 % medium shards, 50 % small flat-shaded chips) paired with a filled hard-edged shockwave ring (thickness >= 4 % of ring diameter) and irregular lumpy 2-tone smoke cards.
- **Acceptance test:** Automated set + explosion check on Canyon r7: crash mesa and close rock each have >= 3 measurable silhouette ledges/undercuts; far-rock luminance >= mid-rock + 10 %; explosion at `f32–f44` contains >= 3 fragment area classes spanning at least a 10:1 pixel-area ratio between largest and smallest class; shockwave ring stroke >= 4 % of ring diameter; and flash count = 1.
- **Expected effect:** Closes the remaining gap between Canyon r6 and the approved goalpost and makes rock explosions read as hand-drawn DBS destruction.
- **Confidence:** high

### Finding G9
- **ID:** G9
- **Where:** Dark topic (`dark/still_0.jpg`, updated 16:25 CST) and Fight topic (`fight/still_1.jpg`, updated 16:23 CST).
- **What's wrong:** [Lens: 3D-anime pipeline specialist] Two published topic stills contradict the current iteration notes (D13): `dark/still_0.jpg` shows the `AT_BobShort` shortened-bob test and the dropped silhouette-XOR `FAIL` bar even though the page notes say the shorter bob was switched off (hair changes are Neco's call) and replaced by the D15 inner-line gate; `fight/still_1.jpg` still shows the old 14:44 fight contact sheet beside the new 16:23 CR01 video.
- **Severity:** minor
- **Owner layer:** character asset
- **Fix:** Automate topic-page sheet publishing so every `still_*.jpg` carries the exact build revision hash of the active video/asset and replaces the dropped silhouette-XOR footer with the D15 inner-line pass/fail readout.
- **Acceptance test:** Site build gate verifies 100 % of `still_*.jpg` files on every topic page match the active iteration timestamp/revision hash in that page's metadata, and 0 Dark expression sheets print the deprecated silhouette-XOR gate.
- **Expected effect:** Prevents reviewers and downstream agents from judging switched-off test assets or stale renders.
- **Confidence:** high

## 4. Answers to the open questions (Part B)

**Q1. Cast — material slots/rules reading differently across Samples E, F, and G under the identical Dark v2 layer, with one general rule and numeric test each:**

1. **Eyes (iris, highlights, lids, brows):** All three keep VRoid's large glossy gradient eyes and thin pale brows (E: teal gradient; F: neon green/cyan heterochromia; G: glossy blue), reading as moe VRoid rather than DBS.
   - *General rule:* Auto-flatten iris textures to <= 3 discrete cel bands at import, apply uniform eye-box rescale (height -22 %, width -7 %, iris -12 %), add a bold tapered upper lash strip, and thicken brows >= 2.0× stock width.
   - *Numeric test:* Iris luminance histogram has <= 3 discrete bands; eye height / head height <= 0.14; brow stroke >= 2.0× stock VRoid width at 1080p close-up (`head >= 250 px`).
2. **Skin (value & face shadow contrast):** Sample E reads balanced warm peach, Sample F has a visible pink-peach lower-jaw shadow, and Sample G's near-white skin washes out face planes and makes the 3/4 face shadow nearly invisible.
   - *General rule:* Clamp lit skin albedo luminance to `[0.65, 0.86]` at import and enforce a fixed perceptual shadow step `ΔL = -0.14` to `-0.18` (with hue shift <= 15°) driven by the D8 anatomical face-shadow masks.
   - *Numeric test:* Lit skin mean luminance within `[0.65, 0.86]` and lit-vs-shadow skin `ΔL` within `[0.12, 0.20]` across all cast members on the 45° and 80° views.
3. **Hair (value contrast, shadow mass, sky separation):** Sample E (tan) holds a clean 2-tone cel read; Sample F (white/silver) blows out into noisy strand highlights with weak underside shadow; Sample G (pale cream) flattens against the bright sky with almost no shadow or edge separation.
   - *General rule:* Clamp hair base luminance to `<= 0.84` (reserving `0.94–0.98` for the stepped highlight band and `ΔL = -0.16` to `-0.22` for the underside shadow mass), and add a 1.5 px outer-silhouette-only depth contour on hair meshes tinted to 35 % luminance of the hair shade colour (no internal hair-card ink).
   - *Numeric test:* Hair lit-vs-shadow `ΔL` within `[0.14, 0.26]`, highlight band covers 8–18 % of lit hair pixels, and >= 90 % of hair-to-sky boundary pixels achieve contrast ratio >= 2.5:1.
4. **Outline (inverted-hull thickness on thin cloth & hems):** Sample F develops heavy black outline blobs on her thin coat sleeves, cuffs, and coat tails; Samples E and G show chunky dark edge clumps along skirt undersides.
   - *General rule:* Bake per-vertex local mesh thickness at import via inward raycast, clamp inverted-hull extrusion to `min(base_width_cm, 0.35 * local_thickness_cm)`, and switch open thin cloth shells (`thickness < 0.8 cm`) from inverted-hull to a 1.5–2.0 px screen-space depth/normal edge line.
   - *Numeric test:* 0 outline blobs > 6 px thick on any cloth region across all 36 turntable angles at 1080p.
5. **Cloth (dark collapse & pastel hue-shift):** Sample F's dark coat tails collapse into solid black with no 2-tone separation, Sample E's green apron shifts muddy olive-brown in shadow, and Sample G's pale pink dress shifts too aggressively into saturated salmon-orange on the back.
   - *General rule:* Clamp cloth base luminance to `[0.12, 0.86]` so dark garments preserve a 2-tone shadow step (`ΔL >= 0.08`), and bound the cel shadow hue shift to `<= 18°` and saturation delta to `<= +0.15` in perceptual colour space.
   - *Numeric test:* Every cloth material slot has lit-vs-shadow `ΔL` within `[0.08, 0.28]`, shadow hue shift `<= 18°`, and 0 non-outline cloth pixels with luminance `< 0.04` on the lit side.

**Q2. Engine gates:** Skipped — the Engine topic is not published on the repo or live site yet.

## 5. Anything we didn't ask about but should

- **DESIGN QUESTION for Neco (already logged as N1):** In `dark/still_0.jpg`, the test haircut `AT_BobShort` is still displayed on the topic page while the notes say it was turned off. Confirm that Dark keeps her original bob length, and decide on N1 (whether the one profile side lock may be shifted slightly behind the eye line so the eye shows in profile).
- **CR01 stepping vs drawing-ID schedule:** The CPU gate caught 177/324 held pairs, which passed the `>= 45 %` aggregate bar even though 38 one-frame drawings slipped through (including a 10-frame unstepped camera pan at `f125–f134` and 5 unstepped FX frames at `f197–f201`). Adding the G1 rule ("0 untagged 1-frame drawings; max consecutive 1-frame run = 1") to the CPU stepping gate will stop aggregate percentages from hiding local 1s glides.

FINAL
— Grok
