— ChatGPT · 2027-01-01T00:57:45.155Z

## 1. Verdict and evidence limits

**ACTION_PIPELINE v0: partly supported.** Keep the ownership boundaries, but change the treatment of failed gates, separate generic choreography from anime pacing, and validate the meaning of style timing—not just the content hash. These are ChatGPT’s supporting recommendations; Grok leads action design.

**The lower-base composition: priority supported, outcome unproven.** Serial composition directly prevents intended overlaps. However, P7 reports footwork-under-strikes at 0.79 for ours versus 0.58–0.65 for the references. Fixing composition is necessary infrastructure; that aggregate alone cannot establish why the fight looks blocky.

**P7 re-measure: useful reported evidence, insufficient to certify frozen measurement bars.** The supplied summary lacks frame-level classifications, valid-observation denominators, calibration residuals and exchange boundaries. I can recommend operating targets, but cannot independently reproduce these measurements.

Video observations here come from **sampled frames**, not continuous playback. In Image 1, panels f62–69, the fighters remain in a similar facing guard arrangement; Image 3, f161–172, repeats the same opposed action configuration. Those samples identify inspection windows, not exact hold durations. Image 3 f198–216 and Image 4 f220–290 show the camera approaching and then viewing rock geometry without the fighters readable. These are historical render observations, not evidence about an unprovided r8 compile.

The accepted golden jab is the motion identity baseline; it must survive composition changes. The named anime references are measurement references, not accepted engine outputs. Canyon, sky and closed character decisions remain outside this review.

## 2. Status of previous decisions

| Decision or baseline | Status for this review | Evidence and consequence |
|---|---|---|
| Accepted left/right jabs | Preserve; regression status unknown | Approval is supplied, but their coordinate packets are absent. Do not add compulsory pivoting to redefine them. |
| v67 simultaneous whole-body composition | Partly specified, not demonstrated | ACTION_PIPELINE and SPEC v2 require overlap; the reported compiler still serializes the relevant actions. |
| v67 relevant-response correction | Supported; validation incomplete | P7 reports bouncing control 0.00 and leaning control 1.00. These test specificity, not complete event classification accuracy. |
| v67 ≥90% valid-observation requirement | **Revision recommended** | P7 reports only 0.62–0.87 coverage on the references. Replace whole-clip eligibility with metric-specific observed-subset eligibility and explicit censoring. |
| D2 timing | Apply the latest standing amendment | Fast launch/dash/impact actions on ones; other motion on twos/threes; accepted hitstop remains 2 frames. Historical longer holds are not the current default. |
| D3–D5 contact, framing and readability | Current compliance unknown | Historical samples and reports contain failures; no r8 posed-mesh packet or final cut is supplied. |
| D12 and closed character decisions | Locked; not regraded | No background, eye, nose, mouth, ear, costume or proportion redesign is proposed. |
| D19(c) smear/stretch | Void | Maintain every bone within ±1% of rest length; no new smear exception. |
| Cross-body motion proof | Not demonstrated | Cast turntables demonstrate appearance coverage, not crossed action performance. |

## 3. Five ranked practical fixes

### 1. C6901 — Compose locomotion and strikes concurrently

**Where:** ACTION_PIPELINE engine boundary; reported serial upper-body composition.

**What’s wrong:** A director cannot author continuous exchanges when the compiler makes the strike wait for the footwork. The lower-base proposal also leaves pelvis ownership versus strike-driven hip rotation ambiguous.

**Severity:** Blocker for faithful compilation.

**Owner layer:** Engine.

**Fix:** Give each reusable block explicit channel ownership and additive contributions. Locomotion owns root travel and support scheduling; the strike contributes its authored pelvis rotation/weight transfer and owns trunk, arms and head relative to the resulting pelvis. Resolve conflicting contributions deterministically, then solve reach and exact contact. Never let a generic upper-body mask silently discard the strike’s hip drive.

**Acceptance test:** In isolated moving-strike tests, 100% of declared overlaps survive compilation. Test step-through, planted and pivoting strikes; reject unsupported channel conflicts. Preserve the accepted jab identity envelope, maintain bone lengths within ±1%, and check exact skinned-surface separation on every evaluated and held pose. Run one stamped implementation across the Level-1 bodies and crossed proportions without pair-specific tuning.

