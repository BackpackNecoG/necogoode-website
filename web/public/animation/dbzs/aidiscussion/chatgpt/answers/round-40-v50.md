— ChatGPT · 2026-12-31T15:30:33.756Z

## 1. Verdict and evidence limits

**Coordinate strike generator: GENERAL-UNPROVEN.** The specification below generates trajectories from measured limbs, landmarks and contact patches; it contains no stored animation clips or character-specific constants. No supplied evidence demonstrates this generator running across bodies, so no action is certified complete.

**Current strikes:** retain the v48 rejection. The supplied merged report establishes open hands, arm-first delivery, bowed trajectories and receiver-assisted contact. The reported r3 fist and hip-layer restoration is a necessary pipeline repair, not evidence that the resulting actions now satisfy CROSS-01..12. No r3 motion output or v49 reference measurements were supplied.

**T3 hair build: A + C recommended; not yet passed.** Image 2, approved-sheet versus locked front/three-quarter/profile rows, establishes missing hair contours despite similar line widths. Image 3 shows B's broken fringe lines. Image 6 locates remaining misses around side locks and tips. Compare against the accepted sheets, not against A or B as new baselines.

Characters and canyon remain locked. Older fight observations come from sampled frames, not continuous video playback. Those samples cannot establish exact speed, contact onset or finger closure.

## 2. Status of applicable decisions

| Decision | Status for this submission | Evidence |
|---|---|---|
| General engine; no pair tuning | Specified, untested | Measured-proportion formulas and mandatory crossed-body sweep below |
| v48 rejection of the eight previous strikes | Retained | Supplied MERGED_punch_plan_v48, sections 0–4 |
| CROSS-01..12 | Retained | Incorporated below; proposed estimates do not replace decided thresholds |
| r3 fist/pose/contact transaction | Reported repaired; output verification pending | Request's CURRENT STATE; no r3 final-channel or rendered-skin evidence supplied |
| Fast delivery on ones | Required | Every advancing launch exposure; artistic holds use a separate clock |
| No shared space, including held drawings | Required; not demonstrated by this spec | Continuous swept checks plus held-surface checks below |
| T3 outline all | Fixed decision; A and B insufficient | Dark A: 75/66/73%; B: 73/68/77%, versus accepted 91/91/96% |
| Character and canyon acceptance | Preserved | Locked turnaround, accepted character sheets and accepted canyon r7; no redesign proposed |

## 3. Five ranked practical fixes

**CG40-1 — Generate the action before solving contact.**

- **Where:** v48 merged evidence, sections 1 and 4; prior delivery straightness fell to 0.07–0.48 in the stated pelvis-relative measurements.
- **What's wrong:** endpoint success allowed a bowed swing and terminal snap to qualify as a straight punch.
- **Severity / owner / lens:** blocker / engine / animation director and rigging TD.
- **Fix:** implement the procedural paths below in Control Rig; solve a closed-fist knuckle target, then solve body clearance. Reject an infeasible action instead of bending its identity path.
- **Acceptance test:** cross straightness ≥0.90, deviation ≤0.08 L, one elbow extension, terminal correction ≤0.02 L per advancing exposure; every corresponding planted fault fails.
- **Expected effect:** all certified crosses have a straight delivery, rather than merely a correct endpoint.
- **Confidence:** high.

**CG40-2 — Make final posed surfaces authoritative.**

- **Where:** v48 report, pipeline refusal and CROSS-01/08; final files previously omitted the fist and twist layers.
- **What's wrong:** contact was solved using a different hand from the rendered hand.
- **Severity / owner / lens:** blocker / engine / UE technical artist and rigging TD.
- **Fix:** solve hand closure, body pose and contact as one transaction. Validate final skinned knuckles, thumb, fingers, face surface and garments after every downstream stage.
- **Acceptance test:** 0 silent refused stages; 0 finger self-intersections; first contact belongs to the declared patch; 0 negative surface gaps, including every held drawing.
- **Expected effect:** removes false contact passes and open-hand substitutions from certified punches.
- **Confidence:** high.

**CG40-3 — Separate delivery, hitstop and reaction clocks.**

- **Where:** v48 report: early speed peak, mid-delivery stall and pre-contact defender dives.
- **What's wrong:** timing and receiver motion manufacture the hit instead of following it.
- **Severity / owner / lens:** blocker / engine / animation director and FX animator.
- **Fix:** advance fast launch poses on ones; trigger reaction only from measured contact; freeze a shared legal contact drawing for the presentation hold. FX consume the same event, without moving the bodies into each other.
- **Acceptance test:** 0 impact responses before contact; peak approach speed in the last two advancing launch exposures for straights; 0 delivery stalls; misses trigger 0 hit reactions.
- **Expected effect:** preserves fast DBS TV attack accents while eliminating receiver-assisted contact.
- **Confidence:** high.

**CG40-4 — Prove one stamp across different bodies.**

- **Where:** GOAL Level 1 and v48 P8; supplied turnaround shows bodies, not an action sweep.
- **What's wrong:** a proportion-normalized proposal can still hide rig-axis, reach and garment assumptions.
- **Severity / owner / lens:** blocker / engine / rigging TD.
- **Fix:** run every entry through the crossed-body matrix below with one solver/configuration stamp. Intake measurements may vary; move coefficients may not vary by identity or pair.
- **Acceptance test:** 100% of attempted cells report PASS, FAIL or UNSUPPORTED with reasons; 0 missing cells represented as passes; all negative canaries fail.
- **Expected effect:** establishes the specific tested domain of generality without claiming universal success.
- **Confidence:** high.

