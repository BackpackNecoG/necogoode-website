— ChatGPT · 2026-12-30T06:10:00.592Z

Placement review against the accepted D18 sheets: Images 1–4 are the current renders; Images 5–8 are the accepted design references. Coordinates below use the original 1536×1536 render, origin at top left, x right, y down. Marks are ordered by priority within each view. These are visual placement proposals, not measurements from mesh landmarks.

**Character asset / animation director lenses:** Dark’s scattered chest shapes need the connected bow and descending tails in Image 5. Shadow retains the compact segmented motif in Image 7. Both current skirts have angular hip shelves and deeply interrupted hems absent from their accepted body sheets. The head renders retain round eye openings and a heavy hooked nose mark compared with Images 6 and 8.

Polylines specify desired paths; fixed-shadow polygons explicitly repeat their first point. Boundary paths locate transitions, without prescribing an ink stroke. Width rules apply at 1080p. Author the resulting mesh changes, masks and curves once in asset space; do not retain camera-projected overlays as a runtime correction. Reconcile overlapping projections into the same surface feature before baking. No cloth colour, profile side-lock or T-pose-arm changes are requested.

```json
[
  {
    "asset": "dark",
    "view": "front",
    "marks": [
      {
        "id": "C1222-DF01",
        "kind": "boundary",
        "points": [[762,337],[742,344],[714,336],[727,361],[751,350],[737,386],[726,419],[741,423],[765,351]],
        "rules": {"width_px_1080p": 1},
        "notes": "Image 5 front bow: desired viewer-left wing and descending tail. Connect to the central knot; replace the disconnected white islands in this footprint. Contour placement only."
      },
      {
        "id": "C1222-DF02",
        "kind": "boundary",
        "points": [[774,337],[795,344],[821,336],[808,361],[785,350],[796,386],[807,419],[791,423],[771,351]],
        "rules": {"width_px_1080p": 1},
        "notes": "Image 5 front bow: desired viewer-right wing and descending tail, joined to the same knot. Resolve both bow marks as one authored accessory."
      },
      {
        "id": "C1222-DF03",
        "kind": "seam",
        "points": [[697,522],[728,526],[768,528],[808,526],[838,522]],
        "rules": {"width_px_1080p": 1},
        "notes": "Place the bodice-to-skirt seam continuously across the waist. Replace the two isolated diagonal black slashes with the accepted waist construction in Image 5."
      },
      {
        "id": "C1222-DF04",
        "kind": "boundary",
        "points": [[515,985],[559,1003],[626,1014],[696,1020],[768,1022],[840,1020],[910,1014],[977,1003],[1021,985]],
        "rules": {"width_px_1080p": 1},
        "notes": "Target a continuous front hem arc, following Image 5. Remove the central high notch and hanging tooth shapes; this is garment geometry, not a line painted across exposed legs."
      },
      {
        "id": "C1222-DF05",
        "kind": "fold",
        "points": [[715,535],[690,598],[653,706],[611,843],[573,999]],
        "rules": {"width_px_1080p": 1.5},
        "notes": "Place one principal viewer-left skirt fold flowing from the waist to the hem, following Image 5. Resolve the existing hip shelf into a continuous drape."
      },
      {
        "id": "C1222-DF06",
        "kind": "fold",
        "points": [[821,535],[846,598],[883,706],[925,843],[963,999]],
        "rules": {"width_px_1080p": 1.5},
        "notes": "Place the corresponding viewer-right skirt fold. The existing zigzag at approximately x940–976, y640–720 should not define the standing skirt silhouette."
      },
      {
        "id": "C1222-DF07",
        "kind": "boundary",
        "points": [[700,1207],[716,1211],[740,1211],[756,1207]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired viewer-left boot-shaft top, scaled from the accepted Image 5 front body sheet. Move the current transition near y1160 downward to this path; preserve the leg proportions."
      },
      {
        "id": "C1222-DF08",
        "kind": "boundary",
        "points": [[779,1207],[795,1211],[819,1211],[835,1207]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired viewer-right boot-shaft top, paired with DF07. Author an actual shaft opening rather than a broad transverse shade band."
      }
    ]
  },
  {
    "asset": "dark",
    "view": "head_three_quarter",
    "marks": [
      {
        "id": "C1222-DH01",
        "kind": "face_line",
        "points": [[649,399],[677,386],[728,390],[775,407],[803,428]],
        "rules": {"width_px_1080p": 2.5},
        "notes": "Desired near-eye upper lid: replace the rounded arch visible in Image 2 with the flatter angular taper of Image 6, top-middle neutral head. Refit the eye opening to this contour; do not merely add a second line."
      },
      {
        "id": "C1222-DH02",
        "kind": "face_line",
        "points": [[913,438],[933,420],[952,419],[971,434]],
        "rules": {"width_px_1080p": 2},
        "notes": "Desired far-eye upper lid. Narrow the round opening using the accepted Image 6 three-quarter neutral expression; preserve perspective compression."
      },
      {
        "id": "C1222-DH03",
        "kind": "face_line",
        "points": [[790,335],[810,340],[832,351]],
        "rules": {"width_px_1080p": 3},
        "notes": "Desired visible near-brow lower edge: angular and closer to the lid. Preserve the fringe occlusion; do not draw the hidden brow through hair. Compare Image 6 top-middle."
      },
      {
        "id": "C1222-DH04",
        "kind": "face_line",
        "points": [[931,358],[950,348],[973,345]],
        "rules": {"width_px_1080p": 3},
        "notes": "Desired far-brow lower edge, replacing the rounded raised arc in Image 2 with the accepted neutral angular brow."
      },
      {
        "id": "C1222-DH05",
        "kind": "face_line",
        "points": [[902,518],[914,532],[908,540]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired short nose plane/bottom accent. Remove the existing thick black hook near x929, y543; Image 6 uses a small angular nose accent rather than an outlined nostril-shaped hook."
      },
      {
        "id": "C1222-DH06",
        "kind": "fixed_shadow",
        "points": [[916,522],[925,536],[920,550],[916,539],[916,522]],
        "rules": {"name": "nose_side"},
        "notes": "Small anatomical nose-side wedge beside DH05, clipped to face skin. Keep it separate from the nose line and from any cheek-shadow mask."
      },
      {
        "id": "C1222-DH07",
        "kind": "fixed_shadow",
        "points": [[691,681],[756,719],[842,750],[814,773],[750,752],[710,723],[691,681]],
        "rules": {"name": "under_chin"},
        "notes": "Desired jaw-attached shadow footprint: narrow beneath the chin, broadening toward the neck root. Replace the broad straight diagonal facial shade edge visible in Image 2; bake onto the appropriate face/neck surfaces, clipped by the jaw."
      }
    ]
  },
  {
    "asset": "shadow",
    "view": "front",
    "marks": [
      {
        "id": "C1222-SF01",
        "kind": "boundary",
        "points": [[696,522],[729,524],[768,525],[807,524],[839,522]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired upper edge of the narrow waist band visible in accepted Image 7. Replace the disconnected diagonal waist slashes; keep the compact segmented chest motif."
      },
      {
        "id": "C1222-SF02",
        "kind": "boundary",
        "points": [[695,535],[729,538],[768,539],[807,538],[840,535]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired lower edge of the same Image 7 waist band. SF01 and SF02 define one continuous band, not two decorative stripes."
      },
      {
        "id": "C1222-SF03",
        "kind": "boundary",
        "points": [[515,985],[559,1003],[626,1014],[696,1020],[768,1022],[840,1020],[910,1014],[977,1003],[1021,985]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired continuous hem arc from accepted Image 7. Replace the central notch and irregular hanging points visible in Image 3 with a continuous garment edge."
      },
      {
        "id": "C1222-SF04",
        "kind": "fold",
        "points": [[715,542],[690,606],[653,712],[611,848],[573,999]],
        "rules": {"width_px_1080p": 1.5},
        "notes": "Desired principal viewer-left skirt fold from the accepted Image 7 front view. Smooth the hip shelf into the waist-to-hem drape using garment geometry."
      },
      {
        "id": "C1222-SF05",
        "kind": "fold",
        "points": [[821,542],[846,606],[883,712],[925,848],[963,999]],
        "rules": {"width_px_1080p": 1.5},
        "notes": "Desired principal viewer-right skirt fold. Replace the existing angular side break with the accepted continuous A-line drape."
      },
      {
        "id": "C1222-SF06",
        "kind": "boundary",
        "points": [[702,1253],[718,1257],[739,1257],[755,1253]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired viewer-left boot-shaft top, scaled from accepted Image 7. Shadow's accepted boot shaft is shorter than Dark's; do not copy Dark's y1207 boundary."
      },
      {
        "id": "C1222-SF07",
        "kind": "boundary",
        "points": [[780,1253],[796,1257],[817,1257],[833,1253]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired viewer-right boot-shaft top, paired with SF06. Replace the current high transverse transition with an authored shaft opening."
      }
    ]
  },
  {
    "asset": "shadow",
    "view": "head_three_quarter",
    "marks": [
      {
        "id": "C1222-SH01",
        "kind": "face_line",
        "points": [[649,399],[677,386],[728,390],[775,407],[803,428]],
        "rules": {"width_px_1080p": 2.5},
        "notes": "Desired near-eye upper lid: flatter angular taper from accepted Image 8 top-middle neutral head. Replace the round opening in Image 4 and refit the underlying eye aperture."
      },
      {
        "id": "C1222-SH02",
        "kind": "face_line",
        "points": [[913,438],[933,420],[952,419],[971,434]],
        "rules": {"width_px_1080p": 2},
        "notes": "Desired far-eye upper lid, using accepted Image 8 three-quarter neutral head. Preserve its narrower perspective footprint."
      },
      {
        "id": "C1222-SH03",
        "kind": "face_line",
        "points": [[790,335],[810,340],[832,351]],
        "rules": {"width_px_1080p": 3},
        "notes": "Desired visible near-brow lower edge: angular and closer to the lid, following Image 8. Clip against the existing fringe; no brow painted through hair."
      },
      {
        "id": "C1222-SH04",
        "kind": "face_line",
        "points": [[931,358],[950,348],[973,345]],
        "rules": {"width_px_1080p": 3},
        "notes": "Desired far-brow lower edge, replacing Image 4's rounded raised arc with the accepted neutral angular construction."
      },
      {
        "id": "C1222-SH05",
        "kind": "face_line",
        "points": [[902,518],[914,532],[908,540]],
        "rules": {"width_px_1080p": 1},
        "notes": "Desired short angular nose accent from Image 8. Remove the thick hooked mark currently near x929, y543."
      },
      {
        "id": "C1222-SH06",
        "kind": "fixed_shadow",
        "points": [[916,522],[925,536],[920,550],[916,539],[916,522]],
        "rules": {"name": "nose_side"},
        "notes": "Desired small nose-side wedge, separate from SH05 and clipped to face skin. Author the anatomical mask once."
      },
      {
        "id": "C1222-SH07",
        "kind": "fixed_shadow",
        "points": [[691,681],[756,719],[842,750],[814,773],[750,752],[710,723],[691,681]],
        "rules": {"name": "under_chin"},
        "notes": "Desired jaw-attached shadow footprint, following accepted Image 8's jaw/neck separation. Replace the broad straight diagonal shade edge visible in Image 4; keep the shadow below the jaw rather than across the lower cheek."
      }
    ]
  }
]
```

**Pipeline lens:** Fixed-shadow marks specify anatomical footprints; they do not override D8’s light-dependent activation. Use the same authored feature across views. These four views do not establish unseen underside boundaries, so no hidden-surface polygons are invented.

1. **R-a — Confirm**, provided the foreground exemption concerns central-80% placement only; it does not exempt required contact visibility or applicable outcome head/torso framing.
2. **R-b — Confirm:** minimum camera clearance is 0.60 m from non-floor set geometry, 0.25 m from the floor and 0.50 m from fighter bodies; report the three minima separately because an aggregate 0.549 m cannot prove the set threshold.
3. **R-c — Accept the explicit amendment to D4:** use the 2–4-frame contact insert with head ≥48 px at 1080p, then the exterior flight/burst wide with victim height ≥8%; retain victim and impact-face visibility through impact and settle, and retain no-shared-space checks on every exposure, including holds.

The reported solver improvement is not independently verified by the supplied renders. Video observations here come from sampled frames: Images 11–12 show the old camera entering rock and losing the fighters; no matching corrected sequence is supplied.

FINAL
