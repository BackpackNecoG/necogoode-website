— ChatGPT · 2026-12-30T18:16:42.267Z

## 1. Verdict — v1.7 final face pass

**Partly: retain v1.7 and make one bounded correction pass on nose, mouth and ears before closing the character assets.** Apply the same construction rules to Dark and Shadow, with their accepted colours.

- **Nose — partly.** Image 1, AFTER column: the new central stroke and triangular patch establish a nose, but the frontal stroke reads as a straight stick. Images 3–4 show different marks on opposite turns without demonstrating a consistent relationship to the light. The approved sheets, Images 9–10, use a shorter, tapered, bent accent with a compact shadow.
- **Mouth — partly.** Images 1–4: the neutral mouth is a pale lavender-grey horizontal sliver. The approved neutral mouths in Images 9–10 are darker, narrower strokes with tapered ends. Image 5 provides a usable profile lip silhouette; it does not establish expression performance.
- **Ears — partly.** Images 2–5 preserve the pointed silhouette, but each visible ear is largely a flat fill with one long internal stripe. Images 9–10 show a branching anatomical fold and a distinct recessed inner shadow, especially at three-quarter and profile views.

Images 6–8 establish the full-body context; their facial details are too small to certify individual pixel widths. All dimensions and hex values below are **proposed build targets**, estimated from the supplied sheets, not measured source colour samples. Only stills are needed for this review. No motion verdict is inferred from the supplied sampled video frames.

## 2. Status of accepted decisions

| Decision | Status for this review | Evidence |
|---|---|---|
| v1.7 eyes accepted | Preserved; excluded from grading | Images 1–5. No eye changes requested. |
| Twins intentionally share facial construction | Preserved | Images 2–5. Use one shared feature system. |
| Six-head proportions and leg ruling | Preserved; excluded from grading | Images 6–8. |
| D18: accepted sheets govern face, ears and colours | Partly met in the reviewed areas | Images 9–10 versus Images 1–5: nose accent, neutral mouth colour and ear interior still differ. |
| D9: nose mark across turns | Partly met | Marks exist in Images 2–5, but the frontal stick and triangular patch need correction. This is not a reversal of the accepted eyes or design. |
| D8: light-driven face-shadow behaviour | Cannot certify from these stills | No fixed-camera light sweep or fixed-light orbit is supplied. Recommendations below concern only the nose and ear shadows. |
| D15/profile expression performance | Cannot certify | Current v1.7 inputs show neutral views. Images 9–10 are expression targets, not evidence that v1.7 expressions pass. |

Other decisions concern work outside this final nose/mouth/ear scope and are not regraded.

## 3. Five practical fixes, ranked by impact

**ID: C2401 — Restore ear structure.**

- **Where:** v1.7 Images 2–5, both characters; compare approved Images 9–10, neutral front/three-quarter/profile.
- **Lens:** anime drawing and character modelling.
- **What's wrong:** the long internal stripe describes an elongated triangle rather than the sheet's folded ear bowl. The recessed root lacks a clearly separated shadow shape.
- **Severity:** major.
- **Owner layer:** character asset.
- **Fix:** author a shallow bowl and forked inner ridge once; use UV-mask fold ink and a separate recessed-shadow mask. Keep the accepted external ear dimensions.
- **Acceptance test:** at head height H=648 px, each unobscured ear shows one main fold and one root branch, with fold width 1.5–2.0 px. At H=110 px, retain at most one main fold per ear and one connected root-shadow region. Test yaw 0°, ±45°, ±90°.
- **Expected effect:** replace the single-stripe interior with two anatomical cues in close-up and one simplified cue at full-body distance.
- **Confidence:** high on the visual mismatch; medium on final numeric tuning.

**ID: C2402 — Replace the frontal nose stick with a bent, tapered accent.**

- **Where:** Image 1 AFTER, both rows; Image 2 front; approved Images 9–10 front neutral.
- **Lens:** anime drawing and material construction.
- **What's wrong:** the continuous vertical stroke and separate triangular patch make the nose look assembled from two symbols. The sheet integrates a short accent with a compact tip/base shadow.
- **Severity:** major.
- **Owner layer:** character asset.
- **Fix:** use an authored distance-field nose accent with front/three-quarter visibility masks, plus an anatomical light-driven nose-shadow mask. At profile, let the mesh silhouette carry the bridge and tip.
- **Acceptance test:** H=648 px: accent length 0.30–0.40 × nearer-eye opening width, maximum width 2.0–2.5 px; no duplicate interior bridge at |yaw|≥80°. H=110 px: zero separate bridge-ink pixels.
- **Expected effect:** one connected close-up nose accent; zero redundant profile bridge strokes.
- **Confidence:** high.

