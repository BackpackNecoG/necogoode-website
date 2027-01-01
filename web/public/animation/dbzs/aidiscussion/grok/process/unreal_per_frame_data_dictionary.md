# Studio Per-Frame Data Dictionary for Unreal Engine 5.8

**Date:** 2027-01-01 (America/Chicago)  
**Pipeline Architecture:** AI writes the scene/fight script -> Our engine compiles exact per-frame coordinates, bone transforms, contacts, and events -> **Unreal Engine 5.8 renders the final output from exact data** (characters, sets, props, lights, VFX, audio). AI-generated video clips exist **only** as modelling and measurement material to quantify how bodies, props, and surfaces move together.  
**Scope:** General animation studio model covering **fights**, **rom-com / drama scenes** (sitting, walking, hugging, prop handling, facial performance & dialogue), and **video-game assets**. Materials, skins, and shading are held in a placeholder section until the motion and contact pipeline is locked.  
**Catalog Cross-Reference:** A companion exhaustive Unreal element catalog is being authored in `grok/process/unreal_element_catalog.md` and `.json`. Consuming UE 5.8 systems below are marked *"to be confirmed against catalog"* wherever exact property paths or track APIs should be verified against that catalog.

---

## 1. Coordinate Frame, Units & Normalisation Law

| Convention | Specification |
|---|---|
| **World Coordinate System** | Unreal Engine 5.8 native: **Left-handed, Z-up** (`+X` forward, `+Y` right, `+Z` up), world lengths in **centimetres (cm)**, angles in **degrees** (or local parent-space **quaternions `[x, y, z, w]`** to avoid gimbal lock). |
| **Body-Height Normalisation (`H`)** | Every character motion trajectory is stored in **`H` units** where `1.0 H = character.standing_height_cm` (e.g., `168.0 cm` for Dark & Shadow). Convert to UE world cm via `pos_cm = pos_H * standing_height_cm`. |
| **Limb-Length Normalisation** | Character metadata stores `limb_lengths_H` (`thigh`, `shin`, `upper_arm`, `forearm`, `torso`, `shoulder_width`, `hip_width`). Retargeting across different body proportions uses UE `IKRetargeter` (Epic UE 5.8 Python API: `dev.epicgames.com/.../class/IKRetargeter.html`) plus IK contact pinning so hands, feet, and strikes still hit exact target patches. |
| **Frame Rate** | Story-time motion is continuous at **24 fps** (film/anime) or **30/60 fps** (game assets), stored as exact integer frame indices + `story_time_s`. Screen-time holds / hit-stop live in the separate **Style Layer** (never baked into story-time curves). |

### UE 5.8 Ingestion Paths (Light Summary — Full Details in `unreal_element_catalog.md`)
- **Skeletal Animation & Curves:** FBX / USD (`UsdSkel`) AnimSequences (per-bone local transforms, root motion, float anim curves, morph target curves, AnimNotifies & Sync Markers) — *exact import flags to be confirmed against catalog*.
- **Live Streaming & Retargeting:** Live Link (`LiveLinkBlueprintLibrary`, Epic UE 5.8 Python API: `dev.epicgames.com/.../class/LiveLinkBlueprintLibrary.html`), Control Rig / IK Rig (hand/foot IK & contact pinning), and `IKRetargeter`.
- **Sequencer & Cinema:** Python Sequencer scripting driving Level Sequence transform tracks, CineCameraActor tracks (focal length, focus distance, aperture), Event tracks, Audio tracks (MetaSounds), Niagara tracks, and Time Dilation tracks (hit-stop) — *exact UE 5.8 Python track bindings to be confirmed against catalog*.
- **Physics & Marks:** Physics Asset (`UPhysicsAsset`) collision capsules, Physical Animation / ragdoll blend weights, Chaos destruction/impulse, Niagara User Parameters, and Deferred Decals for impact marks — *to be confirmed against catalog*.

---

## 2. Scene-Type Layer Applicability Matrix

