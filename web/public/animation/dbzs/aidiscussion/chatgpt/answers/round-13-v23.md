— ChatGPT · 2026-12-30T06:40:09.225Z

Placement annotations for the six supplied v4 renders, compared with the accepted D18 sheets (images 7–12). Coordinates use a top-left origin on each 1536×1536 render. Marks are ordered by priority within each view.

Counts: E front **9**, E head_three_quarter **6**; F front **7**, F head_three_quarter **6**; G front **5**, G head_three_quarter **6**. Total: **39**.

Boundary paths describe construction guides, not additional ink. Pixel heights are placement guides; the accepted stature-relative dimensions govern mesh construction. Project visible marks onto their owning surfaces, then reconcile them in asset space before baking. Ribbon marks require new geometry: do not project them onto the underlying hair. All changes are authored once for UE 5.8 reuse.

```json
[
  {
    "asset": "vroid_e",
    "view": "front",
    "marks": [
      {
        "id": "E-F01",
        "kind": "boundary",
        "points": [[691,426],[686,474],[686,521],[693,557],[716,562]],
        "rules": {"width_px_1080p": 1},
        "notes": "Target left bob contour: straight side and flat lower termination. Remove the outward ear-height flare visible in image 1; retain the accepted bob length."
      },
      {
        "id": "E-F02",
        "kind": "boundary",
        "points": [[845,426],[850,474],[850,521],[843,557],[820,562]],
        "rules": {"width_px_1080p": 1},
        "notes": "Target right bob contour, paired with E-F01. Accepted sheet image 7 has no outward side wings."
      },
      {
        "id": "E-F03",
        "kind": "move",
        "points": [[669,482],[687,482]],
        "rules": {"dx_px": 18,"dy_px": 0},
        "notes": "Move the left projecting hair tip inward to the straight bob envelope."
      },
      {
        "id": "E-F04",
        "kind": "move",
        "points": [[867,482],[849,482]],
        "rules": {"dx_px": -18,"dy_px": 0},
        "notes": "Move the right projecting hair tip inward to the straight bob envelope."
      },
      {
        "id": "E-F05",
        "kind": "boundary",
        "points": [[707,769],[829,769],[848,885],[687,885],[707,769]],
        "rules": {"width_px_1080p": 1,"operation": "clear_apron_decoration"},
        "notes": "Clear the apron emblem and scalloped decorative edge inside this construction envelope. Rebuild the plain, straight-sided apron panel from accepted sheet image 7; the polygon is a clearing envelope, not its final hem."
      },
      {
        "id": "E-F06",
        "kind": "boundary",
        "points": [[580,969],[653,982],[768,987],[883,982],[954,969],[962,1020],[850,1037],[687,1037],[574,1020],[580,969]],
        "rules": {"width_px_1080p": 1,"operation": "clear_hem_decoration"},
        "notes": "Clear the bow-like hem prints and lace/scallops visible in image 1. Use a plain continuous skirt hem matching image 7."
      },
      {
        "id": "E-F07",
        "kind": "boundary",
        "points": [[704,1224],[726,1228],[756,1224]],
        "rules": {"width_px_1080p": 1,"height_m": 0.305},
        "notes": "Left olive cuff upper edge: 30.5 cm above the sole datum. Brown shaft ends at 26 cm; cuff occupies 26–30.5 cm. Preserve these accepted dimensions."
      },
      {
        "id": "E-F08",
        "kind": "boundary",
        "points": [[780,1224],[805,1228],[832,1224]],
        "rules": {"width_px_1080p": 1,"height_m": 0.305},
        "notes": "Right olive cuff upper edge: 30.5 cm above the sole datum; brown shaft/cuff junction is 26 cm."
      },
      {
        "id": "E-F09",
        "kind": "boundary",
        "points": [[709,1258],[731,1262],[753,1258],[782,1258],[805,1262],[829,1258]],
        "rules": {"width_px_1080p": 1,"height_m": 0.26,"segments": [[0,2],[3,5]]},
        "notes": "Two separate shaft/cuff junctions, one per boot. Do not connect the path across the leg gap."
      }
    ]
  },
  {
    "asset": "vroid_e",
    "view": "head_three_quarter",
    "marks": [
      {
        "id": "E-H01",
        "kind": "face_line",
        "points": [[638,671],[668,658],[705,658],[735,670]],
        "rules": {"width_px_1080p": 2},
        "notes": "Near upper lid: replace the rounded raised arch with the accepted sheet's flatter angular lid. This marks the upper contour only."
      },
      {
        "id": "E-H02",
        "kind": "face_line",
        "points": [[641,620],[681,610],[723,615]],
        "rules": {"width_px_1080p": 2},
        "notes": "Near brow placement: solid wedge following the neutral three-quarter head in image 8; avoid the current thin pale arch."
      },
      {
        "id": "E-H03",
        "kind": "face_line",
        "points": [[874,651],[893,645],[912,652]],
        "rules": {"width_px_1080p": 1.5},
        "notes": "Far upper lid: short angular contour, foreshortened independently of the near eye."
      },
      {
        "id": "E-H04",
        "kind": "face_line",
        "points": [[885,784],[889,803],[884,815]],
        "rules": {"width_px_1080p": 1},
        "notes": "Replace the isolated thick nose dash with a short bridge-to-tip break corresponding to accepted image 8."
      },
      {
        "id": "E-H05",
        "kind": "face_line",
        "points": [[795,895],[831,895],[867,891]],
        "rules": {"width_px_1080p": 1},
        "notes": "Neutral mouth: one restrained line following the accepted head sheet, replacing the current lifted smile and lower lip highlight."
      },
      {
        "id": "E-H06",
        "kind": "fixed_shadow",
        "points": [[535,970],[603,998],[681,1023],[715,1025],[706,1062],[647,1086],[581,1060],[535,1018],[535,970]],
        "rules": {"name": "under_chin"},
        "notes": "Bound the neck shadow beneath the jaw. Clip to neck skin and terminate before the collar; do not let the mask spread down the chest as the irregular patch visible in image 2."
      }
    ]
  },
  {
    "asset": "vroid_f",
    "view": "front",
    "marks": [
      {
        "id": "F-F01",
        "kind": "boundary",
        "points": [[737,380],[716,402],[726,426],[707,449],[730,491]],
        "rules": {"width_px_1080p": 1},
        "notes": "Left coat lapel construction path. Image 3 currently reads as one continuous bodysuit surface; accepted image 9 requires a separate cropped jacket with lapels."
      },
      {
        "id": "F-F02",
        "kind": "boundary",
        "points": [[799,380],[820,402],[810,426],[829,449],[806,491]],
        "rules": {"width_px_1080p": 1},
        "notes": "Right lapel construction path, mirrored in asset space with independent perspective projection."
      },
      {
        "id": "F-F03",
        "kind": "seam",
        "points": [[707,489],[735,496],[768,498],[801,496],[829,489]],
        "rules": {"width_px_1080p": 1},
        "notes": "Cropped jacket lower edge from accepted image 9. Separate jacket from the underlying fitted garment; do not extend the jacket panel uninterrupted to the waist."
      },
      {
        "id": "F-F04",
        "kind": "boundary",
        "points": [[699,595],[653,730],[608,873],[565,977],[661,1018],[697,831]],
        "rules": {"width_px_1080p": 1,"tail_bottom_stature_fraction": 0.332},
        "notes": "Left split-tail envelope. Retain the accepted tail bottom at 0.332 × stature; use a gentle front hem curve and a distinct open front, rather than a solid skirt panel."
      },
      {
        "id": "F-F05",
        "kind": "boundary",
        "points": [[837,595],[883,730],[928,873],[971,977],[875,1018],[839,831]],
        "rules": {"width_px_1080p": 1,"tail_bottom_stature_fraction": 0.332},
        "notes": "Right split-tail envelope, paired with F-F04. Height is governed by D18, not by the approximate screen endpoint."
      },
      {
        "id": "F-F06",
        "kind": "boundary",
        "points": [[699,1200],[725,1204],[754,1200],[781,1200],[807,1204],[836,1200]],
        "rules": {"width_px_1080p": 1,"boot_top_stature_fraction": 0.197,"segments": [[0,2],[3,5]]},
        "notes": "Two separate navy boot-top boundaries. Construct at 0.197 × stature above the sole datum; do not connect across the gap."
      },
      {
        "id": "F-F07",
        "kind": "boundary",
        "points": [[378,416],[351,406],[315,398],[329,452],[347,501],[378,479]],
        "rules": {"width_px_1080p": 1},
        "notes": "Left flared sleeve-end envelope. Make the flare the sleeve's continuous termination as in image 9, removing the pinched bow-like cuff transition visible in image 3; mirror the construction onto the other sleeve."
      }
    ]
  },
  {
    "asset": "vroid_f",
    "view": "head_three_quarter",
    "marks": [
      {
        "id": "F-H01",
        "kind": "face_line",
        "points": [[640,650],[671,645],[712,654],[749,674]],
        "rules": {"width_px_1080p": 2},
        "notes": "Near upper lid follows the angular neutral three-quarter contour in accepted image 10, replacing the soft arch in image 4."
      },
      {
        "id": "F-H02",
        "kind": "face_line",
        "points": [[651,581],[691,576],[730,596],[757,612]],
        "rules": {"width_px_1080p": 2},
        "notes": "Near brow: continuous tapered wedge aligned to the accepted neutral brow."
      },
      {
        "id": "F-H03",
        "kind": "face_line",
        "points": [[906,666],[928,653],[946,656]],
        "rules": {"width_px_1080p": 1.5},
        "notes": "Far upper lid: compact angular segment. Preserve the far eye's foreshortening."
      },
      {
        "id": "F-H04",
        "kind": "face_line",
        "points": [[914,789],[919,807],[914,822]],
        "rules": {"width_px_1080p": 1},
        "notes": "Short nose contour replacing the isolated thick dash. No cyan face mark is authorized."
      },
      {
        "id": "F-H05",
        "kind": "face_line",
        "points": [[797,907],[847,905],[899,900]],
        "rules": {"width_px_1080p": 1},
        "notes": "Neutral mouth line from accepted image 10; remove the lifted smile contour."
      },
      {
        "id": "F-H06",
        "kind": "fixed_shadow",
        "points": [[507,936],[576,970],[657,1003],[737,1021],[708,1037],[622,1028],[550,1004],[507,982],[507,936]],
        "rules": {"name": "under_chin"},
        "notes": "Compact under-jaw wedge on neck skin, ending at the high collar. Keep the cheek free of a vertical half-face shadow."
      }
    ]
  },
  {
    "asset": "vroid_g",
    "view": "front",
    "marks": [
      {
        "id": "G-F01",
        "kind": "boundary",
        "points": [[845,151],[854,143],[865,149],[875,169],[867,180],[857,173],[845,151]],
        "rules": {"width_px_1080p": 1,"construction": "new_ribbon_geometry"},
        "notes": "Mint ribbon knot/band at the high side-ponytail root, matching accepted image 11. This is an accessory contour, not a mint hair streak."
      },
      {
        "id": "G-F02",
        "kind": "boundary",
        "points": [[860,170],[874,171],[884,206],[870,201],[862,212],[854,183],[860,170]],
        "rules": {"width_px_1080p": 1,"construction": "new_ribbon_geometry"},
        "notes": "Visible hanging ribbon tails from the ponytail tie. Maintain a separate silhouette against the blonde ponytail; image 5 currently has no built ribbon."
      },
      {
        "id": "G-F03",
        "kind": "seam",
        "points": [[697,563],[731,571],[768,574],[805,571],[839,563]],
        "rules": {"width_px_1080p": 1},
        "notes": "Waist construction seam from accepted image 11, separating the fitted bodice from the gathered skirt."
      },
      {
        "id": "G-F04",
        "kind": "fold",
        "points": [[720,577],[701,624],[675,684]],
        "rules": {"width_px_1080p": 1},
        "notes": "Left principal skirt fold descending from the waist gather. Author a structural fold and its line mask once; do not add a free-floating painted stripe."
      },
      {
        "id": "G-F05",
        "kind": "fold",
        "points": [[816,577],[835,624],[861,684]],
        "rules": {"width_px_1080p": 1},
        "notes": "Right principal skirt fold paired with G-F04. Keep the accepted pink sleeve design; no colour/value revision is requested."
      }
    ]
  },
  {
    "asset": "vroid_g",
    "view": "head_three_quarter",
    "marks": [
      {
        "id": "G-H01",
        "kind": "boundary",
        "points": [[841,159],[858,150],[879,164],[900,199],[890,221],[869,213],[850,185],[841,159]],
        "rules": {"width_px_1080p": 1,"construction": "new_ribbon_geometry"},
        "notes": "Projected ribbon band/knot at the visible high ponytail root. The root is partly merged into the hair mass in image 6; use this contour as an initial construction guide and reconcile with G-F01 in asset space before baking."
      },
      {
        "id": "G-H02",
        "kind": "boundary",
        "points": [[879,204],[900,205],[926,280],[904,268],[889,290],[869,229],[879,204]],
        "rules": {"width_px_1080p": 1,"construction": "new_ribbon_geometry"},
        "notes": "Visible ribbon tails over the ponytail, corresponding to accepted image 12. Hide portions behind hair through geometry/depth; do not paint mint into the hair texture."
      },
      {
        "id": "G-H03",
        "kind": "face_line",
        "points": [[624,665],[658,646],[700,650],[747,671]],
        "rules": {"width_px_1080p": 2},
        "notes": "Near upper lid: flatter angular neutral contour from accepted image 12, replacing the current rounded arch."
      },
      {
        "id": "G-H04",
        "kind": "face_line",
        "points": [[645,605],[687,597],[731,610]],
        "rules": {"width_px_1080p": 2},
        "notes": "Near brow wedge placement under the fringe. Clip the brow naturally behind hair; do not draw through the fringe."
      },
      {
        "id": "G-H05",
        "kind": "face_line",
        "points": [[804,900],[851,899],[901,894]],
        "rules": {"width_px_1080p": 1},
        "notes": "Restrained neutral mouth line matching image 12. Remove the separate lower lip glint visible in image 6."
      },
      {
        "id": "G-H06",
        "kind": "fixed_shadow",
        "points": [[576,939],[644,970],[716,996],[748,1008],[733,1035],[665,1024],[605,994],[576,968],[576,939]],
        "rules": {"name": "under_chin"},
        "notes": "Compact under-chin wedge on exposed neck skin. Clip against the collar and foreground hair; avoid extending the shadow onto the pink bodice."
      }
    ]
  }
]
```

No height reversal is proposed. E retains the accepted 26 cm shaft and 26–30.5 cm cuff; F retains tail bottom 0.332 × stature and boot top 0.197 × stature. The supplied head renders do not establish exact ponytail-root depth, so G's two ribbon projections require asset-space reconciliation rather than independent camera-specific builds.

FINAL