**CG40-5 — Complete T3 contours using visible hair boundaries.**

- **Where:** Images 2–6; Dark B profile remains 77%, against accepted 96%; Image 6 shows long red missed contour segments.
- **What's wrong:** inverted hulls cannot reliably ink thin cards edge-on.
- **Severity / owner / lens:** major / lighting, through the shared look pass / UE technical artist and 3D-anime specialist.
- **Fix:** A + depth-aware C, using alpha-tested visible hair masks and the existing width token. Combine coverage before compositing ink so hull and screen-space lines do not double in width.
- **Acceptance test:** section C below, measured per view and per visible hair contour.
- **Expected effect:** closes the measured contour deficit while preserving accepted widths and designs.
- **Confidence:** high on the need; medium on implementation until rendered.

## 4. Answers 1–9: procedural specification

All numeric strike parameters below are **estimates**, except values explicitly attributed to v48, the supplied schema or fixed T3 measurements. They are buildable starting envelopes, not measured human biomechanics. The absent v49 dataset cannot settle numeric disagreements in this round.

The schema permits descriptive expressions. The JSON therefore uses deterministic landmark expressions, not unresolved prose placeholders. `G`, `T`, `Q` and `B` are defined below. All positions resolve to the supplied frame F. Mirroring changes side labels and lateral/yaw signs, not timing.

A rear/right **jab** is defined here as the requested compact rear straight with limited body turn. In conventional orthodox boxing that hand's straight is commonly called a cross. The machine IDs distinguish the compact requested variant from the committed cross; they do not claim a separate universally recognized technique.

