# Ear rebuild plan v39 — Dark and Shadow

Round 29. Plan only. No mesh change is proposed for locked face features. Design choices are labelled **recommendation**. Anatomy facts are from pages opened for this plan.

## Locked (not reopened)

Dark + Shadow v1.7, height 1.777 m, 6 heads. Eyes v1.7. Twins, matching faces intended. Nose and mouth at L0, face line ink `#1f1716`. Nose shadow follows the light. Canyon and sky. Zero AI in rendering: real-time Unreal 5.8 toon, Blender for modelling. Sheets are the design target (D18).

Head height used below: 1.777 m / 6 = **296.2 mm**.

## Measurement conventions

- **Long axis:** one 3D direction from the centre of the attachment root to the tip. It is not two stacked rotations.
- **Elevation:** angle of that direction above the horizontal plane.
- **Backward sweep:** angle, in the horizontal plane, from the outward lateral axis toward the back of the head.
- **Front projection:** angle of the projected long axis above horizontal in the front view, `atan2(up, lateral)`.
- **Side projection:** angle of the projected long axis above horizontal in the side view, `atan2(up, backward)`.
- Both projections are computed from the same direction, so they cannot disagree.
- **Visible length:** hair-edge of the visible root to the tip, divided by head height.
- **Taper:** width of the ear outline divided by root width, measured at 25%, 50% and 75% of the distance **from root to tip**.
- **Root width:** width of the visible ear where it leaves the hair, perpendicular to the long axis.
- Angles in the v35 overlay are the sheet and current baselines used here: Dark front sheet 21.6°, current 31.6°; side sheet 28.3°, current 51.8°. Visible length / head height: sheet Dark about 0.201, current about 0.225. Root width / visible length: sheet Dark left 0.727, current 0.608.

## 1. Anatomy

### Real ear (sources opened)

The auricle is one plate of elastic cartilage covered by thin skin. The helix is the curled outer rim and ends inferiorly in the tail of the helix, which continues into the earlobe. The antihelix runs inside and roughly parallel to the helix and splits above into two crura, anterior and posterior, which enclose the triangular fossa. The scapha is the groove between helix and antihelix. The concha is the deep central bowl, divided by the crus of the helix into the upper cymba and the lower cavum, which leads to the ear canal. The tragus is the flap in front of the canal opening. The antitragus sits opposite it, separated by the intertragic notch, above the lobule. The lobule is the soft lower lobe and is the part with no cartilage; it is skin with connective tissue and fat. The canal is covered in front by the tragus, so the canal reads as a dark opening, not as a painted ring. The helix skin widens anteriorly and blends with the skin over the zygomatic arch. Behind, the fold where the ear meets the mastoid skin is the postauricular sulcus.

Sources opened:
- https://www.kenhub.com/en/library/anatomy/outer-ear
- https://anatomynote.com/external-ear-anatomy-auricle-helix-tragus-landmarks/
- https://entokey.com/surgery-of-the-auricle-and-ear-canal/

From the entokey page, human placement: in profile the longitudinal axis of the auricle is about 30° to a perpendicular through the Frankfurt horizontal, roughly parallel to the mandibular ramus. In a horizontal section the concha–mastoid angle is about 30°, and the scaphoconchal angle is about 90°. Viewed from the front, a normal helix projects no more than about 1.5 cm from the head. These are human reference angles, not measurements of the elf sheet.

Cartilage thickness is not given as a single millimetre figure on those pages. **Recommendation:** model the cartilage plate at 2.0 mm, the rolled helix at a 3.2 mm tube radius on the sheet target, and the lobe as a soft pad about 3.0 mm thick.

### Elf modification (recommendation)

Keep the human interior: antihelix and both crura, triangular fossa, scapha, concha with cymba and cavum, tragus, antitragus, lobe, and the canal shadow. Add length by drawing the **helix and the scapha** out past the human upper rim into one point. Do not lengthen by stretching the lobe or by painting a longer card. The tip is the meeting of the drawn-out helix and scapha, not a separate spike glued on.

Sheet proportions to hit, Dark, from the v35 overlay and the approved head sheet:
- Visible length / head height **0.201** (about **59.5 mm**).
- Root width / visible length **0.727** (about **43.3 mm**).
- Taper, width / root width, root to tip at 25 / 50 / 75%: **0.463 / 0.630 / 0.833** on the sheet left ear. The sheet gets narrower toward the tip; keep that order.
- Front tip included angle on the sheet about **36–41°**. The current front tip is already sharper, about 25–30°. Do not sharpen the front tip further. The blunt read was in 3/4 and side.
- Upper edge on the sheet is nearly straight and nearly horizontal. Do not keep the current sloping concave upper edge.

### One 3D orientation (recommendation)

Sheet Dark projections, front 21.6° and side 28.3° above horizontal, come from one direction:

