# Engine Reach, Capsule Collision & Ki Physics Pass (`engine_reach_v1`)

Pure math & physics compiler upgrade in `scene_compile.py` (synced to laptop `C:\AI\Tools\anim-studio\grok_engine\scene_compile.py`). Fixes the root causes identified in `dbs_canyon_reversal_v2` (where post-alignment layers shifted pelvises 11–60 cm off contact, no reach envelopes or threat gate existed, collision only checked pelvis X, and ki blasts were FX-only).

---

## 1. Character Anthropometry Profiles (Derived Directly from Rest Skeleton)

Every segment length and capsule radius is computed from the rest skeleton bone positions and scales uniformly to any target `height_m` plugged into `cast`:

| Segment / Radius (cm) | Dark & Shadow (`1.777 m`, scale `1.000`) | Short Variant (`1.600 m`, scale `0.9004`) | Tall Variant (`1.950 m`, scale `1.0974`) |
|---|---:|---:|---:|
| Upper Arm | 27.09 | 24.39 | 29.73 |
| Forearm | 26.09 | 23.5 | 28.63 |
| Hand (wrist to knuckle) | 9.5 | 8.55 | 10.42 |
| **Total Arm Reach** | **62.69** | **56.44** | **68.78** |
| Thigh | 45.75 | 41.19 | 50.21 |
| Shin | 41.7 | 37.55 | 45.76 |
| Foot (ankle to toe) | 19.62 | 17.66 | 21.53 |
| **Total Leg Reach** | **107.07** | **96.41** | **117.5** |
| Torso (`pelvis -> spine_05`) | 40.9 | 36.83 | 44.88 |
| Neck + Head (to crown) | 38.17 | 34.37 | 41.89 |
| Shoulder Width | 32.11 | 28.91 | 35.24 |
| Pelvis Height | 98.69 | 88.86 | 108.3 |
| Capsule Radii (head/torso/pelvis/arm/thigh/foot) | 9.5/12.5/12/4.6/6.8/4.8 | 8.55/11.25/10.8/4.14/6.12/4.32 | 10.42/13.72/13.17/5.05/7.46/5.27 |

---

## 2. Reach Envelopes Per Move Family (Pelvis-to-Pelvis, cm)

| Move Family | Spacing State | 1.777m vs 1.777m (min / ideal / max cm) | 1.60m -> 1.95m (ideal / max cm) | 1.95m -> 1.60m (ideal / max cm) |
|---|---|---:|---:|---:|
| `clinch_hug` | `clinch` | 30 / **38** / 60 | 38 / 60 | 38 / 60 |
| `grab` | `clinch` | 34 / **55** / 84.9 | 52.8 / 80.5 | 57.1 / 89.2 |
| `push` | `elbow_knee` | 36 / **61.2** / 99.2 | 58.4 / 93.1 | 64 / 105 |
| `elbow` | `elbow_knee` | 34 / **54.8** / 86.5 | 52.2 / 82.9 | 57.3 / 89.9 |
| `knee` | `elbow_knee` | 34 / **60.9** / 88.3 | 58.2 / 83.6 | 63.5 / 92.7 |
| `jab_cross` | `punch` | 42 / **75.1** / 107.2 | 70.1 / 100.6 | 80 / 113.7 |
| `hook` | `punch` | 40 / **68.6** / 99.5 | 64 / 93 | 73 / 105.7 |
| `front_kick` | `kick` | 48 / **100.3** / 137.6 | 92.8 / 128.1 | 107.6 / 146.8 |
| `round_kick` | `kick` | 48 / **96** / 135.4 | 88.9 / 126.2 | 102.9 / 144.4 |
| `ki_range` | `ki_range` | 300 / **420** / 600 | 420 / 600 | 420 / 600 |

---

## 3. Per-Contact Distances (Final Post-All-Layers Solver + Analytical 2-Bone IK, Gate `<= 3.0 cm`)

