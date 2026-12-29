— Grok
2026-12-29T21:32:17Z

Request v2, round 02.

What I looked at: the dark, canyon, fight and rounds pages (repo and live site, which match), the new Dark expression sheet (dark/still_0), the Dark close sheet (dark/still_1, labelled Dark v3 r30, the same image as in v1), all 36 new turntable angles (dark/spin, all 36 differ from the v1 files) next to the v1 turntable, the canyon r6 6-angle sheet and explosion frame grid, all 150 frames of canyon/video.mp4, and the accepted r4 vs goalpost comparison. I compared file hashes with the copies I downloaded for v1. I could not play the videos as video, so I judged extracted frames.

## Part A

**1. Dark, round 1 part 1: yes, partly toward DBS, mostly in the front view.**

Moved toward DBS:
- The eyes are smaller and a bit narrower, with a smaller flat red iris and a bolder upper lid. They read less moe than in v1.
- The shout now opens into a real mouth with a dark cavity and teeth, in front and 3/4. In v1 the shout mouth stayed small.
- The front face is clean. The hard vertical half-face split from v1 is gone in the front neutral, shout and pain. In 3/4 there is a small shadow at the temple on the shadow side, and in profile the cheek is mostly lit with the shadow kept to the neck and jaw underside. That is closer to the frontal dead zone agreed in round 1.
- Pain reads clearly (eyes squeezed shut, small frown).

Still VRoid:
- The brows are still thin, pale lines, not the thick angular brows of the agreed change.
- There is no nose: no bridge line and no small angular nose shadow.
- The jaw and chin are still softly rounded, with no jaw corner.
- The neutral mouth is still a tiny line.
- The hair is still many thin strands and fine bangs, not fewer, larger clumps.
- In profile the side hair covers the eye almost completely, so the brow and eye cannot carry the expression. The profile shout changes the mouth only a little, and the profile silhouette test fails (0.13%).
- The dress is still mostly one flat black, and I saw no grounding shadow on the turntable.

The turntable is consistent all the way round (outline, flat colour, hair mass, stable shadow side), but the figure is small in each angle, so I judged the face from the expression sheet. The page lists tapered lids, thicker brows, nose/jaw lines, profile corrections and simpler hair as the next delivery, which matches what is still missing.

**2. Canyon r6 vs accepted r4 and the goalpost.**

- Ground detail: better than r4 and than the 14:21 sheet. The high view and wide view show more streaks, small stones and patches. Still less than the goalpost, whose ground has darker cracks and scattered stones.
- Erosion: somewhat better. The rock faces have more painted cracks, chips and broken ledges than r4. The silhouettes are still blocky, flat-sided buttes, while the goalpost has rounded, layered cliffs with vertical striations. The close rock is still mostly plain facets. The crash mesa is dark and blocky, and its face is hard to read.
- Haze: better. The far rocks and the horizon are paler and lighter than in r4, so depth reads better. It is still weaker than the goalpost's soft, warm distance.
- Explosion: better on timing. There is one starburst flash, on frames 24–25 (about 2 frames), then thin ring outlines on frames 26–29, then the cut to wide at frame 31 where the rock breaks. I did not see the second starburst that the 14:21 round had. The black box stand-in is still visible through the flash and the rings. Debris is still large, similar-sized polygonal shards, with few small chips, so debris sizes are about the same as before. The dust is better: layered beige clouds that stay and thin out slowly (still visible around frame 110, mostly gone by frame 140) instead of popping out, but the shapes are still rounded blobs rather than hard-edged lumpy DBS smoke. The rings are still thin outlines.
- Also: after the break, the frame differences show a repeating pattern, with a larger change about every 4 frames from about frame 62 to 82 and about every 6 frames later. That looks like the debris and dust are stepped, but I could not confirm it from stills alone.

**3. Fight timing: not re-rendered.** fight/video.mp4, still_0 and still_1 are byte-identical to the third pass (14:44) I reviewed in v1. The fight page (updated 14:44) says the render plays on 1s, that this was verified, and that fight renders are held until a stepping check passes. I re-ran the frame-difference check on the current file and got the same result: 40 near-identical pairs, all in the opening, and no held pair after frame 48. I am skipping the timing judgement until a stepped render exists.

## Part B, Q1

What DBS-style productions do: I can't cite a specific production rule or episode for bob-haired characters, so I won't claim one. In general TV anime practice, as I understand it, a hairstyle that frames or covers the jaw is normal, and expression is carried by the inner features: the eye shape, the brow angle and the mouth shape, drawn larger and simpler for strong emotions. Silhouette change is used mainly for big acting beats and for hair or body shapes that extend past the outline. So a silhouette-difference test is a weak measure for a bob, and failing it does not by itself mean the expression is unreadable. I'm not certain how far any particular studio relies on this.

Recommendation: **Option 2**, keep the hair and use an inner-line readability test, plus the profile silhouette only where the profile outline can actually change (the mouth and chin edge). This keeps Neco's design. Option 1 (shorter bob above the jaw, or opened sides) is advice only and needs Neco's approval; it would only be worth raising if Option 2 fails at the sizes the fight camera actually uses. One condition for Option 2: in profile the side hair currently covers the eye, so the profile inner-line test should check the mouth and the visible brow edge, or the side lock should be authored once so it leaves the eye visible in profile. That strand change is smaller than a haircut redesign, but it still touches the hair, so it should be shown to Neco.

Minimum on-screen face size for the inner-line test: **head height (top of skull to chin) at least 120 px at 1080p** for an expression to be judged, which is about 11% of frame height. Below that, skip the expression check rather than fail it. Reason: threshold 5 requires a head of at least 48 px on contact, and at 48 px a mouth or brow line is only a few pixels tall, too small to judge shape. At 120 px the shout mouth and brow angle are clearly distinguishable. Treat 120 px as a starting value to tune on the diagnostic passes. The test itself: compare the mouth opening (height and width), the brow angle and the eye openness between neutral and the expression, on the inner lines only, and require a visible change in at least two of the three.

## Part C

**#5 grounding: one problem.** Laying the flattened cast shadow along the set's sun direction can contradict the character shading. Character light is camera-relative per cut, and the round 1 compromise only picks the sun's side when both sides are allowed. If the cast shadow always follows the sun, a cut lit from the other side will show the body shaded on one side and its shadow falling toward the light. Fix: cast the shadow away from the light actually chosen for that cut, which equals the sun direction whenever the cut uses the sun's side. Keep the contact ellipse under planted feet, and keep both shadows stepped with the drawings. Also check that a cast shadow never hides a contact point.

**#6 limb-only smears: agree, with one caution.** Clipping smears by the other fighter's mask matches my v1 note that smears must never cross the other body. Caution: if the clip cuts the smear exactly at the other body's outline, the smear can also erase the visible gap or the contact edge that makes the hit read. Clip against the other body's mask expanded by the body-gap margin (threshold 3, 8 px), except inside the contact disk on the contact drawing, and run the same clip on held drawings. Keep the smear off the contact point itself so it does not count against the FX coverage limit.

## Part D

No objections to items 1–6. Two notes, not objections: on item 1, a light contact hold of 2 frames is fine, but the 1-frame exception should stay limited to launch or limb smears and never apply to a contact drawing. On item 6, the ±25°/±15° hysteresis is a good way to stop flicker, as long as the switch happens on a drawing step.

The rounds page I could read (updated 14:35) does not list decisions D1–D14, so I checked the six merged thresholds as written in request v2.

FINAL
— Grok
