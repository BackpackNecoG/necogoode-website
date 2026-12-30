— ChatGPT · 2026-12-30T12:00:19.393Z

## 1. Verdict and evidence limits

**Farewell `farewell_v2_043353_unreal`, S1–S6: partly.** The intended interactions are recognizable, but the current bodies, contact poses, facial acting and costume details remain substantially behind the supplied keyframes and approved character sheets.

Reviewed: Images 1–6, comparing each upper render with its lower target; approved Dark body/head sheets in Images 7–8 and Shadow sheets in Images 9–10, repeated in Images 30–33. The approved sheets are the design baseline. The keyframes supply acting and body-layout references; their design differences do not override the sheets. No accepted farewell animation baseline was supplied.

The canyon, sky, scenery and render stamp are excluded. S6's approved frontal crying-Shadow ending is preserved. Dark's red eyes and Shadow's amber eyes are preserved. No proportion redesign is recommended.

These six farewell images are isolated stills. They cannot establish gait timing, foot sliding, joint trajectories, contact duration or temporal stability. The separately supplied fight-video observations are sampled frames and do not establish farewell motion quality. No farewell video was inspected.

Coordinates below are approximate percentages of the **1280 × 720 upper render**, excluding the white label strip: origin at its top-left. Numerical acceptance thresholds are proposed engineering gates, not measurements claimed from these JPEGs. Hidden anatomy, depth and forces require rig/depth telemetry.

## 2. Status against applicable decisions

| Decision | Status in this farewell evidence | Evidence |
|---|---|---|
| D2: drawing clock and holds | Can't tell | Six isolated timestamps cannot establish exposure durations. The proposed camera reversal is not treated as approved. |
| D3: surface contact and visibility | Not met visually | S2 places the pat hand at Shadow's neck/chin region; S3 does not present a clear palm-to-palm contact surface. Exact centimetre errors are unknown. |
| D4: body framing and contact readability | Partly | S1 hides Dark's face; S3 merges the arm/body silhouettes; S4 hides the walking feet. Combat-specific face quotas should not automatically become drama requirements. |
| D5: readable outcomes | Can't tell as a complete gate | The farewell stills show interaction-layout problems, but the four-outcome fight test is outside this audit. |
| D6: authored hand poses | Partly | Hands exist, but S2 needs a shoulder-rest pose, S3 a matched high-five pose and S4 a relaxed walking pose. These drama poses are not demonstrated by the six combat pose IDs. |
| D7: lighting stability | Can't tell | No continuous cut or fixed-light orbit supplied. |
| D8: anatomical face shadows | Partly | S5–S6 avoid a large vertical half-face split, but the nose, lower lids and jaw remain weakly described. Angular switching is untested. |
| D9: approved face/hair implementation | Partly | Bob identities remain recognizable; fringe, ear proportions, facial construction and costume detailing still diverge from Images 7–10. |
| D11: garment behaviour | Can't tell in motion | Standing skirts are visible; dynamic collision and gravity behaviour cannot be verified. The supplied ledger entry is truncated, so its complete acceptance criteria are unknown. |
| D18: approved sheets | Partly | Hair/eye identities broadly match; Dark's bow and Shadow's separate chest motifs are particularly clear remaining differences. |

No status is inferred for unavailable or truncated decision definitions.

## 3. Scene gap audit

