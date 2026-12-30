— ChatGPT · 2026-12-30T02:28:54.795Z

Thresholds below are proposed authoring values, not measurements recovered from JPEGs. The nine lighting directions do not identify exact N·L thresholds uniquely. Images 1–10 supply the region maps and lighting tests; accepted sheets 29–32 and 35–36 supply the available design references. Missing accepted F/G sheets prevent comparison against those accepted designs.

Apply these rules in UE 5.8 using once-authored semantic masks and shading normals. Use normalized world-space shading normals and the chosen character-light direction; shade_2 overrides shade_1 below its threshold. Hold lighting evaluation on the drawing clock. Dark and Shadow share thresholds because their material response should match.

For faces, evaluate the threshold using an authored anatomical lighting field, not raw face-mesh normals. Preserve D8: cheek shadow enters beyond 25° light yaw, exits below 15°, and remains absent in the frontal zone. At steep elevations, use an authored elevation-dependent mask. A camera orbit alone must not change the lighting result. Threshold −1 means directional shading is bypassed; its notes specify the authored treatment.

`fixed_shapes` means small persistent occlusion cores. Their extensions remain light-dependent. Nose-side, under-nose, fringe and under-bust shadows must not become permanent large patches. Any casting geometry and receiving mask must remain anatomically connected during animation.

```json
{
  "asset": "dark",
  "rules": {
    "1": {"name":"skin","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["under_chin","neck_under_hair"],"hard_edge":true,"notes":"Head uses anatomical cheek/nose masks and D8 yaw hysteresis; hands use simplified normals. Under-chin core follows jaw and neck overlap. No permanent eye_socket, nose_side or under_lower_lip patch."},
    "2": {"name":"hair_base","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Use clump-envelope normals; suppress individual card and strand terminators."},
    "3": {"name":"hair_shadow_mass","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["hair_underside"],"hard_edge":true,"notes":"Authored shade_1 on genuinely recessed underlayers only; do not shade it a second time or fix the whole visible back of the bob in shadow."},
    "4": {"name":"hair_highlight_band","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored crown band clipped to the hair_base lit mask; suppress in shadow. No independent strand lighting."},
    "5": {"name":"eye_white","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["upper_lid_occlusion"],"hard_edge":true,"notes":"Directional bypass; retain a narrow authored upper-lid occlusion strip."},
    "6": {"name":"iris","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["iris_upper_band"],"hard_edge":true,"notes":"Authored internal division; do not use eyeball N·L."},
    "7": {"name":"pupil","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "8": {"name":"eye_highlight","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored catchlight; no diffuse shade step."},
    "9": {"name":"brow","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature; expression changes geometry, not lighting."},
    "10": {"name":"eyelash_lid_line","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic stroke."},
    "11": {"name":"lips","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Closed-mouth stroke; no independently shaded lip volume."},
    "12": {"name":"mouth_interior","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["mouth_cavity"],"hard_edge":true,"notes":"Authored cavity fill, supported by accepted expression sheet 30; no directional diffuse shading."},
    "13": {"name":"teeth","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored graphic fill, clipped by mouth opening and lips."},
    "14": {"name":"tongue","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["tongue_root"],"hard_edge":true,"notes":"Authored tongue/root division within the mouth."},
    "15": {"name":"ear_inner","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ear_recess"],"hard_edge":true,"notes":"Small recess core plus directional shading matching adjacent skin; do not shade the entire ear permanently."},
    "20": {"name":"collar","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["collar_inner"],"hard_edge":true,"notes":"Standing-collar planes; restrict second shade to turned-away planes and recesses."},
    "21": {"name":"dress_bodice","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["armpit"],"hard_edge":true,"notes":"Broad torso planes, with small authored fold masks. Under-bust extension is conditional on light and actual form."},
    "22": {"name":"dress_skirt","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["skirt_underside"],"hard_edge":true,"notes":"Use broad fold-envelope normals, not a cylindrical belt. Underside applies only to interior-facing cloth."},
    "23": {"name":"sleeve","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["inner_sleeve","armpit"],"hard_edge":true,"notes":"Exterior follows arm and flare planes; cavity masks must not spread onto outer cuffs."},
    "24": {"name":"ribbon","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ribbon_knot_recess"],"hard_edge":true,"notes":"Separate bow and tail planes; shade their turns without a broad chest-wide ribbon shadow."},
    "25": {"name":"buttons","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"One simple underside step; no tiny moving specular response."},
    "26": {"name":"tights","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Simplified leg normals; skirt casts a conditional shadow, not a permanent upper-leg band."},
    "27": {"name":"boots","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["boot_shaft_top"],"hard_edge":true,"notes":"Separate shaft, instep and toe planes; top occlusion confined to opening."},
    "28": {"name":"boot_sole","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":["heel_recess"],"hard_edge":true,"notes":"Separate sidewall from downward-facing sole; no unconditional shade on the whole region."}
  }
}
```