```json
{
  "spec_version": "chatgpt_strikes_v50_proposed_1",
  "status": "GENERAL_UNPROVEN",
  "common": {
    "frame": {
      "origin": "GUARD LowerTorso head projected to floor; fixed throughout the beat",
      "x": "horizontal GUARD origin toward selected defender face patch",
      "y": "attacker left; orthonormal to x and z",
      "z": "up",
      "aim_update": "solve before launch; no per-frame coordinate-frame rotation; moving-target replanning must rerun all gates",
      "mirror": "southpaw swaps lead/rear anatomical sides and negates y and yaw"
    },
    "measurements": {
      "L": "striking UpperArm length u plus LowerArm length v",
      "H": "attacker measured rest height",
      "h": "attacker measured hand length",
      "D": "defender measured head size; record the intake definition and axis",
      "required": ["u", "v", "H", "h", "defender_D", "joint_limits", "bone_local_axes", "foot_support_polygons", "skinned_collision_surfaces", "posed_W_to_K_vector", "face_patch_positions_and_normals"]
    },
    "notation": {
      "G": "striking-hand GUARD K at launch start",
      "T": "selected defender patch plus the strike target offset; offsets use attacker L in F",
      "Q": "declared chamber point in F",
      "B": "quadratic Bezier unless a strike explicitly declares another curve",
      "landmark_resolution": "attacker chamber anchors follow solved attacker bones; defender targets follow the independent defender baseline; evaluate all final trajectories in F",
      "side": "left sign +1, right sign -1",
      "straightness": "endpoint chord length divided by total advancing delivery path length; exclude hold and retract",
      "cross_measurement_frame": "also transform each sample by inverse current pelvis translation and yaw, following CROSS-03"
    },
    "guard": {
      "lead_hand": {"K": "C + (0.08, 0.14, 0.08)*L", "elbow_interior_deg": [65, 95]},
      "rear_hand": {"K": "C + (0.02, -0.14, 0.06)*L", "elbow_interior_deg": [65, 95]},
      "chin": "Head pitch 5 degrees downward relative to neutral; preserve airway and neck limits",
      "knees": "15 degrees flexion from straight",
      "stance_width": "lateral ball-of-foot separation 0.14*H; fore-aft separation 0.20*H",
      "weight": "lead support share 0.50; actual CoM projection inside support polygon",
      "anchor_rule": "C-based points are cheek-side guard anchors, clipped to nonintersecting skinned clearance; CROSS-02 distance <=0.35*L remains mandatory"
    },
    "hand_shape": {
      "fist": "Index/Middle/Ring/Pinky MCP 75, PIP 95, DIP 55 degrees flexion are IK seeds only; solve fingertip-to-palm distance <=0.15*h with zero skin self-intersection",
      "thumb": "oppose onto outside of curled index/middle proximal phalanges; never inside fingers or ahead of K along approach; solve against measured thumb chain",
      "timeline": "beat frame 0 begins closure; frame 1 reaches legal fist; launch start tightens to minimum legal nonpenetrating fingertip clearance; retain through contact and separation; loosen after first retract exposure with surface separation >=0.10*h; guard retains closure measure >=0.80",
      "closure_measure": "1 means the solved collision-free fist, not a fixed angle vector; tightening may not penetrate skin",
      "ownership": "strike hand > guard > reaction from closure through separation; conflicting write must fail"
    },
    "angles": {
      "elbow": "interior angle: 180 degrees is straight",
      "shoulder": "report UpperArm direction azimuth atan2(y,x) and elevation atan2(z,sqrt(x*x+y*y)) in F; solve bone-local rotation from measured axes and limits",
      "forearm": "pronation relative to calibrated thumb-up neutral; do not equate with an arbitrary local Euler axis",
      "wrist": "hand/forearm anatomical flexion and deviation; align K surface from measured posed hand",
      "rotation_order": "pelvis world yaw, chest yaw relative to pelvis, shoulder swing then twist, elbow flexion, forearm axial rotation, wrist; solve as quaternions"
    },
    "solver": {
      "knuckle_to_wrist": "W(t)=K(t)-R_hand(t)*posed_W_to_K",
      "reach": "r=length(W-S); alpha=acos(clamp((u*u+v*v-r*r)/(2*u*v),-1,1)); reject unreachable r before clamping",
      "elbow": "two-bone IK with continuous collision-clear swivel; all joint limits and identity angles enforced",
      "elbow_effector": "for O strikes solve measured UpperArm-to-olecranon geometry directly; do not substitute wrist IK",
      "placement": "choose nonintersecting stance and an optional pre-launch step <=0.12*H; complete step before launch; if infeasible report UNSUPPORTED",
      "trajectory": "generate in F; optimize support and body rotation while constraining both declared F path and strike-specific identity measurements",
      "no_shared_space": "continuous swept final-skin collision checks including fingers, hair and garments; 0 penetration outside designated contact; contact gap never negative; revalidate every held drawing",
      "terminal_correction_max_L": 0.02,
      "support_foot_slip_max_H": 0.01,
      "failure": "do not move defender toward fist, bend identity path, hide overlap or snap to contact"
    },
    "speed": "speed_k entries are estimated nominal targets only, not certified magnitude gates. Compute actual peak speed/sqrt(g*L) from the solved physical trajectory. For straights use s(q)=0.25*q+0.75*q*q, q in [0,1]; peak at terminal launch. Arc/spline curves use the same monotonic parameter then arc-length reparameterization. Nominal duration is authoritative for the initial render; report target-speed residual rather than silently changing duration or path. Any retiming creates a new tested variant.",
    "rotation_order": "per-entry onsets are relative to launch frame 0; negative values occur in load; onset means first nonzero segment angular velocity",
    "impact": {
      "hold_frames": 2,
      "clock": "impact is one presentation exposure at physical contact; hold_frames are additional duplicate presentation exposures; physical simulation time does not advance during duplicates",
      "surface": "K is the index/middle knuckle patch, not MCP joint centers alone; O is the measured olecranon skin patch",
      "normal_mismatch_max_deg": 30,
      "gap": "0 to 0.02*defender_D against final deformed skin; zero penetration; normalized upper bound is an estimate replacing no accepted physical-gap tolerance",
      "compression": "optional collision-preserving surface deformation <=0.01*defender_D, estimate; no deformation required for acceptance"
    },
    "defender": {
      "response": "no impact-attributable motion before measured contact; first response is first advancing physical frame after contact, following the artistic hold",
      "precontact": "undeclared head travel <=0.03*defender_H over the preceding 6 advancing frames; independent declared motion is logged separately",
      "mechanics": "if measured mass/inertia exist, direction follows J and inverse(I)*(r cross J); otherwise use the explicitly estimated kinematic response envelopes, not a claimed physical impulse",
      "miss": "no contact event means no hit response or impact FX",
      "feet": "no unsupported lift; large reactions require a solved step or declared airborne launch"
    },
    "sources": [
      "SCHEMA: supplied STRIKE_SPEC_SCHEMA_v50; coordinate frame, units, landmarks and 24 fps",
      "V48: supplied MERGED_punch_plan_v48 section 4; CROSS-01..12",
      "V48_MECHANICS: supplied section 6; impulse equations; cited publications not independently reverified here",
      "ESTIMATE: all remaining angles, offsets, timings, speed targets, reaction magnitudes, curve and identity thresholds in this JSON; require reference measurement",
      "No v49 reference data or new r3 output was supplied"
    ]
  },
  "strikes": {
    "jab_lead": {
      "id": "punch.lead_compact_straight.proposed_v1",
      "hand": "lead/left",
      "effector": "K",
      "target": "nose + (0,0,0)*L",
      "phases_f": {"load": 2, "launch": 3, "impact": 1, "hold": 2, "retract": 4, "total": 12},
      "chamber": "Q=G; no hand draw-back; pelvis drop <=0.01*H; chest preload +3 degrees; lead weight 0.50",
      "path": {"type": "line", "control_points": ["G", "T"], "plane": "line through G,T", "max_dev": "0.05*L in F", "straightness": "min 0.95 in F"},
      "angles": {"elbow_interior_impact": [150,170], "shoulder": "IK from line; striking shoulder covers chin; no shrug above collision-free neck limit", "forearm": "0 to 70 degrees pronation over launch", "wrist": "flexion/deviation <=10 degrees", "pelvis_yaw_total": "-5 degrees from guard", "chest_yaw_total": "-10 degrees world from guard", "knees": "lead 12, rear 15 degrees flexion", "feet": "planted; lead ball pivot <=10 degrees; no launch step", "weight": "lead 0.55 at contact"},
      "onsets_f_rel_launch": {"pelvis": -1, "chest": 0, "shoulder": 0, "elbow_extension": 0, "forearm_pronation": 1},
      "speed_k": 2.6,
      "impact": "K first on nose patch; direction normalize(T-G)",
      "retract": "reverse line to G in 4 advancing frames; begin immediately after hold; no second outward maximum",
      "guard_hand": "rear K stays within 0.15*L of rear cheek anchor",
      "defender": "after hold, head moves 0.08*D along approach over 3 advancing frames; backward pitch 5 degrees; support maintained",
      "identity": ["fist legal before launch", "hand draw-back <=0.02*L", "one elbow extension with reversal <=5 degrees", "straightness >=0.95", "pelvis yaw magnitude <=8 degrees"],
      "canary": "insert a 0.20*L lateral midpoint bow; must fail path identity",
      "sources": ["SCHEMA", "V48 fist, wrist and one-extension principles", "ESTIMATE: every move-specific number"]
    },
    "jab_rear": {
      "id": "punch.rear_compact_straight.proposed_v1",
      "hand": "rear/right",
      "effector": "K",
      "target": "nose + (0,0,0)*L",
      "phases_f": {"load": 2, "launch": 4, "impact": 1, "hold": 2, "retract": 4, "total": 13},
      "chamber": "Q=G; no waist chamber; pelvis drop <=0.01*H; chest preload -3 degrees; lead weight 0.50",
      "path": {"type": "line", "control_points": ["G", "T"], "plane": "line through G,T", "max_dev": "0.05*L in F", "straightness": "min 0.95 in F"},
      "angles": {"elbow_interior_impact": [150,170], "shoulder": "IK from line; rear shoulder covers chin", "forearm": "0 to 70 degrees pronation", "wrist": "flexion/deviation <=10 degrees", "pelvis_yaw_total": "+7 degrees", "chest_yaw_total": "+12 degrees world", "knees": "lead 12, rear 15 degrees flexion", "feet": "rear ball pivot <=15 degrees; planted support", "weight": "lead 0.55"},
      "onsets_f_rel_launch": {"pelvis": -1, "chest": 0, "shoulder": 0, "elbow_extension": 0, "forearm_pronation": 1},
      "speed_k": 2.6,
      "impact": "K first on nose patch; direction normalize(T-G)",
      "retract": "reverse delivery line in 4 advancing frames",
      "guard_hand": "lead K stays within 0.15*L of lead cheek anchor",
      "defender": "after hold, head translation 0.08*D along approach over 3 advancing frames; backward pitch 5 degrees",
      "identity": ["compact requested rear jab variant, not certified as a separate boxing category", "pelvis yaw magnitude <=8 degrees", "straightness >=0.95", "no deliberate 12-degree hip/chest wind-up separation", "one extension"],
      "canary": "substitute 25-degree pelvis turn and 15-degree wind-up separation; must fail compact-variant identity",
      "sources": ["SCHEMA", "V48 general punch constraints", "ESTIMATE: every move-specific number"]
    },
    "combo_jab_LRLRL": {
      "id": "combo.compact_straights.LRLRL.proposed_v1",
      "hand": "left,right,left,right,left",
      "effector": "K",
      "target": "nose + (0,0,0)*L; independently solve each legal contact",
      "phases_f": {"load": 2, "launch": 19, "impact": 1, "hold": 1, "retract": 5, "total": 28},
      "chamber": "start common guard; alternate the two compact straight generators; no waist reset",
      "path": {"type": "line", "control_points": ["each hand's current legal guard anchor", "current T"], "plane": "each strike's G,T line", "max_dev": "0.05*that_arm_L", "straightness": "min 0.95 for every delivery"},
      "angles": {"elbow_interior_impact": [150,170], "shoulder": "inherit jab entry for active side", "forearm": "inherit jab entry", "wrist": "<=10 degrees flexion/deviation", "pelvis_yaw_total": "alternate -5,+7,-5,+7,-5 degrees relative to common guard, not cumulative", "chest_yaw_total": "alternate -10,+12,-10,+12,-10 degrees world relative to guard", "knees": "12-15 degrees flexion", "feet": "no accumulated root drift; planted pivots as single entries", "weight": "lead share 0.50-0.55"},
      "onsets_f_rel_launch": {"pelvis": -1, "chest": 0, "shoulder": 0, "elbow_extension": 0},
      "speed_k": 2.6,
      "impact": "five K contacts; event table below is authoritative, not aggregate phase labels",
      "retract": "each active hand returns along its delivery line in 4 advancing frames; final return uses frames 23-27",
      "guard_hand": "opposite hand remains at cheek or is returning directly to cheek; do not launch next hand until prior fist is >=0.10*h separated and inside 0.35*L guard envelope",
      "defender": "contact-driven 0.05*D displacement and 3-degree backward pitch increment per hit; collision-aware cumulative response capped at 0.20*D and 12 degrees; do not reset between hits; re-solve reach or reject",
      "identity": ["exactly five contacts in L-R-L-R-L order", "no same-hand consecutive contact", "each sub-delivery passes its compact-straight gates", "inter-contact physical intervals 4,5,4,5 frames", "no mid-delivery holds"],
      "canary": "swap contacts 3 and 4 to R,L; must fail sequence gate even if every contact lands",
      "timeline_override": {
        "semantics": "all listed frames are presentation frames; each hold duplicates its immediately preceding contact and adds no physical time",
        "load": [0,1],
        "deliveries": [[2,4],[6,9],[11,13],[15,18],[20,22]],
        "contacts": [4,9,13,18,22],
        "extra_hold_frames": [5,10,14,19],
        "last_contact_hold": "none beyond contact exposure; combo exception replaces common 2-frame extra hold",
        "final_retract": [23,27],
        "presentation_contact_intervals": [5,4,5,4],
        "physical_contact_intervals": [4,3,4,3],
        "rhythm_correction": "the explicit contacts and computed physical intervals override the nominal rhythm sentence; acceptance uses physical intervals [4,3,4,3] and presentation intervals [5,4,5,4]"
      },
      "sources": ["SCHEMA", "ESTIMATE: complete combo timing, rhythm, overlap scheduling and response"]
    },
    "cross": {
      "id": "punch.rear_straight.cross_v1.v50_proposal",
      "hand": "rear/right",
      "effector": "K",
      "target": "nose + (0,0,0)*L",
      "phases_f": {"load": 4, "launch": 4, "impact": 1, "hold": 2, "retract": 5, "total": 16},
      "chamber": "Q=G; pelvis drop <=0.02*H; pelvis preload -8 degrees, chest preload -23 degrees world, producing 15-degree separation; no hand draw-back beyond 0.02*L",
      "path": {"type": "line", "control_points": ["G", "T"], "plane": "G,T line in F with mandatory pelvis-translated/yaw-rotated measurement too", "max_dev": "0.08*L in CROSS-03 frame; also report F", "straightness": "min 0.90 in CROSS-03 frame; also report F and shoulder-relative"},
      "angles": {"elbow_interior_impact": [150,170], "shoulder": "IK on target line; rear shoulder covers chin; shoulder onset follows pelvis by 1 frame", "forearm": "0 to 80 degrees pronation", "wrist": "flexion/deviation <=15 degrees; forearm-to-knuckle axis <=15 degrees", "pelvis_yaw_total": "+25 degrees guard-to-impact; load-to-impact excursion 33 degrees", "chest_yaw_total": "+35 degrees world guard-to-impact", "knees": "lead 12, rear 18 degrees flexion; total pelvis vertical range <=0.04*H", "feet": "rear ball pivot +30 degrees; lead planted; no step during launch", "weight": "lead 0.60 at impact; pelvis forward velocity >=0 during final 3 advancing frames"},
      "onsets_f_rel_launch": {"pelvis": -1, "chest": 0, "shoulder": 0, "elbow_extension": 1, "forearm_pronation": 2},
      "speed_k": 3.0,
      "impact": "K first on face-front nose patch; direction normalize(T-G); peak approach speed in final 2 advancing exposures",
      "retract": "starts first advancing frame after hold; reverse line to guard in 5 frames; elbow flexes once",
      "guard_hand": "lead K remains within 0.35*L of cheek anchor throughout delivery and hold",
      "defender": "after hold, head displacement 0.15*D along approach over 4 advancing frames, backward pitch 10 degrees; support or recovery step solved independently",
      "identity": ["all CROSS-01..12 mandatory", "elbow extension reversal <=5 degrees", "wind-up hip/chest separation >=15 degrees", "pelvis excursion >=10 degrees", "peak order pelvis <= chest <= elbow extension <= wrist", "no zero-speed advancing delivery exposure", "first knuckle contact; normal mismatch <=30 degrees"],
      "canary": "delay pelvis onset until 3 frames after shoulder; must fail CROSS-05 regardless of endpoint contact",
      "sources": ["V48: CROSS-01..12 and 150-170-degree elbow range", "ESTIMATE: nominal phase counts, 15-degree selected separation, target speed, body angles, weight and reaction", "V48_MECHANICS: cited coordination evidence supports ordering, not these exact angles"]
    },
    "hook_lead": {
      "id": "punch.lead_hook.proposed_v1",
      "hand": "lead/left",
      "effector": "K",
      "target": "jaw_R + (0,0,0)*L",
      "phases_f": {"load": 4, "launch": 5, "impact": 1, "hold": 2, "retract": 5, "total": 17},
      "chamber": "Q=S_L+(0.10,0.20,-0.08)*L; move there during load; pelvis preload +10 degrees, chest +20 degrees world; pelvis drop <=0.02*H",
      "path": {"type": "arc", "control_points": ["Q", "(Q+T)/2+(0.18,0.20,0)*L", "T"], "plane": "horizontal plane through T; Q z is adjusted to T z during load", "max_dev": "0.08*L from generated planar arc; chord bow must be 0.10-0.25*L", "straightness": "max 0.90; min 0.65; feasibility solver rejects a degenerate arc"},
      "angles": {"elbow_interior_impact": [80,110], "shoulder": "UpperArm near target elevation, elbow follows turning torso; no straight-arm swing", "forearm": "70 degrees pronation, palm approximately down at contact; solve surface normal", "wrist": "flexion/deviation <=15 degrees", "pelvis_yaw_total": "-35 degrees from guard", "chest_yaw_total": "-50 degrees world from guard", "knees": "lead 18, rear 15 degrees flexion", "feet": "lead ball pivot -35 degrees; rear planted or collision-free compensating pivot <=15 degrees", "weight": "lead share 0.45 at contact from 0.60 during load"},
      "onsets_f_rel_launch": {"pelvis": -1, "chest": 0, "shoulder": 0, "elbow_shape": 0, "forearm_orientation": 1},
      "speed_k": 2.8,
      "impact": "K on jaw_R; direction equals normalized final arc tangent, predominantly toward attacker -y; patch normal alignment remains mandatory",
      "retract": "reverse arc toward Q for 2 frames, then collision-clear guard spline for 3 frames; no outward second swing",
      "guard_hand": "rear K stays within 0.15*L of rear cheek anchor",
      "defender": "after hold, 0.12*D along contact tangent over 4 frames; yaw 12 degrees with sign from cross(contact_offset, tangent); no forward dive",
      "identity": ["planar bow 0.10-0.25*L", "elbow 80-110 degrees at contact", "terminal tangent predominantly lateral: abs(dot(tangent,y))>=0.60", "contact K, never forearm", "no full elbow extension"],
      "canary": "replace arc by Q-to-T line with elbow 160 degrees; must fail hook identity",
      "sources": ["SCHEMA", "ESTIMATE: all hook-specific numeric choices; no supplied measured hook reference"]
    },
    "uppercut_rear": {
      "id": "punch.rear_uppercut.proposed_v1",
      "hand": "rear/right",
      "effector": "K",
      "target": "under_chin + (0,0,0)*L",
      "phases_f": {"load": 5, "launch": 4, "impact": 1, "hold": 2, "retract": 5, "total": 17},
      "chamber": "Q=N+(0.12,-0.12,0.06)*L; lower K along collision-clear load spline; pelvis dip 0.03*H; pelvis preload -10 degrees, chest -20 degrees world",
      "path": {"type": "arc", "control_points": ["Q", "T+(-0.12,0,-0.20)*L", "T"], "plane": "vertical plane containing Q,T and z", "max_dev": "0.06*L from generated arc; chord bow 0.04-0.20*L", "straightness": "max 0.97; no forced threshold below 0.90 for a compact uppercut"},
      "angles": {"elbow_interior_impact": [65,100], "shoulder": "IK raises bent arm in sagittal delivery plane; do not reach with a straight elbow", "forearm": "supinate 60 degrees from thumb-up neutral; palm toward attacker", "wrist": "flexion/deviation <=15 degrees", "pelvis_yaw_total": "+20 degrees from guard", "chest_yaw_total": "+30 degrees world", "knees": "load 25 degrees flexion; contact 12 degrees; no locked knees", "feet": "rear ball pivot +20 degrees; both feet supported", "weight": "lead share 0.60 at contact"},
      "onsets_f_rel_launch": {"leg_extension": -1, "pelvis": -1, "chest": 0, "shoulder": 0, "elbow_shape": 1},
      "speed_k": 2.7,
      "impact": "K on underside chin; final tangent upward, dot(tangent,z)>=0.70; no neck or skull-base target",
      "retract": "reverse rising path downward for 2 frames, then guard spline for 3 frames; no dragging through chin",
      "guard_hand": "lead K stays within 0.15*L of cheek anchor",
      "defender": "after hold, upward head displacement 0.10*D and backward pitch 12 degrees over 4 frames; neck and foot support constraints remain active",
      "identity": ["start below St by >=0.10*L", "terminal upward tangent z>=0.70", "elbow 65-100 degrees at impact", "under_chin first contact", "pelvis dip <=0.04*H"],
      "canary": "keep rising hand path but target nose with a horizontal terminal tangent; must fail uppercut identity",
      "sources": ["SCHEMA", "ESTIMATE: all uppercut-specific numeric choices"]
    },
    "overhand_rear": {
      "id": "punch.rear_overhand.proposed_v1",
      "hand": "rear/right",
      "effector": "K",
      "target": "cheek_L + (0,0,0)*L",
      "phases_f": {"load": 4, "launch": 6, "impact": 1, "hold": 2, "retract": 6, "total": 19},
      "chamber": "Q=C+(0.02,-0.16,0.12)*L; pelvis drop <=0.02*H; pelvis preload -10 degrees, chest -25 degrees world",
      "path": {"type": "spline", "control_points": ["Q", "Q+(0.20,-0.08,0.35)*L", "T+(-0.15,-0.04,0.20)*L", "T"], "plane": "cubic Bezier predominantly in vertical Q,T plane; lateral control offsets retained", "max_dev": "0.06*L from generated spline; apex >=T.z+0.10*L", "straightness": "max 0.90"},
      "angles": {"elbow_interior_impact": [120,150], "shoulder": "IK passes over guard without shoulder-limit violation; elevation from solved spline", "forearm": "80 degrees pronation at impact", "wrist": "flexion/deviation <=15 degrees", "pelvis_yaw_total": "+30 degrees from guard", "chest_yaw_total": "+45 degrees world", "knees": "lead 18, rear 15 degrees flexion", "feet": "rear ball pivot +35 degrees; no launch step", "weight": "lead share 0.65 at impact"},
      "onsets_f_rel_launch": {"pelvis": -1, "chest": 0, "shoulder": 0, "elbow_extension": 1, "forearm_pronation": 2},
      "speed_k": 2.9,
      "impact": "K on cheek_L; terminal tangent forward/down: x>=0.50 and z<=-0.40; reject if patch normal cannot align",
      "retract": "reverse terminal spline segment for 2 frames, then guard-return spline for 4; swept clearance against head required",
      "guard_hand": "lead K stays within 0.15*L of cheek anchor",
      "defender": "after hold, translation 0.12*D along tangent over 4 frames; downward pitch 8 degrees and yaw up to 8 degrees signed by contact lever arm",
      "identity": ["path apex >=target.z+0.10*L", "terminal downward tangent z<=-0.40", "forward tangent x>=0.50", "elbow 120-150 degrees at impact", "K first contact"],
      "canary": "remove elevated controls so final tangent is upward; must fail overhand identity even if cheek contact remains",
      "sources": ["SCHEMA", "ESTIMATE: all overhand-specific numeric choices"]
    },
    "spinning_back_elbow": {
      "id": "strike.rear_spinning_back_elbow.proposed_v1",
      "hand": "rear/right arm; fist closed but noncontacting",
      "effector": "O",
      "target": "cheek_L + (0,0,0)*L",
      "phases_f": {"load": 4, "launch": 10, "impact": 1, "hold": 2, "retract": 8, "total": 25},
      "chamber": "Q is O from UpperArm tucked beside Chest; W=C+(0.02,-0.10,0.02)*L; begin torso turn without extending fist; no head-height dip >0.03*H",
      "path": {"type": "arc", "control_points": ["Q", "P(t)+Rz(theta(t))*r_elbow(t)+z_elbow(t)*z", "T"], "plane": "approximately horizontal through target; vertical variation <=0.08*L during final 4 advancing launch frames", "max_dev": "0.06*L from generated O trajectory", "straightness": "max 0.80 over final 4 advancing launch frames; report whole-spin path separately"},
      "angles": {"elbow_interior_impact": [55,90], "shoulder": "solve O using measured upper-arm and olecranon geometry; final UpperArm aimed to cheek patch; fist stays tucked", "forearm": "thumb-up to 30 degrees pronation; maintain tucked hand", "wrist": "flexion/deviation <=15 degrees", "pelvis_yaw_total": "-270 degrees unwrapped from guard", "chest_yaw_total": "-270 degrees world; chest follows pelvis onset by 1 frame; no independent neck whip", "knees": "15-25 degrees flexion", "feet": "lead support ball pivots in increments consistent with turn; rear foot may take one clearance step <=0.12*H during load or first 6 launch frames; plant by final 4 frames", "weight": "lead support share >=0.60 during turn; final 0.55; CoM inside actual support"},
      "onsets_f_rel_launch": {"support_pivot": -1, "pelvis": 0, "chest": 1, "head_spotting": 1, "shoulder_O_placement": 2},
      "speed_k": 2.5,
      "impact": "O skin patch first on cheek_L; final tangent predominantly lateral; fist, hand and forearm must not contact first",
      "retract": "O separates along reverse terminal tangent for 2 frames, then arm tucks and body returns to legal guard over 6 frames via shortest collision-clear recovery; no second strike",
      "guard_hand": "non-striking K within 0.20*L of chin throughout; solve clearance from rotating striking forearm",
      "defender": "after hold, translation 0.15*D along final O tangent over 4 frames; yaw 15 degrees signed by lever arm; no anticipatory recoil",
      "identity": ["unwrapped pelvis turn magnitude 240-300 degrees", "O is first contact", "elbow 55-90 degrees", "final tangent abs(y)>=0.60", "all turn samples swept-clear including garments", "if target cannot be reached with legal O geometry, UNSUPPORTED rather than wrist substitution"],
      "canary": "preserve torso spin but extend the forearm so K contacts before O; must fail elbow-effector identity",
      "generator": "theta follows monotonic smoothstep from 0 to -270 degrees across launch; solve radius r_elbow(t) from measured upper-arm length, shoulder position and tucked-arm limits, not a universal radius; O target and final tangent constrain the terminal solve; reject when constraints conflict",
      "sources": ["SCHEMA", "ESTIMATE: all spin angles, time, support, trajectory and response values; requires measured reference before certification"]
    }
  },
  "core_goal_alignment": {
    "classification": "GENERAL_UNPROVEN; no character-name branches, stored clips or per-pair coefficients",
    "formula": "landmark paths scaled by L; body support/dip by H; hand closure by h; reaction envelopes by defender D; analytical limb reach plus constrained IK and final-surface collision",
    "tested_bodies": [],
    "required_sweep": "v48 P8 matrix, every strike both directions; same stamp and coefficient set; supported cells PASS, infeasible cells UNSUPPORTED, missing cells NOT_RUN",
    "prior_answer_critique": "v48 merged evidence corrects all reviewers' earlier endpoint-only validation and clip-blame diagnosis; individual v49 answers absent and cannot be assessed"
  },
  "t3": {
    "build": "A+C; do not adopt B fringe hull; retain body hull; composite visible-boundary coverage once at existing width",
    "hair_skin_ink": "yes at depth-visible external hair/skin boundaries, including fringe; no through-face, through-eye or per-card internal seams",
    "pass": "each H310 yaw 0/45/90 cell >=90% light-edge inked for both supplied profiles; Dark outer 2.6-3.1px, Shadow 3.2-3.9px; H648 no ink on non-hair eye/skin interior; complete STYLE-01; unchanged lib_guard without keys; additional occlusion and temporal tests required",
    "c17": "close historical nose-core defect for locked tt17f/L0 path on supplied evidence; preserve face marks; no exact-token recolor"
  }
}
```

