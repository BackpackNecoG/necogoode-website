# Ear root zone v40 — clay geometry review

Round 30. Geometry only. The blade silhouette is accepted and is not re-graded. Locked items stay closed: Dark + Shadow v1.7 (1.777 m, 6 heads), face (eyes, nose, mouth L0), twins, canyon/sky, zero AI in rendering.

The one item is the root zone: concha, tragus, antitragus, lobe, where the helix ends, and how the ear joins the head.

## Scale

Head height = 1.777 m / 6 = **296.2 mm** (the request says about 297 mm). Build numbers from `clay_numbers.json`, tag L1: root-to-tip length **112 mm**, helix rim radius **3.2 mm**, concha depth dial **8 mm**, lobe dial **5 mm**, root width **52 mm**, root centre R (0.0916, 0.0141, 1.5733). Weld: open edges on ear/skirt **4**, open edges touching new **8**, face-lip snap **18** verts, max move **9.0 mm**.

Values marked **estimate** were read from the clay images or from the request's "~40 mm" pad, not from a mesh measurement. Design choices are **recommendations**.

## What the clay shows

Input 1, four root close-ups: the root is a broad flat pad lying in the head surface. The concha is a faint dent, not a bowl. A black triangular see-through gap sits at the front-lower root, between the body seam and the face lip. The helix is a tube along the top edge only, and it ends in a dark open cap at the root. It does not wrap down into the lobe. The lower edge has its own thin lip that never meets that tube.

Input 2, bald head: the same flat root and the gap read in 3/4 and side. Input 3: hair hides part of the root, but the bare views still fail.

The build script explains the pad. The first 3 rows are lofted from the notch outline, resampled to 40 points, and blended to the ear profile by row 3. Stations are denser at the root: row 3 is at **6.4 mm** along the axis, row 4 at **9.4 mm**. So about the first 9 mm of the ear is forced to the notch shape and lies in the head surface. The authored bowl centre is at u = 0.13 × 112 = **14.6 mm**, just outside that blend, but the root around it is the lofted pad.

Authored bowl, computed from the script heightfield before the loft: maximum wall angle along the axis **59.1°**, across the ear **44.3°**. The weaker wall is why a depth dial of 8 mm still reads as a shallow dent once the root is flattened.

## a. Join strategy

**Recommendation: do not keep the notch loft.** It makes the root inherit the notch, which is the flat pad.

**Pick: a separate closed shell, with its own root cap, sunk into a temple patch after the notch is filled with head skin.** Then weld the intersection curve. Do not boolean-remesh the face.

Why not boolean union plus local remesh: it can close a gap, but a remesh beside the face/body seam can move locked face vertices and destroy the authored ear loops. Keep it only as a fallback if the intersection weld leaves open edges.

Steps:
1. On a copy, remove the lofted ear and skirt. Restore the notch.
2. Fill the notch with head skin. Bridge the body boundary to the face lip so the seam is one closed patch **before** the ear is added. This is the gap fix. The earlier face-lip snap moved 18 verts by up to 9.0 mm and the gap is still there, so do not snap the lip again onto the skirt.
3. Do not move eyes, nose, mouth, or the locked face lines. The fill stays on the notch and the seam lip around it.
4. Cap the ear root with a shallow dome, sunk **4 mm** inside the head. The visible join is the curve where the shell meets the temple, not the notch outline.
5. Cut a matching loop in the temple patch along that intersection. Delete the buried cap. Bridge the two loops. New verts 100% HeadBase.
6. Confirm 0 open edges and 0 non-manifold edges on the new join.

## b. Root size and placement

Keep the accepted blade. The **52 mm** root width is the ear cross-section. The flat pad is the lofted skirt, about **40 mm** as the request states (estimate). Shrink the footprint on the head, not the blade.

**Recommendation**, attachment oval on the temple:
- height **30 mm**
- depth, front to back, **20 mm**

This fits inside the ~40 mm pad, so the pad is no longer the visible root.

Placement, side view, **estimates** from the Dark side sheet, using head height 296.2 mm:
- Attachment centre stays at the current root centre height, z = 1.5733 m.
- Top of the attachment is about **8 mm above the eye line**.
- Tragus sits about **4 mm below the eye line**, in front of the canal, and about **6 mm behind the cheek/jaw line** where the jaw turns up toward the ear. It does not sit on the jaw.
- Bottom of the lobe is about **at the nose base**, and about **18 mm above the jaw angle**.

Root-zone parts, L0 recommendations:
- Concha opening: width **18 mm**, height **20 mm**. Fits inside the 52 mm root section.
- Tragus: width **7 mm**, height **9 mm**, projection **5.0 mm** forward over the canal.
- Antitragus: width **6 mm**, height **5 mm**, projection **2.5 mm**.
- Lobe: height **16 mm**, width **16 mm**, thickness **6.0 mm**.

Fit: concha opening height 20 mm is inside the 52 mm root section. Attachment height 30 mm is smaller than the ~40 mm pad and smaller than the 52 mm section, because the section includes the free blade leaving the head.

## c. Making the concha read in clay

Depth alone is not enough. The current dial is already 8 mm, and the close-ups still barely show a bowl, because the root is flat and the across-ear wall is only about 44°.

