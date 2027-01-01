# DIAGNOSIS: "she turns around and punches the other direction" (Neco ~20:05), seg1 sheet-ideal (a34426), action orchestrator 2027-01-01 ~17:20
Data: `seg1/25_ideal/run/compiled.choreo.json` (the valid ideal; root jump PASS), 17 joints per actor per frame (H36M order), facing = the hip line's forward, checked against the shoulder line; aim = the fist/foot velocity over the 2 f before the contact vs the vector to the opponent's target (head for head patches, thorax otherwise). First pass, by the action orchestrator; engine-lead + the reviewer confirm with their own tools.

## Finding
- **Dark (A) faces more than 90° AWAY from Shadow in 175 of 372 frames** (runs f108–163, 178–213, 239–267, 277–282, 296–316, 318–330, 350–363). Shadow (B): 7 frames (235–238, 293–295).
- 23 of 30 strike contacts are aimed > 30° off or thrown facing > 60° off; **Dark's strikes are thrown with her body facing 120–176° away** (d_hk1 f111 167°, d_j1 f134 176°, d_co1 f182–202 123–162°, d_cr1 f209 146°, d_up2 f356 169°).
- Hips and shoulders turn TOGETHER (the whole body), not a trunk twist: e.g. during d_hk1 (f98–112) Dark rotates from +59° to −139° relative to Shadow (~200° in 12 f) while the sheet asks only a 12° circle under the hook; a guard block (f158–172) snaps her back (+46° at f170), then the next strike-over-circle (d_co1 over d_co1_ft, f172–184) spins her away again (−134° at f180).

## Likely cause (to verify by engine-lead)
The **underlay composition** (a strike over a `footwork.circle_v2` "layer: under"): every spin starts at a strike whose footwork underlay is a circle "around S". The strike's own root/pelvis yaw appears to be applied in the circling footwork's MOVING frame (or added on top of it) instead of being re-aimed at the opponent, so the whole body yaws ~180°. Shadow, whose strikes mostly ride step/shuffle underlays, is barely affected. A guard block (a base block that re-faces the opponent) resets it. It is the same code path in the compile.

## Also noted
- The sheet's facing fields are not stale: the compile log's TRUE END STATE has D yaw −168.7° (toward +y, toward S) while her JOINTS face away, so the root yaw and the body disagree, which points at the composition, not the sheet.
- Measure caveat: the hip-line forward includes the stance blade (~30°); the spins are 120–200°, far beyond the blade.
