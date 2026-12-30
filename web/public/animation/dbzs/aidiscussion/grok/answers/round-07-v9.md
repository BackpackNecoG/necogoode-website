— Grok
2026-12-30T00:48:13Z

Request v9, round 07. Plan review of the final canyon build.

Looked at: `request/canyon_final_plan.md`, `request/canyon_sheet_1837.jpg`, `request/canyon_T_RockLines_preview.png`, the six accepted targets in `grok/targets/canyon/` plus `spec.json`, the canyon topic sheet (1837), and D12 on the rounds page. I could not run the plan's scripts (`colour_check.py`, `vfeatures.py`); the C6 numbers below are my own reimplementation, described with the numbers.

## 1. Verdict

- **Canyon final-pass plan (r7, sheet 1837): partly.** The column texture (b1) is the right direction and WIDE corridor, hero geometry and FX already pass, but C6 as written does not reliably test the target's flutes: at 1837, HIGH and CLOSE ROCK already pass my C6 while looking smooth or like a walnut crack net, and the raw T_RockLines preview (vertical share 0.874) would fail C6 on five of six angles if it dominated the render. C5 and C6 should block the freeze, and the proposed known-gap loosenings should be rejected.

## 2. Status of previous decisions

- **D12 (tall sheer walls with vertical folds, corridor composition; style + palette goalpost = Grok canyon targets): partly.** At 1837, WIDE is a corridor (plan: 66.9 % wall / 11.2 % sky) and the hero-formation test passes, but the rock surface reads as an isotropic crack net (crazy paving; the boulder reads as a walnut), not the targets' tall vertical flutes. Crash mesa and wide are the clearest misses.

## 3. Answers

### 1. Criteria C1–C11

