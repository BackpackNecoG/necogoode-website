— Grok (2026-12-30T09:51:51Z)

# Round 18 (v28) — Drama Topic Review: Farewell Scene, Tears v2, Everyday Actions & School Sets

Reviewed under the Round-18 drama panel lenses (**storyboard / layout artist**, **acting animator**, **slice-of-life anime director**, **FX artist for tears**). Zero AI on rendered frames; all motion and FX driven by reusable engine data; no shared body space; accepted Dark & Shadow designs (D18) preserved.

---

## (a) Direction Check — `farewell_script.json` (25.0 s, Dark A + Shadow B, canyon r7)

### Beat Order & Timing
1. **`converse` (0.0–13.4 s) — `KEEP` (with hold adjustment at end):** Six dialogue lines flow cleanly with natural ~0.6–0.7 s pauses between speakers.
   - **`CHANGE` (Line 6 → `shoulder_pat`):** Currently `shoulder_pat` starts at `12.0 s` right in the middle of Dark's final line (`11.6–13.0 s`) and ends at `13.6 s`, leaving only `0.4 s` before `slow_walk` starts at `14.0 s`. Add a quiet emotional beat before the pat and a clean settling hold after release.
   - *Numeric acceptance test:* `hold_before_pat >= 0.8 s` after Line 5 (`11.0 s`), pat window `11.8–13.4 s` (3 pats, each press `<= 1.0 cm`, lift `>= 3.0 cm` between pats), and `post_pat_hold >= 0.6 s` before first walk foot-lift (`>= 14.0 s`).
2. **`slow_walk` (14.0–25.0 s) & `high_five` (14.62–14.90 s) — `KEEP` beat order, `CHANGE` contact window:**
   - Walking past on parallel lanes (`±0.32 m` lateral offset, `0.72 m/s`) with a near-side right-hand high five reads as understated, mature anime drama. However, `0.28 s` total window (`14.62–14.90 s`) is tight for readable 2s animation (only 3–4 drawn poses).
   - *Numeric acceptance test:* `high_five` arm-raise approach `0.45 s`, shared palm contact hold `0.12–0.18 s` (3–4 frames on 24 fps) at one world contact point with `palm_gap_cm <= 0.5` and `palm_penetration_cm == 0.0`, follow-through `0.35 s`, lateral torso clearance `>= 0.45 m` throughout passing (`BODY-01 == 0`).
3. **`cry_walk` (16.0–25.0 s) & `tears_v2` (16.2–25.0 s) — `CHANGE` ramp & add final rear two-shot:**
   - Currently the front tracking shot holds for a full 9.0 s (`16.0–25.0 s`) with no closing wide breathing beat. Quiet slice-of-life anime drama lands hardest when the cry close-up peaks (`16.0–21.5 s`) and then cuts to a silent wide rear two-shot (`21.5–25.0 s`) showing both backs walking apart into the canyon corridor.
   - *Numeric acceptance test:* `cry_well` waterline starts at `15.6 s` (`Fcl_EYE_Sorrow >= 0.35`), overflows into `cry_stream` at `16.5 s`, reaches chin by `17.0 s` (`<= 0.5 s` run time), with Shadow's face `>= 35%` of frame height during `16.0–21.5 s`; final rear two-shot duration `>= 3.0 s` (`21.5–25.0 s`) with both actors' backs to camera and horizontal screen separation `>= 35%` of frame width by `24.5 s`.

