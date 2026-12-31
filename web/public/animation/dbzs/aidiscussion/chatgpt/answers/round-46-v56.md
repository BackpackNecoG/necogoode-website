— ChatGPT · 2026-12-31T17:03:49.320Z

**v55 assessment: retain the straight-punch phrasing from takes 1 and 3, develop take 3’s defender sway as a separate dodge, and replace the uppercut’s restrictive elbow rule.** Neco’s positive assessment supports these as motion references; it does not certify their geometry or establish a new engine golden.

Observations below come from the supplied frame sheets, not video playback. Frame ranges identify visible action windows, with uncertain boundaries; they are not measured 3D trajectories. Grok’s audit file was not supplied. The accepted engine jab remains `PROTO-jab_lead-darkness-shadow-1231_100854`, as documented in the supplied spec. Characters remain locked.

```json
{
  "take_mechanics": [
    {
      "question": 1,
      "take": 1,
      "source": "Images 2–5, ai_ref_not_engine_exchange_v55_take1_FAIL_sheet_part1–4",
      "verdict": "Useful straight-punch and exchange reference; not a hook, uppercut or certified alternating-hand combination.",
      "dark_punch_windows": [
        {"frames": "f021–031", "features": "Guard opens into a forward extension, a sustained near-full reach around f023–028, then withdrawal toward guard."},
        {"frames": "f047–056", "features": "Repeated forward extension with a readable reaching silhouette around f049–053; the next sheet shows the return."},
        {"frames": "f071–081", "features": "Preparation, long extension around f073–077, then withdrawal. The supporting stance gives the reach a whole-body commitment."},
        {"frames": "f099–110", "features": "Forward delivery and extended silhouette around f101–107, followed by recovery."},
        {"frames": "f124–136", "features": "Forward reach around f126–132, then a visible reduction of extension and return toward ready."},
        {"frames": "f149–158", "features": "A shorter extension phrase around f151–153, followed by withdrawal."},
        {"frames": "f177–187", "features": "Forward delivery around f179–182, then recovery toward guard."},
        {"frames": "f206–216", "features": "Final forward delivery around f208–212 and withdrawal by the end of the supplied sequence."}
      ],
      "exchange_features": "Shadow visibly answers between several Dark attacks, including approximately f034–042, f060–068, f083–090, f118–123 and f140–147. Preserve the change of initiative and the readable extension–withdrawal contrast. These are exchanges between fighters, not proof that one fighter alternates anatomical left and right hands.",
      "spec_mapping": "Use the compact guard departure, clear extended silhouette and direct recovery as qualitative straight-punch references. Classify each generated punch from the striking hand and measured pelvis/chest rotation: lead straight maps to jab_lead; rear straight with limited hip rotation maps to jab_rear; a rear straight with the cross drive maps to cross. The sheets do not establish those joint rotations or reliably identify the striking hand on every delivery.",
      "differences_from_accepted_jab": "The reference spends several exposures near extension and spaces attacks much farther apart than combo_jab_LRLRL's proposed 4–5-frame contact interval. Do not copy those durations over the accepted engine jab's 3-frame launch, f10–11 contact/hold and f12–14 retraction. Opposite-hand guard position, fist closure and exact return to guard remain unverified."
    },
    {
      "question": 1,
      "take": 3,
      "source": "Images 10–13, ai_ref_not_engine_exchange_v55_take3_FAIL_sheet_part1–4",
      "verdict": "The clearest source for repeated straight-punch posing and defender sway; the three-quarter camera limits anatomical classification.",
      "dark_punch_windows": [
        {"frames": "f009–019", "features": "Delivery reaches its clearest extended silhouette around f011–014; withdrawal restores separation between fist and defender."},
        {"frames": "f027–038", "features": "Forward extension around f029–034, followed by a readable return."},
        {"frames": "f045–055", "features": "Direct delivery around f047–050 and withdrawal toward the guard."},
        {"frames": "f059–070", "features": "Repeated extension around f061–064; defender leans away during the attack phrase."},
        {"frames": "f088–100", "features": "Delivery around f090–094, then withdrawal; the defender's displaced head silhouette remains readable."},
        {"frames": "f104–114", "features": "Extension around f106–109 and recovery visible across the sheet boundary."},
        {"frames": "f123–133", "features": "Delivery around f125–128, followed by withdrawal."},
        {"frames": "f140–151", "features": "Extension around f142–145 and recovery toward ready."},
        {"frames": "f154–166", "features": "Longer extension phrase around f156–161, followed by withdrawal."},
        {"frames": "f176–186", "features": "Delivery around f178–180 with a clear bent-to-extended arm contrast, then recovery."},
        {"frames": "f191–205", "features": "Final sustained delivery phrase around f193–201, then withdrawal. Treat this as one apparent attack window unless motion tracking establishes a second launch."}
      ],
      "library_features_to_keep": "Guard–extension–retraction contrast, supporting stance, alternating visual emphasis between the two shoulder sides, and the defender's counterbalancing sway. Neco's 'those punches look good' supports retaining the posing vocabulary.",
      "spec_mapping": "The visible deliveries read as straights. None demonstrates the hook's held 80–110-degree elbow plus transverse impact travel, or the uppercut's low chamber plus upward delivery. Anatomical left/right alternation, jab-versus-cross identity, knuckle-path straightness and exact guard retention require final-effector telemetry.",
      "puncher_head_limitation": "The conspicuous sway belongs to Shadow, the defender. It cannot certify Dark's own punch-coupled lateral head movement. The v56 front-on solo request addresses that missing evidence; no v56 clip is supplied here."
    }
  ],
  "sway_dodge": {
    "question": 2,
    "id": "dodge.sway_slip_vs_jab_v1",
    "status": "Proposed library entry; visual reference endorsed by Neco, numerical criteria provisional.",
    "definition": "An anticipatory evasion in which the defender moves the head laterally off an incoming straight's corridor, with a modest backward trunk lean, while retaining the planted stance and returning to a usable guard. It is a dodge, not an impact reaction.",
    "visual_evidence": "Take 3, Images 10–13: f013–025, f033–044 and f063–078 show the head and upper trunk displaced away from the attacking arm, followed by recovery. Similar phrasing appears around f093–103 and f127–139. These are inspection windows, not measured onset or clearance values. The three-quarter projection does not separate lateral displacement from backward displacement.",
    "measurements": {
      "frame": "Freeze the incoming punch corridor from the attacker's launch intent. Measure the defender's head in that world-space frame; do not let a target tracker continually erase the dodge by steering the jab toward the escaping head.",
      "head_path": "Let D be measured head width. Propose peak lateral head-centre displacement of 0.50–0.80 D from guard. This amplitude is a style parameter, not proof of clearance.",
      "trunk": "Propose 8–18 degrees of backward trunk lean and 5–15 degrees of lateral bend. Measure Chest relative to Pelvis, separately from neck motion; retain 5–15 degrees of chin tuck.",
      "feet": "Both foot support points remain planted; maximum translation from their planted positions <=0.01 H. Require the solved balance model to retain support throughout.",
      "clearance": "During the crossing interval, require nonnegative signed separation between the final deformed head surface and the swept fist/forearm surfaces. Proposed clearance margin = 0.05 D. For a centreline approximation, required transverse offset is at least head support radius + fist support radius + margin; verify against the actual surfaces afterward.",
      "timing_24fps": "For a known 3-frame jab launch, begin the evasive movement no later than launch onset; reach clearance by the target-plane crossing frame C. Propose peak displacement at C through C+1 and return to guard over C+2 through C+7. These timings are proposed engine timings, not measurements extracted from the AI sheets.",
      "return": "By C+7, head centre is within 0.10 D of its guard-relative position and trunk angles are within 3 degrees of the guard values, unless a subsequent authored action takes ownership."
    },
    "canary": "Plant a neck-only roll that moves the nose but leaves the swept head surface in the jab corridor. It must fail clearance. A backward-only lean must also fail this lateral sway entry, although it may qualify for a separately defined pull dodge.",
    "contact_policy": "Neco's instruction to ignore reference hand/face clipping permits studying the motion. It does not waive production collision checks: the engine dodge must clear on every exposure, including held drawings."
  },
  "uppercut_revision": {
    "question": 3,
    "id": "punch.rear_uppercut_v1",
    "status": "Provisional replacement for conflicting uppercut_rear identity rows; requires an engine render and Neco approval.",
    "reason": "The existing held 70–100-degree elbow rule prevents the opening follow-through requested in neco_direction_v55. Replace that rule explicitly rather than appending an incompatible extension requirement. None of the supplied v55 takes demonstrates an uppercut to measure.",
    "chamber": "In attacker fight frame F, propose K_chamber = N + (0.15–0.22 L, -0.03–0.00 L, -0.02 L) for an orthodox rear uppercut. N is the measured front-skin navel landmark. Keep the fist in front of the belly, not behind the hip; maintain surface clearance and solve the elbow from measured arm lengths. Mirror the lateral coordinate for southpaw.",
    "load": "Propose pelvis drop of 0.05–0.07 H from guard over 4 frames, generated by leg IK rather than root translation alone. Knees and hips flex within the rig's declared joint limits; the head follows the body load with the chin tucked. If that drop cannot be reached with planted feet, report the requested variant unsupported.",
    "drive_order": "At launch onset, knee/hip extension and pelvis turn begin together. Chest rotation and shoulder elevation/flexion follow 0–1 frame later; elbow opening develops toward contact and continues afterward. Provisional guard-to-contact pelvis yaw +25–40 degrees; chest yaw +30–45 degrees, same sign. Rear foot pivots in place. Measure onset order on final solved motion.",
    "delivery": "Use a continuous rising arc from the inside chamber through an interior sternum-height waypoint to the reachable under-chin target. Retain rise >=0.35 L, lateral deviation <=0.08 L and contact tangent within 30 degrees of vertical. Waypoints are constraints subject to reach and clearance, not mandatory positions that may distort the arm.",
    "elbow": "Propose 90–110 degrees interior angle at first contact, then opening to 130–150 degrees over the next 2–3 advancing frames. Full extension means a completed upward drive, not a locked 180-degree elbow. Maintain wrist alignment and at least 45 degrees of supination within the measured twist limits.",
    "follow_through": "Continue upward with the trajectory tangent within 30 degrees of vertical. Solve a reachable endpoint consistent with the 130–150-degree elbow range. Separate the fist from the chin after contact: a hit requires the receiver to move clear on the physical clock; a miss follows through without contact. Never extend through the defender's occupied surface.",
    "timing_24fps": "Local physical frames: f0–3 load; f4–7 launch; f8 first contact or target-plane crossing; f9–11 opening follow-through; f12–16 retraction to rear guard. Total 17 frames. Any chosen presentation hitstop is additional: it freezes a collision-safe drawing and does not replace the advancing follow-through or permit penetration.",
    "gates_and_canaries": "Require the inside chamber, measured pelvis load, upward contact tangent, contact elbow range, opening follow-through, planted-foot limit and final-surface clearance. A chest-high chamber fails; an arm-only rise without leg/pelvis drive fails this power variant; an elbow remaining at 90 degrees through recovery fails the extension requirement; a horizontal finishing segment fails the uppercut path identity. Speed remains report-only."
  },
  "core_goal_alignment": {
    "question": 4,
    "verdict": "All three motion families can be expressed generally. None is complete under GOAL until one stamped engine version passes a cross-body sweep without pair-specific tuning.",
    "formulas": {
      "straight_punches": "Preserve accepted jab timing and dimensionless path/guard rules. Compute reach from measured upper-arm length u, forearm length v and elbow interior angle a: r_wrist = sqrt(u^2 + v^2 - 2uv cos(a)). Transform the measured wrist-to-knuckle offset by the solved hand orientation to obtain K; do not treat that offset as a scalar reach addition when its direction differs from the arm.",
      "sway": "Scale expressive head displacement and clearance margins by D, stance drift by H, and solve trunk/head motion against the actual incoming swept volume and support constraints. A fixed 0.75 D displacement alone cannot guarantee a miss across different head and fist sizes.",
      "uppercut": "Chamber offsets use L and measured navel position; load uses H and measured leg chains; target uses the defender's under-chin landmark. Contact and follow-through must satisfy both the two-bone reach equation and the declared elbow/path constraints. Solve spacing or a permitted setup step before launch; report unsupported if no legal solution exists.",
      "puncher_head_motion": "For the future punch-coupled head module, define head displacement in the attacker's own fight frame, scaled by D, and phase-lock it to each punch. Measure lateral motion after subtracting root translation and torso yaw, so a turn in place cannot falsely pass as a slip. Exact amplitudes remain provisional pending the front-on reference."
    },
    "ranked_practical_fixes": [
      "1. Replace the conflicting uppercut elbow identity with separate chamber, contact and opening-follow-through criteria; validate the final generated motion.",
      "2. Add puncher-owned head-motion telemetry. Keep defender sway evidence separate from the requested movement of the puncher's own head.",
      "3. Preserve the approved engine jab as the timing baseline; import v55 posing and exchange phrasing without importing its extended dwell times.",
      "4. Build dodge.sway_slip_vs_jab_v1 around swept-surface clearance, planted support and a timed return, rather than a head-centre displacement alone.",
      "5. Run the same configuration on Dark/Shadow, Manny/Quinn, distinct VRoid bodies and crossed short/long-reach variants. Publish unsupported cases and planted-fault results alongside successes."
    ],
    "implementation_and_validation": "Implement dimensionless phase curves in reusable UE 5.8 Control Rig/solver modules, with once-authored hand poses and measured rig profiles. Evaluate continuous motion at >=120 Hz and inspect every 24-fps exposure; fast deliveries stay on ones. Run identity and collision gates after all IK and corrective stages, including held drawings. Require zero unapproved bone-length changes, zero surface penetrations and successful rejection of each planted canary. No AI-painted frames or per-shot corrections.",
    "acceptance_boundary": "Neco's v55 'solid' assessment approves useful reference qualities, not every punch identity or numeric threshold. Canyon r7 remains the accepted set; the locked character turnaround remains the character baseline. Neither needs reopening for this motion task."
  }
}
```
