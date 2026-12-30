— ChatGPT · 2026-12-30T21:05:20.951Z

**CURRENT_STATE — Round 29 / v39**
Locked: Dark + Shadow v1.7; height 1.777 m; six heads; eyes v1.7; matching twin faces; nose and mouth L0; face ink `#1F1716`; light-following nose shadow; canyon and sky. **The sole task is rebuilding the ears from anatomy.** v38 is superseded. No locked item is reopened.

Neco’s brief: “first look up what an ear looks like rather than just trying to copy the image… elvish ears… go for a more realistic approach and animify that… they need to be properly connected to the face… meshed in with the hair… when the hair sways, the ears remain.”

This is an independently proposed construction plan, not approval of an existing rebuild. Dimensions below are initial engineering targets. Sheet proportions are approximate readings of the supplied images; hidden roots and physical depth cannot be measured reliably from these drawings. Hex colours are provisional visual matches, not verified pixel samples. Plan, machine-readable specification and public answer are supplied inline; no files were committed.

## 1. Verdict and accepted baseline

**Current ears: no.** Image 2’s front panel shows a narrow painted upper stripe, a closed ring near the root and a brown patch underneath. Its middle panel exposes a broad, nearly flat surface terminated by a straight hair boundary. Its profile panel gives the ear a pointed silhouette but does not establish a rolled edge, recessed bowl or fleshy lower attachment. Changing orientation alone cannot supply those missing structures.

**Design baseline: D18 accepted Dark and Shadow sheets, Images 3–6.** In Image 3’s top-middle and top-right heads, the upper rim encloses an elongated recess, the lower internal contour curls toward the root, and the lower ear rounds into its attachment. Image 5’s equivalent Shadow views repeat that construction. Preserve the shared design and use one ear mesh for both characters.

Image 7 reports front-axis angles of 21.6° for the sheet versus 31.6° for the old model, and profile angles of 28.3° versus 51.8°. These are useful initialization clues, not new measurements or proof that a particular 3D rotation is correct: the overlay explicitly estimates the root under hair.

Fight and canyon are outside this round’s scope. Their supplied video evidence consists of sampled frames; it is not used to infer ear motion or certify attachment stability.

## 2. Previous decisions and five ranked practical fixes

D18 ear design: **not met**, comparing Image 2 with Images 3 and 5. Locked v1.7 character decisions remain closed. The supplied historical ledger does not establish a newer ear acceptance; do not treat the old ladder as an accepted asset. Other historical decisions are not re-adjudicated in this ear-only competition.

### C3901 — Build the anatomical volume

**Where:** Image 2, all three panels; accepted Images 3 and 5, top-middle/profile heads.

**Lens:** anatomical modelling / 3D-anime pipeline.

**What’s wrong:** The current interior reads as symbols painted onto a plate. The isolated ring resembles jewellery because it does not connect to a believable cartilage structure.

**Severity:** major.

**Owner layer:** character asset.

**Fix:** Replace the VRoid ear and `AT_EarSheet` deformation with one continuous, volumetric pinna: rolled helix, connected antihelix, recessed concha, tragus, antitragus and rounded lobe. Extend the upper helix/scapha into the elf point. Use the dimensions and topology in answer 2.

**Acceptance test:** At 1080p with head height normalized to 300 px, the 45° test must show separate rim and bowl regions, each at least 3 px wide over a continuous 12 px segment. Mesh cross-sections must confirm the selected bowl depth within ±0.5 mm.

**Expected effect:** Replace the three disconnected interior marks visible in Image 2 with one connected anatomical structure; establish two independently readable depth levels.

**Confidence:** high on diagnosis; medium on initial dimensions.

### C3902 — Make the head connection structural

**Where:** Image 2, middle panel, straight hair/ear boundary and concealed root.

**Lens:** rigging / technical direction.

**What’s wrong:** Hair hides the mounting area so completely that the ear reads as an inserted accessory. A still cannot prove whether the existing ear is welded or how it behaves under sway.

**Severity:** major.

**Owner layer:** character asset.

