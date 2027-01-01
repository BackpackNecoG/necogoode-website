— ChatGPT · 2027-01-01T00:39:38.150Z

## 1. Verdict and evidence limits

**Per-fighter criteria v1: PARTLY.** M1–M5 address Neco’s central complaint: event density can conceal isolated limb motion and a passive opponent. Approve the measurement plan after correcting camera contamination, held-pose semantics, action classification and the distinction between visible movement and weight transfer.

**Dense seg2 CPU preview: PARTLY, diagnostic only.** Image 1 shows changes in arm configurations against comparatively persistent upright trunk and leg configurations. That supports investigating sequential construction. It does **not** establish per-fighter activity percentages, response latency or simultaneous movement at screen-frame resolution.

All video observations here come from **sampled frames**. Seg2 is supplied at 3 samples/s: approximately 333 ms between samples. At 24 fps, that skips approximately eight screen-frame intervals, so it cannot resolve a six-frame idle limit, two-frame hitstop or drawing cadence. The raw motion packet, full-rate video and local reference videos are absent. Numerical motion and contact results therefore remain **NOT RUN**.

The named DBS/DBZ references and their supplied measurements are reported evidence, not independently verified measurements. No current-versus-reference M1–M5 improvement is demonstrated yet.

## 2. Status against accepted decisions

| Decision or baseline | Status in this review | Evidence and consequence |
|---|---|---|
| Approved coordinate-spec lead jab; left/right jabs accepted | Preserve; current conformance unknown | Approval is stated in the briefing. The approved coordinates, identity envelope and current corresponding packet are missing. Do not redesign the jab merely to increase movement scores. |
| D2, amended timing: fast actions on ones; other motion on twos/threes; hitstop 2 frames | Cannot tell | Image 1 samples at 3 fps. Activity must distinguish legitimate held drawings from an inactive actor track. |
| Independent motion blocks; crouch is a reusable posture layer | Proposal needs clarification | Whole-body strike support must not automatically instantiate an opponent weave or a particular locomotion block. |
| BONE-01: every bone within ±1% of rest length | Cannot tell | A projected point-cloud sheet cannot verify three-dimensional bone lengths. No stretch or smear exception is proposed. |
| V20/V21/V22: idle, active response and clean-hit share | NOT RUN | No full-rate actor tracks, response annotations or outcomes packet supplied. M1–M5 supplement these checks. |
| Exact skinned-mesh contact; one contact resolver; no shared space, including holds | NOT RUN | Image 1 cannot establish skin distances, penetration or contact types. Two-dimensional proximity is not contact evidence. |
| D12 canyon, accepted character features and proportions | Preserved; outside this motion review | Older canyon and character images do not reopen locked decisions. Sleeves and costume occlusion are not graded as motion faults. |

The older CR01 sampled renders in Images 2–5 belong to a different delivery. Their historical failures must not be attributed to dense seg2. Conversely, the accepted jab validates that action’s identity; it does not establish successful two-fighter composition.

## 3. Five ranked practical fixes

### 1. Make coupling measure a relevant response

**ID:** C56-01  
**Where:** CRITERIA SPEC §1, M3; Image 1, row 4, columns 3–5.  
**What’s wrong:** “B is not idle” rewards unrelated motion. A bouncing defender can pass while failing to address the incoming strike. The listed states also overlap: a fighter can attack, reposition and evade simultaneously.  
**Severity:** Major.  
**Owner layer:** Engine—planner and measurement.

**Fix:** Use independent state labels with confidence, rather than one exclusive state. For each attack window, measure whether the opponent’s selected response changes the threatened relationship: clearance, interception, range, or a counter opportunity. Record active preparation, sustained guard, reaction and recovery separately. A sustained guard is not necessarily waiting, but it does not automatically satisfy the project’s active-response requirement. Motion classification must never create a hit/block contact event.