| # | Layer | Fight Scene | Rom-Com / Drama | Game Asset / Locomotion |
|---:|---|---|---|---|
| 1 | **World / Scene** | Required | Required | Required |
| 2 | **Per-Character Skeleton (55+ joints)** | Required | Required | Required |
| 3 | **Per-Character Physics / Balance** | Required | Required | Required |
| 4 | **Two-Body Interaction / Contact** | **Required** | Conditional (hugs, hand-holding) | Conditional (grapples, finishers) |
| 5 | **Props & Attachments** | Optional (weapons) | **Required** (cups, phones, doors) | Conditional (equipped items) |
| 6 | **Environment Contact** | Required (floor, walls) | **Required** (chairs, tables, lean) | Required (floor, ledges) |
| 7 | **Face & Dialogue** | Optional (effort, gaze) | **Required** (ARKit-52, gaze, visemes) | Conditional (cinematics) |
| 8 | **Timing / Dynamics** | Required | Required | Required |
| 9 | **Script Semantics** | Required | Required | Required |
| 10 | **Camera** | Required | Required | Optional (engine gameplay cam) |
| 11 | **Screen-Time Style Layer** | **Required** (hit-stop, smears) | Optional (subtle pacing) | Optional (hit-stop only) |
| 12 | **VFX / Impact** | **Required** | Optional | Conditional |
| 13 | **Audio Cue Events** | Required | Required (dialogue + foley) | Required (AnimNotifies) |
| 14 | **Provenance / Confidence** | Required | Required | Required |

---

## 3. Complete Per-Frame Data Dictionary (14 Layers)

### Layer 1: World / Scene (`world_scene`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `fps`, `total_frames` | Hz, int | Scene | LevelSequence DisplayRate (*confirm vs catalog*) | Req | Script authored | Exact (0 frame drift) |
| `set_asset_id`, `ground_plane_z_cm` | string, cm (+Z) | Scene | World Level / Floor Plane | Req | Script authored | `<= 0.1 cm` |
| `gravity_cm_s2` | cm/s² (`-980`) | Scene | Chaos Physics World Settings (*confirm vs catalog*) | Req | Script authored | Exact |
| `static_assets[].pos/rot/scale` | cm, deg PYR, vec3 | Scene / Event | StaticMeshActor Transform | Req | Script authored / photogrammetry | `<= 0.5 cm`, `<= 0.5°` |
| `lights[].type/pos/rot/intensity` | cm, deg, lux/cd | Scene / Event | Directional/Rect/PointLight (*confirm vs catalog*) | Opt | Script authored | `<= 2% intensity`, `<= 1°` |

### Layer 2: Per-Character Skeleton (`characters[id].skeleton`) — ~55+ Joints
Target rig: UE 5.8 Mannequin / MetaHuman hierarchy (**pelvis, spine_01..05, neck_01..02, head, eye_l/r, clavicle_l/r, upperarm_l/r, lowerarm_l/r, hand_l/r, 15 finger joints/hand, thigh_l/r, calf_l/r, foot_l/r, ball_l/r**).
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `root_world_pos_H` | `[X,Y,Z]` in `H` (UE Z-up) | Every frame | AnimSequence Root Motion / Sequencer Transform | Req | Needs 3-D recovery (locked-wide or 2-phone) | `<= 0.006 H` (`~1.0 cm`) |
| `root_world_quat_xyzw` | unit quat (UE LH) | Every frame | AnimSequence Root Motion | Req | Needs 3-D recovery | `<= 1.5°` |
| `pelvis_world_pos_H` | `[X,Y,Z]` in `H` | Every frame | Skeleton `pelvis` / Control Rig | Req | 2-D proj measurable now; 3-D needs mesh/2-phone | `<= 0.006 H` (`~1.0 cm`) |
| `bones[j].rot_quat_xyzw` | local parent quat | Every frame | AnimSequence Bone Track (FBX / UsdSkel) | Req | Needs 3-D mesh recovery (WHAM/TRAM/2-phone) + HaMeR for hands | `<= 1.5°` primary, `<= 3.0°` fingers |
| `bones[j].twist_deg` | deg (roll around bone axis) | Every frame | Twist Corrective / Control Rig (*confirm vs catalog*) | Req | Needs 3-D mesh recovery / 2-phone | `<= 2.0°` |
| `bones[j].pos_local_H` | `[X,Y,Z]` in `H` (pelvis-rel) | Every frame | Verification / IK fallback | Opt | 2-D measurable now; 3-D needs recovery | `<= 0.01 H` |
| `ik_targets_world_H.{hand,foot}_{L,R}` | `[X,Y,Z]` in `H` | Every frame | Control Rig / IK Rig Pinning (*confirm vs catalog*) | Req | 3-D recovery + contact lock | `<= 0.005 H` (`~0.8 cm`) when pinned |

