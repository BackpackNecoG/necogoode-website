# Engine Fight-Feel Pass v1 (`engine_fight_feel_v1`)

Diagnosis, compiler choreography rules, golden-calibrated QA gates, and rendered 1080p scene addressing why `engine_both_active` (commit `3f994b0`) had actions happening on both fighters yet still didn't feel like a full anime fight. Per Neco's note, the spinning tornado kick is **dropped** until its foot orientation is fixed.

---

## 1. Quantitative Diagnosis: Golden vs Old (`engine_both_active`) vs New (`engine_fight_feel_v1`)

Measured with `diagnose_fight_feel.py` against the two golden reference clips (`/workspace/aidiscussion-golden/clinch_knee_clip1` and `sweep_throw_clip2`), using body height `H = 1.70 m` for compiled 3D scenes and tracked median person height for 2D golden clips.

### Ranked Gaps by Fight-Feel Impact

| Rank | Gap / Fight-Feel Dimension | Golden Clip 1 | Golden Clip 2 | Old (`engine_both_active`) | New (`engine_fight_feel_v1`) | Gate Threshold | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | **Stage Travel & Range Dynamics** — `dist_range_H` (min..max H) | `1.54 H` (0.01..1.54) | `1.81 H` (0.02..1.84) | `0.76 H` (0.24..1.00) | **`1.52 H`** (0.25..1.76) | `>= 0.95 H` | PASS |
| 1b | **Stage Travel Rate** — `mid_travel` (H/s) & `mid_span` (H) | `1.05 H/s` (1.67 H) | `0.70 H/s` (1.52 H) | `0.24 H/s` (0.79 H) | **`0.56 H/s`** (1.49 H) | `>= 0.40 H/s` | PASS |
| 2 | **Attacker Follow-Through** — median post-hit forward travel (cm) | `+19.4 cm` | `-26.4 cm` (throw) | `+2.9 cm` | **`+11.0 cm`** | `>= 10.0 cm` | PASS |
| 3 | **Hit Weight / Hit-Stop Decel** — median post/pre effector vel ratio | — | — | `1.78` (accelerating!) | **`0.68`** (crisp impact brake) | `<= 0.85` | PASS |
| 4 | **Reaction Variety** — unique reaction families / total reactions | — | — | `0.50` (2/4; `stagger_back` 3×) | **`1.00`** (7/7 unique families) | `>= 0.75` | PASS |
| 5 | **Combo Flurry Cadence & Trades** — flurries `<= 0.55 s` / handoffs | `0` / `2` | `0` / `4` | `0` / `2` | **`3`** / **`4`** | `>= 2` / `>= 3` | PASS |
| 6 | **Orbit & Depth Drift** — lateral `std_dy` / `max_dy` (cm) | 2D | 2D | `8.3 cm` / `29.7 cm` | **`11.4 cm`** / **`37.9 cm`** | — | Improved |
| — | **Both-Active Activity Gate** (preserved from prior pass) | `94.47%` | `96.77%` | `96.05%` (max idle 1f) | **`97.97%`** (A 98.64%, B 99.32%, max idle 2f) | `>= 94.47%`, idle `<= 4f` | PASS |

### What a Fight Choreographer Sees (Golden vs Old)
1. **Stuck in a phone booth:** `engine_both_active` hovered inside `0.24–1.00 H` with only `0.24 H/s` midpoint drift, so the two fighters looked glued to one spot trading turns instead of crashing in, clinching, and breaking back out to neutral range.
2. **Dead-stop impacts:** The attacker stopped cold at contact (`+2.9 cm` follow-through vs `+19.4 cm` in Golden Clip 1), while effector velocity *accelerated* after contact (`1.78` ratio) instead of biting into a 2-frame anime hit-stop.
3. **Copy-paste reactions & dodges:** Reusing `keyframes_proc_react_stagger_back` 3 of 4 times and `kimodo_casual_sway_dodge` 3 of 4 times immediately signals canned procedural playback.
4. **One-strike-per-beat metronome:** Zero flurry cancels `<= 0.55 s` and only 2 initiative handoffs made it read as turn-taking rather than pressure strings + counter-trades.

