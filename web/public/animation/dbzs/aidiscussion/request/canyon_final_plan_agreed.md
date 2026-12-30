# canyon_dbz_v1 r7: AGREED final plan (Grok + ChatGPT + Claude + orchestrator), 2026-12-29

**Status:** final. It replaces section c (criteria) and section e (known gaps) of scene-builder's `FINAL_PASS_PLAN.md`. Sections a (state), b (changes b1–b4) and the build order stay as written, with the additions below.
**Sources:** Round A (Grok v9, ChatGPT v11), Round B (Grok v12, ChatGPT v12, all FINAL), reconciled in `final_reconcile_v12.md`; the orchestrator's decision under Neco's 18:45 instruction.

## 0. The rule that governs this pass (orchestrator, under Neco: "our last canyon attempt before we go back onto the characters")
- Scene-builder builds **ONCE**. r7 is then **frozen whatever the result**. There's no second build now.
- The gates below are the **measurement standard**. Every failing gate is listed in the freeze note as an **open canyon item, with numbers**, for a later canyon overlay round if Neco reopens the canyon.
- "BLOCKING" below therefore means: **reported as a blocking open item in the freeze note**. It doesn't trigger a rebuild.

## 1. Prerequisites (before the build)
- **P1. Measurement spec, pinned and versioned:** script versions and every parameter: semantic-mask method, colour conversion, fixed exposure, filtering, edge thresholds (Sobel/Canny), 864 px and 432 px scales, histogram normalisation (unsigned 0–180°, 18 bins, distance = ½Σ(p−q)²/(p+q+ε)), structural-chain extraction, annotation sources. Target and render are processed identically. Every gate record names the spec version and the asset/render revision.
- **P2. Reproducibility check:** with the pinned spec, reproduce Grok's v9 orientation numbers for the 1837 sheet within tolerance (vertical share ±0.05 per angle; Grok: target wide .737, mid .477, low .577, high .564, close_rock .354, crash_mesa .596; 1837: wide .393, mid .590, low .697, high .581, close_rock .423, crash_mesa .394). If they can't be reproduced, document why (the mask or threshold difference) and pin the agreed definition before building.
- **P3. Annotated target masks:** lit rock, shadow rock, blue sky, haze and sand on the 6 Grok canyon targets (from v13: Grok's lossless id PNGs, ChatGPT's polygons). Validation ≤5 % mislabelled pixels.
- **P4. Overlay marks (v13)** for M1 (cleft/value masks) and M2 (boulder seams), authored once on the asset.