**Acceptance test:** Score 100% of attack windows in both directions; report relevant-response coverage, unrelated-motion coverage, response onset and unknown share separately. A defender bouncing in place while the threatened zone remains exposed must fail the relevant-response canary. Deleting B’s response must reduce relevant-response coverage; it need not increase both-idle time while A remains active.

**Expected effect:** Eliminates a direct route to high coupling scores with a passive defender; perceptual improvement remains unmeasured.  
**Confidence:** High.

### 2. Separate whole-body articulation from camera and root motion

**ID:** C56-02  
**Where:** CRITERIA SPEC §0 and M2; Image 1, row 2, columns 5–6.  
**What’s wrong:** A pan, zoom or rigid body translation can move all five regions without adding any internal layering. Counting absolute joint displacement would reward precisely the stiff, sliding motion the review is trying to detect.  
**Severity:** Major.  
**Owner layer:** Engine—measurement.

**Fix:** Retain camera-compensated screen travel and internal articulation as separate channels. Measure translation from the pelvis trajectory; measure articulation from root-relative joint configurations, segment orientations and joint angles. Define region membership explicitly so one shared shoulder joint cannot activate several regions by itself. Use a stable shot-level scale estimate, with uncertainty, rather than recomputing body height from each crouching or cropped pose.

**Acceptance test:** A held pose moved rigidly across the screen must register travel but zero internal articulation beyond calibrated noise. A camera-only move must produce zero actor-articulation activity. An arm-only synthetic punch must yield blocky index 1.0 on its observable active transitions. All three canaries must run.

**Expected effect:** Removes three major measurement confounds before reference comparisons.  
**Confidence:** High.

### 3. Compose a strike around support and phase

**ID:** C56-03  
**Where:** CRITERIA SPEC §4; Image 1, row 4, columns 3–5 and row 5, columns 3–6.  
**What’s wrong:** Persistent upright lower-body configurations around changing arm poses are a visible warning sign. Nevertheless, mandatory foot travel or rear-foot pivot on every strike would distort valid compact strikes and could introduce sliding.  
**Severity:** Major.  
**Owner layer:** Engine—motion composition and contact.

**Fix:** Give each strike an identity-preserving phase specification: preparation, propulsion, contact and recovery. Compose pelvis/trunk drive and support-foot behaviour during those phases using measured reach, limb lengths and support geometry. A planted strike may transfer load and rotate without taking a step. A stepping strike overlaps propulsion and arm acceleration. Independent locomotion and posture blocks contribute through declared constraints; they do not overwrite the strike or its support contacts.

**Acceptance test:** Preserve 100% of the approved jab’s mandatory identity criteria. Run planted, advancing and retreating variants across the Level-1 body sweep with one stamped solver and zero per-pair tuning. Report strike/support overlap, foot slip, support-surface clearance and exact skin contact separately. Bone-length deviation remains ≤1%; unintended interpenetration remains zero, including held drawings. Foot measurements reference the set’s support surface, never frame 0.

**Expected effect:** Addresses step-stop-punch construction while preserving compact jabs and stable planted strikes; improvement magnitude unknown.  
**Confidence:** High on architecture; medium on the visual diagnosis from sparse samples.

### 4. Measure drawing exposure separately from meaningful actions

**ID:** C56-04  
**Where:** CRITERIA SPEC M1/M5 and their canaries.  
**What’s wrong:** Keypoint changes do not equal drawing changes. A facial change may leave the 17 joints unchanged; estimator jitter can change joints on a held drawing. Merging speed peaks within four frames can merge independent simultaneous actions or count one strike several times.  
**Severity:** Major.  
**Owner layer:** Engine—measurement and timing.

**Fix:** Report three quantities separately: exposure changes, articulated pose changes and labelled action onsets. Use actor-aligned appearance evidence for exposure changes, keypoints for articulation, and validated event segmentation for actions. Preserve per-fighter clocks and exclude cuts from temporal differences. Express temporal windows in seconds and retain source fps. Measure thresholds from held and genuinely changing examples, then validate on unseen examples before freezing.