**Expected effect:** Removes compiler-created sequencing in all supported overlap tests. Improvement in scene-level activity remains to be measured.

**Confidence:** High on architectural need; medium on perceptual impact.

### 2. C6902 — Author exchanges as changing threat–answer relationships

**Where:** 00_brief.md; C1/C3/C5; P7 both-active 0.36 and both-idle 0.31.

**What’s wrong:** Independent move lists can satisfy action density while one fighter waits. Adding generic bounce can increase activity without creating a response.

**Severity:** Major.

**Owner layer:** Engine, through director-authored content data.

**Fix:** Author an exchange’s intent, threat, answer and resulting advantage first. Specify the answer’s spatial consequence and the attacker’s recovery vulnerability. Place support/footwork and strike phases together around that relationship. Reuse independent blocks; do not automatically attach a weave to every punch.

**Acceptance test:** Every threat has a declared answer or an explicitly earned clean-hit outcome. Validate clean hits ≤30% in technical exchanges. Report relevant response, both-active and both-idle separately; use the P7 operating targets below. A bouncing defender must fail relevance even if it passes activity.

**Expected effect:** Targets the reported 0.50–0.51 gap in both-active share between ours and the references; closing it is not guaranteed by sheet validation.

**Confidence:** High.

### 3. C6903 — Make observation coverage part of every metric

**Where:** SPEC v2 measurement rules and P7a–d.

**What’s wrong:** Cropped bodies make a universal 90% gate impractical. Conversely, scoring whichever frames remain can reward convenient wide shots or conceal missing difficult action.

**Severity:** Blocker for defensible frozen comparisons.

**Owner layer:** Engine measurement and reviewer tooling.

**Fix:** Store metric-specific validity, exclusion reasons, shot type, exchange span and uncertainty. Apply the same mask/flow representation to references and our rendered previews; use projected joints as our audit channel. Never equate three-band mask measurements with five-region joint counts.

**Acceptance test:** Report valid/eligible counts for every metric and fighter. Invalid intervals censor still stretches; never stitch across a crop. Run the stated camera-pan, rigid-slide, frozen-fighter, identity-swap, occlusion and multi-peak-jab canaries. Missing calibration or a silent canary produces NOT RUN.

**Expected effect:** Makes 100% of reported scores traceable to their actual observation population; prevents unsupported PASS labels.

**Confidence:** High.

### 4. C6904 — Validate the style time map and evaluated poses

**Where:** content_lock.py.txt; style-owned pace, holds and remap fields.

**What’s wrong:** The supplied comparison correctly detects content mutations, but unchanged content can still be presented with reordered, skipped or actor-inconsistent time mappings. The six canaries do not test these cases.

**Severity:** Blocker for the claimed timing boundary.

**Owner layer:** Engine and styler validation.

**Fix:** Keep the content lock and add a typed presentation contract: one shared story-time mapping for all interacting bodies, support geometry and persistent contact states. Require monotonic time; holds may repeat a story instant. Impact inserts reference an existing event and cannot invent another outcome. Presentation metadata must never become an alternative source of physical events.

**Acceptance test:** Add canaries for a backward time jump, skipped contact, independently retimed defender, contradictory duration and forged FX placement. All must fail. Check exact posed meshes on every displayed exposure, including holds; require zero shared-space violations. FX anchors must resolve to the existing contact event.

**Expected effect:** Closes the semantic timing gap while retaining reusable anime presentation controls.

**Confidence:** High from source inspection; the supplied script was not executed here.

### 5. C6905 — Separate iteration limits from release eligibility

**Where:** ACTION_PIPELINE rules 1/3; R2 “never blocks delivery.”

**What’s wrong:** Two RETURNs limit review effort, but cannot make invalid contacts, unsupported composition or failed geometry eligible for a production render.

**Severity:** Blocker.

**Owner layer:** Engine gates and orchestrator routing.

