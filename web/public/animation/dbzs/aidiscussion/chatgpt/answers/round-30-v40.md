— ChatGPT · 2026-12-30T21:52:09.641Z

**CURRENT_STATE — Round 30 / v40.** Dark + Shadow v1.7, height 1.777 m, six-head proportions, face L0, twins, canyon and sky remain locked. The blade silhouette is accepted and is not re-graded. This review covers only the new clay ear’s root anatomy and head connection. Recommendations are once-authored geometry for UE 5.8; no frame painting or per-shot corrections.

Neco’s brief: “None of them have the depth of an earlobe, eardrum… first look up what an ear looks like… go for a more realistic approach and animify that… they need to be properly connected to the face… meshed in with the hair.” Model a blind canal entrance; an exposed eardrum is unnecessary.

## 1. Verdict and evidence

**Root zone: no, not ready to accept.** In `clay_root_macros.jpg` (Image 1), the top-left and top-right panels show a broad mounting pad with weak separation between concha, tragus and lobe. The bottom-left panel exposes the lower attachment transition. The upper rim reads as a separate rail, with a dark wedge at its root in the upper panels. Darkness alone cannot establish whether that wedge is an actual opening.

**Head connection: not met.** The supplied JSON reports **4 boundary edges on ear/skirt and 8 touching new geometry**. That contradicts the briefing’s “0 open edges” claim. Snapping 18 face vertices, with movement up to 9 mm, does not weld the face and body together.

**Hair integration: partly.** Image 3 shows the existing side lock crossing the attachment. Image 1 bottom-right demonstrates that hair conceals part of the root; it cannot prove closure. Keep the approved hairstyle and validate the connection bald.

The accepted Dark head sheet, Image 4 top-middle and top-right, provides a compact root with a distinct inner recess beneath the upper rim. The current clay has a broader, less articulated attachment. The sheet establishes the visual relationship, **not measured anatomical dimensions**. Every new millimetre value below is a proposed build setting, not a measurement recovered from that drawing.

## 2. Status against accepted decisions

- **Accepted blade silhouette: retained.** Keep the 112 mm axis, elevation 17.7° and sweep 36.3°. All root and helix edits must preserve the accepted external contour.
- **Locked face and body: retained.** Work only inside a bounded ear mounting patch; preserve facial landmarks and existing expression deltas outside that patch.
- **Anatomical root requested in v39: partly achieved.** The script contains named anatomical relief, but the close-ups do not separate those structures sufficiently.
- **Watertight attachment: not met.** The supplied boundary-edge counts fail it. No new mesh was supplied for independent topology measurement.
- **Other historical D# decisions: not re-adjudicated.** This is a geometry follow-up, not a fight, shading or canyon review. No motion conclusions are drawn from the supplied sampled video frames.

## 3. Five ranked practical fixes

### 1 — C30401: Replace the socket-driven anatomical root

**Where:** Image 1, all panels; `ear_clay_v39_part2.txt`, `ROOT LOFT`.

**What is wrong:** The first four rows are moved toward the socket outline. Their anatomical relief is therefore attenuated exactly where the root anatomy needs to survive. At row zero, the original profile is replaced completely. The mounting notch is controlling the visible ear’s shape.

**Severity:** major. **Owner layer:** character asset. **Lens:** rigging / technical direction.

**Fix:** Choose **local boolean union followed by local retopology**, using a repaired temple patch and a separately authored anatomical root as construction inputs. The final result must be one welded skin surface. Separate the broad mounting patch from the smaller visible concha; do not loft the visible bowl directly from the entire notch.

**Acceptance test:** Final local skin patch has 0 boundary edges, 0 edges with more than two incident faces, 0 duplicate internal faces and 0 self-intersections. Compare the concha before and after attachment: opening dimensions and depth change by no more than 0.5 mm.

**Expected effect:** Removes the notch-sized pad as the governing root shape and preserves the authored bowl through attachment. **Confidence:** high on cause; medium on proposed dimensions.

### 2 — C30402: Weld the front-lower face junction

**Where:** Image 1 lower-left; supplied JSON `weld`; script’s final face-lip snap.

**What is wrong:** Nearest-surface snapping produces positional contact between separate boundaries, not shared topology. Boundary counts are also calculated before the final snapping stage.

**Severity:** blocker for attachment acceptance. **Owner layer:** character asset. **Lens:** rigging / technical direction.

**Fix:** Replace the local face/body overlap with a common seam loop. Split edges to establish matching vertex correspondence, bridge the patch, then merge corresponding vertices within **0.05 mm**. Reconstruct the mounting patch for every relevant shape key from the same correspondence; preserve the locked face outside the patch. Recompute topology checks after every operation and after export.

