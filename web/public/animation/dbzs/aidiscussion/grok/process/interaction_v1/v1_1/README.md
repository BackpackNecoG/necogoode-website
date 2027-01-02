# Interaction Engine v1.1 — readable clinch and grip review

122 frames at 24 fps: shot 2 clinch (golden f50–110), shot 4 kick (f160–200), and a 20-frame hand close-up replaying f72–91. The comparison shows the golden AI reference on the left and direct Unreal Engine output on the right. No AI was applied to the rendered frames.

## Changes
- Shadow (left) is dark blue; Dark (right) is lighter orange. Simple toon shading, key and rim lights, and a mid-grey backdrop. The separate v1.1 stage removes the inherited fog and excess effects.
- Cameras view from +Y toward -Y. Unreal's left-handed coordinates then put negative X on screen left and positive X on screen right. The previous camera mirrored the scene.
- Shot 2 shows both fighters from the hips up. Shot 4 uses a camera 320 cm away. A separate close-up frames the blue fighter's hand on the orange fighter's neck.
- Arm IK uses actual forward-kinematics positions. Wrists aim palms toward the partner, and slightly curled, spread fingers wrap around the neck.
- Shot 4 follows the visible golden action: Dark on the right kicks toward Shadow on the left. The golden caption names the opposite fighter, but the visible frames show the right-hand fighter kicking leftward.

## Build and run
```bash
python compile_v1_1.py
python pose_gate_v1.py
# In Unreal, with INTERACTION_COMPILED_JSON set to compiled_interaction_v1.json:
# First run: launch the UE loader on /Game/GrokEngineScene/DBS/L_DBSStage_v2.
# This saves a separate copy as /Game/GrokEngineScene/InteractionV11/L_InteractionStage and stops before editing.
# Second and later runs: launch the loader directly on /Game/GrokEngineScene/InteractionV11/L_InteractionStage.
# Render that map with /Game/GrokEngineScene/InteractionV11/Seq/LS_InteractionV1
# and /Game/GrokEngineScene/InteractionV11/Seq/MRQ_InteractionV1.
# Encode the output PNGs at 24 fps as interaction_v1_1.mp4 beside these scripts.
python package_v1_1.py
```
The UE loader modifies only the separate InteractionV11 stage.

## Results
| Metric | Result | Target | Status |
|---|---:|---:|---|
| Mean 2D keypoint error | 25.93% (shot 2: 8.22%; shot 4: 32.96%) | <= 18% | FAIL |
| Maximum hand-to-grip target | 0.001 cm | <= 2 cm | PASS |
| Maximum body-capsule penetration | 0.000 cm | <= 0.5 cm | PASS |
| Joint-limit violations | 0 | 0 | PASS |

Overall gate: **FAIL**. Unreal animation readback differs from the compiled poses by at most 0.0063 cm.

Final render timing: MRQ 15.02 s for 122 frames at 1920×1080; FFmpeg 0.77 s. Two UE renders were made; the first was mirrored and had overly clenched fingers.

## Remaining issues
- At the delivered shot 4 focal length of 36 mm, the bottoms of some feet are cropped, particularly around the peak kick. Use a wider lens, such as 28 mm, for the next render.
- Shot 2 keeps the fighters somewhat farther apart than the golden clinch. The hands rest on the outer sides of the partners' necks.
- The final raw UE frame was severely blurred. The packaged comparison repeats the preceding UE frame for that single last frame.
- Shot 4 still has the largest keypoint error. The reference range starts with a closer counter-punch and then cuts to the wide kick.
