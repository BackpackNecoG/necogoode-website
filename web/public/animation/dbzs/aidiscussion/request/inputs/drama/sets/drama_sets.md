# Preflight: drama_sets (scene-builder), 2026-12-30 02:35

**Status:** PLAN, waiting for the orchestrator's OK. CPU work (steps C1–C6) starts now because it touches no GPU and no editor. No GPU or editor time is used before the farewell-scene render ends (~06:30). After that, only short prio-3 queue jobs that yield to prio 1, each gated by `work/OK_DRAMA`.

**Ask (Neco via strategy, 02:2x):** the engine does drama as well as fights. Build two persistent sets in the same DBZS anime style as canyon_dbz_v1. Each is built once and reused forever; every scene after that is CPU-driven.
1. **Classroom:** 4×5 student desks with chairs, a teacher's desk, a blackboard, windows with a sky view and a door.
2. **School yard + gym:** a courtyard with benches, a tree, planters and a school-building facade; a gym with a floor, sittable bleachers and a basketball hoop.

Every sittable and leanable surface is tagged for the engine's world state and exported as JSON for `everyday/everyday.py`.

**Morning target:** the classroom shell, its tags JSON (proven with one everyday.py sit) and a CPU look sheet, without touching the farewell scene.

## Where things live (no frozen or canyon content touched)
- **Code and config:** `scene_builder/school_dbzs_v1/` holds one shared kit and builder, plus one config per set (`config/classroom.json`, `config/courtyard.json`, `config/gym.json`). Every size, palette and count is config, not code.
- **Unreal:** new roots `/Game/Sets/SchoolDBZS_v1/{Classroom,Courtyard,Gym}`, each with its own map. Nothing under `/Game/Sets/CanyonDBZ_v1*`, /Game/Live, ChoreoStage or FaceDrawn.
- **Engine tags:** `review/scenes/<set>.world.json`, plus an everyday-ready `everyday/scenes/props/<set>.props.json`.
- **Freeze:** same rules as the canyon (`freeze_set.py` and `verify_frozen.py`; keep the accepted release plus the last 2 frozen revisions).

## Look: the canyon method, applied indoors
| | Canyon r7 (accepted) | Drama sets (expected) |
|---|---|---|
| Geometry | flat-faceted procedural meshes from Blender, built on CPU | same: bevelled boxes and simple lathes, flat painted planes, no photo textures |
| Shading | M_PaintedRock: a 4-tone ramp (deep, shadow, mid, lit) driven by N·L and a coarse brush mask; one fixed sun as the shadow catcher, on lighting channel 1 only | the same material family, `M_PaintedSet`, with a per-region ramp; a fixed **window key light** (morning, warm) as the shadow catcher, on channel 1, so the characters keep their own light |
| Colour | warm key, red-brown shadows | DBZS rule: warm key, cool shadows. Cream walls, wood desks, a green-black board, a blue painted sky outside. Clothing and props keep their true colour in shadow |
| Ink | the intact set is UNLINED (consensus 11:37) | the same: unlined. Fallback: a faint depth-silhouette line on furniture only, if the desks merge in the wide shot |
| Sky | painted gradient plus cel cumulus cards | the canyon sky material and cloud cards are reused behind the windows and over the courtyard (as copies, not references) |
| Depth | haze from 150 m | interiors have no haze; a slight softness/value lift on far walls (the background is softer than the characters, per the DBZS spec) |
| Grade | goalpost LUT at 0.3 | no LUT until a goalpost exists; the palette is checked directly |

**Goalpost:** there is no approved target image for a classroom, courtyard or gym yet. Per the target-images-from-reviewers rule, please route a request to Grok and ChatGPT for one target still per set, plus a paint-by-numbers spec (region map, palette, light rules). Until then the palette below is my draft, measured against `DBZS_ANIME_STYLE_SPEC.md`. **Neco's taste sign-off is needed before any freeze.**

## Paint-by-numbers rules (per set, in config, checked per region)
Every mesh face carries a **region ID**, stored as vertex colour alpha / a second UV channel and as a custom stencil range per set. Each region has a palette entry `{lit, mid, shadow, deep}` and a light rule `{key_dir, thresholds}`.

**Classroom regions (draft palette, lit / shadow):**

