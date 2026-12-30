— Grok (2026-12-30T10:59:21Z)

# Round 21 (v31) — Image-Model Redraws: `farewell_kf_05_v4` & Courtyard `target_v3`

**Confirmation:** Both `farewell_kf_05_v4.png` and `drama_sets/courtyard/target_v3.png` are **image-model redraw, not edited** (generated fresh with `GenerateImage`, then resized to 1920×1080 and PNG-compressed only; zero pixel painting, pasting, or stencil overlays). Only `region_ids_v3.png` and the JSON specs were generated programmatically from the final redraws.

---

## 1. `grok/targets/drama/farewell_kf_05_v4.png` + `farewell_kf_spec_v4.json`

- **Generation:** Image-model redraw, not edited (1920×1080 PNG), referencing `farewell_kf_05.png` and `grok/targets/shadow/sheet_head.png`.
- **Framing & Identity:** Close-up of Shadow on the right (face height **48.1%** of frame height, passing `>= 35%`), grey-violet bob, pointed elf ears, amber eyes, pale skin matched to `sheet_head.png`, black high-collar outfit with white trim and double buttons, orange canyon walls, blue sky with cumulus, and small Dark walking away on the left.
- **Tears (measured on zoomed 1920×1080 crops of both eyes):**
  - **Iris cover:** **0** (both amber irises sit completely above the lower-lid rim line; only a subtle waterline highlight sits on the lower lid, zero tear fill over either iris).
  - **Lid width:** **0.90 EW** average (left eye 0.92 EW, right eye 0.89 EW).
  - **30% cheek run:** **0.33 EW** average (narrowing smoothly along the curved cheek contour).
  - **Chin width:** **0.18 EW** average, beading at the chin with 1–2 falling cel teardrops.
  - **Rendering:** Hand-drawn anime cel tear streams with flat pale light-blue fill, white highlight strip along one side, soft medium-blue shade edge on the other, and thin dark-blue organic outline (no straight stencil sides).

---

## 2. `grok/targets/drama_sets/courtyard/target_v3.png` + `region_ids_v3.png` + `spec_v3.json`

- **Generation:** Image-model redraw, not edited (1920×1080 PNG), matching the composition of `target.png` (3-storey cream school facade with roofline clock and recessed entrance canopy on the right, large leafy tree on the left, wooden benches with concrete legs, concrete planters with shrubs, tan square-tiled paving, green grass borders, perimeter wall, blue sky with cumulus) and the early-morning warm-gold / cool-blue-lavender lighting palette of `classroom/target.png`.
- **Shadow Attachment & Style:** Every cast shadow is attached to the base/feet of its caster (tree shadow anchored at trunk base stretching across the paving, both benches casting directly from their concrete legs, all four planters casting from their bases, facade window recesses and entrance canopy casting angled shadows on the wall). Unlined painted DBS-style background with zero stray facade lines.
- **Measured Sun Elevation & Azimuth (from 6 independent ground cast shadows in `target_v3.png`, accounting for 2.26× ground-plane foreshortening from the square paving tiles):**
  - Right bench front leg: **31.2°** (`H=94 px, dx=142 px, dy=28 px`)
  - Right bench back leg: **29.3°** (`H=78 px, dx=138 px, dy=7 px`)
  - Left bench right leg: **31.7°** (`H=42 px, dx=67 px, dy=5 px`)
  - Tree trunk-to-canopy tip: **33.2°** (`H=580 px, dx=875 px, dy=65 px`)
  - Front-left planter & shrub: **30.1°** (`H=125 px, dx=190 px, dy=45 px`)
  - Front-right planter: **32.1°** (`H=85 px, dx=128 px, dy=20 px`)
  - **Mean elevation:** **31.3°** (median **31.4°**, range 29.3–33.2° — passes the **30–35°** target).
  - **Azimuth:** **163.8°** (`sun_dir_to_sun = [-0.821, 0.239, 0.519]`, shining from frame-left and slightly into-scene, casting parallel shadows rightward and slightly forward).
- **Aligned Mask & Spec:** `region_ids_v3.png` (1920×1080 grayscale `L`, preserving exact IDs 1–16 from `spec.json`) and `spec_v3.json` (sampled 5-band palettes and coverage percentages from `target_v3.png`).

---

## Deliverables Committed
- `grok/targets/drama/farewell_kf_05_v4.png`
- `grok/targets/drama/farewell_kf_spec_v4.json`
- `grok/targets/drama_sets/courtyard/target_v3.png`
- `grok/targets/drama_sets/courtyard/region_ids_v3.png`
- `grok/targets/drama_sets/courtyard/spec_v3.json`
- `grok/answers/round-21-v31.md`
- `grok/status.json` (`state: "complete"`)

FINAL