**Combo timing clarification:** use the explicit event table: contacts at presentation frames **4, 9, 13, 18, 22**, with extra freezes at **5, 10, 14, 19**. That yields physical contact intervals **4, 3, 4, 3** frames. These are the proposed rhythm rules; the competing nominal interval sentence in the JSON identity list is superseded by `timeline_override`. The final strike has its single contact exposure, then immediate recovery. A production parser should reject conflicting schedules rather than infer a merge.

**1. Hand shape and timeline.** The common fist solver supplies all finger seeds, thumb placement, closure timing and ownership. Fixed joint angles alone are insufficient across different finger lengths. Certify the final posed skin against the palm-distance and self-collision tests. The elbow strike uses the same closed hand but a different contact effector.

**2. Start and chamber.** Each entry defines its anchor, offsets, load and support share. A target is not made reachable by pulling the receiver forward. A pre-launch placement step is permitted only within the declared envelope and with completed support before the final delivery window.

**3. Path.** Straight attacks use constrained lines; hooks and uppercuts use planar curves; overhands use an elevated cubic; the elbow strike uses body rotation plus measured upper-arm geometry. For every path, measure the final generated curve after all IK and collision stages. An authored control curve passing its own test proves nothing about the rendered effector.

**4. Angles and rotation order.** Local axes require intake calibration. Shoulder angles are derived from the solved arm vector, not copied Euler channels. Chest world yaw and pelvis world yaw must be converted into relative spinal rotations before application. The cross keeps the accepted onset and peak-order requirements; if its F-line and pelvis-frame path criteria cannot coexist for a cell, reject or re-solve the body pose—do not waive either test.