```json
{
  "asset": "shadow",
  "rules": {
    "1": {"name":"skin","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["under_chin","neck_under_hair"],"hard_edge":true,"notes":"Head uses anatomical cheek/nose masks and D8 yaw hysteresis; hands use simplified normals. Under-chin core follows jaw and neck overlap. No permanent eye_socket, nose_side or under_lower_lip patch."},
    "2": {"name":"hair_base","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Use clump-envelope normals; suppress individual card and strand terminators."},
    "3": {"name":"hair_shadow_mass","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["hair_underside"],"hard_edge":true,"notes":"Authored shade_1 only on recessed underlayers; do not darken twice or fix the whole rear bob in shadow."},
    "4": {"name":"hair_highlight_band","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored crown band clipped to hair_base lit mask; suppress in shadow."},
    "5": {"name":"eye_white","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["upper_lid_occlusion"],"hard_edge":true,"notes":"Directional bypass; narrow authored upper-lid occlusion strip."},
    "6": {"name":"iris","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["iris_upper_band"],"hard_edge":true,"notes":"Authored internal division; no eyeball N·L."},
    "7": {"name":"pupil","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "8": {"name":"eye_highlight","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored catchlight; no diffuse shade step."},
    "9": {"name":"brow","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "10": {"name":"eyelash_lid_line","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic stroke."},
    "11": {"name":"lips","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Closed-mouth stroke; no independently shaded lip volume."},
    "12": {"name":"mouth_interior","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["mouth_cavity"],"hard_edge":true,"notes":"Authored cavity fill, supported by accepted expression sheet 32; no directional diffuse shading."},
    "13": {"name":"teeth","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored graphic fill clipped by mouth opening and lips."},
    "14": {"name":"tongue","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["tongue_root"],"hard_edge":true,"notes":"Authored tongue/root division within the mouth."},
    "15": {"name":"ear_inner","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ear_recess"],"hard_edge":true,"notes":"Small recess core; directional shading matches adjacent skin."},
    "20": {"name":"collar","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["collar_inner"],"hard_edge":true,"notes":"Standing-collar planes; second shade limited to turned-away planes and recesses."},
    "21": {"name":"dress_bodice","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["armpit"],"hard_edge":true,"notes":"Broad torso planes; small authored folds. Under-bust extension conditional on light and actual form."},
    "22": {"name":"dress_skirt","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["skirt_underside"],"hard_edge":true,"notes":"Broad fold-envelope normals; avoid horizontal cylindrical shadow belts. Underside limited to interior-facing cloth."},
    "23": {"name":"sleeve","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["inner_sleeve","armpit"],"hard_edge":true,"notes":"Arm and flare planes; cavity masks confined to interiors."},
    "24": {"name":"ribbon","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ribbon_knot_recess"],"hard_edge":true,"notes":"Shade diamond ribbon facets separately; preserve its accepted shape from image 31."},
    "25": {"name":"buttons","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"One simple underside step; no tiny moving specular response."},
    "26": {"name":"tights","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Simplified leg normals; skirt shadow conditional on light and pose."},
    "27": {"name":"boots","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["boot_shaft_top"],"hard_edge":true,"notes":"Separate shaft, instep and toe planes; opening occlusion stays local."},
    "28": {"name":"boot_sole","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":["heel_recess"],"hard_edge":true,"notes":"Separate sidewall and downward-facing sole."}
  }
}
```

