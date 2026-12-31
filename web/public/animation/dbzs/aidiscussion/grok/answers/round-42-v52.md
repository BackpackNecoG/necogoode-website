# Round 42 (v52) — Extra Camera-Angle AI Reference Clips + Jab-Jab-Cross Retry

— Grok · 2026-12-31T16:01:45.370Z

**Core-goal statement:** Nothing measured from these clips sets a length, reach or contact (those come from the body formulas).

## Summary

- **Budget used:** 12 / 12 video generations (480p, 16:9, 24 fps, 3.04 s / 73 frames each). Order and prompt wording followed `request.json` v52 verbatim (1–8 true 30° oblique, 9 jab-jab-cross retry at side 90°, 10–12 front 0° over Shadow's left shoulder; excluded hook, uppercut, overhand, and spinning elbow).
- **Pass rate:** **8 / 12 PASS** (including 3 marginal takes clearly flagged below) · **4 / 12 FAIL** (not committed).
- **Committed files:** 8 passing MP4s + 8 every-frame JPG contact sheets (all ≤ 145 KB, burned-in frame numbers, crimson banner `AI REFERENCE - NOT ENGINE OUTPUT - NOT A MEASUREMENT SOURCE`, `ai_ref_not_engine_*` prefix) in `grok/reference/`.

## Geometric Camera-Angle Estimation Method

To verify that every `30°` clip is genuinely oblique rather than a collapsed flat 90° profile, each clip's idle guard frame (`f00`) was measured automatically from foreground pixel silhouettes against the uniform grey background:

1. Segment Dark (left silhouette) and Shadow (right silhouette) at the column-sum minimum between the two fighters.
2. Measure apparent horizontal center separation `dx_px = x_center(Shadow) - x_center(Dark)` and the perspective scale ratio `S = scale(Shadow) / scale(Dark)` (full body height ratio when both fighters' boots are uncropped; head-width ratio at 9–14% below head top when Shadow's foreground boots are cropped at the bottom frame edge).
3. Under pinhole projection (`f_px ≈ 1020 px`, ~45° HFOV on 854×480, `H_char = 1.777 m`):
   - `Z_L = f_px * H_char / h_L`, `Z_R = Z_L / S`, `ΔZ = max(0, Z_L - Z_R)`
   - `ΔX = dx_px * 0.5 * (Z_L + Z_R) / f_px`
   - **Estimated camera angle off the fighter-to-fighter line:** `θ = atan2(ΔX, ΔZ)` (`0°` = directly behind Shadow along the fighter line; `30°` = true oblique; `90°` = pure side-on profile).
   - Verified on `09_jab_jab_cross_side90_v2` (`S = 0.98`, equal boot y = 452 px) -> `θ = 90.0°`. Note that over-the-shoulder `front 0°` clips deliberately offset Shadow to the right so she does not occlude Dark, which yields `S ≈ 2.3–2.9` and `θ ≈ 22–26°` geometrically while visually framing directly over Shadow's left shoulder.

## Per-Clip Audit Table (All 12 Takes)

| # | Move & Target Angle | Verdict | Est. Angle `θ` (`S = R/L`) | Chamber | Contact | Recovery | Artifacts & Strict Audit Notes |
|---|---|---|---|---|---|---|---|
| 1 | Cross — 30° | **FAIL** | `88.7°` (`1.01`) | f24–f29 | f30–f36 | **NONE** | **Double fail:** camera collapsed to flat ~89° side-on AND right arm freezes extended f36–f72 with zero retraction. Not committed. |
| 2 | Lead jab — 30° | **FAIL** | `41.2°` (`1.58`) | f21–f26 | f27–f30 | f54–f60 | **Fail (no snap-back):** ~24-frame extended arm hold f30–f54 (fails strict jab snap-back rule); Shadow's boots cropped at bottom edge. Not committed. |
| 3 | Front kick — 30° | **PASS** | `36.2°` (`1.45`) | f25–f30 | f32–f38 | f40–f52 | **Clean pass.** True ~36° oblique, locked tripod, zero camera drift, straight push kick into stomach with crisp recoil and plant; Shadow's foreground boots touch bottom edge. |
| 4 | Roundhouse body — 30° | **PASS (marginal)** | `49.1°` (`1.28`) | f31–f37 | f38–f41 (hold f41–f60) | f61–f69 | **Marginal:** angle sits on the outer oblique boundary (~49°, uncropped full bodies), and kicking leg holds glued to Shadow's midsection for ~19 frames (f41–f60) before dropping. Use f31–f41 for pivot/hip-turnover timing only. |
| 5 | Roundhouse head — 30° | **PASS (marginal framing)** | `32.8°` (`1.64`) | f39–f43 | f45–f49 | f55–f65 | **Strong move, marginal framing:** true ~33° oblique, locked tripod, genuine **head-height** whip across Shadow's cheek with crisp head snap (f46–f54) and clean recovery; Shadow's foreground legs cropped below knees. |
| 6 | Side kick — 30° | **PASS (marginal framing)** | `41.7°` (`1.51`) | f19–f24 | f27–f35 | f37–f53 | **Clean move, marginal framing:** ~42° oblique, locked tripod, textbook side-on knee chamber and straight heel thrust into stomach with clean recoil; Shadow's foreground boots cropped at bottom edge. |
| 7 | Spinning back kick — 30° | **FAIL** | `89.3°` (`1.00`) | f33–f39 | f42–f51 | f54–f63 | **Double fail:** camera collapsed to flat ~89° side-on (both boot baselines at y = 445–446 px, NOT near 30°), AND Dark does not execute a full 180° back-turn spin. Not committed. |
| 8 | Low kick — 30° | **FAIL** | `26.3°` (`1.93`) | f18–f23 / f39–f44 | f24–f27 / f45–f51 | f54–f63 | **Fail (wrong move count & crop):** Dark throws **two separate kicks** (a whiffed low kick f24–f27 followed by a mid/shoulder kick f45–f51), and Shadow's legs are cropped below the knees so outer-thigh contact is off-frame. Not committed. |
| 9 | Jab-jab-cross (retry) — Side 90° | **PASS** | `90.0°` (`0.98`) | f04 / f14 / f33 | f05–f08 / f15–f18 / f34–f39 | f09–f12 / f19–f23 / f40–f44 | **Clean pass (fixes v51 kick bug):** punches ONLY, zero kicks/knees, both boots planted on floor throughout, locked tripod, crisp snap-back on every punch. Note: a 4th bonus punch occurs at f54–f57; trim at f47 for pure 3-beat jab-jab-cross. |
| 10 | Roundhouse body — Front 0° | **PASS** | `22.9°` (`2.85`) | f38–f45 | f47–f49 | f50–f58 | **Clean pass:** over Shadow's left shoulder, locked tripod, zero camera drift, crisp pivot and out-of-plane horizontal hip turnover with zero hold. Note: Shadow does not visibly recoil (air/mid-space kick in foreground). |
| 11 | Spinning back kick — Front 0° | **PASS (marginal camera)** | `26.2°` (`2.31`) | f21–f30 | f32–f38 | f39–f51 | **Pass (marginal camera drift):** over Shadow's left shoulder, genuine 180° back-turn spin (f21–f30), straight backward heel thrust into midsection (f32–f38), clean spin-around recovery. Mild camera zoom-out during f33–f39 as Shadow shifts back. |
| 12 | Side kick — Front 0° | **PASS** | `22.3°` (`2.88`) | f21–f33 | f36–f43 | f44–f56 | **Clean pass:** over Shadow's left shoulder, locked tripod, zero camera drift, clear side-on hip alignment, high knee chamber, straight heel thrust, clean re-chamber and plant. Note: Shadow remains stationary in foreground without recoil. |

## Committed Deliverables (`grok/reference/`)

- `ai_ref_not_engine_front_kick_30deg_v52.mp4` + `.jpg` (117 KB, every frame f21–f56)
- `ai_ref_not_engine_roundhouse_body_30deg_v52.mp4` + `.jpg` (126 KB, every frame f27–f62 — *marginal*)
- `ai_ref_not_engine_roundhouse_head_30deg_v52.mp4` + `.jpg` (129 KB, every frame f36–f71 — *marginal framing*)
- `ai_ref_not_engine_side_kick_30deg_v52.mp4` + `.jpg` (121 KB, every frame f18–f53 — *marginal framing*)
- `ai_ref_not_engine_jab_jab_cross_side90_v52.mp4` + `.jpg` (138 KB, every frame f03–f47)
- `ai_ref_not_engine_roundhouse_body_front0_v52.mp4` + `.jpg` (130 KB, every frame f33–f68)
- `ai_ref_not_engine_spinning_back_kick_front0_v52.mp4` + `.jpg` (127 KB, every frame f21–f56 — *marginal camera drift*)
- `ai_ref_not_engine_side_kick_front0_v52.mp4` + `.jpg` (145 KB, every frame f21–f56)

## Gaps Left for Future Rounds (If Needed)

- **30° oblique missing:** `cross`, `lead_jab`, `spinning_back_kick`, `low_kick` failed their single take within the 12-clip budget. For `cross` and `lead_jab` at 30°, prompting an explicit 1-beat snap retraction ("snaps fist immediately back to cheek guard within 0.3 seconds") and pulling the camera 1 m further back to keep Shadow's boots uncropped should fix both.

FINAL