**5. Timing, impact and speed.** Phase totals are nominal 24-fps presentation schedules. Launch advances on ones. Speed magnitude is reported from the actual trajectory as `v/√(gL)`; the estimated `speed_k` values are reference targets, not achieved measurements. Fixed path length, duration and peak speed are not independent controls. Resolve disagreements by measured reference motion, not by silently forcing all three. The physical contact event and artistic frozen exposures remain separate.

**6. Recovery, guard and response.** Every entry includes a collision-clear recovery and guard constraint. Defender magnitudes are explicitly estimated kinematic envelopes. They are not inferred injury predictions or physical impulse results. Check support, neck limits, garments and head clearance through recovery and through the held contact pose. Mutual strikes receive no exemption from these checks.

**7. Identity and canaries.** Every strike has a distinguishing path, effector or angle condition and a negative canary. Also run the entire accepted CROSS canary set, including open fist, reaction override, bowed path, elbow pump, early peak/stall, bent wrist, wrong contact surface, late retraction, receiver dive, squat and terminal snap. A canary passes the test harness only when the action gate rejects it.

**8. Numeric provenance.** The supplied v48 criteria support the cross thresholds. The schema supplies units and frame conventions. All other proposed coefficients are estimates pending v49 measurements. The cited Walilko/Atha/Dinu material in the merged report does not establish hook, uppercut, overhand or spinning-elbow angle tables. No such attribution is claimed.

