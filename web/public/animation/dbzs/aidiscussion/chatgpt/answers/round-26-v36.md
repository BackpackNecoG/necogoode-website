— ChatGPT · 2026-12-30T20:05:11.372Z

## 1. Verdict and evidence limits

**Batch 1 plan: partly ready. Clip 4b v17: no—repair the motion constraints before Unreal rendering.** Clips 1–3 have no supplied motion, so the values below are proposed starting targets for authoring, not measurements of completed clips or population averages.

Reviewed: `clip4b_skeleton_keyframes.jpg`, frames 17, 41, 47, 53, 65 and 89, and `clip4b_codes.json`, run `ENG-20261230-E2E-CLIP4b-v17-1339`, 143 frames at 24 fps. These are sampled skeleton frames, not continuous playback. Older fight-video observations also come from sampled frames.

CHI3D, Hi4D, InterHuman and ExPI are useful sources of paired motion and coordination examples. No sequences, annotations or measurements from those datasets are supplied here; I have not verified that any contains these exact actions. Do not treat the targets below as dataset-derived statistics. Fit paired examples to the actual rigs and validate the resulting surfaces, support and contact timing.

No full motion packet is supplied. Fist speed, joint angles, pelvis distance and actual head clearance cannot be reconstructed reliably from these perspective images.

## 2. Accepted baselines and decision status

- **Canyon:** r7 is explicitly accepted as “solved for now.” Keep that environment baseline; this motion review does not reopen its art direction.
- **Characters:** D18 target sheets are accepted design goalposts. Images 21–24 establish Dark and Shadow’s designs; they do not establish an accepted motion baseline. Preserve their proportions, bob, ears and costumes.
- **D3, contact/no penetration: not met by 4b.** The report gives 4.5 cm forearm penetration at f42–44 and f59. For a successful slip, fist–face contact must be absent; incidental arm contact requires its own declared contact event.
- **D4–D5, staging and readability: not demonstrated.** Frame 53 tightly merges the interacting arm silhouettes; f89 merges the projected heads. The six samples cannot establish a full-clip camera pass. These are occlusions in projection, not proof of skull penetration.
- **D2, drawing timing/camera: cannot tell.** Six samples provide no exposure manifest. The proposed camera-clause reversal has no supplied approval; this review does not approve it.
- **D6, hand poses: cannot tell from the point-cloud preview.** Check the final fist pose and wrist alignment on the actual mesh.

The older fight’s claimed passes are not an accepted biomechanical reference. In particular, no previous pass can override the supplied 4b penetration and airborne failures.

## 3. Five ranked practical fixes

### C2601 — Resolve the action contract before solving trajectories

**Where:** Clip 4b v17; f41 header says `strike+hit`; both AIM-01 records describe intended clean head hits landing on `RightUpperArm`.

**Lens / severity / owner:** Animation direction and motion TD / blocker / engine.

**What is wrong:** The requested action is two punches that miss because both fighters lean back. The run instead attempts head hits and resolves guard hits. A solver cannot satisfy both outcomes simultaneously.

**Fix:** Define two synchronized `right_cross_miss_by_pull` events. Freeze each punch’s intended target trajectory before the defender’s withdrawal; do not let aim IK chase the retreating face. Assign separate arm travel lanes before solving either actor. Any deliberate forearm brush becomes a separate contact constraint, never a head-hit substitute.

**Acceptance test:** Two declared misses, zero head-hit or guard-hit outcomes, zero AIM-01 substitutions, and at least 3 cm fist-to-face clearance at each closest approach. Require at least 12 px projected miss clearance at 1080p in the outcome view, consistent with D5.

**Expected effect:** Both requested outcomes become mechanically and visually distinguishable from a double block.

**Confidence:** High.

### C2602 — Rebuild 4b around grounded support

**Where:** Clip 4b v17; f47 shows the pair without a convincing planted stance; AIR-01 reports A airborne f20–68 and B f24–65.

**Lens / severity / owner:** Biomechanics and motion TD / blocker / engine.

**What is wrong:** A standing pull-counter exchange has become prolonged floating motion. Root displacement and foot placement appear insufficiently coupled; the precise implementation cause remains unverified.