**Acceptance test:** 0 boundary edges in the complete junction region, including both old and new vertices; 0 background-visible crack pixels in bald front, 3/4, side, back and low views. Repeat on expression extremes and the exported UE mesh.

**Expected effect:** Closes the reported front-lower leak structurally. **Confidence:** high.

### 3 — C30403: Build a bowl with independent walls and floor

**Where:** Image 1 top-left and top-right; `front()` and `profile()` in script part 1.

**What is wrong:** An 8 mm parameter does not prove 8 mm of surviving visible depth. The loft alters the relief, and the sparse sampling can blur narrow features. The back shell also follows the front relief, so a deeper bowl can push the entire shell into the head unless clearance is checked.

**Severity:** major. **Owner layer:** character asset. **Lens:** anatomy / 3D-anime pipeline.

**Fix:** Author explicit opening, wall and floor loops. Start with an **18 × 25 mm opening**, **10 mm depth**, walls at **65° to the opening plane**, and a rounded floor approximately **8 × 12 mm**. Raise the posterior antihelix crest **3 mm** above the opening plane. Use local edge spacing **≤1.5 mm** around walls and small root features; allow **≤2.5 mm** on the floor.

**Acceptance test:** Section measurements match those settings within 0.5 mm and 5°. Under the diagnostic light described below, self-shadow covers 15–50% of the visible bowl opening in 3/4 view.

**Expected effect:** Makes the recess readable through geometric occlusion instead of a broad smooth dent. **Confidence:** medium; light-test percentages require calibration on the rebuilt mesh.

### 4 — C30404: Replace the upper rail with one anatomical helix sweep

**Where:** Image 1 upper panels and lower-left; `profile()` upper and lower rolls.

**What is wrong:** Independent upper and lower profile rolls do not guarantee one continuous anatomical helix path. The root end reads detached from the lobe.

**Severity:** major. **Owner layer:** character asset. **Lens:** anatomy / modeling.

**Fix:** Author one swept helix curve from the crus, around the accepted blade perimeter, through the inferior return and into the upper posterior lobe. Union and retopologize the sweep into the ear shell. Place tube thickness inward where necessary to preserve the accepted blade outline.

**Acceptance test:** One connected helix guide; no exposed endpoint disks; 0 boundary edges after integration. Adjacent guide segments differ by **≤10°** through the root return, except the deliberately pointed blade tip.

**Expected effect:** Connects rim, root and lobe as one structure. **Confidence:** high on construction method.

### 5 — C30405: Give tragus, antitragus and lobe separate volumes

**Where:** Image 1 top-right and lower-left; comparison with Image 4 top-right.

**What is wrong:** The lower root reads as a pinched continuation of the pad. The tragus and antitragus do not clearly bracket a canal entrance.

**Severity:** major. **Owner layer:** character asset. **Lens:** anatomy / anime model consistency.

**Fix:** Use distinct rounded masses: tragus **6 × 9 mm**, projecting **4 mm**; antitragus **5 × 7 mm**, projecting **3 mm**; intertragic notch **3 mm wide × 3 mm deep**; lobe **11 × 13 mm**, **7 mm thick**. Blend masses into the shell while retaining their valleys.

**Acceptance test:** Section measurements within 0.5 mm; tragus and antitragus remain separated by the notch in 3/4 and low views. Hair clearance is **≥1 mm** outside intentional contact, with no hair/ear intersections.

**Expected effect:** Replaces the pinched lower pad with identifiable root anatomy. **Confidence:** medium on dimensions.

## 4. Build answers and machine-readable specification

### a. Join strategy and gap closure

**Pick: local boolean union + local retopology.** Use the boolean as an authoring construction step, never as a runtime operation. A sunk closed shell could hide the leak while retaining intersecting surfaces; the requested connection warrants a welded result.

1. Preserve a copy of the accepted blade and locked facial landmarks.
2. Remove the current skirt and only the damaged mounting faces. Include the front-lower face lip in the repair region.
3. Fill the original notch with a curved temple patch interpolated from its surrounding skin. Use **3–4 mm edge spacing**, refined near the seam. Do not flatten the patch into a disk.
4. Author the smaller anatomical root independently. Extend its hidden base **3 mm** through the patch for the construction union.
5. Union on a construction copy; retopologize the resulting local junction to **1.5–3 mm edge spacing**. Delete internal surfaces. The delivered mesh must contain no overlapping shell beneath the ear.
6. Establish the shared face/body seam described in C30402. Transfer existing expression deltas by stable surface correspondence; give new stationary mounting vertices zero expression delta and **100% HeadBase** weight.
7. Export and recheck. A manifold ear object alone is insufficient: test the entire repaired face/body junction.