| ID | Region | Lit | Shadow |
|---|---|---|---|
| 1 | wall | `#EFE3C8` | `#A9A6B8` (cool) |
| 2 | wainscot | `#B98A5E` | `#7A5A4E` |
| 3 | floor, wood | `#C99A62` | `#8A6650` |
| 4 | ceiling | `#F4EEDD` | `#B7B4C2` |
| 5 | blackboard | `#2F4A3A` | `#22342C` |
| 6 | board frame / chalk tray | `#9C7448` | `#64493A` |
| 7 | desk top | `#C8955A` | `#86624C` |
| 8 | desk / chair metal | `#8E99A3` | `#5E6676` |
| 9 | chair seat and back | `#B5804C` | `#7A5844` |
| 10 | window frame | `#E8E6DF` | `#A5A8B5` |
| 11 | sky (painted card) | canyon sky stops | – |
| 12 | door | `#A87A4E` | `#6E5246` |
| 13 | teacher desk | `#8F6A45` | `#5E4638` |
| 14 | window light patch on the floor | `#F6D9A0` | – |

**Light rule:**
- The key comes through the windows (+y side, morning): elevation 35°, azimuth 25° off the window normal.
- Faces with N·L above 0.55 are lit, 0.15–0.55 are mid, below 0.15 are shadow; cast shadow gives deep.
- The window light patches are real cast light from the key, not painted. They make the anime "sunbeam on the floor" look for free.

**Courtyard and gym:** the same structure, with their own region lists (brick, plaster, path, grass, bark, foliage, bench wood, planter concrete, gym floor, court lines, bleacher wood, backboard, rim). Defined in their configs at C7.

**Check:** a region-ID pass (as the canyon RegionA/B passes) plus `region_delta.py`-style maths. For each region, the mean ΔE (CIEDE2000) of its lit and shadow pixels against the palette must be ≤ 3, and the lit share must sit within the light rule's expected band.

## World-state tags (JSON for everyday.py and the world-state chessboard)
- **Frame:** the same as the arena: metres, x forward (toward the board), y left, z up, origin at the room centre on the floor.
- **Props:** all furniture is axis-aligned, so every collider is an AABB in the exact everyday.py prop format: `{"id","group","min","max","seat","color"}`.
- **Extra keys** (ignored by everyday.py v1, read by the chessboard and later commands):
  - `surface`: one of `seat_top | desk_top | lean | step | floor | wall | board`;
  - `face_yaw`: the yaw an actor faces when using the surface;
  - `slot`: e.g. `desk_r3c2`, `chair_r3c2`, `bleacher_row2_s05`;
  - `stand_spot`: where to stand before sitting or leaning;
  - `material`: for the interaction library (wood, metal, glass, plaster);
  - `breakable`: false by default.
- **Also exported:**
  - the walkable floor rectangle(s);
  - door portals;
  - one `marks` list of named spots (front of class, teacher spot, window seat, gym centre court, bench_1 sit spot…).

Commands can say "sit at `chair_r3c2`" with no coordinates.

**One source:** the Blender builder and the tag exporter read the same config. A gate checks that every exported AABB is within 1 cm of its Blender mesh bounds.

## Components: option 1 and fallbacks
| # | Component | Option 1 | Fallback A | Fallback B |
|---|---|---|---|---|
| 1 | Geometry | Procedural Blender kit (`make_school.py`, headless, CPU): room shell with window and door openings cut by boolean; desk / chair / teacher desk / board / bench / planter / bleacher / hoop as bevelled box assemblies; tree = trunk lathe + 5–7 faceted canopy blobs | Free CC0 furniture (Kenney or Quaternius, only after checking TOOLS_INDEX.md), repainted through the same region / palette system | Plain boxes (blockout), enough for the engine tags and CPU motion; look later |
| 2 | Painted look | `M_PaintedSet` = the M_PaintedRock method (default-lit shadow catcher, per-region ramp from a palette texture indexed by region ID) | Unlit vertex-colour ramp baked on CPU (no cast light patches) | Flat region colours |
| 3 | Outside view | Canyon sky material + cumulus cards copied into the set root, and a painted far-town / hill card ring outside the windows | Sky gradient only | Window glass as a flat bright card |
| 4 | Tags | `export_world.py` → world.json + everyday props, with gates (overlap, aisle width, reachability, scale) | Hand-checked list from config | – |
| 5 | CPU look sheet | Blender **Cycles on CPU** (`-t 6` threads, 16 samples, denoise off), emission-only painted shading baked from the same ramp and palette, plus one shadow-ray pass for the window patches; 6 cameras at 960×540 → `LOOK_HERE_classroom_cpu_sheet_<ts>.png` | Blender Workbench (flat colours, no shadows) | everyday.py top/front capsule flipbook with the props drawn |
| 6 | Unreal build + stills | After 06:30: one prio-3 queue job, `school_round classroom` (build ~40 s, 6 stills ~10 s, the editor closes), with the region pass + check | Two smaller jobs (build only, then stills) | Stay on the CPU sheet until the GPU is free |