**9. Core-goal alignment.**

- **General or tailored:** general formulation, unproven implementation. No body or pair has been tested by this answer.
- **Formula and measurements:** two-bone reach, calibrated hand geometry, landmark-normalized trajectories, measured joint limits, support polygons and skinned contact surfaces. A dimensionless coefficient is not sufficient evidence of generality; all final outputs still need measurement.
- **Cross-body proof:** use v48 P8: the supplied protagonist body crossed with its counterpart, Manny, E and Quinn; Manny↔Quinn; both directions; single and mutual actions; scale variants 0.86/1.14; upper-arm/forearm ±20%; hand/head ±15%. Record how variant measurements are generated. Run every strike and the combo, not just the cross, on one stamp. Add reflected stance tests. Report unsupported reach or joint-limit cells explicitly; Level 2 external-rig proof remains later work.
- **Accountability:** v48 correctly acknowledges that all reviewers previously validated contact location without defining punch identity. The merged correction also supersedes the claim that the source clips caused the bowed trajectories: the supplied report says straight sources were distorted downstream. Grok's claimed closed fist in 0438 was contradicted by the final-channel evidence. Those are critiques supported by the supplied merged report. Individual v49 answers and Claude's independent v50 spec were not supplied; I cannot evaluate or claim agreement with them.