---

## 2. Compiler Rules & QA Gates Added to `scene_compile.py`

All rules are general compiler mechanisms (no per-frame hand edits), backward compatible with existing scripts and the laptop Pixel Streaming live editor (`C:\AI\Tools\anim-studio\grok_engine\scene_compile.py` updated in sync):

1. **Range / Pressure / Break-Away Controller (`solve_positions`)**
   - Supports `attacker_follow_cm` (attacker drives forward through contact into vacated space), `knockback_cm` (momentum transfer to defender), and `break_away_cm` (post-exchange separation back to neutral).
   - Smooth camera-safe stage centering (`mx = 1.18 * tanh(mx / 1.18)`) + `±1.75 m` hard framing clamp + `>= 0.24 H` anti-passthrough guard so fights oscillate across center stage without ever walking off the static 1080p camera.
   - **QA Gates:** `dist_range_H >= 0.95 H`, `mid_travel_H_per_s >= 0.40 H/s`, `attacker_follow_cm >= 10.0 cm`.
2. **Combo-Flurry Cancel Overlaps (`combo_flurry: true`)**
   - Allows tight 14-frame cancel overlaps between chained strikes so 2–3 hit strings land inside `<= 0.55 s` bursts while preserving clean neutral resets between exchanges.
   - **QA Gates:** `flurry_count_le_0_55s >= 2`, `attacker_handoffs >= 3`.
3. **Force- & Location-Aware Reaction Selector + Per-Bucket No-Repeat Window (`select_hit_reaction`)**
   - When a beat sets `auto_reaction: true`, selects reactions by `force` (`light`, `medium`, `heavy`, `finisher`) while blocking any move family used in the last 6 selections across reactions, counters, and recoveries.
   - **QA Gate:** `rx_unique_ratio >= 0.75`.
4. **2-Frame Anime Hit-Stop Deceleration & Lateral Y-Orbit (`apply_orbit_and_hitstop`)**
   - Applies a 2-frame velocity brake on non-miss contacts so strikes bite into impact rather than gliding through, plus smooth `±16 cm` Y-axis circling that zeros cleanly at contact frames so strikes always align on the engagement line.
   - **QA Gate:** `median_decel_ratio <= 0.85`.
5. **CLI & Compatibility:** Existing CLI flags (`--script`, `--out-compiled`, `--out-chain`) and JSON schema are unchanged; new `--fight-feel-gate` flag enforces all 7 fight-feel checks alongside the existing `both_active` gate (`>= 94.47%`, max idle `<= 4f`).

---

## 3. Beat List — `engine_fight_feel_v1` (Dark vs Shadow, 295f / 9.83 s @ 30 fps, NO Tornado Kick)