**Fix:** Weld the new root into the head. Give the pinna 100% head-bone weighting. Author an ear clearance envelope and reshape only the local concealed hair surface around it; constrain moving hair against that envelope.

**Acceptance test:** Zero unwelded edges on the attachment loop; zero hair–ear triangle penetrations and zero rendered penetration pixels throughout the sway suite; maximum ear displacement relative to the head ≤1 mm.

**Expected effect:** One continuous skin attachment and zero motion-driven ear cuts across the tested motion envelope.

**Confidence:** high on construction method; current rig behaviour unknown.

### C3903 — Fit one mesh to the approved views

**Where:** Image 1’s front/profile ladder, Image 7 overlay, Images 3 and 5 neutral heads.

**Lens:** animation director / model-sheet supervision.

**What’s wrong:** The ladder changes presentation but retains the plate construction. Image 7 also shows a substantially steeper old profile axis than the reference.

**Severity:** major.

**Owner layer:** character asset.

**Fix:** Fit one mirrored mesh simultaneously to front, 45° and profile sheet views. Initialize root-to-tip elevation around 22° in front and 28° in profile, then optimize the silhouette with cameras fixed by head landmarks. Do not rotate or reshape the ear separately per camera.

**Acceptance test:** Visible-ear silhouette IoU ≥0.90 front, ≥0.88 three-quarter and ≥0.90 profile; 95th-percentile contour error ≤0.015 head height. Both characters must pass using the same ear geometry.

**Expected effect:** Bring all three approved projections within explicit contour tolerances rather than selecting a flattering single view.

**Confidence:** medium; sheet projection and hidden-root ambiguity remain.

### C3904 — Replace painted symbols with restrained toon shading

**Where:** Image 2, upper stripe, root ring and brown patch; Image 3, top-middle ear.

**Lens:** UE technical art / anime colour and ink.

**What’s wrong:** The painted stripe and detached patch describe neither a bowl nor a coherent light-facing surface.

**Severity:** major.

**Owner layer:** character asset.

**Fix:** Use shared skin base/shade colours, one connected cavity mask and two open inner ink strokes. Drive exposed ear shading with the locked character light. Keep the cavity darkening attached to anatomy without permanently painting a directional shadow across the ear.

**Acceptance test:** Skin-tone difference across the welded root ΔE00 ≤2 under identical lighting; zero detached closed-ring ink components; zero shadow changes during a camera-only orbit at fixed head and light transforms.

**Expected effect:** Remove the jewellery reading and produce a light-responsive ear with two skin tones and restrained recess darkening.

**Confidence:** high on material structure; medium on provisional swatches.

### C3905 — Publish a reproducible ear gate

**Where:** Image 1’s comparison layout; missing new-mesh turntable and sway evidence.

**Lens:** UE validation / pipeline direction.

**What’s wrong:** Existing stills cannot verify a seamless back attachment, fixed head weighting or hair clearance throughout motion.

**Severity:** major.

**Owner layer:** character asset.

**Fix:** Add one repeatable UE 5.8 test map with fixed cameras, controlled light, sway animation, diagnostic buffers and numerical reports. Compare every candidate to the same accepted-sheet traces.

**Acceptance test:** Both characters pass every test in answer 6 at all specified views and every rendered exposure, including held drawings. Untested checks report `unknown`, never `pass`.

**Expected effect:** Make selection depend on one reproducible suite with zero unreported gates.

**Confidence:** high.

## 3. Complete plan — answers to the six questions

### 1. Anatomy first

**Human structure.** The helix is the rolled outer cartilage rim. Inside it, the scapha is the elongated groove separating helix from antihelix. The antihelix is a branching ridge: its superior and inferior crura surround the triangular fossa. The concha is the deeper bowl beside the ear opening; the crus of the helix divides its upper cymba from its lower cavum. The tragus guards the opening anteriorly; the smaller antitragus sits opposite it, separated by the intertragic notch. The lobe is soft tissue below the cartilage and must have a rounded underside rather than a sharp sheet edge.