## 2. Gates (per angle unless noted; all six angles unless noted)
| ID | Gate |
|---|---|
| C1 | Lit rock CIEDE2000 ≤5.0 on EVERY angle; no ≤8 exception. Labels: render = normal + light-visibility passes; target = annotated masks; ≤5 % misclassification both sides; near and far reported separately. Lit rock <5 % of rock pixels → UNASSESSABLE → add a diagnostic view of the same asset under the unchanged sun; still unassessable = blocking open item (never PASS). |
| C2 | Shadow rock dE ≤5.0, and shadow-region 10th-percentile L* within ±5 of the target. |
| C3 | Blue sky and horizon haze with ANNOTATED masks (position may only seed them), each dE ≤5.0, clouds excluded on both sides. Checked on every view where target sky ≥1 % of the frame, including close_rock (17.4 %) and crash_mesa (8.2 %). |
| C4 | Lit share ±8 points (measured, near/far separately); ≥70 % of major clefts carry a continuous shadow over ≥60 % of formation height. |
| C5 | Edge density within ±30 % of the target at 864 px AND at 432 px. |
| C6 | Counts only when C5 passes on the same angle. Vertical share ±0.10, histogram distance ≤0.15; horizontal-edge share ≤ target +0.08 (WIDE, LOW, CRASH_MESA); close_rock vertical share ≤0.50. |
| C6s | STRUCTURAL: each hero wall/mesa shows 3–8 broad cleft/buttress chains ≥60 % of projected height, median ≤25° from projected world-up, in ≥2 sheet views including WIDE or MID. Fine cracks and silhouettes are excluded. No target-count matching. CLOSE_ROCK: 4–5 dominant crown-to-base clefts with ≥60 % lobe-height continuity. |
| C7 | WIDE: wall-only occupancy (boulders and pillars excluded) 56.9–76.9 %; sky opening (blue + cloud + pale horizon) 0–17.0 %. |
| C8 | Hero test per formation (D12): 3–8 features, amplitude ≥10 % of local radius, height ≥60 %; spacing ≥25° (mesas) or ≥12 % of wall width (walls); ≤2 ledge bands spanning >50 % of width; ≥60 % uninterrupted height. |
| C9 | Per formation (not scene totals): 3–8 qualifying features visible in ≥2 sheet views (≤300 m, ≥30 px). |
| C10 | Full D10 on the smash clip:<br>- 1 flash × 2 frames; ring 3–4 frames; band ≥ max(4 px, 4 % of diameter);<br>- 0 ring pixels over the fighter's torso outside the contact disk (8 px dilation); fighter never behind the ring;<br>- ≥3 fragment classes with ≥3 fragments each, ≥10:1 area ratio;<br>- ≥6 dust silhouettes; dust drop ≤15 % of the local peak per frame and ≤15 % of peak per drawing; final alpha 0;<br>- **0 production proxy pixels**; 0 FX/debris changes inside a held drawing. |
| C11 | Zero AI on rendered frames (provenance record); 0 enabled standing-scenery outline passes; seams: L* >30, a* >10, hue within ±15° of the surrounding rock, final graded seam dE ≤5 to an authored warm-brown swatch; 0 unintended continuous outline contours in a fixed 12-view orbit. |
| R6 | No silent `default.json` fallback (a missing target = failure); octave blend: seam contrast changes ≤5 % per drawing, 0 discontinuous octave switches on tracked surfaces (excluding disocclusions). |
| R9 | Overlay marks authored on the ASSET (never frame patches): ≥90 % of marks AND 100 % of marks needed for C6s/C4-clefts/close_rock continuity; each verified in an independent view; omitted mark IDs listed. |
| D12+ | Far-rock mean luminance ≥1.10× mid-rock at fixed exposure; 0 ground-detail instances inside the combat clearance; fracture assets rebuilt from the final source meshes (0 revision mismatches); 0 unintended penetrations on any exposure. |

## 3. Assumptions after review (checked against the result)
- **A1:** Targets define style, palette, texture and shadow character per angle. D12 (C7–C9 + D12+) governs composition. Framing isn't copied.
- **A2:** Grok targets supersede the old style reference. **r4 stays the accepted render save point.** No silent fallback.
- **A3:** Same mask rule both sides (annotated target masks); ≤5 % mislabel.
- **A4:** The sun stays fixed (azimuth 152°, elevation 28°). Camera aims are chosen and then validated per view on layout AND tone; aim is not a lighting correction.
- **A5:** World-fixed octaves; the pop test is in R6.
- **A6:** Edge statistics compare busyness and direction only together with C5 and C6s.
- **A7:** Every gate is re-run after the re-aims; nothing is carried from 1837.
- **A8:** The interpolated aims are starting guesses; the measured result is what counts.
- **A9:** Seam darkness is judged by C11's measured tests, not by the 0.42 multiplier.
- **A10:** GPU time is operational; acceptance is only from measured logs, with 100 % of outputs and checks completed.

## 4. Freeze note (required content)
- Per-gate table per angle: value, threshold, PASS / FAIL / UNASSESSABLE.
- The spec version and render revision.
- Overlay coverage with the omitted mark IDs.
- The A1–A10 check.
- Every FAIL listed as an open canyon item, with numbers.
- r7 frozen regardless (Neco's rule). r4 stays the accepted render save point unless Neco accepts r7.