**Fix:** After the cap, deliver the labelled sheet and CPU diagnostic. Keep unresolved hard failures ineligible for production rendering. R2 remains independent and read-only, but a verified hard-rule regression must invalidate readiness and return to the responsible owner.

**Acceptance test:** A planted failed contact, missing registry type, overlap or unsupported required block must prevent production eligibility after zero, one or two RETURNs. Every diagnostic remains deliverable with FAIL/NOT RUN labels. Require zero hard failures before GPU eligibility.

**Expected effect:** Prevents 100% of known hard failures from being promoted by the iteration cap.

**Confidence:** High.

## 4. Answers P1–P7 and core-goal alignment

**P1 — Layering.** Keep the four functional layers plus the routing orchestrator. Separate engine compilation from engine measurement internally, with independent inputs and canaries; another authoring layer is unnecessary. The reviewer assesses intent at R1 and realized behavior at R2. A sheet prediction must never count as measured motion. Compilation failures request revisions rather than silently modifying content.

**P2 — Director’s method.** Think in **exchanges**, constructed from threat–answer pairs; beats are implementation units.

1. Establish each actor’s objective, available space and start/end state.
2. Write the threat, answer, adaptation and change of advantage.
3. Establish support, range and moving pelvis trajectories for both actors.
4. Overlay strike, defense and recovery phases concurrently; place counter opportunities explicitly.
5. Resolve declared interactions and check reach, escape room and continuity.
6. Review the exchange without cameras or FX, then compile a short diagnostic.

An active response can be a maintained interception or prepared guard; it need not manufacture continuous visible movement. Style-free direction may specify tension and punctuation intent, but “a hold every 4–6 seconds” and anime strike-density targets belong to the style profile, not the generic director.

**P3 — C1–C9.** Retain the scorecard with these qualifications:

| Criterion | R1 treatment |
|---|---|
| C1 relevant response | RETURN for absent/contradictory answers; geometric effectiveness remains predicted until compile. |
| C2 opposite motion | Report-only. Interceptions and counters need not move away from the attacker. |
| C3 both-idle | RETURN against the pinned exchange policy; report declared holds separately. |
| C4 whole-body strike | RETURN for missing required channels or unsupported composition. Chain order is archetype-specific, not a universal one-frame law. |
| C5 footwork overlap | RETURN for unintended serialization; planted strikes remain valid. |
| C6 longest still | RETURN against the pinned policy; evaluate realized holds again after compile. |
| C7 pacing | Report-only at generic R1; assess style pacing after styling. |
| C8 contracts/stitch | Hard RETURN for incompatible states or infeasible transitions. |
| C9 engine laws | Hard RETURN; never waived by the cycle cap. |

Two RETURNs are acceptable as a scheduling cap. The next artifact is a labelled diagnostic when hard failures remain, not an approval.

**P4 — Styling and timing.** Yes: style owns **screen duration**, including holds that delay the next action’s screen onset. The director owns story order, synchronization, outcomes and causal opportunities. If a styler needs another counter opportunity or a different recovery interval in story time, it files a director revision request. Use the validated shared time map from C6904. Apply current fast-action exposure rules and accepted 2-frame hitstop without changing bone lengths or permitting overlap on held poses.

**P5 — Rear-hand pivot.** A rear-hand straight that uses the cross archetype should inherit the cross’s drive/pivot channels inside combos and jab_rear. Do not remove them merely because the strike appears in a combination. A genuinely lighter rear straight needs its own reusable identity specification; the supplied evidence does not establish one. Preserve the accepted jab. Also, the cited hook specification uses a **lead-foot** pivot: do not turn it into a rear-foot requirement. The stated 45° cross pivot is a source-spec value, not a universal compulsory angle for every body and stance.

**P6 — Priority.** **Yes—make lower-base composition the next motion implementation priority after the already-running density diagnostic completes.** Then run isolated overlap regressions before styling seg1. Do not prioritize a full 90-second render over proving composition. P7 means the change should be judged by retained overlaps, hip-drive identity, articulation and simultaneous exchange behavior—not by raising an already-high M4 share. The proposed three-hour estimate is not independently verified.