### Layer 3: Per-Character Physics / Balance (`characters[id].physics_balance`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `com_world_H`, `com_vel_Hs` | `H`, `H/s` (UE Z-up) | Every frame | Balance validator / Control Rig COM | Req | Derived from 3-D skeleton + segment masses | `<= 0.015 H` |
| `foot_contact_L/R` | enum (`planted/sliding/toe_pivot/airborne`) | Every frame | Control Rig Foot Lock / AnimNotify | Req | Foot speed + floor Z (locked-wide / 2-phone) | `<= 1 frame` transition |
| `weight_share_L` | `[0..1]` (R = `1 - L`) | Every frame | Control Rig / Foot IK bias | Opt | Derived from COM projection onto foot line | `<= 0.10` |
| `airborne` | bool | Every frame | CharacterMovement / Ballistic Arc | Req | Both feet `Z > 0.02 H` | Exact frame |
| `phys_anim_blend`, `ragdoll_blend` | `[0..1]` float | Every frame | Physical Animation Component / Chaos (*confirm vs catalog*) | Opt | Script authored + impact events | `<= 0.05` |

### Layer 4: Two-Body Interaction / Contact (`two_body_interactions[]`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `type`, `driver`, `passenger` | string, actor IDs | Every frame (active) | Engine Interaction Solver / Control Rig | Req | Script authored + verified on video | Exact |
| `effector_bone`, `target_patch` | bone ID, patch ID | Every frame (active) | Control Rig IK Pin + Physics Asset surface | Req | Script authored + contact solver | Exact patch |
| `contact_point_world_H`, `contact_normal_world` | `H`, unit vec3 | Event / Active | Control Rig / Niagara / Decal anchor | Req | 3-D mesh surface intersection / 2-phone | **`<= 0.08 H`** direct hit, **`<= 0.10–0.12 H`** grapple |
| `contact_err_H` | `H` scalar | Event / Active | Gate validator (`<= 0.08 H` pass bar) | Req | Measured effector-to-patch distance | **`<= 0.08 H`** (target `<= 0.03 H` in UE) |
| `force_proxy_N`, `grip_pin_active` | Newtons, bool | Event / Active | Chaos impulse / Control Rig Parent Constraint | Req | Impulse from `mass * delta_v` / script | `<= 15%` force, exact bool |

### Layer 5: Props & Attachments (`props_attachments[]`) — Studio General Layer
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `prop_id`, `state` | string, `free/grasping/attached/releasing` | Every frame (active) | Sequencer Attach Track (*confirm vs catalog*) | Req (drama) | Script authored + video timing | Exact transition frame |
| `attached_actor`, `attached_socket` | actor ID, UE socket name | Event | SkeletalMesh Socket / Parent Constraint | Req (drama) | Script authored | Exact |
| `world_pos_H`, `world_quat_xyzw` | `H`, unit quat | Every frame | StaticMesh/SkeletalMesh Transform Track | Req (drama) | 2-phone / script / Chaos rigid body | `<= 0.5 cm`, `<= 1.5°` |
| `local_offset_cm` | `[X,Y,Z]` cm in socket | Event | Socket relative offset | Opt | Authored per prop | `<= 0.2 cm` |

### Layer 6: Environment Contact (`environment_contacts[]`) — Studio General Layer
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `actor`, `body_part`, `surface_asset_id`, `surface_patch` | IDs (`floor`, `seat_top`, `backrest`, `wall`) | Every frame (active) | Control Rig Surface Pin / Physics Asset | Req | Script authored + 3-D collision check | Exact surface |
| `contact_type` | `floor_support/seat_support/lean_support/impact_slam/hand_brace` | Every frame (active) | Control Rig / Foot & Pelvis Lock | Req | Script authored + contact state | Exact |
| `contact_point_world_H`, `penetration_cm` | `H`, cm | Every frame (active) | Collision gate validator | Req | 3-D mesh vs asset collider | **`<= 0.5 cm`** penetration / float |

### Layer 7: Face & Dialogue (`characters[id].face_dialogue`) — Studio General Layer
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `gaze_target_world_H`, `eye_vergence_deg` | `H`, deg | Every frame | Control Rig Eye Aim / MetaHuman LookAt (*confirm vs catalog*) | Req (drama) | Script authored / iPhone Live Link Face | `<= 2.0°` gaze error |
| `arkit_curves` (52 blendshapes) | `[0..1]` float map | Every frame | SkeletalMesh Morph Targets / Anim Curves | Req (drama) | iPhone TrueDepth Live Link Face / Audio2Face | `<= 0.05` curve RMSE |
| `viseme_id`, `viseme_weight`, `audio_timecode_s` | string, `[0..1]`, s | Every frame | MetaHuman Lip-Sync / Anim Curve | Req (drama) | Audio phoneme aligner / Live Link Face | `<= 1 frame` (`41 ms`) sync |

