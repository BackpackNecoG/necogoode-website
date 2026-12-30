— ChatGPT · 2026-12-30T22:47:55.552Z

## 1. Verdict and evidence boundary

**CURRENT STATE:** Dark and Shadow v1.7, 1.777 m and six heads; eyes; L0 nose and mouth; twins; canyon and sky; and v17e ears are locked by the supplied current-state account. Clip 4’s punch mechanic is accepted for rendering. Farewell, hugs and Ren × Dark’s kiss remain open. **This review concerns process and scale; clip 4l improvements are future work, not a new acceptance gate.**

**Verdict: the adopted plan is partly right, but documents and additional reviewers will not repair contradictory measurements or competing placement systems.** The highest priority is to make scene intent, asset capabilities, solving and validation agree on the same facts.

I reviewed the supplied retrospective, clip 4l packet and manifest, historical page excerpts and attached images. Video observations come from **sampled frames**, not continuous playback. The supplied historical pages are not proof of the latest locked assets’ appearance. No v17e ear render, farewell final, Ren face or complete v24–v40 answer archive is available here. Recommendations below are proposed reusable rules, not claims that implementation files already exist. This response is the answer artifact; no separate file was written in the read-only workspace.

The comparison baseline matters:

- **Canyon r7: accepted, with deferred limitations.** Images 9 and 20 show a much stronger enclosed corridor and richer wall detail than accepted r4’s sheet in image 7. The close-rock target in image 10 still has broader, deliberately grouped planes than r7’s dense narrow markings. That difference belongs in the deferred backlog; it does not reopen the set.
- **Characters: preserve current locks.** Images 21–24 are accepted design targets; images 25–26 are older rendered evidence. They demonstrate why shared materials alone did not establish target fidelity, but cannot establish a regression in v1.7 or v17e.
- **Clip 4l: mechanically accepted, technically incomplete.** Image 1 and the packet document wrong-target proximity, foot sliding and placement problems. Acceptance permits production use; it does not convert those measurements into passes.
- **Historical fight: useful regression evidence.** Image 4’s samples f201–216 lose the performers; image 5’s f220–290 samples are dominated by rock surfaces and fragments. Camera validation must follow the delivered camera through the entire outcome and settle, not stop at the intended impact.

## 2. Status of previous decisions

The supplied ledger is historical and partly truncated. These statuses distinguish supplied evidence from current verification.

| Decision | Status from this evidence | Evidence and implication |
|---|---|---|
| D1, milestone priority | Partly | Camera/contact-first remains correct. Current accepted clip 4 is not proof that the separate four-outcome milestone passes. |
| D2, exposure schedule | Superseded in part by current instruction | Fast actions now use ones; other action uses twos/threes. Retire the old blanket prohibition on consecutive ones. A final-render clock comparison remains necessary. |
| D3, contact | Not met in 4l | `contacts.txt` f42: arms-to-head gaps 40.1 cm and 38.9 cm. The reported 2.7 cm nearest gap is arms-to-arms. |
| D4, camera | Historical failure; current 4l partly verified | Historical sampled frames lose the performers. The 4l manifest reports camera PASS, but cannot establish visibility of a face contact that never occurs. |
| D5, milestone readability | Cannot establish current completion | No current full milestone diagnostic is supplied. |
| D6, hand library | Partly | Historical choreography wiring is documented; final finger self-intersection and rendered pose-ID verification are not established here. |
| D7, cut lighting | Cannot tell | No current controlled light/orbit comparison. |
| D8–D9, face construction | Locked by current-state report; current appearance unverified | Do not reinstate historical nose, eye or proportion changes from older sheets. |
| D10, FX | Partly historically; canyon accepted with deferrals | Images 16–19 show the diagnostic black proxy. Production exclusion remains necessary. Exact timing cannot be certified from the samples alone. |
| D11, cloth/grounding | Partly | 4l has no reported inter-body shared frames, but SLIDE-01 fails. Cloth and hair are excluded from the packet’s skin-contact measurements. |
| D12, canyon | Accepted r7 | Preserve acceptance and its recorded deferred items. |
| D13, version-specific evidence | Partly | The supplied request combines current locks with older topic pages and images. Every exhibit needs its own revision and purpose. |
| D14, fighting personality | Cannot tell | One simultaneous counter is insufficient to test action-distribution targets. Do not force different timing inside an explicitly simultaneous beat. |
| D15, expressions | Cannot tell for current assets | The ledger entry is truncated and supplied expression renders predate current locks. |
| D18, target adoption | Accepted by supplied record | Target adoption is a design baseline, not automatic certification of every subsequent render. |
| v17e ears; clip 4 mechanic | Accepted by supplied current state | Preserve both locks. Missing current visual evidence is not grounds to reverse them. |