The visible dark opening is the entrance to the external auditory canal. **The eardrum is deeper inside the canal and should not be drawn or modelled as a visible ring on the outer ear.** Give the canal a short, occluded recess, not a hole through the head.

The anterior root attaches continuously beside the temple and preauricular cheek. The posterior surface rises away from the skull and returns through a shallow sulcus. Establish a roughly 50 mm vertical attachment, with a 10–15 mm transition into surrounding head topology. Begin with 20° posterior pinna stand-off from the local skull tangent at the root. This local mounting angle is separate from root-to-tip direction.

**Elf modification.** Extend the upper helix and scapha into the point. Keep the concha, tragus, antitragus and lobe near the head; stretching the entire ear would produce an oversized bowl and jewellery-like root detail. Allocate approximately 55–60% of root-to-tip length to the elongated outer portion, with the remaining 40–45% containing the proximal anatomy.

At 1.777 m / six heads, use head height **H = 296.2 mm** as a scale reference. Approximate visible root-to-tip projections in Images 3 and 5 are about **0.30–0.34H front**, **0.38–0.44H three-quarter**, and **0.34–0.40H profile**, depending on root visibility. These are tracing search ranges, not completed measurements. They do not determine depth.

Start with 112 mm 3D root-to-tip length. A useful head-local initialization is approximately **86 mm outward, 63 mm posterior, 34 mm upward** from root centre to tip. Its projected axis elevations are about 22° front and 28° profile. Fit the actual silhouette afterward; do not infer a unique mesh from these angles.

**Anime simplification.** Preserve real geometry for the outer rim, bowl, main antihelix, tragus, lobe and tip. Keep the two crura and triangular fossa shallow; they may disappear into one broad form at medium distance. Use at most two primary internal ink strokes: an open upper fold and an open proximal bowl/antihelix curve. Use two skin tones, with cavity darkening confined to the deepest recess. This supports the DBS TV target without turning the ear into a photoreal anatomical study.

### 2. Geometry, Blender, UVs and normals

**Chosen method: box modelling with a sculpted reference proxy.** The final topology must be deliberately placed around the folds; automated retopology is unnecessary for this small, symmetric asset.

1. Work in metres, apply object scale and preserve a copy of the locked head. Remove only the old ear faces and the smallest necessary mounting patch. Disable the old ear shape-key contribution so the new mesh is never double-deformed.
2. Build one ear with a 24–32 vertex outer contour and a 12–16 vertex root loop. Mirror across the head centre plane. Match front/profile contours before building tiny folds.
3. Add three continuous bands around the outer contour: rim crest, inner rim return and scapha floor. Carry the helix toward the root as a connected fold. Close the posterior shell.
4. Inset the proximal bowl and move its floor posteriorly. Build antihelix ridges around the bowl, split the superior region into two shallow crura, and retain a triangular depression between them.
5. Form the tragus and antitragus from the same surface. Add a shallow intertragic notch. Close the canal recess 6–8 mm behind its entrance.
6. Round the lobe independently of the cartilage bands. Give the terminal point a 1.0 mm radius at the selected setting; do not collapse it to a zero-area spike.
7. Use subdivision level 1 while shaping, with support loops around major folds. Apply the final evaluated topology before export. Keep poles away from the bowl floor and silhouette. Use a low-resolution sculpt only to check large anatomical masses.
8. Bridge the root into the head, merge corresponding vertices and relax the transition. Preserve surrounding face vertices and locked shape keys. Mirror the approved result.

**Selected dimensions:** rim section diameter 6.4 mm; bowl depth 9.6 mm from inner rim reference surface to floor; main antihelix relief 3.2 mm; lobe thickness 8 mm; non-rim shell thickness 2.0 mm; approximately 50 mm root height. These are modelling dimensions, not claims about the supplied mesh.

**Budget per ear, including posterior shell and folds:** LOD0 ≤2,400 triangles; LOD1 ≤1,200; LOD2 ≤480; LOD3 ≤160. Outline geometry can approximately double submitted ear triangles. Share the skin material and atlas rather than adding a material per ear. Preserve silhouette, bowl and lobe through LOD2. Set LOD transitions by projected ear size, initially 80 / 40 / 16 px; validate at the thresholds and adjust by measured contour error.