**Acceptance test:** One jab containing several speed peaks counts as one strike. Two overlapping independent actions remain two labelled actions. A camera pan over a held actor creates zero pose changes. A face-only drawing change registers in appearance but not skeletal articulation. An inserted eight-frame hold is recovered to within one screen frame on a full-rate test clip.

**Expected effect:** Prevents action-rate inflation and separates anime exposure rhythm from motion density.  
**Confidence:** High.

### 5. Make uncertainty and cross-body validity part of the result

**ID:** C56-05  
**Where:** CRITERIA SPEC §0 calibration, §2 canaries and §3 delivery plan.  
**What’s wrong:** Projected engine joints are exact projections of the selected skeleton landmarks, not exact equivalents of estimator landmarks. Calibration on the engine render alone does not establish estimator accuracy on anime occlusion, extreme perspective or stylised drawings.  
**Severity:** Major.  
**Owner layer:** Engine—validation and reporting.

**Fix:** Define the landmark mapping once. Audit reference subsets with independently checked labels, stratified by visibility, scale, view and action. Attach per-joint confidence, identity confidence and temporal validity. Unknown intervals remain unknown. Run the same observable pipeline on reference and engine images; retain projected joints as the engine-side audit channel. Test short isolated exchanges before commissioning another full scene.

**Acceptance test:** Publish error and coverage for every stratum; establish a provisional minimum of 90% valid observations before issuing a numerical comparison, and show sensitivity to excluded intervals. Identity-swap, occlusion and frame-duplication canaries must fail appropriately. Publish per-body results for the proven Level-1 cast and crossed proportions using one version and zero per-pair overrides.

**Expected effect:** Makes numerical comparisons auditable and prevents a twin-only result from being called general.  
**Confidence:** High.

## 4. Answers to the numbered questions

**1. Do M1–M5 capture the complaint? What is missing?**

Yes, as complementary diagnostics. M2 addresses within-fighter simultaneity; M3 addresses between-fighter interaction; M4 tests sequencing; M1/M5 expose waiting and sparse exposure changes.

Add phase relationships, support/load transfer, recovery overlap, trajectory continuity and pose readability. Track silhouette change and screen travel separately from articulation. More moving regions are not automatically better: a clear anticipation or stable impact pose may deliberately simplify motion. Micro-jitter must not satisfy activity gates.

Resolve the timing ambiguity explicitly: “both active every frame” should mean both actor tracks have purposeful states throughout the exchange. It cannot mean both drawings change on every screen frame while also requiring twos/threes and hitstop. Separately identify deliberate holds and unscripted waiting. The supplied reference pause range, 0.6–0.8 s, is approximately 14–19 frames at 24 fps; the project’s six-frame idle cap is stricter and must be labelled as project policy, not a measured reference threshold.

**2. Is 2-D keypoint data the right single representation?**

It is a useful common comparison layer, but insufficient as the sole representation. Seventeen joints cannot reliably establish rear-foot pivot, hand shape, load transfer, axial trunk rotation, facial exposure changes or exact contact.

Use shared 2-D landmarks plus confidence, identity, visibility, camera compensation and actor-aligned appearance evidence. Segmentation-assisted tracking or optical flow can provide motion evidence when pose estimation fails; neither proves a strike’s identity or contact. Reject or independently annotate ambiguous intervals. Do not turn a failed pose estimate into an idle label.

Projected 3-D joints are a valuable calibration source. The engine can additionally report support, balance and skin geometry, clearly labelled as engine-only diagnostics rather than pretending equivalent reference measurements exist.

**3. Three clearest blocky candidates in seg2?**

The defensible locators are Image 1’s panel positions. Source timestamps and frame IDs are not reliably legible in the supplied sheet; I will not invent them.