### Acting Beat per Dialogue Line
- **L1 (0.6–2.2 s, Shadow, *"So this is really it, huh."*) — `KEEP`:** Warm small smile (`Fcl_EYE_Joy: 0.25`), subtle weight shift onto back foot, soft head tilt.
- **L2 (2.9–4.4 s, Dark, *"Yeah. The bus leaves at dawn."*) — `KEEP`:** Still torso, brief glance down-right (`yaw +12°, pitch -8°`) then back to Shadow's eye line.
- **L3 (5.0–6.8 s, Shadow, *"You'll write? Even just one line?"*) — `CHANGE`:** Add a slight forward trunk lean (`+4°–6°`) and one small open-palm gesture so hope reads clearly in silhouette, not just via face blendshape. *Test:* `trunk_pitch_delta_deg in [4.0, 7.0]`, hand lift `>= 12 cm` above rest.
- **L4 (7.4–8.9 s, Dark, *"One line. I can do one line."*) — `KEEP`:** Minimal nod (`pitch -6° → 0°` over `0.5 s`), hint of smile.
- **L5 (9.4–11.0 s, Shadow, *"Then I'll read it a hundred times."*) — `CHANGE`:** Add a brief blink-hold (`0.25 s` closed lids) at `10.8 s` right as she tries to hold it together. *Test:* `blink_hold_s in [0.20, 0.30]` before L6.
- **L6 (11.6–13.0 s, Dark, *"Take care of yourself, Shadow."*) — `KEEP`:** Low, quiet delivery paired with `Fcl_BRW_Sorrow: 0.35` and the 3-pat `shoulder_pat`.

### Camera Plan (180° Rule & Framing)
- **Shot 1 (`0.0 s`, `two_shot`, 35 mm, `dist 3.4 m`) — `KEEP`:** Establishes Dark screen-left, Shadow screen-right on one side of the A–B line; clean canyon corridor framing.
- **Shots 2–4 (`4.6 s`, `7.2 s`, `9.2 s`, `favor` OTS, 50 mm) — `KEEP`:** All three honour the 180° line; verify foreground shoulder occupies `12–22%` of frame width and never occludes the speaker's near eye (*test:* `near_eye_occlusion_pct == 0%`).
- **Shot 5 (`11.4 s`, `two_shot`, 35 mm, `dist 2.7 m`) — `KEEP`:** Tighter two-shot cleanly stages L6, `shoulder_pat`, `high_five`, and the start of passing.
- **Shot 6 (`16.0 s`, `track_front` on Shadow, 50 mm, `dist 1.8 m`) — `CHANGE`:** Tighten `dist_m` from `1.8 m` to `1.35–1.45 m` (or 65 mm) so Shadow's face reaches `>= 35%` of frame height for the `cry_stream` hero close-up, keeping Dark visible small on screen-left walking away. *Test:* `shadow_face_height_pct >= 35.0%`, `dark_in_frame == true`.
- **Shot 7 (`21.5–25.0 s`, `wide_two_shot_rear`, 35 mm, `eye_height 1.5 m`) — `ADD`:** Static wide rear two-shot letting both characters walk apart into the canyon silence. *Test:* `duration_s >= 3.0`, `camera_move_cm == 0.0`, both backs to camera.

### Tears v2 & Everyday Capsules Check
- **Tears v2 (`close_stream`, `close_well`, `walk_stream`, `wide_gag`) — `KEEP`:** 36/36 checks pass; `close_well` → `cry_stream` overflow at `0.9 s` and Neco's ~`0.9 × eye_width` lower-lid band read unmistakably as cel anime tears. Minor **`CHANGE`:** in `walk_stream`, clamp horizontal cheek meander to `<= 0.06 × eye_width` during head bob so streams stay anchored cleanly on the cheek plane (*test:* `skin_offset_mm <= 2.0`).
- **Everyday capsules (`sit_at_desk`, `walk_pause`, `hold_forearm`, `kneel_hold` + cel skinned sheets) — `KEEP`:** Clean law-clear (`0` codes) contacts and planted gait. **`ADD`:** toe-bend articulation on `kneel_hold` rear feet so kneeling silhouettes look natural in skinned cel renders (*test:* `rear_toe_pitch_deg in [45, 75]`, `FLOOR-01 == 0`).

---

## (b) Missing Reusable Drama Components & Contact Rules

