# MERGED v67 (round 56): per-fighter motion criteria, the first full trio round (2027-01-01 ~00:45)
Sources:
- **Grok:** `dbzs/grok/round-56-v67.md`.
- **ChatGPT:** `dbzs/chatgpt/round-56-v67.md`.
- **Claude:** the spec (`CRITERIA_SPEC_per_fighter_motion.md`) + this merge.
- **Measured evidence:** the choreographer's `PER_FIGHTER_REF_MEASURES.md` (masks × flow, calibrated on our exact projected joints at 0.84–0.87 agreement).

Both answers passed the handshake gate (`tools/laws_check.py`: ACCEPT). Both Laws checks: general (per fighter, per region, fractions of the fighter's own H); no new contact path.

## Verdict
All three agree: **M1–M5 are the right direction** (Neco's "one part at a time", "the other waits", "step then punch" are each measurable). They need the additions and fixes below before any bar freezes. ChatGPT says PARTLY, Grok says "mostly yes, with gaps", and Claude agrees with both.

## Agreed (all three) → DECIDED
1. **Coupling must be a RELEVANT response, not "not idle"** (both reviewers, independently). A bouncing defender must FAIL. M3 becomes:
   - **relevant-response coverage:** the share of A's attack frames in which B's response changes the threatened relation (clearance, interception, range, a counter opportunity);
   - **opposite-motion share:** B's head/torso moving away from or across the attack line;
   - **unrelated-motion share**, **both-idle**, and the **response lag** (negative allowed: already moving).
   Motion classification never creates a contact event (law 2).
2. **Articulation vs travel vs camera are separate channels** (both): camera-compensated screen travel (the pelvis path) vs root-relative articulation (joint angles / segment orientations); a stable shot-level scale. Canaries: a rigidly translated held pose = travel but zero articulation; a camera-only move = zero actor activity.
3. **Out-of-frame or low-confidence regions are NOT MEASURED, never "still"** (both). A metric whose excluded share exceeds the limit reads NOT RUN. ChatGPT's provisional gate: ≥ 90 % valid observations before any numeric comparison.
4. **New metrics:**
   - **M2b chain order:** per strike, the onsets of the drive foot / pelvis / chest / arm relative to launch, proximal-to-distal (v50: foot at launch−1..0, pelvis at launch, chest at +1, arm from +1). "Arm before pelvis" = blocky even with 3 regions moving.
   - **M6 weight transfer:** the pelvis relative to the foot midpoint / H, plus the lead/rear support-share change. The feet are referenced to the set's support surface, never frame 0.
   - **M7 anticipation + follow-through:** load frames before launch, settle frames after impact.
   - **M8 silhouette change** and **M9 travel** (camera-compensated, the root path / H).
5. **M4 counts pivots, heel lifts and weight shifts as footwork under a strike, not only root travel** (Grok; ChatGPT's "a planted strike may transfer load and rotate without stepping"). Otherwise the approved golden jab (+0.06 H lead step) and the cross (+45° rear pivot) would fail M4. No mandatory step on every strike.
6. **Exposure vs pose vs action are three separate counts** (ChatGPT). One jab with several speed peaks = ONE strike; two overlapping actions = two; a face-only drawing change shows in appearance but not articulation; windows are expressed in seconds with the source fps kept.
7. **Projected 3-D joints = our exact audit channel** (both). The comparison space is 2-D (video has no 3-D), and the 3-D value is reported beside it for our compiles as part of the error bar.
8. **The strike block carries the whole body** (both, converging on v50's channels):
   - one phase variable (load → launch → impact → retract);
   - the lower-body track in the same window as the arm (the drive heel lifts and the pelvis coils at load; the foot pivots, the pelvis then the chest yaw at launch; the weight arrives at impact; the feet/pelvis return DURING the retract);
   - footwork is a LAYER that may overlap (the strike may start while the root travels), never a predecessor the arm waits for;
   - the defender's response is its OWN block placed to overlap the attack (already running / within the lag), not an early hit reaction;
   - identity of the approved jab preserved; a planted strike is valid without a step.
9. **Cross-body proof:** the frozen metrics are run on the Level-1 cast + crossed proportions, one stamped version, no per-pair tuning, and the planted faults (arms-only punch, step-then-punch, idle defender) must fail on EVERY body.

## Provisional targets (hypotheses until the references are measured with the corrected definitions; the measurement wins)
| metric | Grok | ChatGPT | the choreographer measured (refs / ours) | provisional bar |
|---|---|---|---|---|
| M2 mean regions per active transition | 2.5–3.5 | 2.5–3.5 | (masks: coarse 3 bands) | ≥ 2.5 (target 3) |
| M2 share with ≥ 3 regions | 45–70 % | 50–75 % | — | ≥ 45 % (Grok leads) |
| M2 blocky (one region) | 10–25 % | 10–25 % | refs ~0 on wide-shot STRIKES (hand) / ours 24–30 % | ≤ 0.10 on strike frames; ≤ 0.25 on all active frames |
| M3 relevant response | 70–90 % | 70–90 % | refs 0.88–0.93 "not idle" / ours 0.60–0.69 | ≥ 0.70 relevant (re-measure with the new definition) |
| M3 both-idle in exchanges | < 10 % | 0–10 % | refs ~0 / ours 30–33 % | ≤ 0.10 |
| M3 response lag (median) | −2..+3 f | measure first | — | ≤ +3 f (provisional) |
| M3 opposite motion | 50–75 % | — | — | ≥ 50 % (provisional) |
| M1 longest still (exchange, not a held beat) | judged vs the 0.6–0.8 s pause | — | refs 4–34 f / ours 57–83 f | ≤ 30 f; held beats reported separately |
| M4 step-then-strike | — | — | refs 0–5/min / ours up to 9.8 | ≤ 5 /min |

## Where Grok and ChatGPT differ (Neco ~19:05: GROK LEADS action/video design; a discrepancy goes in Grok's favour, a serious one to Neco)
| point | Grok | ChatGPT | resolution (Grok leads) | serious? |
|---|---|---|---|---|
| the rear-foot pivot on strikes | part of the strike spec where v50 defines it (cross +45° rear pivot, hook −45° lead pivot); "no added travel required" | an archetype-dependent OPTION, "not a compulsory flourish" | the pivot is REQUIRED on the strikes whose v50 spec has it (cross, hook) and not forced on the others (jab); planted strikes stay valid without a step (both agree on that) | no |
| M2 share with ≥ 3 regions | 45–70 % | 50–75 % | ≥ 45 % (the lower bound of Grok's range) | no |
| M3 response lag | median −2..+3 f as the hypothesis | measure first, then choose a latency threshold | provisional ≤ +3 f; re-measured with the corrected definition | no |
| M3 opposite-motion share | a new sub-metric, 50–75 % | not proposed | adopted (≥ 50 % provisional) | no |
| the representation | 2-D keypoints = the common comparison space; masks as a fallback | 2-D is useful but insufficient alone; add actor-aligned appearance evidence | 2-D common space (Grok) + masks/appearance as the fallback and the channel for exposure/silhouette (both agree in substance) | no |
None is serious, so nothing goes to Neco from this round.

## Open, for the orchestrator/Neco (not blocking)
- **The idle cap vs the reference pause:** the project's "no idle > 3–6 f" (no beat at all) is POLICY; the references' measured in-exchange pause is 0.6–0.8 s (14–19 f). Both reviewers ask that this be labelled, not confused. Proposal: keep the policy cap for "no beat at all" (it already holds in our sheets); the measured 14 f is the strike/dodge-gap bar; held beats are separate.
- **Held-beat exemption** from M1's still-stretch limit: Grok recommends exempting declared held beats/buildups.

## Evidence from the seg2 preview (visual, 3 fps samples; inspection candidates, not proofs)
- Grok:
  - f000–f032: planted guard, only the arms change (M2, M4);
  - f048 and f160–f176: blue reaches, pink stands with her arms down (M3);
  - f120–f144: BOTH drop into the same crouch and hold ~1 s, mirroring instead of opposing (M1, M2, M3).
- ChatGPT (by panel): row 2 cols 5–6, row 4 cols 3–5, row 5 cols 3–6, the same pattern.
These match the measured gap.

## Next (owners)
1. **Spec v2** (roundtable): the additions above.
2. **The measurement pipeline v2** (choreographer: refs, masks × flow + hand annotation; engine-lead: ours from the projected + 3-D joints). Re-measure with the corrected M3/M2/M4 definitions, then freeze the bars.
3. **Gates/V-checks** (engine-lead: M1/M2/M2b/M6/M7 compile gates; roundtable: M3/M4 sheet checks).
4. **The strike-block whole-body channels** (pose-solver, v50 numbers) + **the sheet grammar revision** (the defender always responding, the footwork layered under strikes).