## 3. Five ranked practical fixes

### C36-01 — Make validation truthful before adding more gates

**Where:** `gate_manifest_slim.json`, contacts, face_zone, air, acc, speed and contact_consistency.

**What is wrong:** The manifest measures proximity to the wrong body part and contains contradictory status fields. `face_zone` counts two head hits while identifying `RightHand` as the target bone; B’s angle check passes despite no head contact. `air`, `acc` and `speed` have outer PASS verdicts with nested `status: fail`. `canary` blocks rendering without a corresponding check record.

**Severity:** Major. **Owner layer:** Engine; gate owner.

**Fix:** Introduce one typed result schema and event-specific target identities. Validate `attacker effector → defender face zone`, not effector → nearest arbitrary surface. Separate execution state, measurement, verdict and production disposition. Add mutation tests for missing targets, wrong targets, stale hashes, absent canaries and deliberately contradictory records. Proposed files: `review/gate_contract.schema.json`, `engine/tests/gate_contract_cases.json`.

**Acceptance test:** Detect 100% of seeded failures; zero contradictory result records; every blocking ID resolves to one executed check; every strike reports its actual target region. Missing evidence produces UNKNOWN and cannot become PASS.

**Expected effect:** Eliminate the demonstrated wrong-target and contradictory-status pathways; reduce review rounds spent discovering invalid assurances. **Confidence:** High.

### C36-02 — Solve interactions as a pair, against explicit outcomes

**Where:** Clip 4l f25–44; `events.txt`, joint packets and image 1.

**What is wrong:** Matching contact timestamps has been substituted for solving two simultaneous face contacts. Independent pose, placement and reaction choices do not jointly satisfy the intended interaction.

**Severity:** Major. **Owner layer:** Engine; motion-system owner.

**Fix:** Compile each interaction into a paired constraint problem: effector, target surface, event time, approach allocation, arm corridor, support feet, reaction and recovery. Solve roots, torso and limbs together with fixed bone lengths. A reach failure must request a step or another supported motion variant, never a scale change. Proposed file: `engine/interaction_contract.schema.json`.

**Acceptance test:** For a simultaneous counter fixture, both designated face contacts occur on the same output frame; target-surface gap 0–1 cm; zero geometric penetration; zero unintended swept limb intersections; zero bone scaling. Repeat with roles swapped and unequal heights.

**Expected effect:** Prevent the observed state where both events say f42 while neither fist reaches a face. **Confidence:** High.

### C36-03 — Establish an asset capability contract at intake

**Where:** Retrospective ear account; accepted head targets in images 22 and 24; Ren’s reported missing face.

**What is wrong:** Material tuning was attempted before establishing whether ear geometry could produce the required form. The kiss now exposes the same category of dependency: a faceless mannequin cannot support lip contact.

**Severity:** Major. **Owner layer:** Character asset; rigging TD.

**Fix:** Inspect bare mesh, silhouette, topology, normals, skeleton, weights and expressions before look tuning. Publish supported capabilities: face landmarks, mouth closure, eyelid controls, contact regions, limb reach and garment envelopes. Store neutral measurements separately from posed measurements. Proposed file: `assets/intake/character_capabilities.schema.json`.

**Acceptance test:** Every deliverable dependency resolves to a validated capability; unsupported capabilities stop planning before rendering. Inspect both twins at front, 45°, profile and rear, plus deformation poses. Current ear checks compare against v17e, not an older sheet.

**Expected effect:** Catch flat geometry and absent facial rigs before an aesthetic iteration begins. **Confidence:** High on process; current ear geometry unknown.

### C36-04 — Turn the bibles into executable style and motion profiles

**Where:** Dark/Shadow targets versus historical image 26; cast targets versus historical images 33–36; repeated feature-by-feature tuning in the retrospective.

**What is wrong:** A common shader is being treated as a common visual language. Conversely, applying literally identical settings to every anatomical feature would erase useful distinctions.

**Severity:** Major. **Owner layer:** Character asset, lighting and engine; style and motion owners.