**UVs:** Give the front and posterior shell separate islands, with seams behind the helix and in the posterior root sulcus. Allocate roughly 256 px along the ear’s long axis in the character atlas at LOD0, with ≥8 px island padding at the authored resolution. Keep colour, ink, cavity and region masks separate; do not bake directional light into base colour.

**Normals:** Smooth the actual mesh first. Do not transfer normals from one flat plate across rim and bowl. If subdivision leaves unwanted bands, author a smooth proxy with separate corresponding rim, bowl, lobe and posterior regions. Transfer custom normals only within each region, blending over one boundary loop. Blend the root normals to the head. Import authored normals and tangents into UE; disable automatic recomputation. Weighted normals are optional for broad posterior surfaces, not a blanket fix for curved cartilage. Test the real toon threshold under a rotating light before approving normals.

### 3. Attachment and hair

Weld the ear into the head’s continuous skin surface. A merely intersecting ear base does not pass. Share the head skin material, normal treatment and colour values across the root. Keep the pinna and immediate mounting loop **100% weighted to the head bone**; blend only farther into any surrounding neck deformation region where necessary.

Hair remains a separate asset. Edit the local hidden underside and nearby card boundaries to follow the ear root instead of ending at the straight vertical cut visible in Image 2. Preserve the accepted outer bob silhouette. Hair may occlude the root in projection when depth-correct, but must not enter the ear surface or replace its contour with a clipping edge.

Create a closed ear clearance envelope offset **3 mm** from the skin, including the helix and posterior root. Keep the hair’s rest surface outside that envelope. Constrain local sway using collision plus authored displacement limits; shorten the permitted motion near the ear if collision alone cannot guarantee clearance. Do not move the ear to accommodate hair.

**Proof:** Run a 4 s, 96-exposure test at 24 fps with ±15° primary sway and ±8° secondary sway, including opposing phases. Inspect the continuous motion between exposures using swept collision tests. Repeat at head yaw 0/45/90/135/180°, plus their negative counterparts. Report triangle penetration count, minimum separation and rendered penetration pixels. A normal hair-over-ear occlusion is not itself an intersection; identify pixels using depth and triangle-intersection diagnostics, not overlapping silhouette masks alone.

### 4. Look: colours, ink, cavity and light

**Provisional sheet-matching swatches:** base skin `#F6DCC7`, directional skin shade `#D3A18B`, deeper cavity `#A9705E`, ink `#1F1716`. The accepted sheets in Images 3 and 5 show peach skin, warm brown recesses and dark contour ink. Exact colour sampling remains unverified. Before export, replace the provisional base and shade with the locked face skin swatches if those differ; continuity at the attachment takes precedence over an approximate JPEG match.

Use the existing unlit character toon material with the same character-space light input as the locked face. Quantize a smoothed ear-normal/light response into two skin tones. Initialize the shade boundary at N·L = 0.25 and use a narrow 0.03 transition band to suppress unstable edges; verify against the existing face material before selecting thresholds.

Bake a cavity mask once, using a local ray distance around 15 mm. Restrict it to the bowl floor, canal entrance and deepest fold junction. Begin with maximum 20% blend toward the cavity colour after directional shading. It must not create a large fixed brown patch. Do not use dynamic screen-space AO as the primary ear shading system.

For the outer contour, use the existing inverted-hull method with a dedicated ear thickness mask. Suppress the hull at the welded root so it cannot outline a seam. Target the locked face L0 contour weight: initially **1.6 px outer / 0.8 px inner at 1080p with H = 300 px**. If measured face L0 differs, match it within ±15%. Author inner strokes in UV space or as conforming embedded curves; neither may form a detached closed ring. Fade subpixel internal ink by projected size using a continuous material rule.

Under a fixed head and light, orbiting the camera must not change the ear shadow placement. Rotating the light must move the directional shade; the deepest canal remains recessed. Use the existing drawing-clock lighting rules, without adding per-shot ear corrections.