**ID: C2403 — Correct the neutral mouth colour and shape.**

- **Where:** Images 1–4, both characters; approved Images 9–10 neutral row.
- **Lens:** anime drawing and facial rigging.
- **What's wrong:** the pale cool mouth resembles a small highlight rather than the sheet's dark lip separation.
- **Severity:** major.
- **Owner layer:** character asset.
- **Fix:** replace the existing neutral mouth paint with a warm dark, tapered material line anchored to the lip seam. Use actual lip geometry and cavity shading when the mouth opens.
- **Acceptance test:** H=648 px: neutral mouth width 0.11–0.14 × face width, centre thickness 1.5–2.0 px; H=110 px: one connected 0.8–1.0 px line with no separate corner dots. Check both characters at yaw 0° and ±45°.
- **Expected effect:** one readable neutral mouth at both requested distances, with no lavender highlight strip.
- **Confidence:** high.

**ID: C2404 — Make nose and mouth transitions continuous across turns.**

- **Where:** Images 2–5 provide four discrete neutral views; intermediate angles and current expressions are unknown.
- **Lens:** rigging and real-time anime pipeline.
- **What's wrong:** these stills cannot establish that line variants, mouth corners and nose shading remain attached and undoubled during a turn.
- **Severity:** minor verification gap; potentially major if transitions fail.
- **Owner layer:** character asset.
- **Fix:** drive authored visibility masks and profile mouth correctives from head-local view yaw. Drive shadows separately from head-local key-light direction. Depth-test every feature against the face.
- **Acceptance test:** render yaw −90° to +90° in 5° increments, neutral/shout/pain, at H=648 and 110 px: zero detached line pixels, zero strokes visible through the face, zero duplicate nose accents. At H=648, the profile shout opening must reach at least 0.08H vertically.
- **Expected effect:** verify all 228 character/angle/expression/size combinations without per-shot repairs.
- **Confidence:** high on the method; current performance unknown.

**ID: C2405 — Add explicit facial-detail distance rules.**

- **Where:** close-ups Images 1–5 versus full-body Images 6–8.
- **Lens:** Unreal technical art and TV image readability.
- **What's wrong:** one texture footprint cannot preserve close-up taper while preventing tiny nose and ear strokes from breaking into isolated pixels at full-body distance.
- **Severity:** minor.
- **Owner layer:** character asset.
- **Fix:** supply projected head height and final output resolution to the character materials; filter distance-field lines analytically and fade optional detail by size.
- **Acceptance test:** test H=80, 110, 165, 240 and 648 px at final output resolution. Within each fixed-size 24-frame hold, connected-component count must remain constant; for interior lines, pixels outside a 1 px dilation of the preceding frame's mask must total ≤1% of line area.
- **Expected effect:** eliminate isolated subpixel bridge/ear-branch fragments while retaining mouth and external silhouettes.
- **Confidence:** medium until tested with the production antialiasing settings.

## 4. Requested look and build specification

The following is the proposed content for `chatgpt/drama/face_final_v34.json`. It is provided here as review content; no repository write or commit is claimed. The public review above is the accompanying answer text.