| | elevation | backward sweep | front projection | side projection |
|---|---:|---:|---:|---:|
| Sheet Dark | 17.69° | 36.33° | 21.6° | 28.3° |
| Current v1.7 | 28.97° | 25.83° | 31.6° | 51.8° |
| L0 overshoot | 15.48° | 36.44° | 19.0° | 25.0° |

L0 is slightly past the sheet: front 19.0° and side 25.0°, both derived from elevation 15.48° and backward sweep 36.44°. Do not rotate the front view and then rotate the side view again. Apply one direction to the ear object, root fixed.

Attachment off the head, **recommendation:** concha–mastoid angle **32°** at the root, close to the human ~30°, so the bowl sits off the skull and the back of the ear has a real sulcus. The tip then follows the long-axis sweep above. Do not flare the whole ear as a flat plate.

### Anime simplification (recommendation)

Stay as geometry: rolled helix, recessed concha, antihelix ridge as a low form, lobe thickness, pointed tip, attachment blend into the cheek and temple.

Become ink, at most two inner lines: (1) the antihelix, continuing into the upper crus, (2) a short helix-inner edge or scapha edge. No ring, no earring loop, no brown patch.

Become shade, two tones plus the base: base skin of the rim, one mid shade on the bowl, one darker cavity for the canal. The toon terminator follows the same light as the face. The nose shadow already follows the light; the ear shade uses that same light direction and does not get a painted fixed shadow.

## 2. Geometry

**Recommendation:** a new ear mesh. Do not push the flat VRoid card further with AT_EarSheet. A card cannot hold a rolled rim, a recessed bowl and a lobe.

Build, box model, Blender:
1. Start from a 8 × 6 quad grid on the lateral plane, root at the head side.
2. Extrude the outer boundary into a helix tube: 6 sides around the roll, radius L0 **3.8 mm**, tapering to **1.6 mm** at the tip.
3. Inset the inner face and push the concha in by L0 **6.5 mm** from the rim plane. Split the bowl into cymba above the crus and cavum below.
4. Raise a low antihelix ridge, about **1.2 mm**, and leave the triangular fossa as a shallow dip between the two crura, about **1.5 mm**.
5. Model the lobe as a rounded pad, thickness L0 **3.6 mm**, no cartilage edge.
6. Draw the helix and scapha to a point. Tip included angle **38°** in front, within the sheet 36–41°.
7. Mirror for the other side. Do not sculpt the face.
8. Solidify is not the rim method; the roll is modelled, so the back of the ear is a real surface and the sulcus can exist.

Topology: quad loops along the helix, one loop around the concha rim, poles only at the tip and at the canal floor. No n-gons on the visible front.

Poly budget per ear, **recommendation:**
- LOD0: **720** triangles.
- LOD1: **360** triangles.
- LOD2: **140** triangles.
Both ears together at LOD0: 1440 triangles.

UVs: one new island per ear, texel density matched to the face. Do not repack or move the face UV islands.

Normals: shade smooth, then Data Transfer of custom normals from a smoothed proxy of the same ear (proxy subdivided once, no sharp helix crease). Alternative if transfer fails: weighted normals, keep sharp off, angle 60°. Goal: no faceted bands across the bowl or the rim. Outline uses the smoothed normals, not the faceted ones.

## 3. Attachment

**Recommendation:** weld the new ear into the head mesh at the cheek and temple. It becomes part of the head, not a separate floating card.

How the locked face, UVs and skinning stay:
- The weld boundary is only the ear-root loop, behind the side hair and along the cheek/temple where the current ear already meets the head.
- Face vertices of the eyes, nose, mouth, and the locked nose and mouth lines are not moved. Freeze those vertices with a vertex group before any weld or relax.
- Only the boundary loop may be relaxed, and only along the existing head surface, by at most **0.5 mm**.
- Face UV islands stay where they are. The ear gets its own island.
- Existing head weights stay. New ear vertices, and only those, are set to **100% head bone**. No hair bone, no cloth bone, no ear bone.

Hair is a separate layer. Cut or mask the hair cards around the ear root so the cards pass behind and in front of the root without crossing the ear volume. Leave a clearance of **2 mm** between hair and ear at rest. Hair sway must not move the ear and must not cut it with a hard vertical edge.

Proof: during a hair-sway clip, render an ear ID pass and a hair ID pass. Count pixels where both IDs claim the same pixel, and count mesh intersections. Both counts must be **0** at yaw 0, 45, 90, 135 and 180. Also record the ear-root vertex positions; they must stay within **1 mm** of the rest pose while the hair moves.

Seam check: sample a 6 px strip across the weld. Colour difference across the join must be under **4/255** per channel, and there must be no dark outline drawn on the join itself.

## 4. Look

Sampled from the approved sheets for this plan, 3×3 patches:

| role | Dark | Shadow |
|---|---|---|
| rim / base | `#F6DFCC` | `#FADDCE` |
| bowl | `#C99A87` | `#CA9886` |
| inner fold | `#6B5345` | `#342019` |
| outline | `#312B2C` | `#12100E` |

