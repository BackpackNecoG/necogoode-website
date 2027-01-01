# Video Inventory & Move-Library Gap Analysis (Owner Request — Clinch, Knee, Sweep, Throw & DBZ Clips)

**Scope:** Analyses all 4 v75 DBZ TV anime clips (`/workspace/aidiscussion-v75/deliver/`), the 2 new owner-request labelled DBZ clips (`/workspace/aidiscussion-clinch/deliver/`), and cross-checks the 7 v70 reference clips (`grok/reference/seg1_clip1..3`, `seg2_clip1..4`) against the engine move library found in `BackpackNecoG/necogoode-website`.

---

## 1. Engine Library Locations Found in `BackpackNecoG/necogoode-website`

| File in Repo | Role & Structure |
|---|---|
| `web/public/animation/dbzs/aidiscussion/request/inputs/code/20261231_1319/engine/runtime/block_registry.json` | **40-block runtime Lego registry** (`registry_version`, `body_parts`, `patches` [20 target patches], `blocks` dict keyed by block id with `adapter`, `status`, `owns`, `mode`, `outcomes`, `phrase`, `actors`, `params`, `nearest`, `aliases`, `note`). |
| `web/public/animation/dbzs/aidiscussion/request/inputs/code/20261231_1319/engine/runtime/beat_sheet_schema.json` | JSON Schema (`beat_sheet/1`) defining `scene`, `actors`, `beats`, `events`, `camera`, `pace`, `grade`, `fx`. |
| `web/public/animation/dbzs/aidiscussion/request/inputs/code/20261231_1319/engine/runtime/validate_beat_sheet.py` | Semantic validator checking registry membership, layer ownership, phrase cuts, dependencies, and pace totals. |
| `web/public/animation/dbzs/aidiscussion/request/inputs/code/20261231_1319/engine/runtime/adapters/strike.py` & `pose_solver/proto_strikes/strikegen.py` | Strike adapter & procedural strike generator. |
| `web/public/animation/dbzs/aidiscussion/grok/process/strikes_v50.json` | Kinematic strike specs for 8 strikes (`jab_lead`, `jab_rear`, `combo_jab_LRLRL`, `cross`, `hook_lead`, `uppercut_rear`, `overhand_rear`, `spinning_back_elbow`) in body-proportional `H` / `L` coordinates. |
| `web/public/animation/dbzs/aidiscussion/request/v68_action/content_lock.py.txt` | Layer-boundary content hash checker. |
| `web/public/animation/dbzs/aidiscussion/request/v73_r61/IMPULSE_PROPOSAL.md` | Documents `interactions/interaction_types.json` v2.2 (contact types + `consequence` family: `push`, `knock_down`, `launch`; `transfer` factors). |

### How Editing Works & `content_lock` Hash Impact
- The files under `request/inputs/code/20261231_1319/` are **review snapshots** in the website repo; the live engine files live on Neco's dev machine (`engine/runtime/block_registry.json`, `interactions/interaction_types.json`, `pose_solver/proto_strikes/`).
- **`content_lock.py` hashes ONLY beat-sheet JSON content** (`scene` minus `screen_frames`, `actors`, `beats`, `events`, `script` minus `camera`/`lighting`). Adding new blocks to `block_registry.json`, new contact types to `interaction_types.json`, or new specs to `strikes_v50.json` **does NOT alter any existing approved sheet's `content_lock` hash** (preserving Engine Law 3). Only authoring new beats in a sheet or editing an existing beat changes that sheet's hash.

---

## 2. Move & Transition Inventory Across All Clips