| # | Beat ID | Frames | Contact | Attacker | Move | Defender Reaction / Action | Role in Choreography |
|---:|---|---:|---:|---|---|---|---|
| 0 | `b00_open_stance` | f0–23 | — | — | `dodge_slip_L_v1` | Active circling stance | Wide neutral opening (~1.5 H) |
| 1 | `b01_dark_dash_punch` | f16–51 | f35 | Dark (A) | `kimodo_dash_in_punch_s1` | `kimodo_flinch_head_s1` (auto, light) | Gap-closing dash punch (Combo 1) |
| 2 | `b02_dark_clinch_entry` | f38–65 | f64 | Dark (A) | `clinch_entry_collar_tie_v1` | Clinch tie-up | Pressure into collar tie (Combo 2) |
| 3 | `b03_dark_clinch_knee` | f60–87 | f74 | Dark (A) | `rising_knee_roundtrip_v1` | Clinch knee impact | Flurry 1 (`0.33 s` after collar tie, Combo 3) |
| 4 | `b04_shadow_parry_push` | f81–110 | f95 | Shadow (B) | `clinch_break_push_v1` | Shoved back | **Trade 1** — Shadow breaks clinch & reverses pressure |
| 5 | `b05_shadow_dash_punch` | f97–124 | f109 | Shadow (B) | `kimodo_dash_in_punch_s1` | `keyframes_proc_react_stagger_back` (auto, med) | Flurry 2 (`0.47 s`), Shadow Combo 2 |
| 6 | `b06_shadow_back_elbow` | f111–148 | f125 | Shadow (B) | `kimodo_back_elbow_s1` | `kimodo_heavy_stagger_s1` (auto, med) | Flurry 3 (`0.53 s`), Shadow Combo 3 + break reset |
| 7 | `b07_dark_leap_punch` | f141–188 | f163 | Dark (A) | `kimodo_leap_in_punch_kf_s1` | `kimodo_staggered_guard_knockback_s1` (auto, heavy) | **Trade 2** — Dark leaps back across neutral |
| 8 | `b08_shadow_jump_knee` | f181–224 | f202 | Shadow (B) | `kimodo_jumping_knee_chin_s1` | `kimodo_blasted_back_fall_kf_s1` (auto, heavy) | **Trade 3** — Shadow counters with jumping knee + reset |
| 9 | `b09_dark_palm_blast` | f217–252 | f231 | Dark (A) | `keyframes_proc_chibi_lunge_palm` | `kimodo_blasted_back_skid_s1` (auto, heavy) | **Trade 4** — In-Unreal cyan **Palm Blast** core/beam/ring FX |
| 10 | `b10_dark_backfist_ko` | f239–294 | f263 | Dark (A) | `kimodo_spin_backfist_kf_s1` | `react_knockdown_airborne_back_v1` (finisher) | Spinning backfist airborne knockdown finish |

---

## 4. Render & Coordination Notes
- **Stage & Pipeline:** `/Game/GrokEngineScene/L_StyledStage` via `ue5_load_styled_scene.py` → UE 5.8 Movie Render Queue (1920×1080 @ 30 fps, `playback_start=1`, `playback_end=n_frames-1`, `ffmpeg -start_number 1`, 293 rendered frames = `9.77 s`, 4.50 MB MP4).
- **Timings (with GPU contention):** Waited ~40 s for a concurrent `UnrealEditor-Cmd` (DBS worker) to clear before starting; LevelSequence load `25.73 s`, MRQ 1080p render `27.52 s`, ffmpeg encode `2.21 s`. Hidden Pixel Streaming `UnrealEditor.exe` remained untouched and alive throughout.
- **Visual Inspection (`contact_sheet.jpg`):** Frame `v000` opens cleanly in wide fighting stances (zero T-pose); cyan palm blast core, beam, and shockwave ring connect visibly from Dark's palm into Shadow's chest at `v230–v233`; both fighters remain in-frame all the way through the spinning backfist (`v262`) and floor knockdown (`v292`).

## 5. Honest Remaining Issues
1. **Static camera framing near right edge on final KO:** Because `L_StyledStage` uses a fixed camera, Shadow lands near the right fifth of the 1080p frame on the final knockdown (`v292`). Adding a dynamic midpoint-tracking camera rig with gentle zoom-on-range in `ue5_load_styled_scene.py` will give far better framing and let fighters use even wider stage travel without worrying about frame edges.
2. **Clinch-to-standing posture handoffs:** `b04_shadow_parry_push`, `b09_dark_palm_blast`, and `b10_dark_backfist_ko` still log soft `can_chain_from_prev` warnings (`posture` / `pelvis_height`), absorbed by 7–14f blends; adding explicit standing-to-clinch bridge clips or IK pelvis leveling would tighten those transitions.
3. **Skirt/coat overlap during tight clinch frames (`v063–v124`):** At `0.24–0.35 H` clinch distance, the two dark coat silhouettes merge visually against the brown canyon wall; rim lighting or distinct fighter color accents (or DBS aura/impact sparks) will dramatically improve mid-clinch silhouette readability.
4. **Mixed-source foot slide:** Median foot slide is `2.37–2.47 cm/frame` (p95 `4.84 cm`, max `4.99 cm`) — acceptable for fast anime dashes, though true foot-locking IK on planted stances would make neutral footwork feel even more grounded.