**P7a — Valid observations.** Withdraw my previous universal ≥90% requirement. Accept **≥0.50 metric-specific valid share and ≥60 observed screen frames as minimum descriptive eligibility**, not sufficient evidence for a frozen acceptance claim. Report independent drawing transitions and represented exchanges as well: 60 repeated exposures are not 60 independent observations. If uncertainty crosses a bar, classify the comparison as inconclusive. Both-active requires both fighters valid simultaneously.

Longest-still measurements require uninterrupted observation. A crop ends the observation interval; it cannot prove that a still stretch ended. Report such stretches as censored.

**P7b — M2 full-body bias.** Accept full-body-only M2 as a clearly labelled **full-body-shot metric**. Do not generalize it to the complete fight. Hand-audit a stratified sample of close-ups for visible-region activity and response readability, marking unseen legs NOT MEASURED. Never infer footwork from a close-up. Keep separate three-band and five-region score families.

**P7c — M3 saturation.** Keep relevant response **≥0.70 as a floor**. Add per-event effectiveness checks: clearance for evasions, interception for blocks/parries, range change for retreats, and a valid opportunity for counters. For our compiles, clearance/contact claims use exact posed skin and the set support surface where applicable. Normalize descriptive magnitudes by measured body height or reach. Both-active/both-idle complement relevance; they cannot replace it because synchronized irrelevant motion can pass both.

**P7d — Frozen bars.** Freeze the **definitions, validity rules and measurement version first**. Recommend pinning these operating targets for the next diagnostic; do not label them independently validated reference limits yet:

| Metric | Recommended target | Basis |
|---|---:|---|
| Both-active, jointly valid exchange frames | ≥0.80 | Below reported references 0.86–0.87; clearly above ours 0.36. |
| Both-idle | ≤0.10 | Retained project policy; stricter than one reported reference value of 0.13. |
| Longest observed exchange still | ≤1.25 s, equivalent to 30 f at 24 fps | Retained project policy; reported reference maximum is 32 f. |
| Mean moving regions | ≥2.5 | Apply only within the identical region definition and activity denominator. |
| Share with ≥3 moving regions | ≥0.75 | Proposed revised target below reported 0.84–0.94; conditional on confirming the region definition. |
| One-region/blocky share, all active frames | ≤0.10 | Proposed revised target above reported 0.02–0.05; conditional on the same representation. |

The last two replace v67’s weaker operating targets if Grok agrees. The supplied table does not provide a separate strike-only distribution, so it cannot establish a new strike-only bar. Keep M4, silhouette change and rates as supporting diagnostics; do not tighten them merely to produce separation. A separating metric is useful evidence, not proof of causation.

**Core-goal alignment.** Verdict: **GENERAL-UNPROVEN**. The proposed architecture is general; scene contracts remain content data. Generality comes from measured bone lengths, support geometry, reachable targets, contact zones and normalized quantities such as displacement/body-height and target-distance/reach. Root-relative strike targets transform through the moving pelvis, then solve against the other posed body’s exact skin.

No supplied action sweep proves these rules across the Level-1 cast and crossed proportions. Dark–Shadow alone remains single-body evidence. Require one stamped version, no pair-specific tuning, preserved action identities and planted faults failing on every tested body.

Regarding previous reviewers: Grok’s v67 distinction between specified pivots and optional travel is useful; copying fixed angles without body/stance feasibility would not prove generality. Claude’s merged acceptance language must distinguish predictions, reported measurements and independently reproduced results. My previous 90% coverage proposal was too restrictive for anime cropping and is revised above. No current Grok or Claude P1–P7 answer is supplied, so I cannot claim agreement or a resolved disagreement with either.

**Laws check:** (1) All proposed engine rules are GENERAL for any supported body, fight and set; scene identities and outcomes live in data, and DBS-specific timing/appearance lives in the style profile. No character-, fight-, set- or effect-specific code is proposed. Cross-body generality remains unproven. (2) Every contact uses ONE contact path: one flag resolved by the declared interaction type from the open registry, with response determined by type × material; motion classifiers and FX never create or independently place contacts.

FINAL