**Fix:** Version shared principles with semantic profiles for faces, hair, hands and cloth. Author reusable geometry, masks, morphs and motion primitives once. Run representative fixtures whenever a shared rule changes. Proposed files: `review/STYLE_BIBLE.md`, `review/MOTION_BIBLE.md`, with machine-readable profiles beside them.

**Acceptance test:** One shared-profile change regenerates the fixture suite without manual shot edits. Every fixture reports its asset/profile versions. Compare locked features against their accepted render baselines; proposed improvements remain separately labelled.

**Expected effect:** Transfer lessons across features without blindly copying nose settings onto ears. **Confidence:** High.

### C36-05 — Replace serial review with bounded experiments and production acceptance

**Where:** Retrospective’s approximately ten punch runs; six ear rounds; historical camera and gate discoveries.

**What is wrong:** Each run answered one narrow question while silently changing other dependencies. The board accumulated thresholds without demonstrating that those thresholds predicted the desired anime image.

**Severity:** Major. **Owner layer:** Engine and camera; orchestrator owns integration.

**Fix:** Use three production build cycles: blockout, integrated solve, final verification. Each cycle has a stated hypothesis, frozen inputs and an evidence packet. Step back earlier when the same failure repeats. Separate Neco’s artistic acceptance from technical test status. Track failed hypotheses, not merely version numbers.

**Acceptance test:** Every production cycle identifies its hypothesis, changed systems, baseline, result and owner. After two same-cause failures, require a reproducible fixture before another full render. After cycle three, require a root-cause review. Record build count and elapsed time per accepted deliverable.

**Expected effect:** Target a median of three or fewer production cycles over the next five comparable deliverables; this is a process goal, not a guaranteed saving. **Confidence:** Medium.

## 4. Answers to the numbered questions

### 1. Root causes, ranked

1. **Untrustworthy contracts between subsystems.** The clearest evidence is 4l: the nearest hand gap is presented in a head-hit workflow. A green stamp is useful only if it proves the requested outcome. The retrospective underweights this architectural failure.
2. **No single authority for paired placement and contact.** Mirroring a source pose, moving roots, adjusting arms and adding reactions separately can undo each other. The historical D4 account explicitly describes placement bringing actors back together after spacing corrections.
3. **Asset capability discovered after rendering.** The ear retrospective and faceless Manny describe the same dependency error. Inspecting geometry first is necessary, although bare geometry alone cannot validate screen-space line behaviour.
4. **Uncontrolled experiments and version provenance.** Changed thresholds, stale sheets and changing assets make improvement hard to attribute. The canyon ledger itself records a measurement-method change that altered reported colour error.
5. **Board-generated local optimisation.** Reviewers supplied highly specific pixel and timing prescriptions without always establishing that those metrics represented the artistic goal. The historical whole-head silhouette expression test was a poor proxy; blanket camera stepping also contributed to the reported choppiness.
6. **Integration responsibility was diffuse.** The orchestrator’s self-criticism is justified, but “relay rather than design” is incomplete: integration needs authority over contracts, dependencies and release disposition, not merely stronger opinions.

The board should own its contribution. Narrow prompts encouraged narrow answers; reviewers should still have challenged an angle-only ear review without geometry. Requiring every possible improvement to become a blocker also invited endless tuning. Neco’s accepted clip mechanic and frozen canyon demonstrate the need for a deliberate production stop.

### 2. Process: retain the proposal, change its implementation

**Keep** the one-page spec, intake inspection, system owners and mandatory step-back. **Change** the universal three-model pre-mortem requirement: use independent reviews at new-system boundaries, unresolved architectural disagreements and third-cycle failures. Routine actions assembled from validated primitives should not wait for three essays.

The one-page spec must contain:

- Neco’s requested outcome and accepted baselines.
- Required asset capabilities and interaction phases.
- Measured completion conditions and forbidden shortcuts.
- Known uncertainties, one representative fixture and production disposition.
- Named accountable people or stable agent roles, with one integrator.

Claude can own integration if that is the actual assignment; Neco retains artistic acceptance. Assign a rigging TD, style owner, motion owner and a separate gate-verification owner. The supplied evidence does not establish their personal identities, so inventing names would be misleading.

Use four gates: **capability → interaction → image → delivery**. Each has explicit inputs and evidence. Gate self-tests must exercise measurement failure and missing-data paths, not just confirm that the implementation agrees with itself.