**Fix:** Use a supported staggered stance throughout the exchange. Permit the rear heel to pivot while the forefoot remains supported. Solve pelvis, knees, ankles and torso together; reaching the opponent must never introduce an undeclared jump. Keep physical support validation on the continuous underlying trajectory and collision validation on every displayed pose and hold.

**Acceptance test:** Zero undeclared airborne intervals; at least one foot support patch per actor at every exchange sample; planted contact-point drift at most 0.5 cm per stance. For any separately authored jump, fit center-of-mass acceleration to gravity, not visible-skin height.

**Expected effect:** Removes the reported 49-frame and 42-frame floating intervals and gives the lean-back a recoverable base.

**Confidence:** High on the failure; medium on its implementation cause.

### C2603 — Solve paired surfaces, not two independent limb chains

**Where:** Clip 4b v17 f42–44, f46–50 and f59; all proposed hugs and kiss.

**Lens / severity / owner:** Rigging and contact mechanics / blocker / engine with reusable character collision assets.

**What is wrong:** BODY-01 reports forearm penetration of 4.5 cm. SHARE-02 additionally reports 0.6 cm overlap during f46–50. Independent endpoint IK can place hands correctly while elbows, heads or garments intersect.

**Fix:** Build a paired contact graph with named permitted contact patches, limb lanes and exclusion surfaces. Use continuous swept collision between solved samples. Use reusable contact correctives for palms, lips and clothing; never shrink colliders or disable whole body-part pairs to obtain a pass. Body-surface dots are useful diagnostics but cannot certify empty space between sampled points.

**Acceptance test:** Zero detected penetration in every pose, held drawing and swept interval; permitted contacts have nonnegative surface separation of 0–0.5 cm for at least 95% of their hold and never exceed 1 cm. A 1 mm numerical uncertainty must trigger refinement, not authorize 1 mm penetration.

**Expected effect:** Eliminates the reported forearm intersections and provides one contact system for all four clips.

**Confidence:** High.

### C2604 — Make the gates report the actual physical quantity

**Where:** Clip 4b codes; BAL-01 A f69–81, SLIDE-01 A f74–79, and summary `critical: 0`.

**Lens / severity / owner:** Physics validation / major / engine.

**What is wrong:** A reported ZMP 768.5 cm outside support warrants checking the estimator, forces and units. ZMP is unstable near zero vertical support force. A sideways acceleration of 6.9 g is not itself a foot-slide measurement. `critical: 0` does not establish readiness when explicit failures exist.

**Fix:** Separate stance drift, support force, dynamic balance and ballistic checks. Mark ZMP undefined when vertical support force is insufficient. Report gate coverage and missing inputs separately from pass/fail. Block delivery on any hard-law failure regardless of the summary severity count.

**Acceptance test:** Every balance result records units, support state, vertical-force validity and calculation method; every slide result records a named foot contact point and displacement; zero passed hard gates with missing required data; zero release passes while BODY-01 or unplanned AIR-01 failures remain.

**Expected effect:** Converts alarming but ambiguous codes into independently reproducible diagnostics.

**Confidence:** High.

### C2605 — Author coordinated phases, then choose honest views

**Where:** Clips 1–3 plans; 4b f53 and f89.

**Lens / severity / owner:** Acting, animation direction and layout / major / engine and camera.

**What is wrong:** Simultaneous endpoint arrival produces mechanical embraces; late head avoidance produces nose collisions. Tight projection can conceal contact errors. Frame 89’s merged head silhouettes cannot establish safe clearance.

**Fix:** Use paired phase graphs: approach, decelerate, offer, accommodate, contact, settle, release. Add role-based delays without hand-editing individual shots. Select camera candidates after physical validation. Provide an unobstructed diagnostic side or three-quarter view in addition to the presentation view. Contact constraints must remain satisfied when poses are held on 2s/3s.

**Acceptance test:** Record every phase boundary; use the clip-specific delays below; zero collision on every held pose. At 1080p, show the defining contact patch at least 8 px across in the diagnostic view, with zero partner occlusion of that patch during the sampled contact evidence. Evaluate act readability with FX off.

