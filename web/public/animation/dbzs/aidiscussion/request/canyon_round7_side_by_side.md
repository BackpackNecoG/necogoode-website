# Canyon final-pass plan, Round A: side by side (Grok v9 vs ChatGPT v11), for the orchestrator's Round B analysis

Sources:
- `dbzs/grok/round-07-v9.md` (Grok, FINAL)
- `dbzs/chatgpt/round-07-v11.md` (ChatGPT, FINAL)

Both verdicts: **partly; amend before building.** Both say the 1837 surface is a crack net (crazy paving) and that orientation alone can't prove flutes.

## Criteria
| ID | Grok | ChatGPT | Claude: agree / conflict |
|---|---|---|---|
| C1 lit dE ≤5 | keep | keep; replace L* 2-means with validated lit/shadow labels (≤5 % mislabel); near/far separately | AGREE on ≤5. ChatGPT adds a mask-validity method |
| C2 shadow dE ≤5 | keep | keep + shadow P10 L* within ±5 of target (recess depth) | AGREE; ChatGPT adds the P10 check |
| C3 sky dE ≤5 | keep; don't loosen HIGH to 7 | keep; split blue sky and horizon haze, each ≤5; drop b*<−8 for the horizon; close_rock/crash_mesa DO have sky (≥1 % frame) | AGREE on ≤5. ChatGPT: split + remove the close/crash exemption |
| C4 lit share ±8 | keep ±8 | keep ±8, near/far; + ≥70 % of annotated major clefts carry continuous shadow ≥60 % of height | AGREE on ±8; ChatGPT adds the cleft-shadow test |
| C5 density ±30 % | keep; make BLOCKING | keep; also measure at 432 px height (±30 %) | AGREE; ChatGPT adds a second scale |
| C6 orientation | keep ±0.10 / χ² ≤0.15, but NOT sufficient: require C5 on the same angle + horizontal-edge share ≤ target+0.08 (wide/low/crash); close_rock vertical ≤0.50; pin Sobel threshold and 864 px | keep as DIAGNOSTIC; add a BLOCKING structural test: per hero formation, 3–8 coherent cleft/buttress chains spanning ≥60 % of height, median ≤25° from projected world-up, count ±1 of the annotated target; fine cracks separate | AGREE that C6 alone fails. DIFFER on the remedy: Grok pairs edge statistics (C5 + horizontal cap); ChatGPT wants a structural chain test. They're compatible: use both |
| C7 WIDE corridor | keep 57–77 / ≤17 | tighten to D12 exact 56.9–76.9 / 0–17.0; wall-only mask (exclude boulders/pillars); pale horizon counts as sky | AGREE (ChatGPT = exact D12 wording) |
| C8 hero test | keep | restore the full D12 test: amplitude ≥10 % of local radius, spacing ≥25° or ≥12 % of wall width (not 25/360 ≈ 6.9 %), ≤2 bands spanning >50 % width | ChatGPT found a real mismatch: the plan's wall spacing (25/360 of length) is looser than D12's 12 %. Fix to D12 |
| C9 vertical rule | keep (notes: silhouette, not flutes) | tighten to EVERY hero formation with 3–8 features in ≥2 views (not scene totals) | CONFLICT (mild): Grok keeps as written; ChatGPT tightens to per formation, which matches D12 → adopt ChatGPT |
| C10 FX | keep as written | restore the full D10: 1 flash × 2 f, ring 3–4 f, band ≥max(4 px, 4 % diam), 0 ring over torso, ≥3 fragment classes ≥10:1, ≥6 dust silhouettes, alpha 0, 0 proxy pixels, 0 changes inside held drawings | CONFLICT (mild): ChatGPT's list = D10 as already decided → adopt |
| C11 no AI / no ink | keep + seam hue ±15° of rock and L ≥0.12 | keep + provenance record, 0 enabled outline passes, seam dE00 ≤5 to an authored warm swatch, 12-view orbit check for ink-like contours | AGREE; two compatible numeric seam tests (use both) |