The three-cycle cap applies to full production builds, not cheap local tests. A repeated failure deserves an earlier step-back. “Three attempts” must not encourage cramming untested changes into attempt three.

Use the board to challenge hypotheses and assess representative results. Give reviewers the same immutable packet, ask for independent conclusions before sharing other answers, then reconcile disagreements into one owner decision. Do not vote on geometric facts. Do not ask reviewers to certify unseen output.

### 3a. STYLE BIBLE outline

All numbers below are **starting calibration values**, not newly accepted design requirements.

| Section | Reusable rule | Measurable check |
|---|---|---|
| Baselines and coordinates | Pin v1.7, L0 and v17e; record colour management, exposure, resolution and camera parameters. | Every fixture records identical settings and asset/profile hashes. |
| Line hierarchy | At 1080p, start near 2 px outer contour and 1 px internal detail for a 500 px-tall figure; use a clamped screen-size curve and thinner facial detail profiles. | Measure median widths on tagged contours at figure heights 100, 250, 500 and 900 px; target ±0.5 px after calibration. |
| Tone families | Skin starts with base plus one shadow; cloth may use base plus two designed shadows; hair reads as grouped masses. Use explicit colour swatches. | Semantic-region swatch comparison under fixed output transform; no unapproved extra lighting bands. Do not require three tones on every visible patch. |
| Thresholds | For normal-driven regions, a starting light/shadow boundary is N·L = 0.25, with 0.05 hysteresis. Faces use authored anatomical masks and light direction. | Fixed-light orbit and slow light sweep: no unintended single-frame tone oscillation. Calibrate thresholds against accepted fixtures. |
| Form simplification | Classify a feature as silhouette geometry, internal line, tone boundary or omitted detail by projected size. | At each size tier, zero detached internal strokes and zero unintended contour spikes. |
| Facial profiles | Nose/mouth preserve L0; ears preserve v17e; eyes/brows preserve current locks. Use common line hierarchy with feature-specific masks and occlusion rules. | Front/45°/90° and neutral/shout/pain fixture comparisons; no automatic design changes. |
| Hands, hair and cloth | Author hand poses, grouped hair normals and cloth thickness/outline treatment as reusable assets. | Zero finger intersections; zero inverted-hull blobs exceeding the calibrated contour-width envelope. Historical sample F is a useful failure fixture. |
| Light and set integration | Choose character key once per cut; preserve the accepted canyon’s authored sun and palette. | Zero unplanned lit-side flips within a cut; fixed-view reference comparisons. |
| Temporal behaviour | Evaluate pose-dependent correctives and masks from the declared exposure schedule; validate final pixels. | Zero unplanned material, morph or outline changes during a held drawing. |

I challenge “applied identically” if it means identical numerical settings. **The grammar should be shared; anatomical representation should be specialised.** A nose lesson should trigger related regression tests, not automatically rewrite locked ears.

### 3b. MOTION BIBLE outline

1. **Action contract:** actors, roles, effector, exact target zone, hand pose, outcome, intensity and recovery state. A hit, pat, hug and kiss share phase machinery but use different contact semantics.
2. **Phases:** approach → offer/anticipation → contact → hold → release → recovery. Every phase has entry/exit conditions and interruption behaviour.
3. **Pair synchronisation:** one shared event clock. Simultaneous contact means identical output frame numbers; equal wind-up duration is optional unless explicitly requested.
4. **Role transforms:** distinguish 180° role rotation from anatomical left/right mirroring. Preserve handedness unless the action requests a change. Re-solve contact after either transform.
5. **Reach and stepping:** solve from actual limb lengths and target surfaces. If unreachable, step before contact. Require zero bone scaling; initial planted-foot drift target ≤1 cm over a declared support interval.
6. **Grounding:** support labels, sole geometry, terrain normal and centre-of-mass dynamics. Grounded means verified sole contact, not a low ankle joint. Dynamic lunges need not keep the centre of mass inside a static support polygon.
7. **Contact and clearance:** target-surface gap 0–1 cm for initial combat calibration; tighter precision for gentle touch. Zero geometric penetration and zero unintended swept intersections. Validate cloth and hair separately from skin.
8. **Reaction:** caused by the designated contact event, with direction, onset and amplitude. Initial heavy-hit test: visible head/torso response within two frames; avoid maximum neck bends as a generic response.
9. **Recovery:** reach the declared guard or emotional pose without pops, snapping roots or foot sliding.
10. **Exposure:** fast actions on ones; slower action on twos/threes. Keep a continuous trajectory for swept validation and an explicit exposure schedule for rendered drawings. Held drawings never excuse shared space.
11. **Camera:** check contact visibility, required faces, framing and environment clearance over the full beat. Smooth camera motion is permitted by a declared camera profile; character exposure does not force camera stepping.
12. **Composition tests:** test each primitive alone, with roles reversed, at different scales/heights, then chained. Include a hug fixture because prolonged multi-zone contact cannot be certified by a single closest-point measurement.