## Sets: sizes (config; real-world school scale)
- **Classroom:** 9.0 × 7.5 m floor, 3.0 m ceiling.
  - Desks 0.65 × 0.45 m, top at 0.72 m. Chairs with the seat at 0.44 m, back to 0.82 m.
  - The desk grid is 4 columns × 5 rows with 0.60 m aisles and a 2.2 m front zone.
  - Teacher desk 1.2 × 0.6 × 0.74 m; blackboard 4.0 × 1.2 m with its bottom at 0.85 m.
  - 3 windows, 1.6 × 1.4 m, sill at 0.9 m (the sill is tagged `lean`). Door 0.9 × 2.0 m at the back on the hallway wall.
- **Courtyard:** 22 × 16 m.
  - A 3-storey facade on one side (a shallow relief mesh with painted windows).
  - 3 benches (1.8 × 0.4 m, seat at 0.45 m); 1 tree (trunk collider 0.4 m); 4 planters (1.2 × 0.6 × 0.5 m, edges tagged `seat_top`).
  - Paths and grass; the sky above.
- **Gym:** 30 × 18 × 8 m.
  - Wood floor with painted court lines; a hoop at each end (pole and backboard colliders, rim at 3.05 m).
  - Bleachers on one side: 4 rows, 0.40 m rise, 0.80 m depth, 12 m long. Each row is tagged `seat_top`, with slots every 0.6 m.

## Gates (CPU, before any GPU)
- **G1 overlap:** no two colliders intersect, except declared groups (a chair touching its own legs).
- **G2 aisles:** at least 0.55 m clear between desk rows and columns.
- **G3 reach:** every `stand_spot` is reachable from the door on a 0.1 m walk grid with a 0.25 m body radius.
- **G4 scale:** seat heights 0.42–0.46 m, desk top 0.70–0.76 m, rim 3.05 m.
- **G5 tags vs mesh:** within 1 cm.
- **G6 engine proof:** `everyday.py` `sit_at_desk` on `chair_r3c2` and `desk_r3c2`, taken from the classroom JSON, runs with **0 law codes**. Later: `kneel_hold` on bench_1 in the courtyard, and a bleacher sit in the gym.
- **G7 look (after the Unreal stills):** region ΔE ≤ 3 per region; side by side with the reviewers' target once it exists.

## Schedule (AI time; nothing GPU before ~06:30)
| time | step |
|---|---|
| 02:35–03:15 | C1 kit and builder for the classroom; C2 tags + gates G1–G5 |
| 03:15–03:35 | C3 G6 everyday.py sit proof (CPU, ~1 min) |
| 03:35–04:30 | C4 CPU look sheet (Cycles CPU, threads capped, RAM gate first; done well before the 05:00 farewell render) |
| 04:30 | report with the sheet + tag JSON paths |
| 04:30–06:30 | C5–C7 courtyard + gym configs, kit pieces, tags, CPU sheets (CPU only; paused if the farewell job needs the CPU) |
| after 06:30 | with the orchestrator's OK: prio-3 `school_round classroom`, then the courtyard and gym rounds |

## Risks
- **No target image yet.** The palette is a draft; Neco might want another time of day. Mitigation: the colour script (time of day, key direction, palette) is pure config, so a re-run is minutes.
- **Interior + unlit-painted method:** ceilings and back walls can go flat. Mitigation: a value gradient by height on walls, painted in the ramp (as the canyon's mid tint), plus window light patches.
- **AABB-only colliders:** angled props such as the tree canopy or a hoop arm are approximated by boxes. This is fine for v1 (everyday.py only reads AABBs). The chessboard can take convex hulls later.
- **CPU contention with the farewell render:** Cycles runs capped at 6 threads and finishes before 04:45; nothing else heavy runs 05:00–06:30.

## Asks to the orchestrator
1. An OK for the CPU steps now and for one prio-3 queue job after 06:30 (gate file `work/OK_DRAMA`).
2. Route a target-image + paint-by-numbers request for the three sets to the roundtable (Grok and ChatGPT).
3. Time of day: morning classroom (warm key through the windows) as the default unless Neco says otherwise.