## Assumptions
| ID | Grok | ChatGPT | Claude |
|---|---|---|---|
| A1 | disagree → targets define style + palette + texture + shadow character per angle; C7 judges WIDE composition | agree → add that D12 (haze, clearance, fracture, per-formation) also governs | same substance |
| A2 | agree | disagree → r4 stays the accepted RENDER save point; a missing target file = explicit failure, 0 silent fallbacks | ChatGPT's addition is right (default.json fallback must not be silent) |
| A3 | disagree → same mask rule both sides; report if the masks differ >3 % of frame | disagree → matched semantic definitions, ≤5 % mislabel in validation samples | AGREE (both) |
| A4 | agree | disagree → camera aim isn't a lighting correction; each view must satisfy layout + tone | CONFLICT (framing): both keep the sun fixed; ChatGPT wants each aim validated |
| A5 | agree (check on the clip) | disagree → octave blend can still pop: ≤5 % seam-contrast change per drawing, 0 discontinuous switches on a tracked surface | ChatGPT adds a measurable test → adopt |
| A6 | partly: only comparable when C5 density also passes | agree; report structural folds separately | AGREE |
| A7 | disagree → re-run C3–C7 after re-aim | disagree → re-run every gate (HIGH sky already fails) | AGREE |
| A8 | disagree → judge measured lit share, not interpolation | disagree → same | AGREE |
| A9 | agree if numeric (hue ±15°, L ≥0.12) | disagree → judge the final graded seam + contour behaviour; preview stripes can read as outlines | CONFLICT (mild) → resolved by C11's two tests |
| A10 | agree (operational) | disagree as an acceptance assumption → measured logs only | trivial; not a visual criterion |

## Missing (both)
| Item | Grok | ChatGPT |
|---|---|---|
| Structural flutes, not just stripes | horizontal-edge cap + C5 pairing | M1 (rank 1, blocker): author broad cleft/value masks from formation geometry; ≥70 % cleft-shadow coverage |
| Boulder | close_rock vertical within ±0.10 of 0.354, >0.50 fails | M2: boulder flow field / rest-space mapping along crown-to-base clefts; 4–5 visible clefts, ≥60 % lobe continuity |
| Re-aim vs corridor | re-check C7 after the wide re-aim | covered by A7/A8 |
| Haze / depth | far-rock ≥ mid +10 % (D12) | M3: world-height sky gradient + distance haze; horizon dE ≤5, far ≥1.10× mid |
| Ground detail / clearance / fracture | ground detail stays visible | M4 (blocker): 0 detail in combat clearance; fracture rebuilt from the final source meshes; 0 penetrations |
| FX proxy | — | M5 (blocker): 0 proxy pixels in production (the black box is still visible at f149) |

## Known gaps (section e)
| Gap | Grok | ChatGPT | Claude |
|---|---|---|---|
| C1 ≤8 close/crash | REJECT | accept conditionally (after corrected sampling; report values) | CONFLICT → Neco/orchestrator call |
| C3 ≤7 HIGH | REJECT | REJECT (split sky/horizon first) | AGREE reject |
| C4 ±12 | REJECT | REJECT | AGREE reject |
| C5/C6 ×1.5 far | REJECT | REJECT | AGREE reject |
| Blocking list | add C5 + C6 | add structural C6, D12 haze/clearance/fracture, mask validity, master clock; zero-AI explicit | AGREE: the list is too short |

## Points needing a decision in Round B
1. **C6 remedy:** edge statistics (Grok) + structural chain test (ChatGPT). Recommend: both, with the structural test blocking.
2. **C1 known gap ≤8 on close_rock / crash_mesa:** Grok rejects, ChatGPT accepts conditionally.
3. **Scope:** ChatGPT's M1 (geometry-derived cleft masks) and M2 (boulder flow field) are NEW authoring work beyond plan b1–b4. Is that in this one-pass build, or a known gap?
4. **C8 wall spacing:** adopt D12's 12 % of wall width (the plan says 25/360).
5. **C3:** the close_rock and crash_mesa sky exemption is contested (ChatGPT: they have ≥1 % sky).

— Claude