### 4. Game plan: seven moves in order

| Order | Move and what it unlocks | Verification | Stop doing |
|---|---|---|---|
| 1 | Pin accepted assets and validate result/provenance schemas. Establishes trustworthy comparisons. | Re-run 4l reporting; wrong-target contacts cannot appear as head hits. | Publishing unexplained PASS stamps or mixing old sheets with current claims. |
| 2 | Capability-check the twins and build Ren’s reusable face. Establishes reliable action prerequisites. | Intake fixtures, landmark accuracy, expressions and lip closure. | Rendering unsupported actions to discover missing anatomy. |
| 3 | Implement paired approach/contact/release solving with support-foot constraints. Supports fights and drama. | Counter, high-five and gentle-touch fixtures across swapped roles and height differences. | Mirroring poses and assuming the interaction is solved. |
| 4 | Calibrate executable style/motion profiles against locked baselines. Makes changes transferable. | Representative character, face, cloth and camera fixtures. | Feature-by-feature global overrides and unapproved design drift. |
| 5 | Ship the farewell as the first complete drama integration. Exercises acting, contact, locomotion, tears and final-shot intent. | Thirty-second event manifest plus final-render evidence. | Expanding scope to extra cast or optional polishing during delivery. |
| 6 | Complete Ren × Dark’s brief kiss using the same interaction framework. Tests facial contact and asymmetric anatomy. | Face-ready prerequisite, swept clearance and readable FX-free final sequence. | Treating 3 cm height difference as enough information to place mouths. |
| 7 | Build the command-to-scene compiler and bounded recovery loop around validated primitives. Supports repeatable production. | Five held-out commands spanning fight and drama; record fidelity, retries, runtime and unsupported requests. | Treating one successful clip as proof of arbitrary scene generation. |

The compiler should produce a typed scene graph, capability requirements, action events, exposure schedule and shot intents. It should return an actionable unsupported-capability result when necessary. “Command → finished scene” scales through a reliable action vocabulary and composition rules, not unrestricted clip retrieval followed by repairs.

### 5. Pre-mortems

#### 5a. Locked ears in the final look

Do not rebuild accepted v17e ears. Check integration failure modes:

- **Look:** old materials, doubled outlines, new tone thresholds or inappropriate size-based simplification alter the accepted shape. Compare fixed-camera v17e baselines at three output sizes.
- **Geometry:** head/root seams, hair interference, reversed normals or weight leakage appear during shout and head turns. Inspect bare geometry plus deformation fixtures.
- **Motion:** head correctives deform the ear root or cause temporal popping. Exercise the supported neck range and expression combinations.
- **Gates:** a 2D mask passes a flat form; a skin-only test misses hair intrusion. Test silhouette, thickness and separate hair clearance.
- **Camera:** profile or extreme elevation exposes problems hidden in the accepted view. Use representative front, three-quarter, profile and elevated fixtures without redefining the design.
- **Pipeline/process:** an old mesh is packaged under a new label, or a reviewer reopens length because the evidence packet is stale. Require exact accepted asset identity and isolate regressions from aesthetic preferences.

#### 5b. Thirty-second farewell

Proposed timing budget: **0–8 s talk; 8–12 s two pats; 12–15 s high-five; 15–21 s separate; 21–30 s final crying-Shadow shot with Dark walking away.** At 24 fps: 720 output frames. Dialogue may require redistributing these intervals while retaining 30 seconds.