**Expected effect:** Adds observable invitation, accommodation and settling while making failed contact harder to hide.

**Confidence:** Medium; acting quality still needs playback review.

## 4. Clip answers and inline motion-plan JSON

Inline delivery follows; no repository commit or separate answer file was created. This response is the answer text.

All distances below are meters unless stated. `pelvis_center_distance` means distance between pelvis joint centers; `surface_gap` means nearest visible-surface separation. Those quantities are not interchangeable. Elbow angles use 180° for a straight elbow. Head roll is measured relative to the actor’s torso. Targets are deliberately readable starting settings under the overshoot rule; reduce them when collision, reach or comfort checks fail. A geometric conflict requires restaging, not interpenetration.

```json
{
  "clips": {
    "1": {
      "real": {
        "action": "Over-under hug between equal-height adults",
        "approach": {
          "start_pelvis_center_distance_m": 2.0,
          "contact_pelvis_center_distance_m": [0.30, 0.40],
          "timing_walk_to_first_contact_s": [1.5, 2.1],
          "last_two_step_lengths_per_actor_m": [0.32, 0.15],
          "qualification": "Earlier steps cover the remaining travel; fit final spacing to actual torso and garment surfaces.",
          "lead": "A offers arms 0.15 s before B; A brakes first and B accommodates. Mirror roles for the alternate library variant."
        },
        "arms": {
          "routing": "A right arm over B left shoulder; B right arm over A left shoulder. Each left arm passes under the partner's right upper arm. Establish these lanes before closing the chest gap.",
          "elbow_contact_deg": [75, 110],
          "over_hand_zone": "Palm on upper back, medial to the opposite shoulder blade; avoid the cervical spine.",
          "under_hand_zone": "Palm on lateral mid-back below the shoulder blade, above the waist.",
          "hand_shape": "Relaxed curved palm with fingers following the back; no fingertip-only anchor."
        },
        "head": {
          "routing": "Each moves the head toward their own left so the heads occupy different sides of the pair.",
          "roll_target_deg": 15,
          "yaw_toward_partner_shoulder_deg": [15, 25],
          "chin_flexion_deg": [5, 10],
          "clearance": "Keep nose and ear tips outside the partner's head, neck and shoulder surfaces. Optional cheek-to-shoulder contact is a separately named patch."
        },
        "contact": {
          "required": ["Both palms on assigned back patches", "Upper-chest contact after arm lanes are established"],
          "pelvis_surface_gap_cm": [5, 12],
          "head_surface_clearance_cm_except_named_contact": 2,
          "pressure_cues": "Small knee settling and distributed palm pressure; use authored garment compression without moving either skin surface through the other."
        },
        "weight": {
          "knee_flexion_deg": [8, 15],
          "whole_body_forward_inclination_deg": [3, 6],
          "heel_lift": "None required; both actors retain independent support.",
          "settling_s": [0.2, 0.35],
          "hold_s": [1.0, 1.8],
          "sway_cm": [1, 2],
          "release": "Reduce palm pressure, separate torsos 5-10 cm, then withdraw arms through the established lanes over 0.4-0.7 s."
        }
      },
      "fail_risks": [
        "Entry: both over-arms select the same physical shoulder corridor; elbows or upper arms intersect.",
        "First chest contact: noses, long ear tips and collars collide before head accommodation is complete.",
        "Hold: hand IK follows a world point instead of the moving back patch, producing floating palms or penetration.",
        "Release: hands retract through ribs because only the final wrist position is constrained.",
        "Close camera: one head hides chest and hand gaps; validate from a second angle.",
        "Rigid skirt hulls can make the proposed pelvis spacing infeasible; solve cloth contact or increase spacing without changing the design."
      ],
      "checks": [
        "Every hold sample: each required palm patch has surface gap 0-0.5 cm for at least 95% of hold, maximum 1 cm, and zero penetration.",
        "Every pose and swept interval: zero head, ear, elbow, torso or garment penetration.",
        "Pelvis surface gap 5-12 cm is an authoring target, not permission to violate garment separation.",
        "Each planted support contact drifts at most 0.5 cm over its stance; no undeclared airborne pose.",
        "Accommodation begins at least 0.15 s before first upper-chest contact; release separation precedes arm withdrawal."
      ]
    },
    "2": {
      "real": {
        "action": "Waist/neck hug; A takes the neck role and B the waist role",
        "approach": {
          "start_pelvis_center_distance_m": 2.0,
          "contact_pelvis_center_distance_m": [0.30, 0.42],
          "timing_walk_to_first_contact_s": [1.6, 2.2],
          "last_two_step_lengths_per_actor_m": [0.30, 0.12],
          "lead": "A raises arms first; B places waist hands before the final torso closure. Offset the offers by 0.15-0.25 s."
        },
        "arms": {
          "A_path": "Both arms rise outside B's shoulders, then bend around the shoulder girdle; do not thread hands through the head or ears.",
          "A_hand_zones": "Upper back below the neck and behind the shoulders; avoid pressing the throat or gripping the cervical spine.",
          "A_elbow_contact_deg": [75, 105],
          "B_path": "Both forearms approach the lateral waist from outside and wrap toward the lower back.",
          "B_hand_zones": "Posterolateral waist or lower back above the pelvis; palms conform to clothing.",
          "B_elbow_contact_deg": [80, 115],
          "shoulder_rule": "Allow scapular elevation and upward rotation; do not achieve the overhead reach with a locked shoulder and bent-back elbow."
        },
        "head": {
          "routing": "A head passes to A's left; B head passes to B's left, producing distinct physical lanes.",
          "roll_target_deg": 20,
          "chin_flexion_deg": [5, 10],
          "clearance": "Set head and ear clearance before A's forearms close behind B's shoulders."
        },
        "contact": {
          "required": ["A palms on upper back", "B palms on waist/back", "Upper-chest contact if garment geometry permits"],
          "pelvis_surface_gap_cm": [5, 15],
          "pressure_cues": "A slight shoulder rise and B's small knee settling can show acceptance; A must not hang body weight from B's neck."
        },
        "weight": {
          "knee_flexion_deg": [8, 15],
          "A_optional_heel_rise_cm": [0, 2],
          "heel_rise_qualification": "Equal heights do not require toe standing; if used, retain a forefoot support patch and solve balance.",
          "hold_s": [1.0, 1.8],
          "release": "A opens the elbow loop before lowering arms; B releases waist pressure, then both separate over 0.5-0.8 s."
        }
      },
      "fail_risks": [
        "Entry: A's wrists sweep through B's ears or hair while targeting the upper back.",
        "Closure: both forearms pinch through the neck because shoulder elevation is missing.",
        "Hold: B's waist hands float when the torso settles; excessive neck flexion substitutes for paired head placement.",
        "Balance: A's toe rise is implemented as a vertical root lift with both soles unsupported.",
        "Camera: a rear angle hides whether A is embracing shoulders or intersecting the neck."
      ],
      "checks": [
        "Required palm gaps 0-0.5 cm for at least 95% of hold, never above 1 cm; zero penetration throughout.",
        "Non-contact head, ear and neck surface clearance at least 2 cm; optional shoulder-cheek contact must be named separately.",
        "No arm contact with the anterior throat; no unsupported neck-hanging phase.",
        "A forefoot remains supported on every heel-rise sample; heel rise at most 2 cm in this variant.",
        "All shoulder, elbow and neck angles stay within the rig's calibrated limits, with 5 degrees reserve as the preferred authoring target."
      ]
    },
    "3": {
      "real": {
        "action": "Brief gentle standing lip kiss between adults",
        "approach": {
          "start_pelvis_center_distance_m": 2.0,
          "contact_pelvis_center_distance_m": [0.38, 0.50],
          "timing_walk_to_lip_contact_s": [2.0, 2.8],
          "last_two_step_lengths_per_actor_m": [0.25, 0.10],
          "lead": "A offers the final approach; B reciprocates after 0.15-0.25 s. Both stop walking before final lip closure.",
          "final_closure": "Pause at 8-12 cm lip separation, establish tilt, then close over 0.25-0.40 s."
        },
        "arms": {
          "routing": "A's hands rest on B's lateral upper arms; B's hands rest on A's lateral waist. Keep elbows outside the torso and forearms in separate lanes.",
          "A_elbow_contact_deg": [80, 110],
          "B_elbow_contact_deg": [90, 120],
          "qualification": "Hand placement is a proposed acting variant, not a prerequisite for all kisses."
        },
        "head": {
          "roll_target_deg_each": 20,
          "routing": "Each tilts toward their own right; with actors facing each other this places the noses on different sides of the contact axis. Verify the actual nose meshes rather than relying on sign conventions alone.",
          "local_pitch_adjustment_deg": [0, 8],
          "neck_rule": "Equal heights need little pitch correction. Obtain most closure through small whole-body inclination and coordinated head translation, not cervical hyperextension."
        },
        "contact": {
          "required": ["Small central lip contact patch", "Assigned hand support patches"],
          "chest_surface_gap_cm": [5, 12],
          "pelvis_surface_gap_cm": [10, 20],
          "nose_to_partner_surface_clearance_cm": [1, 2],
          "qualification": "The nose clearance is a production target for this gentle variant, not a universal anatomical rule; lips are the intended facial contact exception.",
          "pressure_cues": "Use a reusable lip contact corrective with slight compression and closed or softly relaxed jaw; preserve disjoint tissue volumes."
        },
        "weight": {
          "whole_body_forward_inclination_deg": [4, 7],
          "knee_flexion_deg": [5, 10],
          "heel_lift": "None required.",
          "lip_hold_s": [0.4, 0.7],
          "release": "Separate lips 3-5 cm over 0.2-0.3 s before reducing head tilt; retain soft eye-line engagement for 0.3-0.5 s."
        }
      },
      "fail_risks": [
        "Final closure: lip-center IK aligns points but noses or chins collide first.",
        "Contact: lip patches remain centimeters apart because the head collider blocks the intended contact.",
        "Hold: rigid lips intersect or both heads jitter as independent IK chains compete.",
        "Release: heads untilt before separating, sweeping noses through faces.",
        "Camera: a rear head silhouette can suggest a kiss despite a visible-surface gap; a frontal axis can hide nose penetration."
      ],
      "checks": [
        "Lip patch gap 0-0.2 cm on every contact-hold sample, with zero penetration; use actual lip surfaces rather than jaw or head joint centers.",
        "Nose clearance at least 1 cm for this variant; other non-contact facial surfaces remain disjoint.",
        "Relative lip-patch tangential speed at most 2 cm/s during the central hold on the continuous underlying trajectory.",
        "Head roll reaches the chosen 20-degree target before final closure; collision tests may reduce it or adjust translation.",
        "No undeclared foot lift; planted contact-point drift at most 0.5 cm per stance.",
        "Lip separation reaches at least 3 cm before return toward neutral roll."
      ]
    },
    "4b": {
      "real": {
        "action": "Both throw a right cross and both pull back so both head strikes miss",
        "approach": {
          "start_pelvis_center_distance_m": 2.0,
          "exchange_pelvis_center_distance_m": [0.85, 1.0],
          "timing_walk_to_exchange_s": [1.2, 1.7],
          "last_two_step_lengths_per_actor_m": [0.25, 0.10],
          "lead": "Coordinated exchange with strike onsets within 1 frame at 24 fps; each begins the defensive withdrawal before the opponent reaches the original head plane.",
          "reach_condition": "Measure each rig's fist reach from its supported stance. The unwithdrawn head must be reachable; the withdrawn head must clear the frozen punch path. Reject distances that satisfy neither condition."
        },
        "arms": {
          "base": "Both use left foot forward and right foot back.",
          "shoulder_girdle_yaw_target_deg": 35,
          "pelvis_yaw_target_deg": 20,
          "qualification": "These are world-space segment rotations from the initial stance, not additive lumbar joint targets.",
          "elbow_extension_target_deg": 160,
          "elbow_allowed_authoring_range_deg": [150, 170],
          "path": "Right fist travels from guard toward the opponent's pre-slip mouth/cheek target. Elbow follows behind the fist; wrist stays close to neutral with knuckles aligned to the forearm.",
          "fist_height": "Target the actual face landmark height. Do not use a fixed world height or redirect toward the guard after the head withdraws.",
          "left_hand": "Remain near the actor's cheek as guard without crossing into the opponent's punch corridor.",
          "crossing_lanes": "Facing actors' right shoulders already occupy different lateral lanes. Preserve that separation. If sweeps still conflict, assign A the higher/outside lane using actual forearm hulls and B the lower lane; do not make both arms independently claim the same outside lane.",
          "brush": "Forearm brushing is optional, not inevitable. Prefer no arm contact in the first batch; author a separate brush variant only if required."
        },
        "head_and_torso": {
          "whole_torso_backward_inclination_target_deg": 20,
          "authoring_range_deg": [15, 25],
          "additional_head_extension_max_deg": 8,
          "knee_flexion_deg": [15, 25],
          "pelvis_retraction_cm": [5, 10],
          "timing": "Reach most head withdrawal before the fist crosses the original face plane. Do not wait for a hit trigger.",
          "qualification": "Backward inclination combines hip, knee and ankle coordination; do not place all 20 degrees into the lumbar spine."
        },
        "contact": {
          "required": "No fist-face or fist-guard contact in the requested successful double-slip variant.",
          "minimum_fist_face_clearance_cm": 3,
          "minimum_unplanned_forearm_clearance_cm": 2,
          "optional_brush_gap_cm": [0, 0.5]
        },
        "weight": {
          "stance_fore_aft_m": [0.35, 0.45],
          "stance_lateral_m": [0.18, 0.25],
          "rearward_load_fraction_start_target": 0.65,
          "qualification": "Use 65% rear support as a starting target, then verify inverse dynamics; do not infer load share solely from pelvis position.",
          "heel_behavior": "Rear heel may pivot or rise 1-3 cm with forefoot contact. Lead foot remains supported during withdrawal.",
          "punch_extension_s": [0.17, 0.25],
          "retraction_and_recovery_s": [0.3, 0.5],
          "endpoint_hold": "No sustained straight-arm freeze; a brief readable near-miss drawing must remain recoverable."
        },
        "plausibility": "A simultaneous double pull-back is physically plausible as coordinated choreography at the measured edge of effective punching range. It is less robust than one fighter attacking and the other defending: each withdrawal reduces their own reach too. At close range, or with both fists continually chasing retreating heads, the specified outcome fails."
      },
      "fail_risks": [
        "Strike extension: crossing forearms intersect because both wrist targets are solved independently.",
        "Slip: root translation lifts both feet; knees do not absorb backward displacement.",
        "Recovery: pelvis accelerates forward while a foot remains falsely tagged planted.",
        "Joint limits: elbow reaches or exceeds 180 degrees, shoulder twist substitutes for scapular motion, or neck extension substitutes for torso withdrawal.",
        "Timing: both actors move as one perfectly mirrored mechanism; maintain synchronized outcome but allow small differences in anticipation and recovery.",
        "Camera: a close view merges heads and arms; apparent overlap cannot distinguish contact from depth separation."
      ],
      "checks": [
        "Two miss outcomes; zero hit substitutions; frozen pre-slip aim paths remain unchanged during withdrawal.",
        "At closest approach: fist-face separation at least 3 cm and projected miss gap at least 12 px at 1080p.",
        "Unplanned opposing forearm separation at least 2 cm; a declared brush uses 0-0.5 cm separation and zero penetration.",
        "At slip apex: torso backward inclination target 20 degrees, authoring band 15-25 degrees; additional neck extension at most 8 degrees.",
        "No unplanned airborne interval; each actor has a valid support patch throughout the exchange.",
        "Planted contact-point drift at most 0.5 cm per stance; intentional pivots preserve the pivot contact rather than freezing the entire foot bone.",
        "Zero penetration at every displayed frame, held drawing and swept transition; zero elbow hyperextension.",
        "Evaluate balance from the continuous underlying trajectory with valid forces; do not differentiate stepped exposure poses to estimate physical acceleration."
      ],
      "now_wrong": [
        "Outcome mismatch: AIM-01 describes intended head hits becoming right-upper-arm hits. The requested double-slip should produce two misses.",
        "f41: red annotations occur around the interacting arm region. The legend and image warrant joint validation, but the sample does not identify a verified offending joint angle.",
        "f47: the supported standing exchange is visually unconvincing. AIR-01 independently reports A f20-68 and B f24-65 with long low-gravity airborne arcs.",
        "BODY-01: opposing right forearms penetrate 4.5 cm at f42-44 and f59. SHARE-02 separately reports a 0.6 cm overlap during f46-50; this remains a failure on held drawings.",
        "f53: tight framing and intertwined arm silhouettes hide whether the forearms pass, touch or penetrate. Geometry must pass before selecting this presentation angle.",
        "f89: projected head silhouettes merge. Actual skull penetration is unproven without the motion packet and surface queries; camera readability remains poor.",
        "BAL-01 A f69-81 reports 768.5 cm outside support and B f66-96 reports 413.0 cm. Validate support-force denominators and units before treating these as trustworthy physical distances.",
        "SLIDE-01 reports B RightFoot speed up to 5.13 m/s; A f74-79 instead reports 6.9 g sideways center-of-mass acceleration. These are different quantities and require separate gates.",
        "CAM, DETECT and INTAKE entries with null detail cannot support a specific diagnosis. Their gate definitions, measured values and thresholds are required."
      ]
    }
  },
  "top_actions": [
    {"rank": 1, "clip": "4b", "action": "C2601: replace hit semantics with two frozen-aim right-cross misses", "check": "Two misses; zero head/guard-hit substitutions; minimum 3 cm fist-face clearance"},
    {"rank": 2, "clip": "4b", "action": "C2602: solve the exchange from supported stances", "check": "Zero unplanned airborne intervals; planted contact drift at most 0.5 cm"},
    {"rank": 3, "clip": "1,2,3,4b", "action": "C2603: paired contact graph, limb lanes and swept visible-surface collision", "check": "Zero penetration including held drawings; required hand contact within 0.5 cm for at least 95% of hold"},
    {"rank": 4, "clip": "1,2,3,4b", "action": "C2604: separate balance, ballistic, foot-drift and completeness gates", "check": "No pass with missing inputs or any hard-law failure"},
    {"rank": 5, "clip": "1,2,3,4b", "action": "C2605: paired phase timing and unobstructed diagnostic views", "check": "Recorded phase boundaries; zero held-pose collision; defining contact patch at least 8 px across in diagnostic view"}
  ]
}
```