**Recommendation, L0:**
- Bowl depth **9.6 mm**, measured from the rim plane down to the floor.
- Wall steepness **72°** on the inner wall, from floor to rim. Run = 9.6 / tan(72°) = **3.1 mm**.
- Antihelix rim **3.0 mm** above the surrounding front surface. Floor-to-crest wall = 9.6 + 3.0 = **12.6 mm**.
- Opening **18 × 20 mm**.
- Floor: shallow dish, not a flat plate. Canal pit **3.0 mm** deeper at the front-lower floor, under the tragus.

Thickness fit: back shell is **2.2 mm**. A 9.6 mm bowl cannot be cut into a 2.2 mm shell. Give the bowl a floor **1.5 mm** thick and let the back of the concha bulge backward. If the root plate from front surface to back surface is **8 mm**, the posterior bulge is 9.6 + 1.5 − 8 = **3.1 mm** behind the normal back surface. If the plate is thinner, bulge by the difference. Do not pierce the back.

Clay light test: one directional light, **30°** from the concha front plane, from above and slightly in front. The inner wall must fall into shadow, and the rim and antihelix must stay lit. Compare mean luminance of the inner wall with the lit rim. Pass if the wall is at least **15%** darker.

## d. Helix path, one continuous swept tube

**Recommendation.** One tube, no open cap.

1. Start at the **helix crus inside the concha**, above the canal, on the front wall of the bowl, about **4 mm** above the canal pit. Radius **1.8 mm**.
2. Run forward and up to the upper root, then along the **top edge** to the tip. Do not change the accepted top-edge silhouette.
3. Turn around the tip and return along the **lower edge**.
4. Continue down into the **lobe** and end by sinking into the lobe pad. Close the end inside the lobe. No open cap at the root.

Radius profile:
| place | radius |
|---|---:|
| crus start | 1.8 mm |
| upper root | 3.2 mm |
| mid blade | 2.4 mm |
| tip | 0.7 mm |
| lower edge, returning | 1.8 mm |
| lobe entry | 1.2 mm |
| end inside lobe | 0.6 mm, buried |

Fit with the lobe: full rim diameter is 2 × 3.2 = **6.4 mm**. Lobe thickness L0 is **6.0 mm**, so the tube must thin to **1.2 mm** radius (**2.4 mm** diameter) before it enters the lobe. The current top tube ends at the root with an open cap, and the lower lip is a separate roll. Join those into this one path.

## e. Ladders

Baseline: **the current clay L1**. L0 is the clearly readable overshoot. L1, L2 and L3 step 20%, 35% and 50% of the way from L0 back toward that current clay:

`value = L0 + fraction × (current − L0)`

| dial | current clay | L0 | L1 −20% | L2 −35% | L3 −50% |
|---|---:|---:|---:|---:|---:|
| concha depth, mm | 8.0 | 9.6 | 9.28 | 9.04 | 8.80 |
| concha wall steepness, deg | 44.3 | 72.0 | 66.46 | 62.305 | 58.15 |
| antihelix rim above front, mm | 1.5 | 3.0 | 2.70 | 2.475 | 2.25 |
| concha opening width, mm | 14.0 | 18.0 | 17.20 | 16.60 | 16.00 |
| concha opening height, mm | 16.0 | 20.0 | 19.20 | 18.60 | 18.00 |
| tragus projection, mm | 2.0 | 5.0 | 4.40 | 3.95 | 3.50 |
| attachment height, mm | 40.0 | 30.0 | 32.00 | 33.50 | 35.00 |
| attachment depth, mm | 32.0 | 20.0 | 22.40 | 24.20 | 26.00 |
| helix crus radius, mm | 3.2 | 1.8 | 2.08 | 2.29 | 2.50 |
| lobe thickness, mm | 5.0 | 6.0 | 5.80 | 5.65 | 5.50 |
| lobe height, mm | 8.0 | 16.0 | 14.40 | 13.20 | 12.00 |

Baselines that are not build numbers:
- Wall steepness **44.3°** is computed from the script heightfield, across the ear.
- Attachment height **40 mm** is the request's "~40 mm" pad, an estimate.
- Antihelix 1.5 mm, opening 14 × 16 mm, tragus projection 2.0 mm, attachment depth 32 mm, and lobe height 8 mm are **estimates** from the clay close-ups and the script's small relief, not recorded build numbers.
- Concha depth 8.0, rim 3.2 and lobe thickness 5.0 are from `clay_numbers.json`.

Show L0–L3 side by side on the bare root, 3/4, side and low angle.

## f. Checks

Each check measures the thing it names.

1. **Flat region.** In the root zone, grow connected patches where neighbouring vertex normals differ by less than **8°**. Measure each patch diameter. Fail if any patch diameter is greater than **8 mm**.
2. **Concha wall shadow.** Raking light **30°** from the concha front plane. Inner wall mean luminance at least **15%** darker than the lit rim.
3. **Open edges.** Count boundary edges on the ear, skirt and join. Pass = **0**. Current clay: 4 on ear/skirt, 8 touching new.
4. **See-through pixels.** Bare-ear renders, black background, views front, 3/4, side, back and low. Count background pixels visible through the root. Pass = **0** in every view.
5. **Helix continuous.** The helix tube is one connected component, and it has **0** boundary edges. No open cap at the root.
6. **Locked face.** Eyes, nose, mouth and face lines unchanged.

## Sketch

An AI sketch was generated and inspected, then not committed. It is labelled "AI TARGET, NOT ENGINE OUTPUT", but it shows a human auricle, not the elf blade, and the two panels are the same view rather than 3/4 and side. It does not show the proposed root correctly.