Face line ink stays locked at `#1f1716`. Ear outline may stay the sheet ear outline colours above; inner lines use the fold colour, not a new black.

Line method, **recommendation:** inverted-hull outline on the ear silhouette, weight L0 **2.4 px** at sheet-head scale, stepping down toward the current ~1 px. Sheet outline is about 2 px. Inner ink is a texture or a second thin line, not a hull. Inner line weight **1.2 px**. Do not draw a ring.

Cavity: bake AO / cavity from the recessed concha and canal into the shade mask, so the bowl darkens because it is deep. Strength readable, not a brown stamp. Canal is the darkest spot, small, at the cavum, hidden partly by the tragus.

Shade follows the light, the same way the locked nose shadow follows the light. Use the face toon light vector. Two shade steps only: bowl mid tone, canal dark. Rim stays base. No fixed painted stripe.

## 5. Unreal

1. Export the head with the welded ears from Blender, FBX, apply transforms, smoothing groups from custom normals.
2. Import into Unreal 5.8 as a skeletal mesh. Confirm the ear vertices are weighted 100% to the head bone.
3. Assign the existing face toon material to the head, and the ear colours above on the ear UV island. Do not change the locked face material response, and do not change the nose-shadow light rule.
4. Hair stays its own mesh and material.
5. Turntable: front, 3/4, side, back, plus the opposite 3/4. Same camera height as the sheet heads.
6. Hair-sway test at yaw 0/45/90/135/180.

The render must show: a rolled rim, a recessed bowl with a small canal shadow, a lobe with thickness, a pointed tip, the ear fused to the cheek with no seam, hair passing around the root without a vertical cut, and shade moving when the light moves.

This is engine output only. No image-model frame is part of the deliverable.

## 6. Acceptance tests

Alignment for silhouette IoU: scale both images by head height, align on the eye line and the head midline, not on the ear tip. Compare the ear silhouette only.

| test | pass |
|---|---|
| Front silhouette IoU vs sheet | ≥ 0.85 |
| 3/4 silhouette IoU vs sheet | ≥ 0.80 |
| Side silhouette IoU vs sheet | ≥ 0.75 |
| Depth in 3/4 | rim, bowl and lobe read as separate tones or lines; bowl darker than rim |
| Hair–ear intersection pixels under sway | 0 at yaw 0/45/90/135/180 |
| L/R symmetry of the long-axis direction | within ±2° |
| Seam at attachment | no visible line; colour step < 4/255 |
| Ear stays put while hair moves | ≤ 1 mm |
| Front tip included angle | 36–41° |
| Locked face | eyes, nose, mouth, face ink and nose-shadow rule unchanged |

Current Dark silhouette IoU from v35 was front 0.773 and side 0.563, so these thresholds are above the current result.

## Ladders

Baseline for every ladder: **the current v1.7 ear**. L0 is the clearly readable overshoot. L1, L2 and L3 step 20%, 35% and 50% of the way from L0 back toward that current ear:

`value = L0 + fraction × (current − L0)`

Orientation is laddered as one direction. Elevation and backward sweep are interpolated together, and the front and side projections are recomputed from that direction. They are not laddered as independent rotations.

| step | elevation | backward sweep | front projection | side projection |
|---|---:|---:|---:|---:|
| L0 | 15.48° | 36.44° | 19.00° | 25.00° |
| L1 −20% | 18.43° | 34.32° | 21.97° | 30.58° |
| L2 −35% | 20.57° | 32.73° | 24.04° | 34.76° |
| L3 −50% | 22.64° | 31.13° | 25.98° | 38.89° |
| current baseline | 28.97° | 25.83° | 31.6° | 51.8° |
| sheet | 17.69° | 36.33° | 21.6° | 28.3° |

L1 lands nearest the sheet projections.

| dial | baseline current | sheet | L0 | L1 −20% | L2 −35% | L3 −50% |
|---|---:|---:|---:|---:|---:|---:|
| visible length / head height | 0.225 | 0.201 | 0.192 | 0.199 | 0.204 | 0.209 |
| helix rim roll radius, mm | 0.4 | 3.2 | 3.8 | 3.12 | 2.61 | 2.10 |
| concha bowl depth, mm | 0.5 | 5.5 | 6.5 | 5.30 | 4.40 | 3.50 |
| lobe thickness, mm | 0.3 | 3.0 | 3.6 | 2.94 | 2.445 | 1.95 |
| outline weight, px at sheet-head scale | 1.0 | 2.0 | 2.4 | 2.12 | 1.91 | 1.70 |

Current rim, bowl and lobe baselines are estimates of a flat card, not measured depths: the current ear has no modelled roll, bowl or lobe. Sheet rim, bowl and lobe millimetres are recommendations for the readable target, not pixel measurements.

Show L0–L3 side by side, front, 3/4 and side, next to the sheet.

## Image

No image-model redraw was made. The request says a redraw “would help” and does not name a file or explicitly permit an image model on the E3 frame.