| Category | Moves Actually Shown | Clips Where Shown | Status in `block_registry.json` (40 blocks) |
|---|---|---|---|
| **Core punches** | Lead/rear jab, cross, lead hook, rear uppercut, 3–5 punch flurry | All v70, v75, and new clips | **PRESENT** (`punch.*`, `combo.jab_alternating_5_v1`) |
| **Clinch / Grapple** | Collar-tie + underhook clinch lock, leverage battle, explosive clinch break | New Clip 1 (f043–f175); accidental clinch in v75 `s1c1` (f164–f180) | **MISSING** (0 grapple/clinch blocks!) |
| **Knee strikes** | Rising body knee from clinch, jumping/flying knee chamber | New Clip 1 (f103–f137); New Clip 2 (f156 chamber) | **MISSING** (0 knee blocks!) |
| **Close-range elbow** | Clinch-break short elbow counter (scripted), spinning back elbow | Scripted in Clip 1; `strike.elbow.spinning_back_v1` in registry | **PARTIAL** (spinning elbow is `status: spec`; no short clinch elbow) |
| **Kicks** | Front push kick, **360° spinning back kick**, **low ankle sweep**, **flying jump kick** | v70/v75 push kick; New Clip 1 (f192 spinning back kick); New Clip 2 (f048 sweep, f168–f180 flying kick) | **PARTIAL** (front push / round / side exist; **spinning back, low sweep, flying jump kick MISSING**) |
| **Throws & Ground** | **Leap-over sweep evasion**, **collar-grab whirlpool hip throw**, supine slam, **engaged scramble-up / kip-up** | New Clip 2 (f062–f149); seg6 prompt kip-up | **MISSING** (`react.get_up_v1` & `react.knockdown_airborne_back_v1` are `status: missing`; **no throw, no leap-over, no kip-up/scramble-up**) |
| **Guards & Clashes** | High/low forearm block, **two-arm braced cross-guard block**, fist-to-fist clash, simultaneous double cross | All clips; braced block in New Clip 2 (f168–f180); clash in v75 `s1c1` | **PARTIAL** (`pair.clash_fist_v1` is `status: missing`; **no braced two-arm guard block**) |
| **Aerial / Flight** | Leap to height, midair hover exchange, midair push kick | v70 `seg2_clip2`, v75 `seg2_anime_clip1` | **MISSING** from 40-block snapshot (no `air.flight_v1` / midair strike variants) |
| **Short Pop Reaction** | Small 0.15–0.28 H airborne hop-back on heavy hits | v73 P28b cross-body sweep (16/60 fails) | **MISSING** (no `react.pop_hop_v1`) |
| **Footwork & Transitions** | Circling, shuffles, sidesteps, step-backs, recoil steps, side swaps | v70/v75/New clips | **PARTIAL** (runtime uses `footwork.circle_v2` etc. not yet reflected in the 13:19 snapshot) |

---

## 3. Proposed Additions & Updates (Staged in `grok/library_proposals/`)

All numbers are body-proportional (`H`, limb length `L`, phase fractions) and labelled **[HYPOTHESIS]** until measured on valid compiles:

1. **`grok/library_proposals/block_registry_additions.json`**:
   - **2 new target patches:** `collar_neck` (for collar ties/throws), `ankle` (for low sweeps).
   - **13 new Lego blocks** in exact `block_registry.json` format:
     - `pair.clinch_collar_tie_v1` (2-actor persistent grapple, `outcomes: ["attach"]`)
     - `pair.clinch_break_v1` (2-actor release + shove break, `outcomes: ["release"]`)
     - `strike.knee.clinch_body_v1` (rising knee from clinch to `stomach`/`solar_plexus`, `cancel_phase: 0.55`)
     - `strike.knee.flying_v1` (airborne flying knee to `sternum`/`jaw`, `cancel_phase: 0.50`)
     - `strike.elbow.short_counter_v1` (close-range clinch-break elbow, `cancel_phase: 0.45`)
     - `kick.spinning_back_v1` (360° spinning back kick, non-default facing band `120–180°` per v74, `cancel_phase: 0.65`)
     - `kick.flying_jump_v1` (airborne flying jump kick, `cancel_phase: 0.50`)
     - `kick.sweep_low_v1` (crouching low sweep targeting `ankle`, `cancel_phase: 0.60`)
     - `dodge.leap_over_sweep_v1` (vertical hop clearing low sweep, apex `≥ 0.25 H`)
     - `pair.throw_hip_v1` (2-actor collar/hip throw -> airborne knockdown, `outcomes: ["throw_release"]`)
     - `react.scramble_up_v1` & `react.kip_up_v1` (engaged ground recovery keeping chest facing opponent)
     - `guard.block_braced_v1` (two-arm braced guard block using P19's `transfer_braced: 0.75–0.85`)
     - `react.pop_hop_v1` (short `0.10–0.28 H` hop-back reaction resolving v73 P28b's 16/60 launch-floor fails)
   - **3 updates to existing entries:** add `cancel_phase`, `weight_dir`, and `orientation` fields to `kick.front_push_v1`, `strike.elbow.spinning_back_v1` (`120–180°`), and `react.get_up_v1` (engaged-facing requirement).
2. **`grok/library_proposals/strikes_v51_additions.json`**: Exact `strikes_v50.json` kinematic format for `knee_clinch_body`, `knee_flying`, `kick_spinning_back`, and `kick_sweep_low`.
3. **`grok/library_proposals/interaction_types_additions.json`**: Exact `interaction_types.json` v2.2 additions for `clinch_attach`, `clinch_release`, `throw_release`, and `sweep_trip`, keeping every grapple/throw inside **Engine Law 2's single contact path**.