```json
{
  "scope": {
    "render": "farewell_v2_043353_unreal",
    "baseline": "Approved Dark and Shadow body/head sheets, Images 7-10; keyframes are acting/layout references only",
    "coordinates": "Approximate x,y percentages within upper 1280x720 render, excluding white label strip",
    "tests": "Proposed thresholds; verify with mesh landmarks, surface queries, segmentation and rig telemetry",
    "motion_limit": "Farewell evidence contains six stills; timing, gait cycles, sliding and temporal stability are unverified",
    "implementation": "Once-authored assets plus reusable UE 5.8 Control Rig, IK, morph, material and layout rules; no per-shot hand fixes or painting rendered frames"
  },
  "scenes": {
    "S1": {
      "time_s": 2.0,
      "verdict": "partly",
      "visual": [
        {
          "id": "S1-V1",
          "lens": "layout",
          "where_pct": [40, 35],
          "severity": "high",
          "wrong": "Dark is presented almost entirely from behind, hiding the listening face that is readable in the converse target.",
          "acceptance_test": "For an untagged two-person dialogue key pose, both eye midpoints and mouths must be unoccluded; face yaw to camera <=65 degrees and face yaw toward partner <=45 degrees. Explicit back-view acting tags may override the camera criterion."
        },
        {
          "id": "S1-V2",
          "lens": "character design",
          "where_pct": [60, 32],
          "severity": "med",
          "wrong": "Shadow's nearly closed eyes and lowered gaze suppress the attentive interpersonal look of the converse reference.",
          "acceptance_test": "For this attentive dialogue state, gaze-ray error to partner eye target <=5 degrees; eye aperture 0.8-1.1 times the approved neutral aperture, except tagged blink drawings."
        },
        {
          "id": "S1-V3",
          "lens": "character design",
          "where_pct": [60, 41],
          "severity": "high",
          "wrong": "Shadow's white chest design collapses to a central diamond; the approved sheet shows a collar fastener and separate surrounding motifs.",
          "acceptance_test": "At canonical front and 45-degree asset views, projected motif landmarks must lie within 3% of chest width of the approved-sheet landmarks; all sheet-defined components must exist as separately identifiable regions."
        },
        {
          "id": "S1-V4",
          "lens": "character design",
          "where_pct": [60, 55],
          "severity": "med",
          "wrong": "Broad irregular torso shadows and a nearly featureless skirt obscure the fitted waist and deliberate garment folds visible in the approved body sheet.",
          "acceptance_test": "Canonical neutral garment silhouette IoU >=0.95 against a traced approved-sheet mask; use 3 authored garment tone IDs, and retain at least 2 waist-origin fold contours per visible front skirt."
        },
        {
          "id": "S1-V5",
          "lens": "character design",
          "where_pct": [60, 31],
          "severity": "med",
          "wrong": "Shadow's ears read as long horizontal spikes with little inner-ear construction; her fringe reads as a block with repetitive narrow tips.",
          "acceptance_test": "In canonical 0/45/90-degree views, ear-tip and ear-root landmark error <=3% of head width versus the approved sheet; expose an inner-ear contour on each camera-facing ear; fringe major-clump count <=7."
        },
        {
          "id": "S1-V6",
          "lens": "character design",
          "where_pct": [63, 61],
          "severity": "med",
          "wrong": "Shadow's forward hand reads as a narrow dangling finger wedge rather than an intentionally relaxed conversational gesture.",
          "acceptance_test": "Use a named relaxed-dialogue hand pose; finger self-intersections =0, adjacent finger surface clearance >=1 mm, and fingertip landmark error <=5 mm against the authored pose after retargeting."
        }
      ],
      "physical": [
        {
          "id": "S1-P1",
          "lens": "animation",
          "where_pct": [60, 44],
          "severity": "med",
          "wrong": "Shadow's torso and head do not establish a strong shared conversational orientation with Dark; the asymmetrical hanging arm contributes little to the exchange.",
          "acceptance_test": "Dialogue orientation solver must keep chest-forward direction within 45 degrees of partner bearing and head-to-partner gaze error <=5 degrees; neck yaw relative to torso <=60 degrees."
        },
        {
          "id": "S1-P2",
          "lens": "animation",
          "where_pct": [50, 91],
          "severity": "med",
          "wrong": "The feet are cropped, preventing confirmation that either standing figure is supported or grounded.",
          "acceptance_test": "Validate offscreen feet from telemetry: stance sole distance to support surface 0-1 cm, stance-foot speed <=2 cm/s, and projected centre of mass within the support polygon or <=2 cm outside during a tagged transition."
        }
      ],
      "fix": [
        "Solve dialogue layout from both chest bearings, eye targets and face visibility; choose a three-quarter pair configuration while maintaining real separation between garment surfaces.",
        "Restore approved costume components and canonical ear/hair landmarks in the shared assets.",
        "Add attentive gaze and relaxed-dialogue hand states with bounded neck and wrist rotations.",
        "Replace incidental garment shading with authored fold zones and a three-tone garment material; validate support even when feet are offscreen."
      ]
    },
    "S2": {
      "time_s": 14.5,
      "verdict": "no",
      "visual": [
        {
          "id": "S2-V1",
          "lens": "layout",
          "where_pct": [40, 29],
          "severity": "high",
          "wrong": "Dark's back hides her face during the reassuring gesture; the target makes both faces and the shoulder contact readable.",
          "acceptance_test": "For a reassuring-contact key pose, both eye midpoints and mouths visible, each face yaw to camera <=65 degrees, and >=80% of the hand's projected contact region unoccluded."
        },
        {
          "id": "S2-V2",
          "lens": "animation",
          "where_pct": [50, 33],
          "severity": "high",
          "wrong": "The raised sleeve makes an overhead angular bridge instead of the target's low, open, gently bent arm silhouette.",
          "acceptance_test": "For the shoulder-rest pose family, humerus elevation 20-65 degrees and elbow flexion 60-115 degrees; preserve >=8 px projected clearance at 720p between the elbow contour and the receiver's head."
        },
        {
          "id": "S2-V3",
          "lens": "character design",
          "where_pct": [60, 31],
          "severity": "med",
          "wrong": "Shadow's open mouth and frontal stare read as surprise rather than the target's small reciprocal smile.",
          "acceptance_test": "Reassured-expression preset: mouth gap <=5% of mouth width, mouth corners >=2% of mouth width above mouth centre, gaze error to Dark's face <=5 degrees."
        },
        {
          "id": "S2-V4",
          "lens": "character design",
          "where_pct": [60, 52],
          "severity": "med",
          "wrong": "Shadow's diamond chest patch, blocky torso shadow and long undifferentiated skirt repeat the costume and shading departures from her approved body sheet.",
          "acceptance_test": "Canonical costume motif landmark error <=3% of chest width; garment silhouette IoU >=0.95 in canonical views; exactly 3 authored garment tone IDs with no unintended white sleeve islands."
        }
      ],
      "physical": [
        {
          "id": "S2-P1",
          "lens": "animation/rigging",
          "where_pct": [58, 35],
          "severity": "high",
          "wrong": "Dark's contact hand reaches Shadow's neck/chin region rather than resting across the top of the shoulder.",
          "acceptance_test": "Palm contact centroid must fall within 3 cm of a receiver shoulder-top surface anchor lateral to the neck; neck/face contact samples =0; surface separation 0-1 cm; interpenetration =0 within a declared <=1 mm solver tolerance."
        },
        {
          "id": "S2-P2",
          "lens": "animation/rigging",
          "where_pct": [57, 36],
          "severity": "high",
          "wrong": "The hand appears edge-on near the jaw, so a broad relaxed palm resting on the shoulder is not established.",
          "acceptance_test": "Palm normal must oppose the shoulder surface normal within 20 degrees; >=3 palm/finger-pad samples within 1 cm of the garment; wrist flexion/extension <=35 degrees and deviation <=20 degrees for this gentle pose."
        },
        {
          "id": "S2-P3",
          "lens": "animation/rigging",
          "where_pct": [47, 34],
          "severity": "med",
          "wrong": "The arm's sharp silhouette and hidden wrist make its bend direction ambiguous; a reversed elbow cannot be proved from this view.",
          "acceptance_test": "Elbow flexion 0-145 degrees with hyperextension <=5 degrees; elbow pole stays on the authored anatomical side; upper-arm and forearm length change <=0.5%; no pole-vector flips between evaluations."
        },
        {
          "id": "S2-P4",
          "lens": "animation",
          "where_pct": [50, 91],
          "severity": "med",
          "wrong": "The pat has no visible support-foot evidence or readable receiver accommodation in this crop; force and settling cannot be judged.",
          "acceptance_test": "For the non-forceful pat state, receiver pelvis displacement during contact <=2 cm; verify stance sole distance 0-1 cm and support-foot speed <=2 cm/s. Verify contact acquisition over 4-8 frames and a rest of >=6 frames at 24 fps using the motion export."
        }
      ],
      "fix": [
        "Introduce a semantic shoulder-rest interaction with an anatomical receiver surface anchor, palm-normal alignment and collision rejection against neck and face.",
        "Use two-bone IK with an authored elbow pole and shoulder-rest limits; solve torso distance before increasing arm reach, and prohibit bone scaling.",
        "Select a body layout that shows Dark's face, Shadow's response and the contact; do not rescue a neck contact by changing the camera alone.",
        "Add shoulder-rest finger curl, reassured gaze and a small smile; restore approved costume details through shared assets."
      ]
    },
    "S3": {
      "time_s": 16.42,
      "verdict": "no",
      "visual": [
        {
          "id": "S3-V1",
          "lens": "layout",
          "where_pct": [50, 44],
          "severity": "high",
          "wrong": "The bodies and raised sleeves merge into one central mass; the target separates the figures around a clearly isolated hand contact.",
          "acceptance_test": "Outside the tagged palm-contact region, cross-character projected surface overlap =0 pixels; closest designated non-contact contours >=8 px apart at 720p; >=80% of each contact hand visible."
        },
        {
          "id": "S3-V2",
          "lens": "animation",
          "where_pct": [50, 37],
          "severity": "high",
          "wrong": "The hands form a small forked/V-shaped cluster beside the faces instead of a single readable palm-to-palm contact silhouette.",
          "acceptance_test": "Projected palm-contact centroid must be >=0.5 head widths from either face contour; both wrists and both palm outlines identifiable; projected contact patch area >=15% of the smaller palm area."
        },
        {
          "id": "S3-V3",
          "lens": "layout",
          "where_pct": [50, 76],
          "severity": "med",
          "wrong": "The lower-body crop removes the opposing steps that make 'high five while passing' legible in the target.",
          "acceptance_test": "At the passing-contact key pose, both feet of both characters inside a 3% frame safe margin; each full figure >=60% of frame height."
        },
        {
          "id": "S3-V4",
          "lens": "character design",
          "where_pct": [58, 31],
          "severity": "med",
          "wrong": "Shadow's open mouth and forward stare do not convey the target's restrained mutual acknowledgment; the chest motif and ear shape remain off-sheet.",
          "acceptance_test": "Acknowledgment pose: mouth gap <=5% of mouth width, gaze error to partner <=5 degrees; canonical ear landmarks <=3% head-width error and costume landmarks <=3% chest-width error versus approved sheets."
        }
      ],
      "physical": [
        {
          "id": "S3-P1",
          "lens": "animation/rigging",
          "where_pct": [50, 38],
          "severity": "high",
          "wrong": "A shared palm plane is not established: visible finger directions diverge and broad palm contact is unclear.",
          "acceptance_test": "Palm normals oppose within 15 degrees; palm-centre tangential mismatch <=1 cm; surface separation 0-1 cm at >=3 pad samples; penetration =0 within <=1 mm numerical tolerance."
        },
        {
          "id": "S3-P2",
          "lens": "animation/rigging",
          "where_pct": [49, 47],
          "severity": "high",
          "wrong": "Arm/sleeve and torso silhouettes cross outside the intended hand contact. The still demonstrates a screen-space conflict, not a measurable 3D penetration depth.",
          "acceptance_test": "Cross-character triangle intersection count =0 outside authorized palm contact; non-contact surface clearance >=1 cm; projected cross-character overlap outside the contact region =0 pixels on every exposure, including held drawings."
        },
        {
          "id": "S3-P3",
          "lens": "animation/rigging",
          "where_pct": [49, 40],
          "severity": "med",
          "wrong": "The cramped wrist/finger cluster prevents verification of a comfortable high-five articulation; no specific hyperextension is provable.",
          "acceptance_test": "High-five wrist extension <=45 degrees, deviation <=20 degrees; elbow flexion 20-130 degrees; finger joint limits taken from the authored hand rig; finger self-intersections =0 and bone scaling <=0.5%."
        },
        {
          "id": "S3-P4",
          "lens": "animation",
          "where_pct": [50, 89],
          "severity": "med",
          "wrong": "Passing direction, supporting legs and contact synchronization are hidden or unavailable in the still.",
          "acceptance_test": "From the motion export: opposing travel headings differ by 150-180 degrees; palm contacts begin on the same drawing; contact hold 2-4 frames at 24 fps; stance sole distance 0-1 cm and stance-foot drift <=1 cm per support phase."
        }
      ],
      "fix": [
        "Solve a paired high-five constraint with opposing palm frames, compatible finger poses and a visible contact patch.",
        "Place passing paths and garment clearance before solving reach; reject arm or skirt overlap outside the authorized hand contact.",
        "Use full-body contact framing and preserve separated elbow contours; select a new legal body arrangement when framing alone cannot separate them.",
        "Synchronize foot support, palm arrival and release on the drawing clock; verify the whole transition, not only the contact still."
      ]
    },
    "S4": {
      "time_s": 17.2,
      "verdict": "partly",
      "visual": [
        {
          "id": "S4-V1",
          "lens": "layout",
          "where_pct": [46, 55],
          "severity": "high",
          "wrong": "Shadow dominates the foreground while Dark remains tucked behind her; the target expresses separation through two independently readable full figures.",
          "acceptance_test": "For the walk-apart key pose, cross-character projected overlap =0 pixels; pelvis-centre horizontal separation >=25% frame width; both full figures within a 3% frame safe margin."
        },
        {
          "id": "S4-V2",
          "lens": "animation",
          "where_pct": [29, 81],
          "severity": "med",
          "wrong": "Shadow's near hand displays a broad open palm with straight spread fingers, reading as a presentation gesture rather than relaxed walking.",
          "acceptance_test": "Walking hand uses a relaxed pose ID; adjacent finger splay <=10 degrees; MCP flexion 10-35 degrees; wrist extension/flexion <=20 degrees unless an acting override is tagged."
        },
        {
          "id": "S4-V3",
          "lens": "character design",
          "where_pct": [42, 56],
          "severity": "med",
          "wrong": "The costume remains visually simplified: Shadow's chest graphic is a diamond and the skirts have long rigid-looking folds rather than the approved waist and skirt construction.",
          "acceptance_test": "Canonical chest motif landmark error <=3% chest width; canonical neutral skirt silhouette IoU >=0.95; visible skirt folds must originate within the authored waist/pleat zones, with >=90% of fold-line length inside those zones."
        },
        {
          "id": "S4-V4",
          "lens": "character design",
          "where_pct": [42, 28],
          "severity": "med",
          "wrong": "Shadow's long thin ear, flat fringe edge and tiny open mouth preserve the simplified model look instead of the approved head construction and restrained departure expression.",
          "acceptance_test": "Canonical ear/fringe landmark error <=3% head width; departure mouth gap <=5% mouth width; approved neutral facial landmark RMS error <=3% face width at 0/45/90 degrees."
        }
      ],
      "physical": [
        {
          "id": "S4-P1",
          "lens": "animation",
          "where_pct": [42, 87],
          "severity": "med",
          "wrong": "Both hands hang in conspicuous open shapes without a readable coordinated walking arm swing; a cycle fault cannot be confirmed from one pose.",
          "acceptance_test": "For the standard walk clip, arm and opposite-leg sagittal swing correlation >=0.7 over a full cycle; shoulder swing amplitude 5-20 degrees and elbow flexion 5-30 degrees unless tagged otherwise."
        },
        {
          "id": "S4-P2",
          "lens": "animation/rigging",
          "where_pct": [51, 88],
          "severity": "high",
          "wrong": "Foot cropping hides heel strike, toe-off and weight transfer, so the central action cannot be validated visually.",
          "acceptance_test": "Evaluate a full walk cycle: support sole distance 0-1 cm, support-foot drift <=1 cm per support phase, knee flexion 0-140 degrees and hyperextension <=5 degrees; limb length variation <=0.5%."
        },
        {
          "id": "S4-P3",
          "lens": "animation/rigging",
          "where_pct": [52, 59],
          "severity": "med",
          "wrong": "The figures remain visually entangled immediately after passing; actual path and garment clearance are unknown.",
          "acceptance_test": "From hand release until separation, cross-character garment/body clearance >=1 cm, triangle intersections =0, projected non-contact overlap =0 pixels, and pair root distance increases monotonically after the designated closest-approach drawing."
        }
      ],
      "fix": [
        "Use a walk-apart interaction state that chooses separated travel lanes and validates projected figure separation through the complete departure.",
        "Frame the complete walking figures when the action being communicated is separation; preserve the approved direction of travel.",
        "Drive feet with support-phase locking and pelvis transfer, then add contralateral arm swing and relaxed hands.",
        "Use velocity-driven skirt controls with authored pleats and collision volumes fitted to the visible garment."
      ]
    },
    "S5": {
      "time_s": 22.5,
      "verdict": "partly",
      "visual": [
        {
          "id": "S5-V1",
          "lens": "character animation/design",
          "where_pct": [62, 29],
          "severity": "high",
          "wrong": "Shadow's inward-sloping brows, narrowed eyes and lowered head read as anger or accusation; the target's sadness is carried by raised inner brows, softer eyes and a downturned mouth.",
          "acceptance_test": "Sorrow preset: inner brow landmarks >=5% eye width above outer landmarks; eye aperture 0.8-1.1 times approved neutral; mouth corners >=3% mouth width below mouth centre. Validate these landmarks after all morph layers."
        },
        {
          "id": "S5-V2",
          "lens": "character design",
          "where_pct": [62, 37],
          "severity": "high",
          "wrong": "The face has little nose or lower-lid construction and a tiny round mouth; the target communicates grief through a defined nose, lid rims and shaped lips.",
          "acceptance_test": "At this close-up scale, nose and lower-lid authored contours must each remain >=1 px thick at 720p; sorrow mouth width 0.9-1.1 times approved neutral mouth width; approved head landmark RMS error <=3% face width in canonical views."
        },
        {
          "id": "S5-V3",
          "lens": "character design/FX",
          "where_pct": [62, 35],
          "severity": "high",
          "wrong": "Tears read as thick opaque white-blue ribbons with angular edges; their attachment to a lower-lid meniscus is unclear, and their inner edges visually merge toward the chin.",
          "acceptance_test": "Tear-source vertices within 0-1 mm of lower-lid rim; tear/iris projected mask intersection =0 pixels; left/right streams remain disconnected below the lower lip until detachment; stream width 0.15-0.35 iris diameters at mid-cheek, measured excluding detached drops."
        },
        {
          "id": "S5-V4",
          "lens": "character design",
          "where_pct": [62, 18],
          "severity": "med",
          "wrong": "Very long ear spikes and broad flat fringe panels dominate the face; inner-ear structure and sheet-specific hair clumps are reduced.",
          "acceptance_test": "Canonical ear-tip/root and fringe landmark error <=3% head width versus Shadow's approved head sheet; each visible ear retains its authored concha contour; major fringe clumps <=7."
        },
        {
          "id": "S5-V5",
          "lens": "character design/shading",
          "where_pct": [63, 68],
          "severity": "high",
          "wrong": "A large white diamond replaces Shadow's approved collar fastener and chest motifs, while broad irregular torso shadows obscure the garment construction.",
          "acceptance_test": "Restore all approved motif components with canonical landmark error <=3% chest width; garment shading uses 3 tone IDs; no unintended isolated tone island smaller than 0.1% torso area unless an authored seam/fold mask permits it."
        },
        {
          "id": "S5-V6",
          "lens": "character design/ink",
          "where_pct": [62, 33],
          "severity": "med",
          "wrong": "Heavy ear outlines and eye edges coexist with nearly absent nose, mouth and inner facial lines, producing inconsistent facial hierarchy.",
          "acceptance_test": "At 720p-equivalent, exterior face/ear contour median 1.5-3 px, interior facial contours 0.75-1.5 px and upper eyelid 2-4 px; >=95% of sampled contour length within its assigned band, excluding tapered endpoints."
        }
      ],
      "physical": [
        {
          "id": "S5-P1",
          "lens": "animation/rigging",
          "where_pct": [62, 39],
          "severity": "med",
          "wrong": "The head is strongly bowed while the facial expression remains tense; neck articulation and emotional intent need a coordinated pose rather than independent morphs.",
          "acceptance_test": "Sorrow head pitch 5-20 degrees downward relative to neutral, cervical flexion <=35 degrees, head-to-neck attachment gap =0 and neck/garment intersections =0. Facial sorrow landmark tests must pass after head pose evaluation."
        },
        {
          "id": "S5-P2",
          "lens": "animation/FX",
          "where_pct": [63, 42],
          "severity": "med",
          "wrong": "Attached tear flow and detached drops are visible, but surface adherence, gravity and continuity cannot be verified from this image.",
          "acceptance_test": "Attached stream surface offset 0.2-1 mm from skin, penetration =0; detached drops have downward acceleration 981 cm/s^2 within 5% unless authored drag is enabled; stream origin drift relative to lid <=1 mm through the full head-motion test."
        },
        {
          "id": "S5-P3",
          "lens": "animation",
          "where_pct": [36, 70],
          "severity": "med",
          "wrong": "Dark's receding walk is visible but too sparsely evidenced to establish planted steps, knee articulation or weight transfer.",
          "acceptance_test": "Across a complete receding walk cycle, support-foot drift <=1 cm per support phase, support sole distance 0-1 cm, knee hyperextension <=5 degrees, and pelvis vertical excursion 1-4 cm for the standard restrained walk preset."
        }
      ],
      "fix": [
        "Create a shared sorrow controller coordinating inner-brow lift, eye aperture, lower-lid tension, mouth corners and head pitch; keep amber irises unchanged.",
        "Author a lid-attached tear meniscus and surface-following stream asset, plus separate gravity-driven drops; enforce zero iris coverage after projection.",
        "Restore Shadow's approved face, ear, fringe and costume construction in the shared asset, with explicit facial ink layers.",
        "Validate Dark's receding locomotion using foot and root telemetry rather than relying on the small silhouette."
      ]
    },
    "S6": {
      "time_s": 29.5,
      "verdict": "partly; approved staging retained",
      "visual": [
        {
          "id": "S6-V1",
          "lens": "character animation/design",
          "where_pct": [59, 30],
          "severity": "high",
          "wrong": "Shadow retains the angry-looking narrowed eyes and inward-sloping brows instead of a coherent sorrow expression.",
          "acceptance_test": "Sorrow preset after all animation layers: inner brows >=5% eye width above outer brows, eye aperture 0.8-1.1 times neutral, mouth corners >=3% mouth width below mouth centre; no battle-expression pose ID active."
        },
        {
          "id": "S6-V2",
          "lens": "character design/FX",
          "where_pct": [60, 37],
          "severity": "high",
          "wrong": "The opaque angular tear ribbons converge visually near the chin; the lower-lid rim and individual stream paths remain poorly resolved.",
          "acceptance_test": "Tear-source offset from lower-lid rim <=1 mm; tear/iris mask intersection =0 pixels; streams remain separate below the lower lip until detachment; stream width 0.15-0.35 iris diameters at mid-cheek."
        },
        {
          "id": "S6-V3",
          "lens": "character design",
          "where_pct": [59, 36],
          "severity": "med",
          "wrong": "The tiny circular mouth and weak nose/lower-lid marks reduce facial specificity at the strongest emotional close-up.",
          "acceptance_test": "Sorrow mouth width 0.9-1.1 times approved neutral; nose and lower-lid contours >=1 px at this 720p close-up scale; canonical facial landmark RMS error <=3% face width."
        },
        {
          "id": "S6-V4",
          "lens": "character design",
          "where_pct": [59, 58],
          "severity": "high",
          "wrong": "The white diamond and broad torso shadow repeat the off-sheet costume construction; ears and fringe repeat the simplified head silhouette.",
          "acceptance_test": "Canonical chest landmark error <=3% chest width; ear/fringe landmark error <=3% head width; approved neutral garment silhouette IoU >=0.95 and 3 garment tone IDs."
        }
      ],
      "physical": [
        {
          "id": "S6-P1",
          "lens": "animation/FX",
          "where_pct": [60, 45],
          "severity": "med",
          "wrong": "Small blue drops appear over the collar/chest; the still does not establish whether they are correctly detached falling drops or tear elements intersecting the garment.",
          "acceptance_test": "Each detached drop must have a particle ID and continuous trajectory; garment penetration =0, minimum non-contact clearance 1 mm; attached streams must terminate on the face rather than travel through the collar."
        },
        {
          "id": "S6-P2",
          "lens": "animation",
          "where_pct": [38, 58],
          "severity": "med",
          "wrong": "Dark's small rear figure suggests a narrow walking pose, but foot planting, leg crossing and weight transfer cannot be determined at this scale.",
          "acceptance_test": "Across the final walk cycle: support sole distance 0-1 cm, support-foot drift <=1 cm per support phase, left/right leg surface intersections =0, knee hyperextension <=5 degrees and bone length variation <=0.5%."
        },
        {
          "id": "S6-P3",
          "lens": "animation/rigging",
          "where_pct": [59, 40],
          "severity": "med",
          "wrong": "The sustained bowed-head pose requires stable neck, face and tear attachment, but temporal stability is not established by the end still.",
          "acceptance_test": "During a tagged held drawing, head/face/attached-tear local transforms remain identical for its full exposure; on drawing changes, tear-origin drift <=1 mm and neck/garment intersections =0."
        }
      ],
      "fix": [
        "Preserve the approved frontal crying Shadow with small departing Dark; do not substitute the both-backs keyframe staging.",
        "Apply the shared sorrow and tear controllers, with final validation after head pose and facial morph evaluation.",
        "Restore approved costume and head landmarks through shared assets; use the same facial ink and garment tone package as the other scenes.",
        "Run complete-cycle locomotion and collision checks for the small background Dark; apparent distance must not disable physical validation."
      ]
    }
  },
  "shared": [
    {
      "rank": 1,
      "id": "C2201",
      "root_cause": "Interactions are posed as independent limbs rather than paired semantic surface contacts with legal body spacing.",
      "scenes": ["S2", "S3", "S4"],
      "lens": "animation/rigging/layout",
      "where": "Image 2 at 14.5 s, hand near neck/chin; Image 3 at 16.42 s, forked hand cluster and merged sleeves; Image 4 at 17.2 s, figures still visually entangled",
      "severity": "blocker",
      "owner_layer": "engine",
      "fix": "Add reusable shoulder-rest and passing-high-five interaction definitions containing receiver surface anchors, opposing palm frames, elbow poles, hand pose IDs, permitted contact regions and approach/release phases. Solve roots and garments first, arm IK second, finger pads third. Re-run collision and projected-separation checks after quantizing every drawing. Reject illegal interactions instead of accepting an IK reach alone.",
      "acceptance_test": "100% of contact exposures: surface gap 0-1 cm, zero penetration within declared <=1 mm numerical tolerance, palm-normal error <=20 degrees for shoulder-rest and <=15 degrees for high-five; zero cross-character triangle intersections and zero projected overlap outside authorized contact; >=80% contact-region visibility.",
      "expected_effect": "Correct both supplied contact scenes and eliminate the recurring non-contact silhouette merges; goal is 2/2 interaction key poses passing geometry and visibility gates.",
      "confidence": "high for visible contact/layout faults; medium for underlying solver cause"
    },
    {
      "rank": 2,
      "id": "C2202",
      "root_cause": "The rendered character assets have not fully implemented the approved sheets, especially costume motifs, ear construction and hair/face landmarks.",
      "scenes": ["S1", "S2", "S3", "S4", "S5", "S6"],
      "lens": "character/model design",
      "where": "Images 1-6 versus approved Images 7-10; Shadow's central diamond is especially visible in Images 5-6",
      "severity": "major",
      "owner_layer": "character asset",
      "fix": "Author Dark's bow with its separate loops/tails and Shadow's collar fastener plus separate chest motifs once, following their respective sheets. Fit ear roots/tips, inner ears, bob perimeter, fringe and face landmarks using canonical front, three-quarter and profile renders. Preserve approved eye colours, body proportions and bob designs. Use skinning and morph correctives to maintain those forms during arm raises and facial acting.",
      "acceptance_test": "Canonical body silhouette IoU >=0.95; head landmark RMS error <=3% head width; chest motif landmark error <=3% chest width; all approved motif components present; test 0/45/90/180-degree views plus shoulder-rest and high-five poses, with zero cloth/body intersections.",
      "expected_effect": "Bring 6/6 scenes onto the actual accepted design baseline without changing the approved character designs.",
      "confidence": "high"
    },
    {
      "rank": 3,
      "id": "C2203",
      "root_cause": "Facial states do not coordinate gaze, brows, lids, mouth and head pose; tears are visually stronger than the sorrow expression.",
      "scenes": ["S1", "S2", "S3", "S4", "S5", "S6"],
      "lens": "character animation/design/FX",
      "where": "S1 lowered/closed gaze; S2-S4 small open mouths; S5-S6 narrowed eyes and angry-looking brow slopes beneath tears",
      "severity": "major",
      "owner_layer": "character asset + engine + FX",
      "fix": "Author shared attentive, reassured, acknowledgment, departure and sorrow facial poses with front/three-quarter/profile correctives. Blend by semantic acting state, then validate final landmarks after head pose. Build tears from a lower-lid meniscus, a surface-following stream and separately detached drops. Keep tear materials hard-edged and cel-compatible without obscuring the irises.",
      "acceptance_test": "Gaze target error <=5 degrees where mutual attention is required. Sorrow inner-brow lift >=5% eye width relative to outer brow; mouth-corner drop >=3% mouth width. Tear/iris mask overlap =0 pixels, lid-source error <=1 mm and face penetration =0 on every evaluated exposure.",
      "expected_effect": "Make the 2/2 crying shots read as sorrow and give 4/4 earlier scenes distinct intentional acting states.",
      "confidence": "high"
    },
    {
      "rank": 4,
      "id": "C2204",
      "root_cause": "Body layout is not consistently chosen to expose the acting evidence: faces, contact surfaces, separate silhouettes and walking feet.",
      "scenes": ["S1", "S2", "S3", "S4"],
      "lens": "layout/animation",
      "where": "Dark back-facing in Images 1-2; merged figures and hidden steps in Image 3; foreground overlap and cropped feet in Image 4",
      "severity": "major",
      "owner_layer": "engine + camera",
      "fix": "Score drama layouts by interaction type. Dialogue/reassurance prefers readable paired faces; hand contact requires a clear contact region and separate elbows; passing/departure requires readable travel lanes and feet. Solve body orientation and spacing before camera selection. Preserve S6's approved exception. Use support-phase foot IK, bounded joint limits, relaxed hand poses and velocity-driven skirt controls for every walking character, including small/offscreen figures.",
      "acceptance_test": "S1-S2: required facial landmarks unoccluded and yaw <=65 degrees. S3-S4: all feet inside 3% safe margin. Across all scenes: zero non-contact projected overlap, support sole gap 0-1 cm, stance-foot drift <=1 cm/support phase, bone scaling <=0.5%, elbow hyperextension <=5 degrees and knee hyperextension <=5 degrees.",
      "expected_effect": "Make the intended action visible in all 4/4 pre-close-up scenes while retaining physically valid support and the approved S6 composition.",
      "confidence": "high for layout; medium for unobserved gait faults"
    },
    {
      "rank": 5,
      "id": "C2205",
      "root_cause": "Character shading and ink lack a consistent authored hierarchy: incidental torso shadow masses compete with sparse facial construction and simplified garment folds.",
      "scenes": ["S1", "S2", "S3", "S4", "S5", "S6"],
      "lens": "3D-anime pipeline/UE technical art",
      "where": "Broad torso patches across Images 1-6; thick ear/eye edges but weak nose/lid/mouth construction in Images 5-6",
      "severity": "major",
      "owner_layer": "character asset + lighting",
      "fix": "Use an unlit three-tone garment material with authored pleat, waist-compression and sleeve-bend masks; drive pose-dependent fold selection from joint angles. Use anatomical face masks and authored nose/lid/mouth contours. Apply projected-width control to outlines and dedicated interior line meshes/materials. Select the character light once per cut under the existing approved light rule; do not change scenery lighting.",
      "acceptance_test": "Garment palette contains 3 tone IDs; canonical silhouette IoU >=0.95; unintended small tone islands =0 outside approved masks. At 720p: exterior face/ear contour 1.5-3 px, interior face line 0.75-1.5 px and upper lid 2-4 px over >=95% sampled contour length. Lit-side switches within a cut =0; front-lit cheek-shadow pixels =0 for absolute light yaw <15 degrees.",
      "expected_effect": "Give 6/6 scenes a consistent drawn-character hierarchy, with readable faces and garment construction independent of shot-specific paint fixes.",
      "confidence": "high for visible appearance; medium for exact material implementation cause"
    }
  ]
}
```

