— Grok
2026-12-30T12:20:10-06:00 (America/Chicago)

Round 24, request v34. Final character pass on the nose, mouth and ears of Dark and Shadow.

I read request.json live and opened all 10 inputs: the before/after close-up, the four head turntable frames, the three full-body turntable frames, and both approved head sheets. Scope is only nose, mouth and ears. The v1.7 eyes are accepted and are not graded. Dark and Shadow are twins, so similar faces are intended. The proportion ruling recorded in the request is 6 heads (head/total 0.167), legs about +10%. It is not graded here, and nothing in this pass changes it.

Measurements are from the sheet pixels. Ratios use each character's own eye width, lash to lash: about 68 px Dark and 75 px Shadow. The 1080p close-up sizes are estimates. The sheet hair is clipped at the panel top, so head height is about 322 px (estimate). Close-up means the head fills about 60% of frame height, about 648 px at 1080p, a scale of about 2.0x.

## Nose

On the sheet front, Dark's nose is a short near-vertical stroke, core median #58362A, darkest #120000, 1-2 px on the sheet, about 2-4 px at 1080p close-up (estimate). Length 19 px, 0.28 of eye width. It sits on the midline, starts about 0.09 eye width below the lower lash line, and is thinner and lighter at the top. The shadow is a soft wedge on the viewer-left of the stroke, median #D2A596 against skin #F7DDCD. It is not a diamond, and the stroke does not continue below the wedge.

Shadow's stroke is similar in length, 22 px, 0.29 of eye width, core median #4F443C, darkest #0D0000. The bottom hooks slightly to the viewer's right. Left wedge median #D1AE9D against skin #FBE0CF.

Current v1.7 front nose has about the right length ratio (0.29), but the stroke is too light (darkest only #684F48 on Dark and #664E42 on Shadow). A hard diamond crosses the lower half, and the line runs below it. A small cap sits above the stroke. In 3/4 left the nose becomes a long diagonal slash. The sheet 3/4 nose is a short angled hook. In profile the sheet nose is a small silhouette bump with a tiny nostril dash under the tip. v1.7 has the bump, but the nostril dash is faint or missing.

The sheet wedge is on the viewer-left. The build key is screen-left, about 30 degrees above, which would cast to screen-right. Keep the sheet placement as a painted mark, and do not let the toon ramp add a second shadow.

Build: paint the stroke and the wedge in the face texture. Do not use an inverted hull or a screen-space edge for this interior mark. Flatten the bridge shading normals so the ramp does not redraw the diamond. Blend by yaw: front stroke from 0 to 20 degrees, short 3/4 hook through about 50 degrees, silhouette bump and nostril dash from about 75 to 90 degrees.

At full-body distance the wedge and the taper disappear. A single dark nose mark should stay at about 1 px while the head is about 110 px tall at 720p.

## Mouth

Sheet Dark mouth: darkest #4E3828, core median #8B7868, length 22 px, 0.32 of eye width, about 2 px tall, nearly flat, ends slightly darker, no corner ticks. Sheet Shadow mouth: darkest #4D3D31, core median #9C8E83, length 29 px, 0.39 of eye width, straighter and a bit longer, with a faint under-lip tint about #F6D8C7.

Current v1.7 mouth is a pale cool band, median #CDC3CD on Dark and #C7C0C8 on Shadow, lavender-grey rather than warm brown. The pale band is longer than the darker core.

Build: paint the mouth in the face texture, darken it to the sheet brown, and set the length to 0.29-0.36 eye width Dark and 0.35-0.43 Shadow. On profile, keep a short lip mark, 0.08-0.20 eye width, behind the nose tip. Fade Shadow's under-lip tint below a head height of 220 px at 1080p.

At full-body distance the soft ends and the under-lip tint disappear. A 1 px warm mouth mark should stay while it can hold 1 px.

## Ears

Sheet outline median about #483D34 Dark and #41362A Shadow, darkest near black. Weight about 2 px perpendicular on the sheet (estimate), about 3-4 px at 1080p close-up (estimate). Current v1.7 outline median #8A817D, paler.

The sheet inner ear has a main fold along the upper inner ridge, median #6C5445 Dark and #594439 Shadow, plus a short crossing fold, and a warm bowl near the base, median #C99987 Dark and about #C89781 Shadow. Current v1.7 has one soft inner diagonal and no bowl.

Front: both pointed ears show the fold and bowl. 3/4: the near ear opens the bowl and fold; the far ear is a thinner point. Side: the ear points back, with helix, antihelix and concha. On the v1.7 side the ear is partly behind hair and shows only a short diagonal.

Build: inverted-hull outline for the ear silhouette, darkened to the sheet colour. Paint the inner folds and the bowl. Do not model a ridge, which would catch the 2-tone terminator, and do not rely on a normal map, which changes with the key and the turn. Paint stays attached to the UV from 0 to 90 degrees.

At full-body distance the inner folds and bowl disappear. The pointed outline must stay.

## Distance

Line width scales with head height: width = close-up width × head height / 648 at 1080p. Drop the nose wedge between head heights 280 and 200 px. Drop inner-ear folds and the bowl below 240 px. Drop Shadow's under-lip tint below 220 px. Keep a 1 px nose mark while head height is at least 140 px, and a 1 px mouth mark while head height is at least 150 px. Keep the ear outline at least 1 px.

## Top actions

1. Nose: remove the diamond and the tail, paint the left wedge, darken the stroke.
2. Mouth: replace the pale lavender band with the sheet warm brown at the sheet length.
3. Ears: darken the outline and paint the folds and bowl.
4. Nose turns: replace the 3/4 left diagonal with the short sheet hook, then the profile bump.
5. Distance: fade the fine detail, keep ear points and a 1 px nose and mouth mark.

The JSON is grok/drama/face_final_v34.json. No annotated copies were added.

Question for Neco: the sheet nose shadow sits on the viewer-left, while the stated key is screen-left. I kept the sheet side. If the wedge should instead follow the key and sit on the right, that would change the nose shadow placement.

FINAL