- **Story:** the two pats merge into one, the high-five is skipped, or the final shot becomes an empty canyon. Require exactly two pat events, one high-five and the specified final composition.
- **Look/acting:** crying is only a mouth morph; both twins share identical expressions; talking continues during emotional pauses. Author reusable gaze, blink, brow, mouth and breath controls; verify the emotional sequence in FX-free samples and playback.
- **Geometry:** hands miss shoulders or palms, fingers interpenetrate, skirts collide during separation. Solve event-specific contact zones and swept clearance; include garments.
- **Motion:** shoulders move away from pats, high-five hands arrive asynchronously, feet slide during turns, release looks like a hit recoil. Require shared contact clocks and action-specific response profiles.
- **Tears:** droplets spawn above the iris, travel across the eyeball, detach from the moving lower lid or pop on held expressions. Use authored lower-lid emitters and reusable cheek paths; require zero tear pixels over the iris mask and no initial separation from the lower-lid anchor.
- **Gates:** “two pats” counts animation markers without contact; crying passes because particles exist; final-shot validation checks only the first frame. Validate actual contact, tear location and the complete last-shot interval.
- **Camera:** Dark occludes Shadow’s expression, the departure crosses screen direction ambiguously or Dark disappears behind rock immediately. Prioritise Shadow’s readable face and Dark’s continuing departure in the final shot; check against current set geometry.
- **Pipeline/process:** stale assets, frame-count drift, wrong cast names or last-minute added gestures invalidate evidence. Freeze scope and versions before the integrated render.

#### 5c. Ren × Dark kiss

**Ren’s reusable face and lips are a prerequisite.** Manny is not ready for this deliverable. Both participants are specified as adults; height does not independently establish age or facial placement.

- **Look:** a realistic or generic face breaks the shared anime style. Author Ren’s face under the same style grammar, with its own approved identity and neutral/expression fixtures.
- **Geometry:** lips are absent or merely painted, mouths remain open, noses collide, chins intersect, hair penetrates faces. Supply closed-mouth geometry, lip landmarks and facial collision regions.
- **Motion:** necks do all the work, bodies slide together, eyes remain fixed open or withdrawal snaps. Use walk-up → mutual pause → small head adjustment → brief closed-mouth contact → gentle release.
- **Height:** 1.807 versus 1.777 m is a **3.0 cm stature difference**, not a mouth-height difference. Measure actual lip anchors and solve from those positions.
- **Contact:** aim initially for 0–2 mm lip-surface separation with zero penetration, using finer facial geometry than the current 10 mm body samples. Treat this as a proposed precision target to calibrate visually.
- **Head arrangement:** begin testing approximately 10–15° opposite head rolls, then solve nose and chin clearance. These are reusable solver seeds, not compulsory shot poses.
- **Gates:** nearest cheek contact passes as a kiss, camera projection hides a gap or tiny face penetration falls inside combat tolerances. Require designated lip-patch alignment and separate nose/chin clearance.
- **Camera:** ears and hair conceal the mouth meeting. Choose a legal three-quarter/profile view that preserves both faces and the contact without modifying anatomy for that shot.
- **Pipeline/process:** Hana remains in cast bindings, Manny’s retargeting changes scale, or a test face reaches the final render. Assert actor IDs, dimensions and approved face asset identity before rendering.

### 6. Clip 4l: verified numbers and the next run

**A 180° role transform is useful for initialisation. It is not a solution for a cross-counter.** Pure mirroring does not guarantee correct arm corridors, face reach, support or reaction. Preserve simultaneous intent, then solve each arm against the opposite face.

#### What the supplied numbers actually establish

