— ChatGPT · 2026-12-30T19:39:47.449Z

## 1. Verdict

**Ears: no—v1.7 does not yet match the accepted sheets.** The largest mismatch is the curved, rising silhouette and broad, undivided interior, especially in the definition ladder’s bottom row. The sheet shows a flatter outward spear, a sharp tip, a narrow rim and a recognisable folded bowl. Apply the correction to both Dark and Shadow.

Evidence: Image 1, bottom row, engine versus SHEET; Images 2–5, both characters; accepted Dark and Shadow head sheets, Images 7 and 9. Image 6 supports the front-view reading at full-body distance.

Measurements below are **manual image-space estimates**, not mesh measurements. Hidden roots, cropped crowns and perspective limit precision. A measured 3D rotation or exact vertex displacement cannot be recovered from these images alone.

## 2. Accepted decisions

- **D18, ears: not met.** The accepted sheets govern; Image 1’s engine interior remains a large brown wedge instead of the sheet’s outlined fold and smaller bowl.
- **Face lock: preserved.** Eyes v1.7 and nose/mouth L0 are outside this review.
- **Twin relationship: preserved.** Use one corrected ear geometry; validate it against both sheets.

## 3. Five ranked practical fixes

**C2501 — Flatten the outward silhouette.**

**Where:** v1.7 front, Image 2; accepted neutral front panels, Images 7 and 9. **Lens:** model-sheet / rigging. **Severity:** major. **Owner layer:** character asset.

**What’s wrong:** The engine’s upper edge climbs in a pronounced curve toward the tip. The sheet’s ear reads as an outward wedge with a comparatively straight upper edge. Front-view axis estimates overlap somewhat because hair hides the root; rotation alone will not fix the complaint.

**Fix:** Edit the existing ear mesh once. Begin by lowering each tip approximately 8° around the head’s forward axis, measured about its root, then reshape the upper edge against the sheet contour. Preserve the attachment.

**Acceptance test:** Front root-to-tip axis within ±3° of the character’s traced sheet; ear-mask IoU ≥0.90 at matched head scale and camera. **Expected effect:** Reduce estimated front-axis error by approximately 5–10°, while correcting the curved contour. **Confidence:** medium.

**C2502 — Replace the broad end with a true tapered point.**

**Where:** Image 1, bottom-row engine ears versus SHEET; Image 4, near ear. **Lens:** model-sheet / mesh authoring. **Severity:** major. **Owner layer:** character asset.

**What’s wrong:** The engine has a pointed endpoint, but the surrounding curved contour and thick terminal section make the ear read rounded. The sheet converges into a much narrower terminal wedge.

**Fix:** Reshape the outer 25% of the existing ear, preserving thickness until the terminal section. Converge the upper and lower contour vertices to one silhouette apex; avoid a bulbous bevel.

**Acceptance test:** Apparent tip included angle 18–28°, measured by contour fits over the final 15% of length; no flattened terminal segment longer than 1% of ear length. **Expected effect:** One sharp apex in front, both three-quarter views and profile. **Confidence:** medium; the current apparent tip angle varies substantially by view.

**C2503 — Author the folded interior instead of a solid brown wedge.**

**Where:** Image 1, bottom row; accepted ear close-up at right. **Lens:** anime drawing / material authoring. **Severity:** major. **Owner layer:** character asset.

**What’s wrong:** The engine’s broad shadow suppresses the concha and antihelix. The sheet uses a narrow upper rim, a hooked inner fold and a smaller root-side bowl.

**Fix:** Author one ear UV layout with a painted fold line and two skin tones. Run the inner line from below the upper rim toward the root, turn it into a short hooked bowl contour, and terminate before the lower outer edge. Keep the tip predominantly in the light skin tone.

**Acceptance test:** Fold path within 3% of ear length of a traced sheet path after landmark alignment; bowl-shadow area within ±5 percentage points of the sheet’s visible interior area. **Expected effect:** Replace the single interior wedge with three readable structures: rim, fold and bowl. **Confidence:** high.

**C2504 — Seat the corrected ear under the existing hair.**

**Where:** Images 3–5, root/hair junctions. **Lens:** rigging / technical art. **Severity:** major. **Owner layer:** character asset.