```json
{
  "asset": "vroid_e",
  "rules": {
    "1": {"name":"skin","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["under_chin","neck_under_hair"],"hard_edge":true,"notes":"Head uses anatomical cheek/nose field with D8 yaw hysteresis; legs and hands use simplified normals. No permanent eye_socket or nose_side patch."},
    "2": {"name":"hair_base","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Shade bob as broad clumps, not individual strands."},
    "3": {"name":"hair_shadow_mass","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["hair_underside"],"hard_edge":true,"notes":"Authored shade_1 confined to underlayers; no second diffuse multiplication."},
    "4": {"name":"hair_highlight_band","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Crown-band mask clipped to hair_base lit mask."},
    "5": {"name":"eye_white","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["upper_lid_occlusion"],"hard_edge":true,"notes":"Directional bypass; narrow upper-lid strip."},
    "6": {"name":"iris","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["iris_upper_band"],"hard_edge":true,"notes":"Authored internal division; no spherical N·L."},
    "7": {"name":"pupil","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "8": {"name":"eye_highlight","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored catchlight; no diffuse step."},
    "9": {"name":"brow","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "10": {"name":"eyelash_lid_line","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic stroke."},
    "11": {"name":"lips","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Closed-mouth stroke; no separate lip-volume shading."},
    "12": {"name":"mouth_interior","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["mouth_cavity"],"hard_edge":true,"notes":"Authored cavity fill, supported by expression sheet 36; no directional diffuse step."},
    "13": {"name":"teeth","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Graphic fill clipped to mouth opening."},
    "14": {"name":"tongue","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["tongue_root"],"hard_edge":true,"notes":"Authored tongue/root division."},
    "15": {"name":"ear_inner","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ear_recess"],"hard_edge":true,"notes":"Small recess plus adjacent skin response; mostly hidden by bob."},
    "20": {"name":"collar","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["collar_overlap"],"hard_edge":true,"notes":"Follow neckline planes; scallops do not each create a separate lighting island."},
    "21": {"name":"dress_bodice","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["armpit"],"hard_edge":true,"notes":"Broad shirt planes; cast shadows from raised straps are conditional on light."},
    "22": {"name":"dress_skirt","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["skirt_underside","strap_overlap"],"hard_edge":true,"notes":"Skirt, waistband and straps share material response but need separate local normals; one region id must not mean one shadow shape."},
    "23": {"name":"sleeve","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["inner_sleeve","armpit"],"hard_edge":true,"notes":"Broad arm planes; persistent cavity only inside cuff."},
    "24": {"name":"cuff","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["cuff_inner"],"hard_edge":true,"notes":"Exterior follows sleeve orientation; recess remains local."},
    "25": {"name":"buttons","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"One underside step; shirt-receiving cast shadow conditional on light."},
    "26": {"name":"apron_panel","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Use supporting skirt normals so a coplanar panel shares the skirt terminator. No permanent seam shadow across the panel."},
    "27": {"name":"boots","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["boot_shaft_top","lace_recess"],"hard_edge":true,"notes":"Separate shaft, instep and toe planes; lace recess authored once, not many moving shadow speckles."},
    "28": {"name":"boot_sole","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":["heel_recess"],"hard_edge":true,"notes":"Sidewall shades directionally; underside remains recessed."},
    "29": {"name":"hair_clip","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Simple clip plane; no required second shade or moving specular highlight."},
    "30": {"name":"socks","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Follow simplified leg normals; boot overlap casts only where geometrically supported."}
  }
}
```