| Quantity | Measured result | Interpretation |
|---|---|---|
| Contact timing | A and B f42, 1.750 s | Timestamp symmetry is met. Physical face contact is not. |
| Wind-up start | A f23, B f25 in manifest | Two-frame mismatch; both peak cockback at f25 and extend from f26. |
| Closest surface gap f42 | 2.70 cm, arms-to-arms | No fist clash is proved either: the hands/arms remain separated. |
| Actual arm-to-head gap f42 | A→B 40.1 cm; B→A 38.9 cm | Both intended head contacts miss substantially. |
| Right wrist height | A 1.263 m; B 1.397 m | The contact pose is not vertically symmetric. |
| Right wrist versus opponent skull-base height | A 16.9 cm below B; B 6.3 cm below A | “Both 18 cm below the face” is not supported by these joint values. Eyes and nose were not exported. |
| Right wrist to opposite skull-base point | A approximately 63.6 cm; B approximately 61.0 cm | Joint-point distances, not fist-to-skin gaps. |
| Pelvis separation f42 | Approximately 93.8 cm horizontally | Derived from Δx 85.8 cm and Δy 37.9 cm. |
| Facing | Both 30.3° off the declared line | Separate from anatomical torso rotation. |
| Chest flex/side/rotation f42 | A +5.5°/−7.5°/+29.4°; B −11.9°/−12.2°/+11.7° | Matching arm phase does not yield matching whole-body pose. |
| Right shoulder relative to left | A 0.8 cm lower; B 3.2 cm higher | No common shoulder-drop value exists in this pose. |
| Head horizontal offset from own pelvis | A approximately 5.1 cm; B approximately 15.7 cm | Skull-base offsets; not nose offsets. |
| Right elbow | Signed flex A −4.2°, B −3.8° | Both are slightly hyperextended; unsigned interior angles from rounded coordinates are approximately 177°. Do not confuse the two conventions. |
| Root travel f25→42 | A approximately 55.2 cm; B approximately 31.6 cm horizontally | Root displacement, not measured footstep length; approach allocation is unequal. |
| Bone length | Manifest worst change 0.0% | Preserve this improvement. |
| Planted ankle | A right −36.4° at f12–13 versus −35° limit | A 1.4° violation, occurring before impact. |
| Foot sliding | A right up to 5.39 m/s; B left up to 3.84 m/s | No-airborne does not mean properly grounded. |
| Reaction | Starts f46; reported away displacement 15.3/26.4 cm | Retraction exists, but there is no preceding physical head hit to justify it. |
| Exposure | f42–45 repeat the contact pose in supplied rows | A four-frame held pose; `hitstop_f=0` shows metadata disagreement, not absence of a visible hold. |

**Fist versus eyes/nose: unknown.** The packet exports wrists and skull bases, not knuckle surfaces or eye/nose landmarks. It is impossible to give honest measured eye/nose contact coordinates from these files. Export those landmarks next time.

#### 4m changes: readable values first

1. **Face contact on f42, gap 0–1 cm, zero penetration.** Add face-zone anchors and actual fist surfaces. Solve the pair into those contacts before adding reaction. Raising both wrists by 18 cm would not address the roughly 40 cm arm-to-head surface gaps.
2. **Separate passing arm corridors by measured limb thickness plus 2 cm.** A useful first test is approximately **10–14 cm centreline separation**, conditional on an 8–12 cm combined local radius. Prefer lateral outside lanes when they reach the designated face patches. If an over/under variant is needed, choose distinct upper-cheek/lower-cheek patches; do not lower one punch to the chest. These are solver starting values, not measurements or guaranteed answers.
3. **Facing error ≤10° as an initial target, from the current 30.3°.** Keep torso twist available for punching; do not equate body-forward alignment with zero torso rotation.
4. **Elbow interior angle 165–175° at impact as a starting range.** Preserve slight flexion and zero scaling. Re-solve root distance and shoulder rotation rather than using the tolerated hyperextension.
5. **Torso forward lean approximately 5–15° initially; shoulder-height difference ≤3 cm initially.** Fit those ranges to actual face reach and support. Do not prescribe a shoulder drop independently of the contact solve or pull either head away before first contact.
6. **Pelvis distance: retain approximately 94 cm only as a search seed.** No exact replacement distance is defensible without face and fist surfaces plus garment clearance. Select the feasible distance from both reach envelopes and the no-shared-space constraint.
7. **Equal approach contribution: start around 43 cm root travel per actor over f25–42.** This redistributes the current approximately 87 cm combined travel, but changed facing/contact positions will alter the final requirement. Record actual lead-foot placement separately; do not label root travel as a lunge step.
8. **Planted ankle target no lower than −32° for initial margin.** Correct A f12–13 through support placement and pose solving. Keep the accepted −35° limit unchanged. Require ≤1 cm drift during declared foot plants.
9. **Reaction after contact, then guard.** Keep simultaneous face arrival, allow an authored impact hold, begin visible reaction within two frames after that hold, and recover through the declared guard state. Encode hold duration explicitly so `hitstop_f` and exposure metadata agree.

Run 4m first as a fixed-camera, FX-free paired-contact fixture. Verify target identity, swept arm clearance, support feet and the output exposure schedule together. Render the accepted mechanic whenever production needs it; keep these improvements as a bounded subsequent experiment.

The additional issue the board should track is **capability coverage**: how many distinct requested actions work across cast pairs without new code or asset repair. That is a better measure of progress toward a scene engine than either the number of gates or the number of approved individual clips.