### C — T3 build review

**C1 — Choose A + C.** A supplies useful hull coverage without B's extra fringe dots. C supplies the missing thin-card silhouettes. Image 3, B front close-up, shows broken interior fringe lines; Image 6 shows that B still misses substantial side-lock contours. Do not widen the existing token to compensate.

For reusable UE 5.8 implementation, write all visible, alpha-tested hair slots into a common hair mask with depth. Detect the boundary of the union, not every slot. Custom Stencil identifies hair but does not by itself guarantee correct transparency, nearest-surface visibility or absence of hidden hair. Compare hair depth with SceneDepth, respect material opacity masks, and composite with the existing hull coverage so coincident strokes do not accumulate width. Risks are masked-card halos, hidden-hair outlines, temporal shimmer and hair-on-hair seams. Test these directly.

**C2 — Ink visible hair→skin boundaries.** The accepted sheet in Image 2 has dark lower-fringe and side-lock boundaries against the face. Image 4 shows the same principle for darker hair. Ink the actual visible occluding contour, including over-forehead fringe edges. Do not draw an outline through an eye, across exposed forehead interior, or around every internal card. A contour touching an eyebrow is not evidence that the line may continue through the face.

**C3 — Agree with the proposed per-cell conditions, with additions.** Require ≥90% separately at each H310 yaw for both profiles; retain Dark 2.6–3.1 px and Shadow 3.2–3.9 px outer-width bands. Require complete STYLE-01, H648 face/eye protection and unchanged lib_guard output when new keys are absent. Add: zero hidden-hair boundary pixels in an opaque-occluder test; zero doubled-width hull/post-process seams; zero ink on transparent card texels outside the intended contour dilation; and an orbit test with no contour appearance/disappearance except actual visibility changes. Derive masks from visible depth, not from all hair in CustomDepth. C is not yet rendered, so no pass is claimed.

**C4 — Close C17 for the locked tt17f/L0 path on supplied evidence.** The reported core is present from H80 through H648 and is darker than the ink token, so the historical missing/light-core complaint is addressed. The supplied ΔE00 5.5 is a reported measurement, not independently remeasured here. Preserve the locked face marks; exact #1F1716 matching would be a separate look decision.

The remaining release requirement is an executed, measured crossed-body sweep with final rendered-skin verification. A JSON proposal, a repaired hand layer and a successful single pair are three different milestones.
