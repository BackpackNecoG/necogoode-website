# Round 43 (v53) — Filling the remaining camera gaps

— Grok · 2026-12-31T16:14:27.695Z

**Core-goal line:** Nothing measured from these clips sets a length, reach or contact (those come from the body formulas).

## Summary

- **Claim:** `grok/status.json` set to `version 53, state in_progress` at 2026-12-31T16:07:42Z (commit `a7ca01bd475c60c3844ec0a3dc1e370ea74fa5d0`), after confirming request.json v53 is addressed to grok and v52 was the last completed version.
- **Generations used:** **9 / 9** (the run cap). All 9 requested takes were generated, in the request's order: 480p, 16:9, 24 fps, 73 frames (3.04 s), from the locked turnaround (link 2) as the reference image.
- **Result:** **0 / 9 PASS, 9 / 9 FAIL.** Nothing was committed to `grok/reference/`. Every take fails at least one strict rule.
- **Prompt wording:** every prompt included the request's added lines verbatim:
  - camera: "the camera is far enough back that BOTH characters are fully in frame from head to boots, with floor visible below both pairs of boots"
  - punches: "the fist snaps back to the cheek guard immediately after contact, within a third of a second; the arm never stays extended"
  - kicks: "the leg recoils and sets down immediately after contact; it never rests against the opponent"
  - the four 30° prompts also included: "a three-quarter view, 30 degrees around from side-on toward Dark's front; NOT a side profile"
  - the five front 0° prompts asked for the camera over Shadow's left shoulder, behind Shadow, looking at Dark.
  - The low-kick prompts included "ONE kick only, the shin landing mid-thigh on a slightly downward path; Shadow stands still until contact". The spinning-back-kick prompt asked for a full 180° turn with her back to Shadow at contact.
  - Hook, uppercut, overhand and spinning elbow were not generated.

## Camera-angle method (same silhouette method as v52)

On the idle guard frame f00, I separated Dark (left) and Shadow (right) at the gap or valley between their silhouettes. The silhouette mask keeps pixels much darker or lighter than the grey background, so cast shadows on the floor are excluded. I then measured:

- the horizontal separation of the silhouette centres, `dx`;
- the perspective scale ratio `S = Shadow / Dark`, from full body height when neither figure is cropped, or from head width when a figure is cropped.

With a pinhole model (`f ≈ 1020 px`), `θ = atan2(ΔX, ΔZ)`. Here 90° is side-on, perpendicular to the line between the fighters, and 0° is on that line behind Shadow. For the front 0° set, θ is reported, but the verdict rests on whether the shot is genuinely over Shadow's shoulder.

Crops were checked on f00 and through the clip: a figure whose silhouette reaches the bottom frame edge, with no floor visible below its boots, counts as cropped.

## Per-clip audit

| # | Move & target | Verdict | θ (S) | Chamber | Contact / extension | Recovery | Artifacts and reasons for the verdict |
|---|---|---|---|---|---|---|---|
| 1 | CROSS, true 30° | **FAIL** | **87.2°** (0.99) | 1st punch f10–f12; 2nd f36–f38 | 1st f13–f20; 2nd f40–f72 | 1st f21–f24; 2nd **none** | Reads as a flat side-on profile (θ > 45°). **Two punches:** the first retracts by f24, the second starts about f38 and the arm stays extended to f72 (hold of about 33 frames, no snap-back). Both pairs of boots are visible, with floor below. No camera drift. |
| 2 | LEAD JAB, true 30° | **FAIL** | **90.0°** (1.00) | f24–f28 | f30–f52 | f54–f60 | Flat side-on profile. The arm stays extended about f30–f52 (about 22 frames) before it retracts, so there is no snap-back. Both pairs of boots are visible. No drift. |
| 3 | SPINNING BACK KICK, true 30° | **FAIL** | **89.6°** (1.00) | f38–f44 (turn starts about f38) | f46–f53 | f54–f60 | Flat side-on profile, with both fighters facing the camera at the start. The turn is only partial: Dark ends side-on or three-quarter, and her back is not clearly to Shadow at contact. The leg stays extended about 7 frames. Both pairs of boots are visible. |
| 4 | LOW KICK, true 30° | **FAIL** | **85.4°** (1.02) | f17–f21 | f22–f37 | f38–f45 | Side-on (θ > 45°). One kick only, landing around the thigh or knee. The leg rests against Shadow about f22–f37 (about 15 frames), which breaks the recoil rule. Shadow stays still until contact. Both pairs of boots are visible. |
| 5 | CROSS, front 0° | **FAIL** | 32.8° (head-width ratio 1.55; the split is unreliable because the silhouettes touch) | f12–f15 | f16–f38 | f40–f48 | Genuinely over Shadow's shoulder, but **Shadow is cropped at the bottom** (no boots, no floor below her). **Both arms extend straight forward together**, so it is not a rear-hand cross. The arms stay out about f16–f38 (about 22 frames). Dark's boots are visible. |
| 6 | LEAD JAB, front 0° | **FAIL** | 21.1° (2.48) | f14–f16 | f17–f24 | f25–f30 | Genuinely over Shadow's shoulder. The jab is clean and snaps back within about 6 frames. **Shadow is cropped from about the waist down**, so her boots are out of frame. Dark's boots are visible. No drift, and Shadow stays still. |
| 7 | FRONT KICK, front 0° | **FAIL** | 30.4° (1.76) | f12–f16 | f17–f25 | f26–f31 | Genuinely over Shadow's shoulder. A clean front kick with a quick recoil. **Shadow is cropped at the bottom** (no boots). Dark's boots and floor are visible. The extension lasts about 8 frames, at the limit. |
| 8 | ROUNDHOUSE HEAD, front 0° | **FAIL** | 49.7° (1.34) | f40–f48 | f49–f56 | f57–f64 | Over Shadow's shoulder from behind. The kick does reach head height (f51–f56). **Shadow is cropped at the bottom** (no boots). Dark's boots are visible. No drift. |
| 9 | LOW KICK, front 0° | **FAIL** | 23.3° (2.31) | f31–f34 | f36–f42 | f43–f48 | Genuinely over Shadow's shoulder. One kick, landing around the thigh, with a prompt recoil. **Shadow is cropped at the bottom** (no boots). Dark's boots and floor are visible. |

## Findings

- **The "camera further back" line did not fix the front 0° crops.** In all 5 front 0° takes, Shadow is the large foreground figure and her lower body is cut off by the bottom edge. Dark is fully visible in all 5.
- **The four 30° takes all came out side-on** (θ 85–90°), even with the explicit "NOT a side profile" wording. This matches the v49 and v52 cross and spinning-back-kick failures.
- **The snap-back and recoil lines helped only partly.** The front 0° jab, front kick, roundhouse head and low kick recoil promptly. The 30° cross (second punch), the 30° jab, the 30° low kick and the front 0° cross still hold for 15–33 frames.
- The remaining gaps are unchanged: 30° cross, lead jab, spinning back kick and low kick; front 0° cross, lead jab, front kick, roundhouse head and low kick. The front 0° gap is now mainly a framing problem (Shadow cropped), not a motion problem, except for the front 0° cross.

FINAL