### Main Scene: `engine_reach_v1` (Dark 1.777 m vs Shadow 1.777 m, 286 frames / 9.53 s)
| Beat ID | Label | Frame | Effector Bone | Target Bone | Joint Dist (cm) | **Surface Dist (cm)** | Gate (`<= 3.0 cm`) |
|---|---|---:|---|---|---:|---:|---|
| `b01_dark_dash_punch` | CONTACT: DASH PUNCH | f29 | `hand_r` | `spine_03` | 16.7 | **0** | PASS |
| `b02_dark_clinch_entry` | CONTACT: COLLAR TIE | f53 | `hand_r` | `head` | 13.7 | **0** | PASS |
| `b03_dark_clinch_knee` | CONTACT: CLINCH KNEE | f66 | `calf_r` | `head` | 13.36 | **0.94** | PASS |
| `b04_shadow_parry_push` | CONTACT: CLINCH PUSH | f86 | `hand_r` | `spine_03` | 16.63 | **0.07** | PASS |
| `b05_shadow_back_elbow` | CONTACT: BACK ELBOW | f99 | `lowerarm_r` | `spine_03` | 15.23 | **1.07** | PASS |
| `b06_dark_full_kick` | CONTACT: FULL KICK | f126 | `foot_l` | `spine_03` | 17.3 | **0** | PASS |
| `b08_shadow_jump_knee` | CONTACT: JUMPING KNEE | f204 | `hand_l` | `spine_03` | 16.7 | **0** | PASS |
| `b09_dark_leap_punch` | CONTACT: LEAP-IN PUNCH | f230 | `hand_r` | `head` | 13.7 | **0** | PASS |
| `b10_dark_backfist_ko` | CONTACT: SPINNING BACKFIST KO | f258 | `lowerarm_r` | `spine_03` | 17.56 | **1.26** | PASS |

### Rescale Verification: `engine_reach_rescale_160_195` (1.60 m vs 1.95 m, 87 frames / 2.90 s)
| Beat ID | Label | Frame | Effector Bone | Target Bone | Joint Dist (cm) | **Surface Dist (cm)** | Gate (`<= 3.0 cm`) |
|---|---|---:|---|---|---:|---:|---|
| `b01_dark_dash_punch` | CONTACT: DASH PUNCH | f29 | `hand_r` | `spine_03` | 17.5 | **0** | PASS |
| `b02_dark_clinch_entry` | CONTACT: COLLAR TIE | f53 | `hand_l` | `head` | 14.2 | **0** | PASS |
| `b06_dark_full_kick` | CONTACT: FULL KICK | f69 | `foot_l` | `spine_03` | 18.04 | **0** | PASS |

---

## 4. Body Collision, Threat, Activity, Fight-Feel & Ki Physics Stats

- **15-Capsule Body Collision Gate (`<= 2.0 cm` outside declared contact/clinch pairs):**
  - `engine_reach_v1`: max penetration = **`1.98 cm`**, violation frames `> 2.0 cm` = **`0`** → **PASS**
  - `engine_reach_rescale_160_195`: max penetration = **`0.9 cm`**, violation frames `> 2.0 cm` = **`0`** → **PASS**
- **Threat Gate (attacker within `max_reach_cm` at strike initiation):**
  - `engine_reach_v1`: **PASS** (9/9 strikes inside reach envelope at launch)
  - `engine_reach_rescale_160_195`: **PASS** (3/3 strikes inside asymmetric reach envelope)
- **Ki Projectile Physics (`b07_ki_barrage_exchange`, 3.90 m leap-back standoff):**
  - **Projectiles:** **`7`** alternating L/R single-hand shots (4 from Dark `L/R/L/R`, 3 from Shadow `R/L/R`)
  - **Mid-Air Projectile-vs-Projectile Clashes:** **`3`** (f153, f161, f170) → each spawns a `ki_clash` explosion FX event
  - **Projectile-vs-Body Hits:** **`1`** (f187 on Shadow's `torso` capsule) → spawns a `ki_hit` explosion FX event
  - **Total Explosions Exported:** **`4`**
- **Both-Active Activity Gate:** **`98.25%`** (A `98.95%` / max idle `2f`, B `99.3%` / max idle `1f`) → **PASS**
- **Fight-Feel Gate:** `dist_range = 2.15 H`, `mid_travel = 0.407 H/s`, `follow = 13 cm`, `decel = 0.47`, `rx_uniq = 1`, `handoffs = 4`, `flurries = 2` → **PASS**

---

## 5. Pipeline Timings & Render Verification (`L_DBSStage_v2`, 1920×1080 @ 30 fps)

| Step | Time |
|---|---:|
| Compile `engine_reach_v1` (with full 15-capsule collision + IK + ki physics) | `13.42 s` |
| Compile `engine_reach_rescale_160_195` (1.60 m vs 1.95 m) | `3.75 s` |
| Retarget to styled Dark/Shadow rig (`retarget_to_styled.py`) | `1.76 s` |
| Prepare DBS v2 scene (`dbs_prepare_scene.py`) | `0.36 s` |
| UE 5.8 LevelSequence + Ki FX load (`dbs_load_reach.py`) | `19.19 s` |
| UE 5.8 MRQ 1080p render on `L_DBSStage_v2` (284 PNGs) | `18.51 s` |
| FFmpeg H.264 encode (`engine_reach_v1.mp4`, 7.17 MiB, 9.47 s) | `2.16 s` |

- Hidden Pixel Streaming live stage (`UnrealEditor.exe` PID `20380`) remained untouched and alive throughout. Zero AI on frames.