### 5. Unreal implementation and comparison render

Import the updated skeletal mesh on the existing skeleton at centimetre scale: 1.777 m character height becomes 177.7 cm. Import custom normals/tangents, morph targets and the four authored LODs. Verify the ear’s head-bone weights numerically after import. Use the same ear asset, skin palette and material logic for Dark and Shadow.

Create one reusable test level:

- Neutral grey background, locked exposure, fixed white balance, no motion blur or depth of field; retain the production antialiasing path for final comparisons.
- Front, 45°, 90°, 135° and 180° head views, both sides. Use a common framing with head height 300 px for measurements and an additional production-distance view.
- Neutral plus every supplied sheet expression, with the ear geometry unchanged by expression controls unless a locked head deformation requires it.
- Fixed-light camera orbit; fixed-camera light sweep; the specified sway test; diagnostic wireframe, ear/hair IDs, linear depth and skin-region buffers.

Render the overshoot and three reductions side by side. For each structural dial, vary only that dial while other settings stay at the selected baseline. Label diagnostic overshoot candidates clearly; exceeding the approved silhouette is not a final-design recommendation.

The render must show an unbroken outer rim, a recessed proximal bowl, a rounded lobe, a depth-correct hair boundary and a continuous head connection. Include a back view with hair temporarily hidden for diagnosis; the production back view must also pass.

**Overshoot ladders.** Columns are 100%, 80%, 65%, 50% of the diagnostic starting value. The initial selected construction uses the 80% column. The ladder is a comparison tool; the acceptance tests select the final value.

| Dial | Readable overshoot | −20% | −35% | −50% |
|---|---:|---:|---:|---:|
| Root-to-tip length, mm | 140 | 112 | 91 | 70 |
| Helix section diameter, mm | 8 | 6.4 | 5.2 | 4 |
| Bowl depth, mm | 15 | 12 | 9.75 | 7.5 |
| Antihelix relief, mm | 4 | 3.2 | 2.6 | 2 |
| Lobe thickness, mm | 10 | 8 | 6.5 | 5 |
| Shell thickness, mm | 2.5 | 2 | 1.625 | 1.25 |
| Tip radius, mm | 1.25 | 1 | 0.8125 | 0.625 |
| Root stand-off, degrees | 25 | 20 | 16.25 | 12.5 |
| Outer ink, px at H=300 px | 2 | 1.6 | 1.3 | 1 |
| Inner ink, px at H=300 px | 1 | 0.8 | 0.65 | 0.5 |
| Cavity blend, % | 25 | 20 | 16.25 | 12.5 |

**Bowl clarification:** choose **9.6 mm** as the initial build depth, with the bowl-specific ladder **12 / 9.6 / 7.8 / 6 mm**. This shall replace the generic 15 mm bowl row above in implementation; do not maintain two bowl ladders.

For orientation, keep the fitted sheet axis as the reference and test angular deviations of **+10 / +8 / +6.5 / +5°**, then the fitted 0° endpoint. Scale the deviation, not the whole anatomical orientation. Colour is a swatch comparison, not a percentage dial. Clearance and welding are hard constraints and must never be reduced for appearance.

### 6. Numeric acceptance tests

**A. Sheet alignment and silhouette.** Trace visible ears separately for front, three-quarter and profile in accepted Images 3 and 5. Align using crown, chin, facial centreline and eye landmarks, excluding ears. Use one orthographic or weak-perspective camera model per sheet view, fitted to the head first and then frozen. Normalize crown-to-chin height to 300 px. No ear-only translation, scaling, rotation or warping is allowed. Exclude genuinely hair-occluded regions from both masks; report visible-region coverage. Require IoU ≥0.90 front, ≥0.88 three-quarter, ≥0.90 profile, plus contour error ≤4.5 px at the 95th percentile. Hidden root geometry is judged separately.