**What’s wrong:** A flatter ear can expose an attachment gap or intersect the side lock if only its visible tip is moved. Existing images do not prove collision-free geometry.

**Fix:** Keep the ear on the head transform and bury its attachment under the existing hair. Use a signed-distance clearance constraint during asset authoring and, if hair moves, a small ear collision proxy. Do not use depth offsets or camera-dependent hiding to conceal intersections.

**Acceptance test:** Zero triangle intersections outside the intentionally buried attachment; zero visible intersection seams at yaw 0/45/90° on both sides, with pitch −15/0/+15°. **Expected effect:** Preserve the silhouette correction across all 18 prescribed views per character. **Confidence:** high for the method; current clearance is unknown.

**C2505 — Give the ear its own outline-width mask.**

**Where:** Images 1 and 4 versus Images 7 and 9. **Lens:** cel-CG / UE technical art. **Severity:** minor. **Owner layer:** character asset.

**What’s wrong:** The current outline cannot supply the missing inner fold, and uniform hull expansion risks blunting the corrected tip.

**Fix:** Retain the inverted-hull system, but add an ear vertex-width mask that tapers toward zero at the apex. Paint or mesh the inner fold separately. Use dark warm brown rather than a heavy black interior line.

**Acceptance test:** At a diagnostic head height of 300 px, outer contour 1.0–1.5 px and fold 0.7–1.0 px; hull adds no more than 1 px to the tip position. Scale widths with projected head size. **Expected effect:** Preserve the sharp apex and distinguish outer contour from interior anatomy. **Confidence:** medium.

## 4. Answers and inline implementation JSON

The following is the requested inline artifact. No repository files or overlay were written. Values marked `proposed` are implementation targets, not measurements of inaccessible mesh data.