```json
{
  "nose": {
    "look": {
      "applies_to": "Dark and Shadow; shared construction, accepted individual skin colours",
      "measurement_basis": "H = projected crown-to-chin height in final output pixels; F = cheek-to-cheek face width; E = nearer eye opening width. Close-up reference H=648 at 1080p. Values are proposed targets, not source pixel measurements.",
      "line_colour_srgb": "#674C43",
      "close_up": "One short bent accent, not a full drawn bridge. Length 0.30-0.40E; maximum thickness 2.0-2.5 px at H=648. Centre the accent on the projected nose-tip/base region. Its upper endpoint sits approximately 0.15-0.25E above the tip; its short lower hook extends approximately 0.08-0.12E toward the shadow-side nostril base. Taper from the lower bend toward the upper endpoint; taper the hook toward its outer end.",
      "shadow": "One compact tip/base wedge, width 0.12-0.18E and height 0.08-0.12E. Root it beneath the nose tip on the side away from the key. Begin with a warm shade 8-12 CIELAB L* below the accepted skin base, using #C29C88 only as an initial swatch for the pale skin shown. No detached triangle and no vertical half-nose band. Camera screen-left key places the shadow on the nose's screen-right-facing side when frontal; use transformed light direction as the head turns.",
      "turns": "Front: short bent accent. Three-quarter: expose the appropriate side accent and attached underside wedge. Profile: the real bridge/tip silhouette replaces the interior bridge; only a small underside accent may remain if separately visible.",
      "full_body": "At nominal H=110 px, remove bridge ink and the lower hook. Retain the actual nose silhouette. Retain at most one filtered warm tip/base shadow mark, approximately 1-2 px across, if its authored projection supports it; otherwise fade it out rather than enlarging it into a dot."
    },
    "build": [
      "Use a UV-anchored signed-distance material mask for nose ink. Do not use normal/depth post-process edges for this stylised interior feature: those would expose incidental nose facets. Store authored front and left/right three-quarter masks with a shared anatomical anchor.",
      "Evaluate view yaw from head-local camera direction. Front weight is 1 through |yaw|=20 degrees and fades to 0 by 40 degrees. Three-quarter weight rises over 20-40 degrees and fades over 65-80 degrees. Blend distance fields before thresholding so two complete strokes do not coexist. Mirrored mask selection follows view side, not light side.",
      "Use a separate authored anatomical shadow mask, with left/right light variants selected from the key vector transformed into head space. Keep view visibility and shadow-side selection independent. For frontal elevation below 10 degrees, fade the underside wedge; reach full strength by 25 degrees. A frontal overhead key can retain a centred underside shadow without inventing a lateral wedge.",
      "At |yaw|>=80 degrees, disable interior bridge ink. Use the face's existing silhouette outline around the actual nose mesh, with authored outline-normal smoothing to avoid facet spikes.",
      "Cost: approximately 2-3 additional packed mask samples in the existing face material, no extra draw call. Reuse the shared face mask atlas. Main risk: doubled marks or sliding during yaw blending. Fix by matching UV anchors, blending fields before coverage evaluation, and testing 5-degree yaw increments."
    ]
  },
  "mouth": {
    "look": {
      "line_colour_srgb": "#59423B",
      "close_up": "Neutral lip separation is 0.11-0.14F wide and 1.5-2.0 px thick at H=648. Centre it on the facial sagittal plane; place its centre about 0.38 of the distance from nose base to chin, measured downward from the nose base. Keep the curve nearly horizontal, with vertical excursion <=0.015F. Both ends taper from the middle thickness to zero over the outer 20 percent of each half.",
      "corners": "Neutral has no detached corner dots. At close range, a tension corner may join the seam for <=0.02F, tapering outward. It must follow its lip-corner rig vertex and disappear when occluded.",
      "shadow": "Neutral has no lavender lip highlight and no lower-lip patch. For open expressions, use a warm dark cavity, initial #38282B, with separately authored teeth and tongue; cavity colour is occlusion, not a screen-left/right face-shadow wedge.",
      "full_body": "Keep one continuous neutral seam, approximately 0.8-1.0 px thick at H=110. Remove separate tension corners and lower-lip accents. Open-mouth expressions keep their actual opening silhouette, cavity and tooth mass; do not replace them with a neutral line."
    },
    "build": [
      "Use a UV-anchored signed-distance material line for the closed seam and any connected tension corners, with lip vertices carrying the UVs through deformation. Do not outline the neutral seam with an inverted hull or screen-space normal detector.",
      "Use actual lip-ring geometry, jaw motion and a recessed mouth cavity for shout/pain. Add authored profile correctives driven by expression weight and |view yaw|: zero corrective below 45 degrees, full corrective by 80 degrees. Move lip vertices rather than projecting a mouth decal through the cheek.",
      "Fade the closed-seam mask as the lips separate; reach zero when the opening is 0.01H high. The cavity supplies the opening's dark boundary. Cull far-side corner features by face depth and view visibility; never keep both profile corners visible through the face.",
      "Cost: 1 packed mask sample, typically no extra draw for the closed seam; cavity cost depends on existing mouth material sections. Correctives add morph evaluation but no necessary material pass. Main risks: line stretching, doubled seam/cavity boundary and profile detachment. Fix with lip-anchored UVs, opening-driven seam fade and angle-expression corrective tests."
    ]
  },
  "ears": {
    "look": {
      "outline_colour_srgb": "#30282B",
      "fold_colour_srgb": "#79584A",
      "close_up_outline": "Preserve accepted tip, length and attachment. External outline 2.0-3.0 px at H=648. Taper the final 10 percent approaching the tip to approximately 60 percent of main width; do not create a black tip cap.",
      "fold_position": "Define ear length L from visible bowl root to tip. Main fold starts near 0.18L inside the root and runs toward 0.75-0.85L, inset approximately 0.15-0.22 of local ear thickness from the upper rim. Add one curved root branch turning into the lower bowl over approximately 0.15-0.25L. Match the sheet's forked structure, not a straight stripe from root to tip.",
      "fold_weight_and_taper": "Main fold 1.5-2.0 px at H=648; root branch 1.0-1.5 px. Main fold is thickest at the bowl junction and tapers toward its outer endpoint. Root branch tapers toward the lower attachment.",
      "shadow": "A connected crescent or triangular bowl shadow sits inside the root, below the upper rim, covering approximately 15-25 percent of visible inner-ear area. Start 10-15 CIELAB L* below accepted skin with a warm hue, initial #C49A84. The bowl is recessed on both ears, but key-facing ears receive a smaller shadow; the ear turned away from the screen-left, 30-degree-elevated key receives the larger connected region. No full-ear dark fill.",
      "turns": "Front: narrow pointed wedge with a visible bowl cue at each root. Three-quarter: nearer ear shows the bowl and branching fold; the far ear compresses and is depth-occluded naturally. Profile: the exposed ear shows its full bowl and main ridge. Do not rotate ear interiors to face the camera.",
      "full_body": "Retain external silhouette and a single connected root shadow. Retain one main fold at 0.8-1.0 px only where it projects to at least 3 px length and the visible ear interior is at least 6 px thick. Remove the small root branch below H=240."
    },
    "build": [
      "Model the bowl and one shallow inner ridge into each accepted ear mesh; do not change external dimensions. Use geometry for volume and occlusion, a UV distance-field mask for fold ink, and no normal map. A normal map alone cannot preserve a reliable bowl silhouette or stable two-tone boundary during a 0-90 degree turn.",
      "Use the existing two-tone material with authored smoothed normals and a bowl vertex-colour or UV mask. Compute illumination from the head-local key vector. Use the bowl mask to confine the recessed shadow; avoid shading every small triangle independently. Keep the fold ink anatomical and fixed to the ear while the shadow responds to light.",
      "Use the existing inverted hull for external silhouette only. Suppress unwanted interior hull creases with authored outline normals and extrusion weights. Apply a screen-space distance-to-tip extrusion mask in the hull material for the tip taper.",
      "Cost target: <=150 added vertices per ear in the close-up mesh, fewer in lower LODs; 1-2 packed mask samples; no new ear material section. Existing hull draw is reused. Main risks: dark facet bands, tip spikes and internal line breakup. Fix with smooth shading normals, tip extrusion taper, analytical distance-field filtering and the explicit distance thresholds."
    ]
  },
  "distance_rules": [
    {
      "rule": "Supply H from camera projection and head bounds, not camera distance alone. Use final output pixels; compensate for render percentage when calculating shader widths. For an internal render height R and output height O, internal stroke width = target output width * R/O."
    },
    {
      "rule": "For active lines use w(H)=clamp(w648*H/648,wmin,wmax). Widths are full stroke widths. Nose: w648=2.25,wmin=0.8,wmax=2.5. Mouth: 1.8,0.85,2.0. Ear main fold: 1.75,0.8,2.0. Ear silhouette: 2.5,1.0,3.0. Apply the visibility fades separately; a minimum width does not force hidden detail to remain."
    },
    {
      "rule": "Nose bridge ink: zero at H<=165, full at H>=240, smooth coverage fade between. Ear root branch: zero at H<=240, full at H>=360. Mouth tension corners: zero at H<=240, full at H>=360. Neutral mouth seam and external silhouettes remain at H=110."
    },
    {
      "rule": "For main ear folds, multiply coverage by smoothstep(3,5,projected_length_px) and smoothstep(6,9,visible_interior_thickness_px). For nose shadow, fade when its projected support is below 1 px; never force it into a minimum-size floating dot."
    },
    {
      "rule": "At 720p full-body H=110: neutral mouth 0.85 px; ear silhouette 1.0 px; nose bridge off; ear root branch off; optional main ear fold 0.8 px if support tests pass. At the equivalent 1080p framing H=165: mouth 0.85 px; ear silhouette 1.0 px; nose bridge off. At 1080p close-up H=648: use the full specified widths."
    },
    {
      "rule": "Use derivative-based coverage on distance fields, ordinary mipmaps, no temporal dithering. Evaluate geometry and morph changes on the accepted drawing clock; evaluate pixel footprint from the actual camera projection. Do not quantise line width into abrupt size steps."
    },
    {
      "rule": "Budget a shared 1024x1024 linear RGBA8 mask atlas for the twins, approximately 5.33 MiB including mipmaps uncompressed. Pack compatible fields and masks; final compression must preserve signed-distance accuracy. Profile the actual format and cooked size rather than assuming lossless BC compression."
    }
  ],
  "top_actions": [
    {
      "rank": 1,
      "area": "ears",
      "action": "Author shallow ear bowl, forked fold ink and connected recessed shadow while preserving the accepted outer shape.",
      "acceptance_test": "H=648: main fold 1.5-2.0 px, one root branch per unobscured ear. H=110: root branch absent, <=1 main fold and one connected root-shadow region per ear. Check yaw 0,+/-45,+/-90 degrees."
    },
    {
      "rank": 2,
      "area": "nose",
      "action": "Replace the frontal stick with one tapered bent distance-field accent and an attached light-driven tip/base wedge.",
      "acceptance_test": "H=648: accent length 0.30-0.40E, maximum width 2.0-2.5 px. H<=165: bridge ink absent. |yaw|>=80 degrees: no interior bridge duplicate."
    },
    {
      "rank": 3,
      "area": "mouth",
      "action": "Use warm dark neutral seam ink, tapered ends, lip-anchored deformation and opening-driven seam fade.",
      "acceptance_test": "H=648: seam width 0.11-0.14F and thickness 1.5-2.0 px. H=110: one connected 0.8-1.0 px seam with no detached corner components."
    },
    {
      "rank": 4,
      "area": "nose and mouth",
      "action": "Validate view-mask transitions and neutral/shout/pain profile correctives separately from light-driven shadows.",
      "acceptance_test": "Both characters, 19 yaw samples from -90 to +90 degrees, 3 expressions, 2 sizes: zero detached, through-face or duplicate feature strokes across 228 renders. H=648 profile shout opening >=0.08H."
    },
    {
      "rank": 5,
      "area": "distance rules",
      "action": "Implement output-pixel line widths, analytical filtering and projected-support detail fades.",
      "acceptance_test": "At H=80,110,165,240,648, fixed-camera 24-frame holds have constant interior-line component count and <=1 percent line pixels outside a 1 px dilation of the preceding frame mask."
    }
  ]
}
```

**Answers by requested area:**

1. **NOSE:** use material-mask ink, a separately light-driven anatomical shadow and the actual profile silhouette. At full-body distance, the bridge disappears. Do not make its disappearance a failure of the older nose-mark checklist.
2. **MOUTH:** use material-mask seam ink for closed lips, geometry for open lips and cavity, and expression/view-driven profile correctives. At full-body distance, the seam or expression opening survives; small corner accents disappear.
3. **EARS:** use geometry for the bowl/ridge, material-mask ink for folds and the existing hull for the external contour. At full-body distance, preserve the silhouette and root shadow; simplify the interior.
4. **Distance and cost:** use the explicit H-based rules above. Extra draw-call target is zero if the existing face, ear, cavity and outline sections can be reused. GPU milliseconds are unknown until measured in the production renderer.
5. **Closeout:** approve only after the neutral turn and expression/size matrix passes. No additional character design change is requested. All recommendations are once-authored assets plus reusable UE 5.8 rules; none requires frame painting, per-shot repair or relaxation of no-shared-space constraints.

FINAL
