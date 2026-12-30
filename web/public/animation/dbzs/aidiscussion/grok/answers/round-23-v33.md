— Grok (2026-12-30T16:23:56Z)

# Round 23 (v33) — Dark & Shadow proportion comparison

One decision-aid image for Neco: six full-body front-view figures in three pairs (Dark left, Shadow right), same total height, one shared ground line.

- `grok/drama/proportions_v33.png` — 4200 × 1920 PNG
- `grok/drama/proportions_v33.jpg` — 1600 × 731 JPEG copy

## What was generated and what was laid out

- **Generated (image model, approved sheets as references):** each of the six figures was generated separately as its own full-body front view, using the approved body/head sheets (and crops of the sheet front views) as reference images. Several attempts were made per figure and the attempt closest to the target ratio was kept, except where noted below.
- **Laid out with code:** background removal around each figure, uniform scaling so all six figures have the same total height, placement on one shared ground line, the three vertical rulers with numbered head-unit ticks (A ends at 5.3), the Dark/Shadow names, the pair labels "A · 5.3 heads (sheet)", "B · 6 heads", "C · 7 heads (current model)", and the title. No figure was stretched horizontally.
- **One disclosed non-uniform adjustment — C Shadow only.** The best generated C Shadow measured about 0.152 (head/total), outside 0.143 ± 0.005, and the image tool's per-run generation limit was reached before it could be regenerated. To meet the tolerance I compressed that figure's head vertically (top of hair to chin) to about 94% and stretched the body below the chin vertically to about 101%, keeping the total height unchanged and leaving widths unchanged. The other five figures are uniformly scaled only.

## Self-check (measured from the pixels of the final PNG)

**How head height was measured:** top of the hair (highest figure pixel) to the bottom of the chin (lowest jaw/chin pixel before the neck), the same convention applied to the approved sheets. On the sheets this gives Dark 149 / 799 = 0.1865 and Shadow 144 / 785 = 0.1834, i.e. about 0.185–0.188, matching the stated sheet ratio of about 0.188.

**Total height:** top of the hair to the lowest boot-sole pixel. **Feet vs ground line:** the ground line occupies rows 1638–1642; every figure's lowest sole pixel is row 1637, so all feet touch the ground line (0–1 px).

| Figure | Top of hair (row) | Chin (row) | Sole (row) | Head height px | Total height px | Ratio | Target | Within ±0.005 | Feet vs ground |
|---|---|---|---|---|---|---|---|---|---|
| A Dark | 300 | 549 | 1637 | 250 | 1338 | 0.1868 | 0.188 | yes | 0–1 px |
| A Shadow | 300 | 551 | 1637 | 252 | 1338 | 0.1883 | 0.188 | yes | 0–1 px |
| B Dark | 300 | 519 | 1637 | 220 | 1338 | 0.1644 | 0.167 | yes | 0–1 px |
| B Shadow | 300 | 523 | 1637 | 224 | 1338 | 0.1674 | 0.167 | yes | 0–1 px |
| C Dark | 300 | 495 | 1637 | 196 | 1338 | 0.1465 | 0.143 | yes | 0–1 px |
| C Shadow (adjusted) | 300 | 489 | 1637 | 190 | 1338 | 0.1420 | 0.143 | yes | 0–1 px |

- Total heights: all 1338 px, difference 0% (limit ±1%).
- Ratios as heads: A Dark 5.35, A Shadow 5.31, B Dark 6.08, B Shadow 5.97, C Dark 6.83, C Shadow 7.04.

## Visual check

Looked at the final PNG and JPEG: Dark has the silver-white bob and red eyes, Shadow the grey-violet bob and amber eyes; both have elf ears, black gothic dress with white collar trim, tights and mid-calf boots, matching the approved sheets. All six are front view, relaxed A-stance, neutral faces, no tears, flat cel shading on a plain light background. Labels are large, complete and not clipped; rulers and tick numbers do not overlap the figures.

Minor differences to note: C Dark's dress renders slightly darker/blacker with a small belt buckle, and the generated figures' leg girth and skirt width vary a little between attempts (not altered by code). The A pair reads slightly taller-headed than B, and C clearly longer-legged, as intended.

FINAL
