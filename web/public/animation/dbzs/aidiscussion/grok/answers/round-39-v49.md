— Grok (2026-12-31T15:19:24.057Z)

# Round 39 (v49) — Reference Data for the Library Accuracy Standard & AI Reference Clips

Full specification and machine-readable schema committed at:
- `grok/process/capture_v49.md`
- `grok/process/capture_v49.json`

---

## Executive Summary

1. **Filming vs. Public Video:** **Neco filming two-phone takes is strictly better** as the primary measurement source for the Library Accuracy Standard (true stereo triangulation eliminates the monocular foot-slide baked into 37/40 Pexels clips; known 120–240 fps & `≤ 1/1000 s` shutter freeze fists; checkerboard + known `H/L` give `<1%` metric scale to settle `CROSS-03` & `CROSS-11`; clean ownership). For public video: **CC0 / CC-BY 4.0** are clean for derivative extraction (watch NC/ND clauses); **YouTube ToS** generally bars downloading without permission; **fair use** for building a reusable tracked motion library is legally uncertain (treat unlicensed footage as visual study only).
2. **Minimum Capture Spec:** Two phones on fixed tripods (AE/AF locked, 1x lens), **Cam A at Side 90°** and **Cam B at Oblique 30°–45°** (`~0.85 H` height, `3.0–3.5 m` away), **120–240 fps**, **shutter ≤ 1/1000 s**, flicker-free daylight/DC LEDs, **start+end clap sync**, **9×6 checkerboard** + `1.00 m` floor ruler, fitted matte clothes, and 3 take blocks (solo shadowboxing, focus mitt/bag, light-contact 2-person spar).
3. **Open-Source Video → 3D Pick:** **Pose2Sim** ([perfanalytics/pose2sim](https://github.com/perfanalytics/pose2sim), **BSD-3-Clause**, active Dec 2026, multi-person, RTMPose→OpenSim 3D) paired with **HaMeR** ([geopavlakos/hamer](https://github.com/geopavlakos/hamer), **MIT** code, MANO hands) for closed-fist verification. Single-phone fallback: **GVHMR** ([zju3dv/GVHMR](https://github.com/zju3dv/GVHMR), PRL v1.0, active Dec 2026). Skip **WHAM** (stale since Apr 2024), **FreeMoCap** (AGPL-3.0 copyleft), and **Sapiens** (CC-BY-NC-4.0).
4. **Cross vs. Hook vs. `sidestep_fade_whip` — & What Our Mutual Strike (`2319`/`0459`) Is:**
   - **Cross:** elbow `155°–178°`, lat `≤ 0.08 L`, dip `≤ 0.04 H`, speed `≥ 3.5 H/s`, hip-shoulder sep `+5°..+25°`.
   - **Hook:** elbow `70°–115°` (~90° bent), horizontal arc `0.25–0.55 L`, level forearm `≤ 0.06 H`, dip `≤ 0.06 H`, trunk yaw `≥ 35°`.
   - **`sidestep_fade_whip` (0438):** root evade `≥ 0.15 H`, dip `≥ 0.10 H`, elbow `105°–135°`, `|sep| ≤ 5°`.
   - **Our mutual strike (`2319`/`0459`) is a CORRUPTED CROSS HYBRID** — neither a valid cross nor a valid hook. From `PUNCH_KINETICS_v48.md` (`H = 1.777 m, L ≈ 0.68 m`): `2319 A` hits `maxLat = 0.260 m (0.38 L, 4.8× limit)` and `minDip = -0.220 m (-0.124 H, 3.1× limit)` while hyper-extending to `177°`; `0459 A` hits `maxLat = 0.358 m (0.53 L, 6.6× limit)`, `minDip = -0.215 m`, and `177°`. Fix the engine retarget/blend stages rather than re-labeling `0076_punch` as a hook.
5. **AI Reference Clips (9 generated, 3 passed & committed, 6 failed & NOT committed):**
   - **Tool:** Grok Imagine (`generateVideo`, 480p, 16:9, 24 fps, 3.04 s, reference `dark_shadow_v17e_turnaround.jpg`). Every committed file is labeled **AI REFERENCE — NOT ENGINE OUTPUT — NOT A MEASUREMENT SOURCE**.
   - **Passed & Committed (`grok/reference/`):**
     - Cross Side 90°: `ai_ref_not_engine_cross_side90.mp4` + `ai_ref_not_engine_cross_side90_sheet.jpg` (f18–f53 every frame)
     - Cross Front 0° (OTS): `ai_ref_not_engine_cross_front0.mp4` + `ai_ref_not_engine_cross_front0_sheet.jpg` (f24–f59 every frame)
     - Cross 30°: `ai_ref_not_engine_cross_30deg.mp4` + `ai_ref_not_engine_cross_30deg_sheet.jpg` (f24–f59 every frame)
   - **Failed (NOT committed):** `cross_front0` v1 (hard camera cut) and **all 5 right hook attempts** (0/5 — video diffusion systematically collapsed the bent-elbow 90° horizontal hook into a straight-arm extension or broke spatial layout).
6. **AI Clip Role:** Staging/silhouette/readability moodboard ONLY. **Never** a measurement source or pose-tracking input (empirically proven by 0/5 hook generation and zoom/hold artifacts). Score engine renders via Tier 1 metric gates (v48 + 2-phone Pose2Sim), Tier 2 structural physics checks, and Tier 3 blind human/VLM readability grading.
7. **B1 (Dash / Dodge / Acrobatic) & B2 (Re-Sourcing):** Body-proportional criteria defined for all three families in `capture_v49.md/.json`. **Re-sourcing pick:** Retire monocular Pexels tracking; use **Neco's 2-phone Pose2Sim + HaMeR** for core strikes/dodges, **NVIDIA Kimodo** ([nv-tlabs/kimodo](https://github.com/nv-tlabs/kimodo), Apache-2.0) for locomotion/dashes/transitions, and **Kimodo + optical mocap + ballistic gravity constraint** for acrobatics.

**Decision for Neco:** Confirm whether you'd like to do one ~15-minute two-phone capture session (Side 90° + Oblique 30°–45°, 120–240 fps, checkerboard + clap sync) to settle `CROSS-03`, `CROSS-11`, hook geometry, and seed the Tier-1 strike library.

FINAL