```json
{
  "asset": "AT_EarSheet",
  "basis": "Images 1–10; accepted sheets are the baseline",
  "measurement_status": "Manual projected estimates; approximately ±4 degrees for axis and ±0.04 for length/head height",
  "sheet": {
    "front_axis_degrees_from_vertical": {
      "Dark": [68, 74],
      "Shadow": [63, 70]
    },
    "front_axis_degrees_above_horizontal": {
      "Dark": [16, 22],
      "Shadow": [20, 27]
    },
    "length_over_crown_to_chin": [0.32, 0.37],
    "root_width_over_length": [0.48, 0.60],
    "width_profile_at_25_50_75_percent_over_root_width": {
      "estimated_ranges": [[0.80, 0.95], [0.55, 0.72], [0.25, 0.40]],
      "definition": "Widths perpendicular to the projected root-to-tip axis; hidden root reconstructed only approximately"
    },
    "upper_edge": "Approximately straight, locally shallow concave",
    "lower_edge": "Gentle convex return into the root",
    "tip_included_angle_degrees_estimate": [18, 28],
    "threequarter": "Outward wedge remains visible; upper rim approaches a straight line, lower edge returns toward the jaw-side root",
    "profile": "Tip remains behind the eye and above the bowl centre; narrow rim and hooked root-side fold remain visible",
    "true_3d_backward_sweep_degrees": null,
    "root_position": "Upper root near upper-lid/brow region; lower root near nose-base to mouth region, above the jaw corner",
    "hair_root_coverage_fraction_estimate": [0.15, 0.30],
    "palette": "Sample the accepted sheet: light peach skin, muted warm brown bowl, dark warm brown contour and fold; exact RGB unknown"
  },
  "ours": {
    "front_axis_degrees_from_vertical_estimate": [60, 66],
    "front_axis_degrees_above_horizontal_estimate": [24, 30],
    "length_over_crown_to_chin_estimate": [0.31, 0.36],
    "root_width_over_length_estimate": [0.55, 0.70],
    "width_profile_at_25_50_75_percent_over_root_width_estimate": [[0.85, 1.00], [0.65, 0.85], [0.35, 0.55]],
    "tip_included_angle_degrees_estimate": [25, 40],
    "upper_edge": "More curved and rising than the sheet",
    "lower_edge": "Broad curved return; comparatively thick outer section",
    "threequarter_and_profile": "Raised curved tip and broad interior shade; profile exposes a large flat root-side strip",
    "true_3d_backward_sweep_degrees": null,
    "root_height": "Approximately the correct facial band; no evidence supporting wholesale root relocation",
    "hair_root_coverage_fraction_estimate": [0.15, 0.30],
    "interior": "Upper ridge exists, but a broad brown wedge replaces the sheet's smaller bowl and hooked fold"
  },
  "build": [
    {
      "choice": "Edit the existing mesh once",
      "reason": "The mismatch affects silhouette, taper, interior topology and UVs. A permanent mesh correction is preferable to maintaining a corrective morph; no evidence requires replacement topology."
    },
    {
      "coordinate_frame": "Head local: F forward, U up, O outward separately for each ear",
      "pivot": "Anatomical root centre",
      "starting_rotation": "Rotate about F so the tip moves downward by 8 degrees, mirrored by side",
      "status": "Proposed starting transform; fit each accepted projected silhouette afterward",
      "backward_sweep_rotation": "Do not prescribe an unmeasured rotation. Fit front, both three-quarter and profile contours jointly."
    },
    {
      "length_scale_start": 1.0,
      "reason": "Projected lengths overlap the sheet range; do not automatically enlarge the ear",
      "final_length_over_head_height": 0.35,
      "final_root_width_over_length": 0.54,
      "final_width_profile_25_50_75": [0.88, 0.64, 0.32]
    },
    {
      "tip_vertex_move": "For current projected axis angle a above horizontal and length L: delta_O=L*(cos(a-8deg)-cos(a)); delta_U=L*(sin(a-8deg)-sin(a)); delta_F=0 initially",
      "example_at_a_28_degrees": "delta_O=+0.057L; delta_U=-0.127L",
      "exact_centimetres": null,
      "terminal_shape": "Collapse contour toward one apex over final 15 percent; retain nonzero mesh thickness behind apex"
    },
    {
      "hair_clearance": "Keep buried root, constrain visible ear and hair surfaces apart, validate actual triangles and render depth; no depth-offset concealment",
      "outline": "Existing inverted hull with ear-specific width mask and apex taper; separate authored interior fold"
    }
  ],
  "ladder": {
    "definition": "Interpolate corresponding ear vertices from current C toward overshoot O: V=C+w*(O-C). Keep camera, face, hair and material exposure fixed.",
    "sheet_target": "Fit accepted silhouettes first; call that vertex set T",
    "L0": {"vertices": "O=C+1.15*(T-C)", "overshoot_percent_beyond_sheet": 15},
    "L1": {"w": 0.80, "equivalent_sheet_delta": 0.92},
    "L2": {"w": 0.65, "equivalent_sheet_delta": 0.7475},
    "L3": {"w": 0.50, "equivalent_sheet_delta": 0.575},
    "presentation": "Show current, exact sheet-fit T, then L0/L1/L2/L3 at front, both three-quarter views, profile and full-body distance. Reject any rung that intersects hair."
  },
  "acceptance_tests": [
    "Front axis within ±3 degrees of the individually traced accepted sheet",
    "Length/head-height within ±5 percent relative to the individually traced sheet ratio, not ±0.05 absolute",
    "Tip included angle within ±5 degrees of sheet trace; provisional target 18–28 degrees",
    "Ear silhouette IoU >=0.90 front and visible three-quarter, >=0.85 profile; also report the minimum across views",
    "Align by crown/chin/eye landmarks and camera fit; prohibit independent ear rescaling or nonrigid mask warping",
    "Zero visible hair–ear intersection seams at yaw 0/45/90 degrees on both sides and pitch -15/0/+15 degrees",
    "Zero triangle intersections outside the buried attachment in tested poses",
    "Inner fold and bowl tests as specified in C2503",
    "Locked face vertices, UVs and material parameters unchanged"
  ]
}
```

**Uncertainty that matters:** Three-quarter and profile pictures establish projected silhouette targets, but they do not uniquely establish backward sweep in 3D. Giving an exact backward rotation or centimetre vertex move would invent asset data. Fit the same authored mesh to all supplied views; do not introduce per-camera ear morphs.

**Recommendation:** Keep ear length near its present value. Spend the correction on lowering and straightening the upper contour, narrowing the terminal wedge, and rebuilding the interior fold. Those changes address the visible complaint most directly.

FINAL