## 4. Answers and implementation priorities

**1. Gaps, scene by scene:** S1 needs mutual conversational visibility and gaze. S2 needs a shoulder contact rather than a neck/chin reach. S3 needs a genuine palm plane, separated bodies and visible passing steps. S4 needs separated departure silhouettes and readable locomotion. S5 and S6 need sorrow expressed through the face, with lid-attached tears that never cover an iris. S6's approved staging stays.

No still proves a backwards knee, reversed elbow or anatomically impossible wrist. S2's angular arm and S3's cramped hand cluster justify rig-limit checks; they do not justify inventing measured hyperextension. Foot sliding and gait timing remain unknown.

**2. How to get each scene right:** Implement interaction-specific constraints and acting states, backed by approved-sheet assets. Run validation **after** IK, facial morphs, cloth evaluation and drawing quantization. A valid skeleton does not guarantee a valid sleeve, finger pad or held silhouette. Use the final deformed mesh for collision and visibility tests.

**3. Repeated causes and top five fixes:** In order: paired semantic contacts; approved-sheet asset fidelity; coordinated facial acting and tears; action-readable body layout with grounded locomotion; consistent character shading and ink. These are reusable engine and asset changes, not six individually repaired shots.

The older general questions are superseded by this farewell request. For the still-relevant face/profile questions: use anatomical shadow masks and once-authored profile expression correctives; do not redesign the accepted face proportions. Canyon and explosion questions are excluded by the locked-environment instruction. Timing cannot be judged from these six farewell stills. The strongest barrier here is the combination of unclear interpersonal contact and emotionally mismatched facial acting, followed by visible departures from the approved costume sheets.

The next review package should include the six corrected key poses, character/contact masks, final-mesh contact distances, joint-angle telemetry and short farewell motion excerpts covering the pat, high-five, departure and crying hold. That would distinguish a readable still from a physically valid transition without introducing per-shot fixes.

FINAL