| Candidate | Precise visual evidence | Metric to test at full rate |
|---|---|---|
| Image 1, row 2, columns 5–6 | Blue changes from a lowered/forward arm arrangement to hands raised near the opponent; both bodies retain broadly upright trunks and similar bent-leg stance silhouettes. | M2 articulation layering; M4 support/drive overlap. |
| Image 1, row 4, columns 3–5 | Blue presents raised forward arms across the three panels while magenta remains comparatively upright with arms low. | M3 relevant response; M1 magenta’s still-stretch distribution. |
| Image 1, row 5, columns 3–6 | Blue repeatedly appears with hands near the face/forward guard while magenta’s trunk and leg silhouette changes relatively little. | M1 per-fighter activity; M2 blocky index; M3 persistent asymmetric activity. |

These are the clearest **inspection candidates**, not proven frame-by-frame faults. Sparse sampling can alias cyclic footwork and omit a complete response between panels. Exact ranking requires the full-rate packet.

**4. Expected M2/M3 targets for top-tier anime?**

For corrected measurements, my initial hypotheses for close-range exchange windows are:

| Quantity | Provisional hypothesis |
|---|---|
| M2 articulated regions per active pose transition | Mean 2.5–3.5 of five regions |
| M2 transitions with ≥3 regions active | 50–75% |
| M2 arm-only/blocky share | 10–25% |
| M3 opponent relevant-response coverage during attack windows | 70–90%, reported separately in each direction |
| M3 both-idle time inside annotated exchanges | 0–10%, with intentional holds separately labelled |

These are measurement hypotheses, **not observations of the missing references or release gates**. Apply them to pose transitions and explicitly defined attack windows, not indiscriminately to held screen frames. Estimate distributions by exchange type. Report anticipatory responses with negative onset offsets; do not force them to zero latency. Measure results before choosing any latency threshold.

**5. How should strike grammar carry the whole body?**

A strike block needs a shared phase variable and constraints, not a sequence of independent limb commands. For example, define `phase = (time − onset) / duration`; define the target from the opponent’s measured contact zone; solve reachable limb configurations from measured bone lengths and current support. Drive pelvis/trunk motion and arm acceleration through overlapping phase envelopes. Resolve foot planting, optional pivot and locomotion contributions together. A rear-foot pivot is an archetype-dependent option, not a compulsory visual flourish.

For pair behaviour, the planner chooses an independent defender response with its own onset and duration. Correlation data can guide that choice without embedding “jab always causes weave” in the strike block. Validate the composed result after solving, rather than accepting overlap between sheet event intervals as proof of simultaneous visible motion.

**Core-goal alignment:** **GENERAL-UNPROVEN.** The proposed architecture can be general through bone-length-constrained reach, proportion-normalised trajectories, support-surface constraints and declared contact zones. The current sheet demonstrates one similar-body pair only. The missing proof is a stamped Level-1 crossed-body sweep, including unequal reach, height and proportions, with no per-pair tuning. Prior Grok and Claude answers for this proposal were not supplied, so their generality claims cannot be independently critiqued. Any claim that the twin preview proves arbitrary-body behaviour would be unsupported.

**Additional audit point:** Calibrate uncertainty separately from artistic thresholds. A noise floor determines whether change is detectable; it does not determine whether motion is good. Keep estimator thresholds, reference distributions and engine policy limits in separately versioned records. None should require spending on capture or reconstructing missing copyrighted footage.

Laws check: Everything proposed is GENERAL across bodies, fights and sets; DBS-specific presentation belongs only in reusable style data. No character-, pair-, fight- or effect-specific engine branch is proposed. Every contact uses ONE path: one contact flag resolved by the declared contact type from the open registry; motion classifiers never create a parallel contact resolver. Exact skinned-mesh distances and support surfaces remain the measurement references, with zero unintended shared space on moving or held poses.

FINAL
