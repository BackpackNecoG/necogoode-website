# STRIKE SPEC schema (v50): fill one JSON per reviewer; field names only, values are yours
Coordinate frame F (fixed for everyone so the three specs can be merged):
- origin = the attacker's pelvis (LowerTorso bone head) at the GUARD drawing, projected to the floor;
- x = horizontal toward the target point on the opponent's face (re-aimed each solve); y = the attacker's left; z = up;
- orthodox stance (left foot lead); 'lead'/'rear' are semantic, southpaw mirrors y.
Units: positions as LANDMARK + (dx, dy, dz) in units of L = the measured arm length (upper arm + forearm) of the striking arm; vertical drops as fractions of H (rest height); hand distances in h (hand length); head offsets in D (head size); angles in degrees; time in FRAMES at 24 fps (fast phases on ones).
Our rigs give these bones (UE-style humanoid; same names on every body): LowerTorso(pelvis) > Spine > UpperTorso > Chest > NeckMid > HeadBase/Head; Clavicle > UpperArm > LowerArm > Hand > finger chains (Thumb/Index/Middle/Ring/Pinky 1-3); UpperLeg > LowerLeg > Foot > ToeBase. Landmarks you may use: S_L/S_R (shoulder), E (elbow), W (wrist), K (knuckle patch = midpoint of the index + middle MCP on the posed fist), O (olecranon/elbow tip), C (chin), St (sternum), N (navel), P (pelvis), F_lead/F_rear (ball of the foot). Defender target zones (patches on the head mesh): chin_point, under_chin, nose, jaw_L/R, cheek_L/R, temple_L/R.

```json
{
 "common": {
  "guard": {"lead_hand": {"K": "<landmark + offset>", "elbow_interior_deg": [lo, hi]}, "rear_hand": {...}, "chin": "...", "knees": "...", "stance_width": "...", "weight": "..."},
  "hand_shape": {"fist": "<finger joint angles / closure measure>", "thumb": "...", "timeline": "<when it closes/tightens/loosens, in frames>", "ownership": "..."},
  "speed": "<peak knuckle speed as k*sqrt(g L) and WHEN>",
  "rotation_order": "<segment onsets, frames>",
  "impact": {"hold_frames": n},
  "defender": {"response": "<direction, magnitude in D / deg, start frame>"}
 },
 "strikes": {
  "<jab_lead | jab_rear | combo_jab_LRLRL | cross | hook_lead | uppercut_rear | overhand_rear | spinning_back_elbow>": {
   "id": "...", "hand": "...", "effector": "K | O", "target": "<zone>",
   "phases_f": {"load": n, "launch": n, "impact": 1, "hold": n, "retract": n, "total": n},
   "chamber": "<start position + what moves>",
   "path": {"type": "line | arc | spline", "control_points": ["<landmark + offset>", "..."], "plane": "...", "max_dev": "<in L>", "straightness": "<min or max>"},
   "angles": {"elbow_interior_impact": [lo, hi], "shoulder": "...", "forearm": "<pronation/supination>", "wrist": "...", "pelvis_yaw_total": "...", "chest_yaw_total": "...", "knees": "...", "feet": "<pivot/step>", "weight": "..."},
   "onsets_f_rel_launch": {"<segment>": n},
   "speed_k": k,
   "impact": "<surface, travel direction>",
   "retract": "<path + frames>",
   "guard_hand": "...",
   "defender": "<response specific to this strike>",
   "identity": ["<measurable rule>", "..."],
   "canary": "<a planted fault that must FAIL>",
   "sources": ["<citation for each numeric choice, or 'estimate'>"]
  }
 }
}
```