### Layer 8: Timing / Dynamics (`characters[id].timing_dynamics`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `root_speed_Hs`, `root_accel_Hs2` | `H/s`, `H/s²` | Every frame | Motion Matching / Dynamics Validator | Req | Finite difference on 3-D/2-D tracks | `<= 5%` peak speed |
| `phase` | `anticipation/launch/contact/hold/follow_through/recovery` | Every frame | AnimNotify State / Beat Compiler | Req | Script + velocity curve segmentation | `<= 1 frame` |
| `active_regions[]`, `chain_onset_lag_f` | region list, int frames | Every frame / Beat | M2 & M2b Quality Gates | Req | Measured from per-joint velocities | `M2 >= 3.5`, `arm-before-pelvis == 0` |

### Layer 9: Script Semantics (`script_semantics`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `beat_id`, `block_id`, `intent`, `outcome` | strings | Every frame / Beat | Engine Compiler + Sequencer Metadata | Req | Authored in beat sheet | Exact |
| `sync_marker` | string (`knee_impact`, `seat_contact`) | Event | UE AnimSequence Sync Markers | Req | Authored + locked to contact frame | `0 frames` |

### Layer 10: Camera (`camera`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `pos_world_cm`, `rot_deg_pyr` | cm (UE Z-up), deg PYR | Every frame | `CineCameraActor` Transform Track | Req | Script authored / SLAM (`TRAM` / `DROID-SLAM`) | `<= 2.0 cm`, `<= 0.5°` |
| `focal_length_mm`, `focus_distance_cm`, `aperture_fstop`, `sensor_width_mm` | mm, cm, f-stop, mm | Every frame | `CineCameraComponent` Tracks (*confirm vs catalog*) | Req | Script authored / lens metadata | `<= 1 mm`, `<= 5 cm` focus |

### Layer 11: Screen-Time Style Layer (`style_layer`) — Decoupled per v69 P4 / v77 P35
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `time_dilation`, `hit_stop_active` | float (`> 0`), bool | Every frame | Sequencer Time Dilation Track (*confirm vs catalog*) | Req (fight) | Script / styler pass | Exact frame onset |
| `smear_active`, `smear_type`, `drawn_hold_step` | bool, string, int (`1=ones, 2=twos`) | Every frame | Niagara Ribbon / Post-Process / Stepped Curve | Opt | Styler pass | Exact frame span |
| `camera_shake_amp_cm` | cm | Event | CameraShakeBase / Sequencer (*confirm vs catalog*) | Opt | Styler pass | `<= 0.5 cm` |

### Layer 12: VFX / Impact (`vfx_impacts[]`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `niagara_system`, `world_pos_H`, `user_params` | asset ID, `H`, dict | Event | Niagara System + User Parameters (*confirm vs catalog*) | Req (fight) | Triggered at `two_body_interactions` contact point | `<= 0.05 H` pos, `0 f` delay |
| `decal_asset` | material asset ID | Event | Deferred Decal Actor / Component (*confirm vs catalog*) | Opt | Spawned at impact patch / floor slam | `<= 0.05 H` pos |

### Layer 13: Audio Cue Events (`audio_cues[]`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `metasound_asset`, `trigger_type`, `world_pos_H`, `gain_db`, `pitch_semitones` | asset ID, enum, `H`, dB, st | Event | MetaSounds / Sequencer Audio Track (*confirm vs catalog*) | Req | Script / AnimNotify / dialogue WAV timecode | `0 frames` (`<= 20 ms`) sync |

### Layer 14: Provenance / Confidence (`characters[id].provenance`)
| Field | Units & Frame | Rate | Consuming UE 5.8 System | Req? | Capture Method | Round-Trip Tolerance |
|---|---|---|---|---|---|---|
| `overall_source`, `measured_joint_share`, `mean_confidence` | enum (`measured/filled/script_authored/inferred_3d/unmeasured`), `[0..1]` | Every frame | QA / Gate Validator (never silently passes filled data as measured) | Req | Auto-emitted by capture pipeline | Exact accounting |

---

## 4. Placeholder: Materials, Skins & Shading (Deferred)
Material Parameter Collections (`UMaterialParameterCollection`), Dynamic Material Instance parameters (sweat, bruising, cloth tear, cel-outline weight, anime shadow ramp), and skin/hair shaders are **intentionally deferred** to a later pass. Each character's `characters_meta[id].materials_skin_placeholder` reserves the hook without blocking choreography, motion, or contact work today.

---

## 5. Worked Examples & Schema
- **JSON Schema (Draft 2020-12):** `grok/process/fight_frame_schema.json`
- **Worked Example 1 (Fight — Golden Clip 1 Rising Knee, 5 real frames `f104..f129`):** `grok/process/golden_clip1_knee_example.json` (validated PASS)
- **Worked Example 2 (Rom-Com / Drama — Sit-Down + Coffee Cup Prop + Dialogue, 3 frames):** `grok/process/drama_sit_down_example.json` (validated PASS)