**Numerical verification available now:** A’s f20–68 interval contains 49 displayed frames, or 2.042 s of exposures; the first-to-last sample span is 2.000 s. B’s f24–65 interval contains 42 displayed frames, or 1.750 s of exposures; its sample span is 1.708 s. The reported accelerations correspond to approximately 0.589 m/s² and 0.785 m/s² downward, versus 9.81 m/s². These conversions verify what the report implies, not the underlying trajectory. A’s reported 6.9 g is approximately 67.7 m/s². B’s 5.13 m/s foot speed would correspond to 21.4 cm travel over one 24 fps interval if maintained; the code does not establish that it was maintained.

**Packet needed for independent verification:** timestamped world transforms with axis conventions; complete drawing/exposure manifest; pelvis, head, shoulder, elbow, wrist, fist, ankle, heel and toe trajectories; joint local rotations and calibrated limits; actual body and garment collision geometry; surface contact pairs, signed gaps, normals and contact states; segment masses and centers of mass; support forces or the balance estimator’s assumptions; and camera intrinsics/extrinsics. Compute fist velocity relative to the moving target as well as in world space. Use one-sided velocities around impacts and continuous trajectories for dynamics; held drawings must still pass surface collision independently.

**Additional implementation point:** retain two clocks: the continuous physical trajectory for velocity, support and gravity, and the approved drawing/exposure schedule for presentation. A physically valid trajectory does not excuse an invalid held drawing, and a valid held drawing does not establish valid dynamics. UE 5.8 can consume the paired motion through Control Rig and reusable contact correctives, with the existing accepted rendering pipeline. None of these changes requires per-shot hand fixes or AI painting rendered frames.

FINAL