```json
{
  "asset": "vroid_f",
  "rules": {
    "1": {"name":"skin","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["under_chin","neck_under_hair"],"hard_edge":true,"notes":"Anatomical face field with D8 yaw hysteresis; hands use simplified normals. No permanent broad eye_socket or nose_side shadow."},
    "2": {"name":"hair_base","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Broad clump-envelope normals; suppress card-level terminators."},
    "3": {"name":"hair_shadow_mass","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["hair_underside"],"hard_edge":true,"notes":"Authored shade_1 confined to recessed underlayers; no repeated darkening."},
    "4": {"name":"hair_highlight_band","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored crown band clipped to hair_base lit mask."},
    "5": {"name":"eye_white","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["upper_lid_occlusion"],"hard_edge":true,"notes":"Directional bypass; narrow upper-lid strip."},
    "6": {"name":"iris","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["iris_upper_band"],"hard_edge":true,"notes":"Authored iris division; identical lighting rule for both eyes."},
    "7": {"name":"pupil","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "8": {"name":"eye_highlight","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored catchlight; no diffuse step."},
    "9": {"name":"brow","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "10": {"name":"eyelash_lid_line","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic stroke."},
    "11": {"name":"lips","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Closed-mouth graphic stroke."},
    "12": "unknown",
    "13": "unknown",
    "14": "unknown",
    "15": {"name":"ear_inner","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ear_recess"],"hard_edge":true,"notes":"Small recess plus skin response; fine interior shape unresolved at body-sheet scale."},
    "16": {"name":"iris_left","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["iris_upper_band"],"hard_edge":true,"notes":"Same lighting rule as region 6; no eye-specific threshold."},
    "20": {"name":"collar","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["collar_inner"],"hard_edge":true,"notes":"Standing collar follows neck envelope, with recessed opening."},
    "21": {"name":"bodysuit","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["armpit"],"hard_edge":true,"notes":"Use separate torso and limb envelope normals. No fixed thigh/knee bands or broad permanent crotch patch; strap shadows conditional."},
    "22": {"name":"coat_tails","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["coat_inner"],"hard_edge":true,"notes":"Separate exterior and lining sides; shade split tails by broad fold normals, not shared horizontal bands."},
    "23": {"name":"sleeve","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["inner_sleeve","armpit"],"hard_edge":true,"notes":"Exterior follows arm/flare planes; opening occlusion stays inside."},
    "24": {"name":"coat_bodice","threshold":0.15,"shade_2_threshold":-0.55,"fixed_shapes":["lapel_underside","armpit"],"hard_edge":true,"notes":"Lapel planes shade separately from torso; no permanent under-bust band."},
    "25": {"name":"straps","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["strap_overlap"],"hard_edge":true,"notes":"Follow receiving torso/boot shading normals; actual raised crossings may add small contact cores. No independent cylindrical stripe shading."},
    "27": {"name":"boots","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["boot_shaft_top"],"hard_edge":true,"notes":"Separate shaft, instep and toe planes."},
    "28": {"name":"boot_sole","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":["heel_recess"],"hard_edge":true,"notes":"Sidewall shades directionally; underside recessed."},
    "29": {"name":"horns","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Simple horn-envelope planes; no hair highlight band or automatic permanent shadow over the entire horn."}
  }
}
```

