# INTENT, NOT ACTIVITY: THREAT + PURPOSE re-assessment (reviewer, report-only until Grok P21/P22)
Tool: review/action/reviewer/intent.py, wired into review_scene.py as the R1 rows I5_threat_info / I6_purpose_info and the R2 rows THREAT_compile / PURPOSE_compile. Canaries FIRE: an out-of-range jab reads wasted (R1 + R2), and circling with no threat window reads NONE. Raw: INTENT_reassessment_seg1-6.json.

| sheet (hash) | threat rate | in reach | aimed | on line | strikes | dist at strike (gap/H p10/med/p90) | purpose NONE | NONE (excl. build-ups) | wasted / purposeless |
|---|---|---|---|---|---|---|---|---|---|
| seg1 a34426ff | 1.00 | 1.00 | 1.00 | 1.00 | 20 | .28/.33/.39 | 0.017 | 0.018 | N: d_ci3 f356 |
| seg2 d0b63c65 | 1.00 | 1.00 | 1.00 | 1.00 | 21 | .27/.34/.38 | 0.000 | 0.000 | — |
| seg3 f7f67271 | 0.95 | 0.95 | 1.00 | 1.00 | 19 | .11/.31/.40 | 0.034 | 0.036 | W: d_hk1 f40 (gap 0.62 > 0.52); N: s_dash2 f268, s_walk f348 |
| seg4 843e0d1e | 0.89 | 0.89 | 1.00 | 1.00 | 18 | .24/.32/.43 | 0.073 | 0.078 | W: d_kk1 f154 (1.04 > 0.95), d_up2 f206 (0.59 > 0.50); N: s_st1, s_ci0 (f0-30), d_follow, d_set (f366-402) |
| seg5 75f3abab | 1.00 | 1.00 | 1.00 | 1.00 | 15 | .26/.32/.34 | 0.000 | 0.000 | — |
| seg6 9e023a26 | 1.00 | 1.00 | 1.00 | 1.00 | 15 (+1 feint) | .24/.31/.44 | 0.050 | 0.053 | N: d_ci1 f176, d_over f250 |
| BASELINE dense seg2 (rejected) SHEET | 0.68 | 0.68 | 1.00 | 1.00 | 25 | .34/.36/.36 | 0.000 | — | 8 out of range |
| BASELINE dense seg2 COMPILE (R2, exact 3-D; input INVALID for the f347 pop, so indicative) | **0.48** | 0.68 | — | 0.56 | 25 | .31/.36/.46 | **0.348** | 0.348 | 13 wasted, 8 purposeless |

## Honest reading
1. **On the SHEET both measures nearly saturate (threat ~0.9-1.0, NONE ~0-0.08), and the rejected dense seg2 SHEET also reads NONE 0.00.** That's by construction: the director composes every strike to the planner's ranges, aims every strike at a zone, and (since the v67 grammar) ties an answer to every miss. R1 can catch planning slips (seg3 d_hk1, seg4 d_kk1/d_up2 out of range; a handful of purposeless entrances/exits), but it can't tell a threatening fight from a drill.
2. **On the COMPILE they discriminate:** the rejected fight's compile reads threat 0.48 (32 % out of the limb's reach, 44 % off line with the defender frozen) and purpose NONE 0.35 (the compiler's serialising leaves slips/steps running with no threat near them). R2 is where P21/P22 bars should bite; R1 stays a planning check.
3. **The purposeless beats on the sheets are entrances/exits around punctuations** (seg4: S's opening shuffles f0-30 and D's follow-in + set f366-402; seg6: d_ci1 in the build-up's first frames, d_over after the finish; seg3: S's dash and the walk to the hole; seg1: the last shuffle). Some are story (the walk up after the wall); under Neco's rule they are still movement with no threat in their window.