### b. Root layout and placement

Use a local anatomical frame: **Z up; anterior toward the nose; outward normal away from the temple**. Measure landmark offsets in side projection, independent of the blade’s swept axis.

- Keep the current root centre **(±91.6, 14.1, 1573.3) mm** as the initial registration anchor. Do not treat that coordinate as an anatomical validation.
- Use a visible attachment footprint approximately **24 mm anterior–posterior × 42 mm high** inside the existing larger repair region. The reported `root_w = 52 mm` is a profile parameter, not proof of the notch’s measured width.
- Put the superior attachment approximately at the **upper-lid/brow transition**. Put the inferior attachment at **nose-base height ±3 mm**. These are fitting targets: measure the locked landmarks before committing them.
- Centre the concha **6 mm above the nose-base plane**, with the proposed **18 × 25 mm** opening.
- Put the tragus on the **anterior opening margin**, just anterior to the canal entrance. In side view, keep its crest **2–4 mm posterior to the preauricular cheek boundary**, over the posterior mandibular region rather than on the cheek surface.
- Place the lobe bottom at **nose-base height ±3 mm**, remaining **≥8 mm above the jaw angle**. Use a **2 mm initial stand-off** between the free lower lobe and adjacent skin, closing into a continuous attached base above it.
- Do not move the face, jaw or accepted blade to satisfy these provisional offsets. If the locked landmarks make the targets incompatible, report the measured conflict and adjust the internal root layout first.

### c. Concha construction and clay test

Depth alone is insufficient. Build a short, steep wall surrounding a smaller curved floor, with an interrupted anterior rim occupied by the tragus and crus. Use **2 mm transition radii** at wall/floor and wall/rim junctions. Give the floor approximately **1 mm of smooth sag** across its 8 mm short dimension; avoid a perfectly flat polygonal shelf.

Make the canal entrance approximately **4 × 6 mm**, with a **4 mm blind recess beyond the bowl floor**. Keep at least **2 mm of closed tissue thickness** behind it and between the recess and skull skin. If there is insufficient space, move the cavity outward within the root rather than tunnelling into the head.

Diagnostic only: neutral diffuse clay, ambient occlusion off, no fill, one directional light **30° above the opening plane**, aimed across the posterior wall toward the floor. Enable geometric self-shadow. Render at **≥300 px root height**. Require 15–50% of the visible opening to be self-shadowed, then reverse the light azimuth and confirm the shadow changes wall. This is a controlled geometric test, not a universal consequence of a 30° light.

### d. Continuous helix path

Start the **crus helicis inside the superior-anterior concha**, approximately **5 mm above the canal entrance**. Flow outward into the upper rim, follow the accepted upper contour to the tip, round the tip within its accepted envelope, return along the **posterior/inferior free perimeter**, and descend into the posterior upper lobe.

Proposed radius profile: **1.8 mm crus → 3.2 mm superior root → 2.2 mm upper blade → 0.7 mm tip → 1.8 mm inferior return → 2.5 mm lobe merge**. Use a **6 mm terminal blending length** into the lobe. Both anatomical endpoints merge into surrounding tissue: no visible caps, and no detached tube resting on the shell. Preserve a **2 mm scapha channel** between helix and antihelix where space permits.

### e. Overshoot ladder

Treat the values above as **L0 diagnostic overshoot**, not acceptance. Generate four once-authored variants with factors **1.00 / 0.80 / 0.65 / 0.50**. Apply the factor to **offsets from the repaired neutral skin or feature baseline**, not to world coordinates or the whole ear.

For cavity dimensions, relief projections, lobe dimensions, free-lobe stand-off, channel widths, transition radii and blend lengths, multiply the stated L0 value by the factor. For concha wall angle, interpolate from a **35° neutral wall** toward 65°: **65 / 59 / 54.5 / 50°**. For a helix radius, interpolate from its existing accepted local radius toward the proposed radius; where the accepted radius is unknown, retain the listed radius until measured.

**Never ladder:** blade silhouette, 112 mm length, axis angles, locked landmarks, topology closure, minimum tissue thickness, hair clearance, sampling limits or pass thresholds. Attachment registration remains fixed between variants so the comparison isolates anatomy. Choose the least exaggerated variant passing the tests, then inspect it beside the accepted head sheet.

### f. Numeric checks