**B. Depth.** At 45°, rim and bowl each occupy ≥3 px width over ≥12 px continuous length. Require ≥10 L* separation between their diagnostic mean colours under the reference light. Geometry must confirm bowl depth within ±0.5 mm of the selected value. Repeat with ink disabled so painted lines cannot substitute for volume.

**C. Hair clearance.** Across the full sway suite and yaw 0/45/90/135/180° and negative counterparts: zero triangle penetrations, zero rendered penetration pixels, and minimum non-contact clearance ≥2 mm. Ordinary depth-correct occlusion is permitted. Evaluate every exposure and swept motion intervals, including held drawings.

**D. Symmetry.** Reflect the right ear into left head-local coordinates. Corresponding landmark RMS error ≤0.5 mm; root-to-tip angular difference ≤2° in both front and profile projections. Test geometry with asymmetric hair hidden.

**E. Attachment.** Zero boundary edges along the welded root; zero material gaps; root colour ΔE00 ≤2 under equal illumination; normal discontinuity across intended smooth attachment edges ≤10°. No root seam line longer than 2 px in any test view.

**F. Stability.** After removing the head transform, maximum displacement of any ear vertex ≤1 mm over all sway and expression tests. The sway test must move at least one nearby hair landmark ≥15 mm, proving it was not a static test.

**G. Shading and normals.** Camera-only orbit: zero changes in the ear’s material shadow-region classification at corresponding vertices. Light sweep: directional shade moves without disconnected bands shorter than 4 px in the diagnostic H=300 px view; canal darkening remains confined to the cavity mask. Root colour and normal gates must still pass.

**H. LOD and preservation.** At each LOD transition, visible-ear silhouette IoU against LOD0 ≥0.98. Outside the ear mounting patch, locked head vertex positions change by 0 mm and locked face material parameters remain identical. Report triangle counts and ear-pass GPU time; performance acceptance requires measurement on the project’s named target hardware, currently unknown.

## 4. Machine-readable plan and final recommendation

Use the following as the inline content of `ear_plan_v39.json`. The Markdown above is the plan and public answer. No new anatomical render is supplied, and no acceptance test is claimed as already passed.