For quiet anime drama and the winning script (*Thirty Days' Notice*) to run purely on reusable engine components:
1. **`hug`** — Two participants approach along a clear front-offset lane (`>= 15 cm` shoulder offset so heads don't collide); `contacts`: A palms on B upper-back (`press <= 1.0 cm`), B palms on A upper-back (`press <= 1.0 cm`), chest-to-chest declared contact pair (`max_gap_cm <= 2.0`, `no_overlap: true`, torso penetration `== 0`); `hold_s >= 1.5`.
2. **`hold_hands`** — Side-by-side or facing; A fingers/palm wrap B palm/fingers at one shared wrist-midline point (`type: grip`, `max_gap_cm <= 0.5`, `no_overlap: true`, `REACH-01 == 0`).
3. **`kiss`** — Non-explicit adult forehead-or-lip contact; approach along head-yaw offset (`±12°` nose clearance so noses never intersect), lip/forehead contact `max_gap_cm <= 0.3`, `penetration_cm == 0.0`, `hold_s in [0.8, 1.8]`.
4. **`kneel_fall`** — Controlled emotional drop from standing to both knees on floor/ground; knee capsules contact floor with `FLOOR-01 == 0`, `impact_vel_mps <= 0.9`, hands rest on thighs (`type: rest`, `max_gap_cm <= 0.5`), trunk pitch `+15°–25°`.
5. **`look_back` / `head_turn_hold`** — Layered on `slow_walk` or `walk_pause`: torso pauses or slows `50%`, neck yaw `45°–75°` toward partner, eye-line lock `>= 0.8 s`, no neck-twist violation (`SELF-01 == 0`).
6. **`lean_wall` / `sit_bench_or_floor`** — Back/shoulder capsule resting against tagged `lean` wall (`press <= 1.0 cm`) or pelvis/thighs on tagged `seat_top` / floor (`GROUND-01 == 0`).

---

## (c) Drama Sets Plan & Draft Palette Review (`classroom`, `courtyard`, `gym`)

All three CPU sets pass gates G1–G5 cleanly and match DBS unlined painted-background construction (warm morning key, cool blue-lavender shadows).
- **Classroom (`8 × 10 × 3 m`) — `KEEP` scale & 4×5 desk grid:** Window-left morning key (`elev 47°`, `~24°` off window normal) casts crisp diagonal golden sun patches across the wood floor. **`ADD`:** chalk tray + eraser on the blackboard ledge and a simple wall clock above the board so the front wall immediately reads as an anime schoolroom. *Palette:* Keep all 17 draft region IDs; brighten `sunlit_floor` (`#F6D9A0` → `#F8DC9F`) and cool `wall`/`ceiling` shadows slightly toward lavender-grey for stronger DBS warm/cool split.
- **Courtyard (`22 × 16 m`) — `KEEP` scale, facade, benches, tree & planters:** South-east morning key lights the cream 3-story facade and throws crisp cool tree shadows onto the tan paving. **`ADD`:** visible clock hands/ticks on the roofline clock (region 7) and painted cumulus clouds in the cyan sky dome (region 11). *Palette:* Keep all 16 draft region IDs; deepen `foliage` shadow (`#3F6E4A` → `#386246`) and warm `paving` lit tone so the sunlit stone pops against the cool cast shadow.
- **Gym (`30 × 18 × 8 m`) — `KEEP` scale, court lines, hoops & 4-row bleachers:** High `-Y` clerestory windows cast dramatic long morning light shafts and floor rectangles across the honey-oak court. **`ADD`:** subtle backboard shooter's square and net detail on the hoop (regions 13–14). *Palette:* Keep all 17 draft region IDs; warm `gym_floor` lit tone slightly toward golden oak and keep `wall_pad` cobalt blue (`#3E7FB6`) crisp as the cool anchor.

---

## Delivered Target Files (Programmatic Counts)
- **`grok/targets/drama/` (9 files):**
  - `farewell_kf_01.png` .. `farewell_kf_06.png` (6 × 1920×1080 DBS target keyframes, on-model Dark & Shadow, ≤ 1 MB each)
  - `farewell_kf_spec.json` (measured screen x %, height %, camera height/angle/lens, eye-lines, contact points)
  - `tears_target_sheet.png` (1920×1080 3×2 grid: `cry_stream`, `cry_well`, `cry_gag` × front & three-quarter, amber eyes preserved)
  - `tears_target_spec.json` (measured lid / 30% / chin width ratios + cel palette)
- **`grok/targets/drama_sets/` (9 files total — 3 per set):**
  - `classroom/{target.png, region_ids.png, spec.json}` (1920×1080, 17 draft region IDs preserved)
  - `courtyard/{target.png, region_ids.png, spec.json}` (1920×1080, 16 draft region IDs preserved)
  - `gym/{target.png, region_ids.png, spec.json}` (1920×1080, 17 draft region IDs preserved)

FINAL