- **Root pad:** within the visible root, no connected patch of geodesic diameter **>10 mm** may have both principal curvature magnitudes **<0.01 mm⁻¹**. Estimate curvature over **3 mm neighbourhoods**. Exempt the intentional concha floor and surrounding skull blend; inspect smooth normals separately from geometric curvature.
- **Concha:** verify opening, depth, wall angle, blind closure and **≥2 mm tissue thickness** by mesh sections and distance queries.
- **Clay shadow:** pass the controlled 30° test above; record the actual shadow fraction for each ladder variant.
- **Topology:** 0 local boundary edges, 0 non-manifold edges, 0 internal duplicate faces, 0 self-intersections. Audit after morph evaluation, export and UE import.
- **Cracks:** in bald front, both 3/4 views, both profiles, back and low views, detect **0 background pixels through the intended closed junction**. Use a contrasting background and supersampled visibility masks; also cast rays through the seam to avoid subpixel cracks escaping detection.
- **Helix:** one guide curve, no visible endpoint caps, no breaks in the integrated shell, and no accepted blade-contour displacement **>0.5 mm**.
- **Hair:** 0 ear/hair intersections; minimum separation **1 mm** outside designated contact. Preserve the approved hair silhouette.

A separate script correction deserves attention before rebuilding: `ss(POCKET_R, POCKET_R * 0.6, dd)` passes descending bounds to a helper written for ascending bounds. It does not produce the intended smooth radial falloff. Use `1 - ss(0.6 * POCKET_R, POCKET_R, dd)` and verify the displacement field. Also replace the final snap’s implemented **22 mm search allowance** with explicit seam correspondence; its comment describes 8 mm, so the documentation and implementation currently disagree.

```json
{
  "join": {
    "method": "local_boolean_construction_then_local_retopology",
    "final_surface": "single_welded_skin",
    "construction_overlap_mm": 3,
    "merge_tolerance_mm": 0.05,
    "local_edge_spacing_mm": [1.5, 3],
    "headbase_weight": 1.0
  },
  "root_layout": {
    "units": "mm",
    "values_are": "proposed_L0_build_settings",
    "registration_root_abs_x_y_z": [91.6, 14.1, 1573.3],
    "attachment_AP_height": [24, 42],
    "inferior_attachment_vs_nose_base": [-3, 3],
    "concha_centre_above_nose_base": 6,
    "tragus_width_height_projection": [6, 9, 4],
    "antitragus_width_height_projection": [5, 7, 3],
    "intertragic_notch_width_depth": [3, 3],
    "lobe_width_height_thickness": [11, 13, 7],
    "lobe_bottom_min_above_jaw_angle": 8,
    "free_lobe_skin_clearance": 2
  },
  "concha": {
    "opening_width_height_mm": [18, 25],
    "depth_mm": 10,
    "wall_angle_from_opening_plane_deg": 65,
    "antihelix_crest_above_opening_mm": 3,
    "floor_width_height_mm": [8, 12],
    "floor_sag_mm": 1,
    "transition_radius_mm": 2,
    "canal_opening_mm": [4, 6],
    "blind_canal_extra_depth_mm": 4,
    "minimum_tissue_mm": 2,
    "test_light_elevation_from_plane_deg": 30,
    "test_shadow_fraction": [0.15, 0.50]
  },
  "helix_path": {
    "route": ["superior_anterior_concha_crus", "upper_root", "upper_blade", "tip", "inferior_return", "posterior_upper_lobe"],
    "radius_mm": [1.8, 3.2, 2.2, 0.7, 1.8, 2.5],
    "crus_above_canal_mm": 5,
    "lobe_blend_length_mm": 6,
    "scapha_channel_mm": 2,
    "exposed_caps": 0,
    "preserve_accepted_blade": true
  },
  "ladders": {
    "factors": [1.0, 0.8, 0.65, 0.5],
    "mode": "scale_feature_offsets_from_fixed_baselines",
    "wall_angles_deg": [65, 59, 54.5, 50],
    "helix_radius_mode": "interpolate_from_measured_accepted_radius",
    "fixed": ["blade", "axis", "registration", "landmarks", "closure", "minimum_tissue", "hair_clearance", "sampling_limits", "test_thresholds"]
  },
  "checks": [
    "boundary_edges_in_complete_junction=0",
    "non_manifold_edges=0",
    "internal_duplicate_faces=0",
    "self_intersections=0",
    "bare_junction_background_pixels=0",
    "helix_exposed_caps=0",
    "blade_contour_change_mm<=0.5",
    "minimum_tissue_mm>=2",
    "hair_clearance_mm>=1_outside_designated_contact",
    "flat_root_patch_diameter_mm<=10_with_documented_exemptions",
    "controlled_30deg_light_shadow_fraction=0.15_to_0.50",
    "repeat_checks_after_morphs_export_and_UE_import"
  ]
}
```

**Build order:** repair and weld the mounting patch; author the independent bowl and lower-root masses; integrate the continuous helix; generate the four ladder variants; validate bald before restoring hair. No new build is claimed to pass until those measurements are supplied.

FINAL