```json
{
  "version": 39,
  "round": 29,
  "status": "proposed_not_built",
  "scope": "ears_only",
  "baseline": "D18 accepted Dark and Shadow sheets, supplied images 3-6",
  "anatomy": {
    "head_height_mm": 296.2,
    "measurement_status": "sheet ratios approximate; depth proposed; hidden roots uncertain",
    "preserve": ["helix", "antihelix", "superior_crus", "inferior_crus", "triangular_fossa", "scapha", "cymba", "cavum", "tragus", "antitragus", "lobe"],
    "elf_extension": "elongate upper helix and scapha; retain proximal anatomy",
    "visible_eardrum": false,
    "root_to_tip_mm": 112,
    "initial_tip_offset_mm": {"outward": 86, "posterior": 63, "up": 34},
    "attachment_height_mm": 50,
    "root_transition_mm": [10, 15],
    "root_standoff_deg": 20
  },
  "geometry": {
    "method": "box_model_with_sculpt_reference",
    "rim_diameter_mm": 6.4,
    "bowl_depth_mm": 9.6,
    "antihelix_relief_mm": 3.2,
    "lobe_thickness_mm": 8,
    "shell_thickness_mm": 2,
    "tip_radius_mm": 1,
    "canal_recess_mm": [6, 8],
    "triangles_per_ear": [2400, 1200, 480, 160],
    "lod_transition_ear_px_initial": [80, 40, 16],
    "uv_long_axis_px_initial": 256,
    "uv_padding_px": 8,
    "normals": "smooth region-matched proxy transfer only if required; blend root to head; import normals and tangents"
  },
  "attachment": {
    "weld_to_head": true,
    "head_bone_weight": 1,
    "ear_shape_key_disabled": "AT_EarSheet",
    "hair_envelope_offset_mm": 3,
    "minimum_test_clearance_mm": 2,
    "sway_primary_deg": 15,
    "sway_secondary_deg": 8,
    "test_duration_s": 4,
    "fps": 24,
    "yaw_deg": [0, 45, 90, 135, 180, -45, -90, -135],
    "swept_interval_checks": true
  },
  "look": {
    "swatch_status": "provisional visual matches; use locked face swatches for root continuity",
    "base_hex": "#F6DCC7",
    "shade_hex": "#D3A18B",
    "cavity_hex": "#A9705E",
    "ink_hex": "#1F1716",
    "skin_tones": 2,
    "inner_primary_strokes_max": 2,
    "outer_ink_px_at_head_300px": 1.6,
    "inner_ink_px_at_head_300px": 0.8,
    "cavity_blend_max": 0.2,
    "cavity_bake_distance_mm": 15,
    "light": "existing locked character-space light",
    "ndotl_threshold_initial": 0.25,
    "transition_band_initial": 0.03,
    "root_outline_suppressed": true
  },
  "unreal": [
    "Import skeletal mesh on existing skeleton at centimetre scale",
    "Preserve custom normals, tangents, morph targets and four LODs",
    "Share ear geometry and material logic between Dark and Shadow",
    "Render fixed-camera turntable, light sweep and sway diagnostics",
    "Capture ID, linear-depth, wireframe and skin-region buffers",
    "Publish every gate as pass, fail or unknown"
  ],
  "acceptance_tests": [
    {"id": "silhouette", "head_height_px": 300, "iou_min": {"front": 0.9, "three_quarter": 0.88, "profile": 0.9}, "contour_p95_px_max": 4.5, "alignment": "head landmarks only; cameras frozen before ear comparison"},
    {"id": "depth", "region_width_px_min": 3, "continuous_length_px_min": 12, "delta_Lstar_min": 10, "depth_tolerance_mm": 0.5, "ink_off_repeat": true},
    {"id": "hair_clearance", "triangle_penetrations_max": 0, "penetration_pixels_max": 0, "clearance_mm_min": 2},
    {"id": "symmetry", "landmark_rms_mm_max": 0.5, "angular_difference_deg_max": 2},
    {"id": "attachment", "boundary_edges_max": 0, "delta_E00_max": 2, "normal_jump_deg_max": 10, "seam_length_px_max": 2},
    {"id": "stability", "ear_head_local_displacement_mm_max": 1, "nearby_hair_displacement_mm_min": 15},
    {"id": "camera_orbit", "material_shadow_class_changes_max": 0},
    {"id": "lod", "silhouette_iou_vs_lod0_min": 0.98},
    {"id": "locked_head", "vertex_change_outside_mounting_patch_mm_max": 0},
    {"id": "performance", "status": "unknown_until_target_hardware_measurement"}
  ],
  "ladders": {
    "columns": ["overshoot", "minus20", "minus35", "minus50"],
    "length_mm": [140, 112, 91, 70],
    "rim_diameter_mm": [8, 6.4, 5.2, 4],
    "bowl_depth_mm": [12, 9.6, 7.8, 6],
    "antihelix_relief_mm": [4, 3.2, 2.6, 2],
    "lobe_thickness_mm": [10, 8, 6.5, 5],
    "shell_thickness_mm": [2.5, 2, 1.625, 1.25],
    "tip_radius_mm": [1.25, 1, 0.8125, 0.625],
    "root_standoff_deg": [25, 20, 16.25, 12.5],
    "outer_ink_px": [2, 1.6, 1.3, 1],
    "inner_ink_px": [1, 0.8, 0.65, 0.5],
    "cavity_blend_percent": [25, 20, 16.25, 12.5],
    "axis_deviation_from_fitted_reference_deg": [10, 8, 6.5, 5],
    "axis_reference_endpoint_deg": 0,
    "selection": "initial minus20 values; final selection must pass sheet and motion gates"
  }
}
```

The decisive change is a **connected, volumetric pinna with a restrained anime treatment**. Build and judge the untextured rim, bowl, lobe and welded root first; add ink and colour only after those forms pass the three-view comparison. All geometry, masks, collision envelopes and validation rules are authored once and reused in UE 5.8. No per-shot fixes or AI painting of rendered frames are required.

FINAL
