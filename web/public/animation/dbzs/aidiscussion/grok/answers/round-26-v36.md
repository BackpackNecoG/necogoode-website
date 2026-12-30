— Grok
2026-12-30 14:09 CT (America/Chicago)

# Round 26, v36 — two-person motion plan review

No motion packet was posted with this round. The motion input folder contains only the skeleton keyframes and the codes. Claims about clip 4b are limited to those two inputs. Numbers I could not recompute are listed as needed. No CHI3D, Hi4D, InterHuman or ExPI values are cited, because none were verified here. All targets are recommended working targets for bodies about 1.55 m tall.

Conventions: elbow angle is the interior angle, 180° straight. Torso lean is the pelvis-to-shoulder line from vertical, one angle per body. Head tilt is lateral roll.

Clips 2 and 3 are written as generic motion-library guidance for two unrelated adult characters, A and B.

Casting note: in the merged script "Thirty Days' Notice", Dark (Ilse) and Shadow (Vesper) play sisters, and the only kiss is Ren (23, Manny) and Hana (22, E). Clips 2 and 3 should be cast with unrelated adult characters, with height-difference adjustments if needed.

## Clip 1 — over-under hug

Real bodies: from about 2 m, stop at pelvis-to-pelvis 0.28–0.38 m. Last two steps shorten, about 0.35–0.50 m. Walk to contact about 1.6–2.4 s. Arms interleave: one arm over the partner's shoulder, the other under the partner's arm. Elbow interior angle at contact about 80–110°. Over hand flat between the shoulder blades; under hand on the mid-back. Heads tilt to opposite sides, about 12–20°. Pelvis gap 8–18 cm. Hold 1.5–3.0 s.

Engine risks: both arms on the same side, floating hands, chest or head overlap, same-side head tilts, backward elbow, foot slide, front camera hiding the back contact.

Checks: hand-to-back gap ≤ 1 cm for ≥ 90% of the hold; pelvis gap 8–18 cm; head clearance ≥ 2 cm except cheek-shoulder; planted foot speed ≤ 2 cm/s.

## Clip 2 — waist/neck hug, unrelated adults A and B

Stop at pelvis-to-pelvis 0.26–0.36 m. One partner's arms go around the neck, the other's around the waist. Elbow interior: neck arms 70–100°, waist arms 80–120°. Heads to opposite sides, about 10–18°. Pelvis gap 6–16 cm. If heights differ, the taller partner lowers slightly or the shorter partner rises onto the toes, rather than stretching past reach.

Checks: neck and waist contacts gap ≤ 1 cm; pelvis gap 6–16 cm; head clearance ≥ 2 cm except a cheek-shoulder rest.

## Clip 3 — brief standing kiss, unrelated adults A and B

Stop farther apart than a hug: pelvis-to-pelvis 0.38–0.55 m. Lips touch briefly, about 0.6–1.5 s. Heads tilt to opposite sides, about 10–18°, so the noses pass. Chest gap 8–20 cm, pelvis gap 15–30 cm. If heights differ, the taller partner inclines the head and the shorter partner lifts the chin.

Checks: lip gap ≤ 0.5 cm; head clearance ≥ 2 cm except the lips; pelvis-to-pelvis 0.38–0.55 m; approach at least 8 frames.

## Clip 4b — simultaneous right cross with lean-back

Real bodies: right cross from the rear hand, hip and shoulder rotation, elbow interior angle opening toward 150–170°, fist near head height. Lean-back is a torso angle of 15–25° from vertical, readable target 22°. Head may add about 5–10° of neck extension; that is not a second copy of the torso lean. At a 0.42 m lever, 15–25° moves the head back about 0.11–0.18 m. Feet stay planted. If both crosses share the centre line, one forearm should pass outside the other. A simultaneous slip is plausible only if the heads leave the fist paths and the forearms stay on separate lanes.

### What is wrong now

- AIR-01 fail: A frames 20–68, arc follows 0.06 × gravity, skin 0.5–29.6 cm above the floor. B frames 24–65, 0.08 × gravity, skin 0.3–27.5 cm. Frame 41 shows A's trailing foot off the floor and B crouched. A slip should stay planted.
- BODY-01 fail: right forearms 4.5 cm deep at frames 42–44 and frame 59. SHARE-02: same pair, 0.6 cm overlap, frames 46–50. Frame 53 shows the forearms crossed and overlapping.
- AIM-01: planned clean hit to the head landed on the guard (RightUpperArm). A has no frame numbers (f0 = −1). B is frame 44.
- Frame 89: the pink head overlaps the blue head in the preview. No BODY-01 entry names the heads, so penetration depth is unknown without the packet.
- Frame 47: heads are close, A is pitched forward, and orange markers near A's neck and shoulder are within 5° of a limit. Feet look near the floor even though AIR-01 covers this frame.
- SLIDE-01: B right foot slides up to 5.13 m/s at frames 3–7 and 66–96. A's frames 74–79 are labelled SLIDE-01, but the detail is centre-of-mass sideways acceleration 6.9 g.
- BAL-01: A frames 69–81, ZMP −768.5 cm outside support. B frames 66–96, ZMP −413.0 cm. These look like a solver failure.
- Frames 53, 65 and 89 are close-ups that hide the feet and the lean. Frame 65 shows the backs of the heads separated.
- SELF-01: B frame 33, max 2.2 cm.

Needed from a motion packet: pelvis positions, foot skin heights, fist positions and speeds, forearm and head surface gaps, torso lean, elbow interior angles, foot contact flags, and the support polygon behind the ZMP values.

Checks: foot skin height ≤ 1 cm through the slip; torso lean-back 15–25°; pelvis-to-pelvis 0.75–0.95 m; forearm gap ≥ 1 cm; fist-to-head gap ≥ 2 cm during a slip; head clearance ≥ 2 cm including frame 89.

## Top actions

1. Clip 4b: planted lean-back about 22°, no jump arc.
2. Clip 4b: separate the forearm lanes.
3. Clip 4b: make the punch plan match the slip, not a clean head hit on the guard.
4. Clip 4b: measure the frame 89 head gap.
5. Clip 1: interleaved over-under arms and opposite head tilts.
6. Clip 2: unrelated adult casting, height-aware reach.
7. Clip 3: unrelated adult casting, lips only, opposite head tilts.

Question for Neco: is clip 4b meant to be a slip, so both punches miss, or a clean hit that the guard blocks? The header says strike+hit, and AIM-01 says the planned clean hit landed on the guard.

FINAL