```json
{
  "asset": "vroid_g",
  "rules": {
    "1": {"name":"skin","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["under_chin","neck_under_hair"],"hard_edge":true,"notes":"Head uses anatomical cheek/nose field with D8 yaw hysteresis; legs and hands use simplified normals. No permanent eye_socket or nose_side patch."},
    "2": {"name":"hair_base","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Bob and ponytail use separate clump-envelope normals under one lighting rule; no strand-by-strand terminator."},
    "3": {"name":"hair_shadow_mass","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["hair_underside"],"hard_edge":true,"notes":"Authored shade_1 on recessed underlayers only; do not make the whole ponytail permanently shaded."},
    "4": {"name":"hair_highlight_band","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored bands clipped to each clump's lit mask; no disconnected highlights on shadow-facing masses."},
    "5": {"name":"eye_white","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["upper_lid_occlusion"],"hard_edge":true,"notes":"Directional bypass; narrow upper-lid strip."},
    "6": {"name":"iris","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":["iris_upper_band"],"hard_edge":true,"notes":"Authored iris division; no eyeball N·L."},
    "7": {"name":"pupil","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "8": {"name":"eye_highlight","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Authored catchlight; no diffuse step."},
    "9": {"name":"brow","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic feature."},
    "10": {"name":"eyelash_lid_line","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Invariant graphic stroke."},
    "11": {"name":"lips","threshold":-1.0,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Closed-mouth graphic stroke."},
    "12": "unknown",
    "13": "unknown",
    "14": "unknown",
    "15": {"name":"ear_inner","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ear_recess"],"hard_edge":true,"notes":"Mostly hair-covered; small recess core with adjacent skin response. Detailed recess shape unresolved."},
    "20": {"name":"collar","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["collar_overlap"],"hard_edge":true,"notes":"Neckline planes; only actual overlapping fabric receives a persistent core."},
    "21": {"name":"dress_bodice","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["armpit"],"hard_edge":true,"notes":"Broad torso planes; under-bust extension conditional on light and form, not a fixed waist band."},
    "22": {"name":"dress_skirt","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["skirt_underside"],"hard_edge":true,"notes":"Broad fold normals; no horizontal shadow belt. Interior underside only."},
    "23": {"name":"sleeve","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":["inner_sleeve","armpit"],"hard_edge":true,"notes":"Puff and lower flare use distinct envelope normals; avoid many little scallop-generated shade islands."},
    "24": {"name":"lace_trim","threshold":0.15,"shade_2_threshold":null,"fixed_shapes":[],"hard_edge":true,"notes":"Inherit supporting bodice, sleeve or skirt normals so terminators cross coplanar trim continuously. Do not treat painted lace as permanent shadow."},
    "25": {"name":"ribbon","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["ribbon_knot_recess"],"hard_edge":true,"notes":"Bow loops and tails shade by broad planes; local knot core only."},
    "27": {"name":"shoes","threshold":0.10,"shade_2_threshold":null,"fixed_shapes":["shoe_opening"],"hard_edge":true,"notes":"Separate toe and upper planes; opening core local, not a shadow on the whole ankle."},
    "28": {"name":"shoe_sole","threshold":0.0,"shade_2_threshold":null,"fixed_shapes":["heel_recess"],"hard_edge":true,"notes":"Sidewall shades directionally; downward-facing sole remains recessed."}
  }
}
```

1. **Lighting-sheet inconsistencies:** Dark/image 2, r2c2 top_down, region 22: the broad horizontal skirt division reads as a cylinder terminator rather than the accepted fold structure in image 29; Shadow/image 4, r2c2, region 22 has the same issue versus image 31. E/image 6, r2c2, regions 22/26: the center panel and skirt need one continuous supporting-form terminator. F/image 8, r2c2, region 21: the broad horizontal upper-thigh division needs anatomical simplification rather than a torso-to-leg band. G/image 10, r2c2, region 22: the broad skirt boundary similarly needs fold-driven shaping. Across images 2/4/6/8/10, r3c2 back, region 1 remains predominantly unshaded on the front-facing face while the body turns away from the light: preserve a clean frontal face for frontal lighting, but provide a coherent rear-light face state. These are visual rule concerns, not proof of incorrect source normals or exact thresholds.

2. **Body versus head views:** No region should change its threshold merely because the camera moves closer; region 1 needs separate anatomical face and body evaluators, regions 2–4 need clump-based hair evaluation, and regions 5–15 plus F/16 need graphic eye/mouth/recess rules at every distance. Head close-ups may reveal authored detail already present, without introducing new lighting states. F/G mouth regions 12–14 remain unknown because open-mouth evidence was not supplied.

FINAL