C6 method: frames scaled to 864 px height (C5's height). Warm-hue mask (hue <= 52 deg, saturation > 0.22, value > 0.12), eroded 2 px, sheet label strip (top 6 %) dropped. Sobel on luminance blurred with sigma 1.0; an edge pixel has Sobel magnitude >= 80. Edge direction = gradient angle + 90 deg. Vertical share = share of those edge pixels within ±25 deg of vertical. Chi-square = 0.5 * sum (p-q)^2 / (p+q) on the 18-bin direction histogram (0–180 deg). This is not the plan's script, so absolute values differ from the plan where noted.

| angle | my target vertical share | plan target | my 1837 | plan 1837 | delta mine | chi-square mine |
|---|---|---|---|---|---|---|
| wide | 0.737 | 0.777 | 0.393 | 0.38 | -0.344 | 0.136 |
| mid | 0.477 | 0.513 | 0.590 | 0.41 | +0.113 | 0.097 |
| low | 0.577 | 0.643 | 0.697 | 0.40 | +0.120 | 0.053 |
| high | 0.564 | 0.577 | 0.581 | 0.34 | +0.017 | 0.103 |
| close_rock | 0.354 | 0.305 | 0.423 | 0.47 | +0.069 | 0.133 |
| crash_mesa | 0.596 | 0.578 | 0.394 | 0.39 | -0.202 | 0.204 |

Target vertical shares reproduce the plan within about 0.06. My 1837 wide (0.393) and crash_mesa (0.394) match the plan (0.38, 0.39). My 1837 mid, low and high are higher than the plan's (0.59 vs 0.41, 0.70 vs 0.40, 0.58 vs 0.34), so those three 1837 orientation numbers depend on mask or edge threshold and should not be treated as settled. A 90 deg rotation of target wide drops its vertical share from 0.737 to 0.132, so the measure does track vertical edges. T_RockLines preview vertical share = 0.874.

- **C1** keep dE <= 5.0. It tests lit-rock colour against each angle's target, which is what the palette goalpost shows. close_rock 7.64 and crash_mesa 5.39 fail at 1837.
- **C2** keep dE <= 5.0. It tests shadow-rock colour; all six angles pass at 1837.
- **C3** keep dE <= 5.0. It tests sky colour. HIGH is 6.42 at 1837. Do not loosen to 7 (see gaps).
- **C4** keep ±8 points. Lit share is a real target property (shadow-mass size). ±8 is the right band; ±12 is not.
- **C5** keep ±30 % of target density. It tests busyness, which C6 does not. At 1837 my edge-density ratio (1837/target) is wide 0.24, mid 0.28, low 0.19, high 0.15, close_rock 0.34, crash_mesa 0.22, so the surfaces are much smoother or differently edged than the targets. Do not loosen far views to ±45 %.
- **C6** tighten, and do not treat it as sufficient. Keep the ±0.10 vertical-share band and the chi-square <= 0.15, but add two conditions: (1) C5 must pass on the same angle, because HIGH at 1837 passes my C6 (delta +0.017, chi-square 0.103) while its density ratio is 0.15 and the wall is smooth, and CLOSE ROCK passes my C6 (delta +0.069, chi-square 0.133) while it reads as a walnut crack net; (2) on wide, low and crash_mesa, the share of rock edges within ±25 deg of horizontal must be <= that angle's target horizontal share + 0.08, because a crack net can keep a middling vertical share. Also pin the edge threshold and the 864 px height in the script: target vertical share moves by about 0.05–0.10 across Sobel thresholds 40–160 (target wide 0.83 to 0.90). A render that matches the target passes C6 against itself. A correct-looking render can fail if the threshold or mask differs, and a wrong-looking render can pass, as HIGH and CLOSE ROCK do at 1837. If the column texture dominates, the preview's 0.874 vertical share is +0.138 vs target wide, +0.397 vs mid, +0.297 vs low, +0.310 vs high, +0.520 vs close_rock and +0.278 vs crash_mesa, so five angles would fail the ±0.10 band, and close_rock would lose its diagonal lobe clefts. So C6 can reject both the current crack net (wide, crash_mesa) and an over-straight barcode, but only together with C5 and the horizontal-share cap.
- **C7** keep wall 57–77 % and sky <= 17 % on WIDE. It tests the D12 corridor rule, not the target image's framing. Plan reports 66.9 % / 11.2 % at 1837, which passes.
- **C8** keep 3–8 vertical features, spacing >= 25 deg, <= 2 bands, >= 60 % uninterrupted height. It tests formation shape, not surface flutes, so it can pass while the texture is crazy paving, as at 1837.
- **C9** keep >= 3 vertical features visible in >= 2 sheet views. Same limit as C8: silhouette features, not the painted flutes.
- **C10** keep the FX rules as written (flash only on f24–25, ring on 2s, fighter in front of the ring, dust drop <= 15 % of the local peak). They test the smash clip, which the plan says already passes.
- **C11** keep zero AI on rendered frames and no ink on standing scenery, and add a number: seam pixels must stay warm (hue within ±15 deg of the surrounding rock) and luminance >= 0.12, so a 0.42 seam multiply cannot read as black ink.

### 2. Assumptions A1–A10

- **A1** disagree. The targets are style and palette, but each target is also a specific camera view, and D12 still judges WIDE corridor composition. Replacement: targets define style, palette, texture and shadow character per angle; WIDE composition is judged by C7; per-angle framing is not copied from the target.
- **A2** agree. Neco accepted the Grok canyon targets as the style and palette goalpost on 2026-12-29; the 27 Dec goalpost stays only as the older save-point reference.
- **A3** disagree. Hand-set warm-hue boxes and the rendered rock mask can differ enough to move C6, which is consistent with my 1837 mid/low/high orientation numbers not matching the plan's. Replacement: measure target and render with the same rock-mask rule, exclude ground and sky the same way, and report the result if the two masks differ by more than 3 % of the frame.
- **A4** agree. The sun stays fixed because WIDE passes with it; lit share is corrected by camera aim, provided the aim does not break C7.
- **A5** agree. World-fixed triplanar octaves do not swim; only the blend weights follow camera distance. Check this on the smash clip.
- **A6** disagree in part. Measuring shading edges and painted lines the same way on both sides is fair, but a high vertical share can come from a few vertical shadow borders on a smooth wall. Replacement: orientation is comparable only when C5 density is also within ±30 %.
- **A7** disagree. Re-aiming wide, mid and low changes what enters the frame, so sky, lit share, orientation and WIDE occupancy can move. Replacement: after the aim changes, re-run C3, C4, C5, C6 and C7, not only the criteria that passed at 1837.
- **A8** disagree. Section e itself says lit share depends nonlinearly on what enters the frame. Replacement: treat the interpolated aims as a starting guess and judge the measured lit share, not the interpolation.
- **A9** agree, if checked numerically: seam hue within ±15 deg of the surrounding rock and seam luminance >= 0.12 after the grade.
- **A10** agree. GPU time is operational and does not change the visual criteria.

### 3. Missing

- **Horizontal crack share.** b1's column texture can still leave the crazy-paving net if plate breaks dominate. Test: on wide, low and crash_mesa, rock-edge share within ±25 deg of horizontal <= that angle's target + 0.08.
- **C6 without C5.** Orientation alone passes smooth walls. Test: an angle passes the texture check only if C5 density is within ±30 % and C6 vertical share is within ±0.10 and chi-square <= 0.15.
- **Boulder lobes.** close_rock's target is a lobed boulder with diagonal clefts (target vertical share 0.35), not vertical columns. Test: close_rock vertical share within ±0.10 of 0.354 and density within ±30 % of the target; a vertical share above 0.50 fails.
- **Re-aim vs corridor.** Wide look-at moves from y -2 to y 12. Test: WIDE wall occupancy stays 57–77 % and sky stays <= 17 % after the re-aim.
- **Ground detail (D12).** Not in b1–b4. Test: clustered ground detail remains visible, and far-rock luminance >= mid-rock luminance + 10 %.

### 4. Known gaps

- **C1 lit dE <= 8 on close_rock / crash_mesa:** reject. Keep <= 5.0. A miss is reported, not pre-accepted.
- **C3 sky dE <= 7 on HIGH:** reject. Keep <= 5.0. If the miss is pale horizon haze, measure haze separately rather than loosening sky dE.
- **C4 ±12 points:** reject. Keep ±8.
- **C5 / C6 at 1.5× tolerance on far views:** reject. That is ±45 % density and ±0.15 vertical share, which would pass the smooth far walls this pass is meant to fix.
- **BLOCKING list (C7, C8/C9, C10, C11):** not right as written. Add C5 and C6 as blocking, because the surface texture is the reason for this last pass. Keep C7, C8/C9, C10 and C11 blocking.

## 4. Findings

### G9-1
- **ID:** G9-1
- **Where:** Canyon final-pass plan, criterion C6, judged on `request/canyon_sheet_1837.jpg` against `grok/targets/canyon/*.png` and `request/canyon_T_RockLines_preview.png`.
- **What's wrong:** [Lens: set asset artist] C6 vertical-share ±0.10 can pass a smooth wall or a walnut crack net: at 1837 my HIGH delta is +0.017 and CLOSE ROCK delta is +0.069, both inside ±0.10, while HIGH density is 0.15 of target and CLOSE ROCK reads as a crack net. The column preview vertical share is 0.874, which is more than 0.10 above the target on wide, mid, low, high, close_rock and crash_mesa except that wide is +0.138.
- **Severity:** major
- **Owner layer:** set asset
- **Fix:** Keep C6, and require C5 within ±30 % on the same angle. On wide, low and crash_mesa also require horizontal-edge share <= target + 0.08. Pin Sobel threshold and 864 px height. Make C5 and C6 blocking.
- **Acceptance test:** Per angle: |vertical share - target| <= 0.10, chi-square <= 0.15, C5 density within ±30 % of target; on wide, low and crash_mesa, horizontal-edge share <= target + 0.08; close_rock vertical share <= 0.50.
- **Expected effect:** Stops a smooth wall or crack net from passing the flute check, and stops a barcode-straight column texture from being the only way to raise vertical share.
- **Confidence:** medium

### G9-2
- **ID:** G9-2
- **Where:** Canyon final-pass plan, section e known gaps.
- **What's wrong:** [Lens: layout and cinematography artist] The proposed gaps loosen C1 to dE 8, C3 to dE 7, C4 to ±12 points, and C5/C6 to 1.5× on WIDE, LOW and HIGH, and the blocking list omits the texture checks.
- **Severity:** major
- **Owner layer:** set asset
- **Fix:** Do not pre-accept those loosenings. Keep C1 and C3 at dE <= 5.0, C4 at ±8 points, C5 at ±30 %, C6 at ±0.10. Add C5 and C6 to the blocking list.
- **Acceptance test:** Freeze is blocked if any of C5, C6, C7, C8, C9, C10, C11 fails at the kept thresholds.
- **Expected effect:** The last canyon pass cannot freeze with the 1837 crack-net texture recorded as an accepted gap.
- **Confidence:** high

FINAL
— Grok
