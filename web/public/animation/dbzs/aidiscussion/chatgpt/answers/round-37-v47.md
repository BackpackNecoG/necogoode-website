— ChatGPT · 2026-12-31T03:46:58.163Z

## 1. Verdict and decision status

**Gate verdict: approve a revised specification; do not declare STEP 4 or any of the six actions complete.** The baseline proves identical commands and releases ran across two different partners. It does not prove successful generalisation: hugs, high fives, mutual crosses and side-by-side walks fail; pats and single crosses achieve useful surface placement while breaking the surrounding pose.

I read the supplied GOAL first. Level 1 requires crossed proportions, one stamped version, trustworthy checks and finished animation in minutes. A written formula is **GENERAL-UNPROVEN** until that sweep passes. No finite sweep proves every possible humanoid; impossible commands must produce a measured infeasibility result instead of distorted limbs or invented contacts.

Evidence limits: baseline numbers below come from the supplied verification reports, not a new independent measurement. Visual observations use the attached sheets. Fight and canyon video observations come from **sampled frames**, so they cannot establish frame-by-frame timing or smoothness. Previous reviewer answers v39–v46 were not supplied.

| Topic/version | Verdict | Evidence and accepted comparison |
|---|---|---|
| Drama DR-20261230-1951: hug | **No** | Image 1, lower pair’s contact panels: E becomes largely hidden inside Dark’s silhouette. Reported capsule overlaps include Dark’s upper arm 9.1 cm into E’s head and Dark’s forearm 10.4 cm into Manny’s chest. Hands landing does not establish a valid embrace. |
| High five r2 | **No** | Image 2, lower contact panels: Dark’s raised hand sits above E’s reaching hand; final panel closes into body overlap. Reported hand separation reaches 26.5 cm. |
| Shoulder pat | **Partly** | Image 3 shows an upper-chest/shoulder interaction, but the hand-placement success conceals an invalid arm route: E’s chin is penetrated by 4.7 cm; Manny produces 108.8° arm elevation. |
| Walk side by side | **No** | Image 4, lower fourth panel: E advances far ahead while Dark is already stopping. Both pairs report approximately 230 cm reach and 62 cm grounding failures. |
| Fight v0.5.0-fight-r1.1: single cross | **Partly** | Image 5, upper sequence, and reported face contacts of 0.5/0.4 cm. Final generated table gives elbow interiors 120.9°/117.4°, outside the requested 152–162° straight-cross range, and facing errors 82.8°/81.4°. |
| Same release: mutual cross | **No** | Image 5, lower contact panels, plus the packet reports: Manny strikes Dark’s forearm; with E both miss by 17.0/28.2 cm. Reactions occur before or without valid contact. |
| Character/look | **Outside this gate; preserve locked v1.7e** | Images 25–28 are accepted design targets; images 29–30 are older render evidence, not proof of the current locked asset. Do not reopen proportions, costume or hair to make the solver pass. |
| Canyon r7 | **Accepted, deferred issues remain** | Images 13/24 show the accepted reusable set. It supersedes r4, despite older page text calling r4 the save point. Target images 14–19 remain style references, not rendered acceptance evidence. |

The flat colour masses and restrained shading support the DBS TV direction. The major remaining game-like cues in this gate are mechanical arm routes, cramped paired silhouettes and movement that does not establish a believable planted contact. Correct geometry is necessary, but a fist touching a face with a hooked elbow is not a successful straight cross.

**Relevant decision status:** D1 contact/readability first remains unmet for this baseline. D2 timing compliance cannot be established from sheets; the new joint/FK discrepancy also invalidates affected physics checks. D3 contact is partly achieved, but action-specific target identity and zero penetration fail. D4–D5 camera/readability remain unproven on the twelve new cells. D6 is incomplete for the supplied drama contacts: the reported hand-shape layer is absent. D12 remains accepted/deferred, not reopened. D13 provenance is partly met by the matching release evidence, with profile/hash coverage still queued. D18’s accepted appearance targets remain binding. No verdict is issued on omitted ledger entries or missing current renders.

## 2. Five ranked practical fixes — one shared change set

These five changes belong in one pinned STEP 4 release. Their order ranks impact; the FK repair is a prerequisite for evaluating every subsequent change.

### C37-1 — Solve the pair’s contact configuration jointly

**Where:** all twelve baseline cells; especially mutual-cross f41/f42 and Image 1 contact panels.  
**Lens:** rigging TD / animation director.  
**What is wrong:** pelvis spacing, target choice and copied poses are being treated as independent decisions. A geometrically close fist can therefore hit the wrong body part, and a landing palm can require an impossible arm route.  
**Severity:** blocker.  
**Owner layer:** engine.

**Change/formula:** optimise both actors’ root positions, root yaw, legal joint rotations and target-zone coordinates together. For measured upper-arm length `u`, forearm length `v` and elbow interior angle `θ`, shoulder-to-wrist distance is:

`d(θ) = sqrt(u² + v² − 2uv cos θ)`.

The wrist target is derived from the contact surface and the posed hand: `W* = P_target − R_hand c_effector`, where `c_effector` is the measured wrist-to-palm/knuckle offset. Use the action’s allowed elbow interval, anatomical ROM and collision constraints to obtain a feasible reach envelope; do not replace it with a stature multiplier.

For each declared contact `k`, enforce registered surface gap, correct zone identity and allowed normal alignment. Enforce zero penetration for every prohibited surface pair. Minimise normalised root travel, joint deviation and effort **after** satisfying these hard constraints. Facing uses the projected target direction: `yaw = atan2(Δy, Δx)` plus the shared action’s permitted torso/stance offset.

There is no universal `pelvis_distance = reach_A + reach_B`: shoulder offsets, target offsets, height differences and hand orientation all change the solution. A passive receiver’s arm reach is not a requirement for a single punch; it becomes a requirement when that receiver also reaches or strikes.

**Measurements:** both skeletons, shoulder offsets, posed palm/knuckle geometry, target surfaces, torso/head/cloth bounds, joint ROM and ground support.  
**Fixes actions:** all six; bilateral reach constraints apply to hug, high five and mutual cross.  
**Cross-body/acceptance test:** all twelve original cells plus twins and the variants below; every intended contact hits its declared zone in the registered 0–0.5 cm band, no prohibited penetration, no bone scaling, and all action-specific joint/facing limits pass. Mutual cross requires **two independently verified face contacts**. A failed or infeasible solve is never PASS.  
**Expected effect:** removes the geometric cause of wrong-zone strikes, jammed arms and pair-specific spacing. Target: reduce the observed 17–28 cm mutual-cross misses to the existing contact band.  
**Confidence:** high in the architecture; medium in implementation cost and convergence.

### C37-2 — Make final rendered FK the single measurement source

**Where:** fight timing stage; reported BL2/BL3 discrepancies up to 4.35 cm, C10 up to 9.9 cm.  
**Lens:** UE technical artist / pipeline TD.  
**What is wrong:** stored joints can describe a pose different from the rotations Unreal renders. Several purported physics failures and successes therefore cannot judge the actual animation.  
**Severity:** blocker.  
**Owner layer:** engine.

**Change/formula:** store root transforms, rotations and shape channels as authoritative. At every final exposure, compute `J(t) = FK(rest_bones, root(t), q(t))`. Generate physics exports, contact events and measurement meshes from that same pose, including render-default corrective keys. Timing resamples rotations and recomputes FK; no stage moves joint arrays independently. Any resampled collision or contact failure returns to the solve.

**Measurements:** rest bones, final rotations, rendered shape keys, skinned contact surfaces, foot soles and release/profile hashes.  
**Fixes actions:** all six; immediately restores the fight gate’s meaning.  
**Cross-body/acceptance test:** retain JOINTS-FK-01’s existing ≤0.5 cm ceiling, report the actual maximum, and require deterministic exports to agree to numerical precision. Plant a 2 cm joint-only shift: mandatory FAIL. Plant a rotation-only penetration: mandatory collision FAIL. Hash every geometry/profile/corrective input used by the run. Recompute affected laws from final FK before comparing results.  
**Expected effect:** eliminates the known 3–10 cm disagreement between evaluated and rendered poses. Does not itself repair contact.  
**Confidence:** high.

### C37-3 — Solve elbow routes and hand shapes over the whole motion

**Where:** Image 1 hug; Image 3 pat; reported 9.1 cm head, 10.4 cm chest and 4.7 cm chin intrusions.  
**Lens:** rigging TD / key animator.  
**What is wrong:** endpoint IK and fixed poles can place the hand correctly while sending the arm through a body. Unposed fingers invalidate palm-surface assumptions.  
**Severity:** blocker.  
**Owner layer:** engine, using once-authored rig assets.

**Change/formula:** for shoulder `S`, wrist `W`, `d=|W−S|`, `e=(W−S)/d`:

`a=(u²−v²+d²)/(2d)`; `r=sqrt(u²−a²)`;  
`E(φ)=S+a e+r(cosφ b1+sinφ b2)`.

`b1,b2` span the plane perpendicular to `e`. Search legal swivel `φ` against self/partner clearance, shoulder ROM and continuity. A negative radicand means infeasible reach; do not silently clamp an impossible contact into a valid one. Evaluate swept arm surfaces between drawings, including both edges of a hold transition.

Choose elbow routes by hard collision rejection, then minimise shoulder elevation, swivel change and deviation from the shared action template. Author semantic hand shapes once; map them through each rig’s measured finger chains and verify the resulting skin. A posed hand changes wrist-to-contact offsets and must participate in C37-1.

**Measurements:** individual arm segments, shoulder axes/ROM, finger chains, palm normal and actual nearby surfaces.  
**Fixes actions:** hug, high five, pat, single cross and mutual cross; walk uses relaxed hands without declared contact.  
**Cross-body/acceptance test:** zero prohibited self/partner penetration throughout every motion; fingers pass self-intersection checks; declared hand-shape ID matches 100% of contact exposures. Include a large-head/short-arm variant. A pole flip planted between valid endpoints must fail the trajectory check.  
**Expected effect:** preserves successful hand placement while removing the documented arm-through-body failures.  
**Confidence:** high for endpoint geometry; medium for full-path robustness.

### C37-4 — Schedule contact and reaction from solved events

**Where:** high-five step endings 2.25/2.88 s versus touch at 2.0 s; mutual-cross Manny reaction f37 versus contact f42.  
**Lens:** animation director / engine TD.  
**What is wrong:** independently scripted clocks request contact before the stance exists and allow reaction without the intended hit.  
**Severity:** blocker.  
**Owner layer:** engine.

**Change/formula:** compute approach duration from the planned legal steps and measured leg/foot constraints. With the action’s declared preparation duration `Tprep`, use `t_contact ≥ max(t_ready_A,t_ready_B)+Tprep`. “Ready” means the required support state and pose have been achieved, not merely that a root interpolation ended. The current plan’s six-frame settle can remain a shared initial policy, but support/continuity checks decide whether six frames suffice.

For a fixed contact deadline, schedule preparation backwards and reject an impossible deadline. Otherwise move the contact event forwards. Define `t_hit` as the first final-FK surface event satisfying the **intended effector, target zone and gap**. Reaction starts at `t_hit + δ`, with the requested +1–2 frames at 24 fps for these crosses. No valid event means no hit reaction. Offline generation may solve this event in advance; runtime latency is unnecessary.

Anime exposures are assigned after trajectory design, followed by complete revalidation. Held poses cannot conceal intersections. D2 camera policy remains subject to its recorded reversal process; this specification does not silently decide it.

**Measurements:** foot support, step path, leg lengths, joint-speed constraints and final surface events.  
**Fixes actions:** all five contact actions and walking transitions.  
**Cross-body/acceptance test:** 100% contacts occur after required preparation; cross reaction starts +1–2 frames after verified contact; zero reactions on planted misses or wrong-zone touches. High five as the first and only beat must solve without an inserted stand command.  
**Expected effect:** removes the high-five timing conflict and every early/unmotivated reaction.  
**Confidence:** high.

### C37-5 — Use authoritative component state and a real paired gait

**Where:** Image 4; supplied diagnosis of stale `marks` and a 2.8 m backward starting-state error.  
**Lens:** locomotion TD / layout artist.  
**What is wrong:** the next component starts from an obsolete mark; parallel lane walks do not maintain a shared pair formation.  
**Severity:** blocker.  
**Owner layer:** engine.

**Change/formula:** initialise every actor at frame zero. Components consume the previous component’s actual terminal root, velocity, support and pose. Cached marks must be derived from that state, never act as a competing source.

For heading `h` and lateral vector `n`, define paired roots around a shared path `C(s)`: `X_A=C(s)−g n/2`, `X_B=C(s)+g n/2`. Choose `g` from the two actors’ measured inward body/garment support extents plus registered clearance, then validate arm swing. Shoulder width alone is insufficient for a wide skirt or coat.

Use shared forward speed `v ≤ min(vmax_A,vmax_B)`, with each actor’s own legal stride/cadence relationship `v=f_i L_i`. Do not force equal cadence and equal normalised stride simultaneously. Decelerate using supported steps, then execute collision-checked turns from the current state.

**Measurements:** legs, soles, gait reach, body/garment envelopes, current support and root state.  
**Fixes actions:** walk side by side directly; approach and exit composition for all other actions.  
**Cross-body/acceptance test:** run walk→face→high-five→release and hug→walk chains with no state reset. Zero stale-state discontinuities; both actors stop at the same declared station; formation and foot-lock residuals pass registered tolerances on every exposure. Report actual maxima rather than accepting an arbitrary new continuity allowance.  
**Expected effect:** removes the diagnosed 2.8 m rewind and the associated approximately 230 cm/62 cm reach/grounding failures.  
**Confidence:** high for composition; medium for paired gait across extreme proportions.

## 3. Answers to numbered asks 1–4

**1. The ONE shared change set.** C37-1 through C37-5 form one versioned implementation: joint pair configuration, final-FK measurement, collision-aware limb/hand trajectories, event scheduling and authoritative component composition. Both fight and drama paths must call the same measurement and pair-solving contracts. Separate action templates are appropriate; separate pair constants are not.

The release must retain identical command text and settings, changing only cast inputs. Sweep the original twelve cells, twins, Dark×F, Manny×Quinn, reversed active roles, and Dark scales ×0.86/×1.14. Add independent arm ±10%, head ±10% and torso-width variants through intake; uniform scaling alone preserves ratios and cannot expose every failure. Include the original partners after every change. Record solve/render time: the supplied ten-minute first-use capsule fit requires intake caching before the product can reliably deliver in minutes.

**2. Per-action rules.** Shared coefficients below belong to versioned action templates, never cast names. A surface target is constructed as `P=SurfaceProjection(Σw_j L_j)` within a named anatomical zone, with `Σw_j=1`; projection must remain inside that zone. Fractions parameterise measured local landmarks, not global body height.

| Action | Stance and facing | Target and elbow route | Timing and height adaptation |
|---|---|---|---|
| Walk-up over-under hug | Jointly solve chest spacing and lateral head offset using both torso surfaces, head bounds and wrap reach. Face toward the shared interaction, allowing only legal torso/head turns. | Back-zone coordinates interpolate measured waist/scapula/trapezius landmarks. Preserve the requested over-under topology; optimise who takes each role against reach and collision, using relative height only as a preference. Search both elbow routes and self-clearance. | Plant approach before wrapping; establish contacts before the hold. Taller actor lowers through legal knees/torso when useful; shorter actor reaches only within ROM. If no legal requested hug exists, report infeasible or offer an explicitly declared alternative. |
| Single right cross | Solve attacker shoulder-to-face wrist distance using the 152–162° elbow range, hand offset and legal torso rotation. Receiver stance and collision bounds constrain placement; receiver arm reach does not set punch distance. Enforce the existing ≤30° facing gate. | Knuckle patch targets the receiver’s measured facial zone, not the HeadBase joint alone. Elbow follows the shoulder-to-target strike plane without crossing the attacker’s torso or guard. | Prepare support before extension; reaction +1–2 frames after the valid hit. For E, a descending punch is not inherently wrong: reduce height difference with legal attacker knee/hip adjustment when the requested cross requires it. Never move E’s head to an arbitrary fixed height. |
| Mutual cross | Solve both face-contact constraints at one shared event; both reaches, shoulder offsets and legal torso poses determine stance. Mirror supplies an initial guess only. | Each fist has its own face zone; forearm contact cannot substitute. Solve nonintersecting arm corridors. If simultaneous straight crosses are infeasible under the requested roles, fail rather than silently stagger them. | Both strikes share the required contact drawing. Each receiver reacts only to its own incoming valid hit. Height adaptation is joint; it must not privilege Dark’s original motion. |
| High five | Solve a common palm patch in the intersection of both legal reach envelopes; face toward the interaction with a lateral offset that clears heads and elbows. | Flat posed palms, opposing normals within the registered ≤30° rule. Apply queued 145–165° elbow limits; derive extension from measured segment lengths. Select elbow swivel away from faces. | Both actors reach the required planted preparation state before touch. Choose contact height from both shoulder/head landmarks and legal reach. The queued head-top ±5 cm rule must identify whose head; an empty intersection is a specification conflict, not permission to overextend. |
| Shoulder pat | Position and yaw the active actor relative to the receiver’s measured shoulder surface, solving legal elevation, reach and chin clearance. Both bodies’ torso/garment envelopes constrain stance. | Cupped palm targets the lateral acromion patch. Approach from the legal outside/back route. The pole search must clear chin and neck over the whole path. | Finish approach before contact. Lift amplitude `a=κ·forearm_length`, with one shared `κ`; remeasure the posed palm for each repeat. Adapt active actor root/knees/torso. Upper-arm fallback requires explicit template permission because it changes the requested shoulder contact. |
| Walk side by side, stop facing | Shared path, gap from inward garment/body extents, independent gait cycles at shared speed. Face the travel heading, then turn toward partner after supported deceleration. | No hand contact or partner-reaching constraint. Elbows follow a legal locomotion swing within the measured lane envelope. | Step timing derives from each leg; synchronise arrival rather than copying cadence. Shorter legs constrain achievable shared speed. Stop and turn consume actual terminal state. |

For the queued high-five elbow/extension bands, compute their intersection using the segment-length equation. A nominal extension fraction and an angle band are not interchangeable on unequal arm segments.

**3. What NOT to do.**

- Do not add Manny/E names, height buckets, special pole angles or per-pair root offsets to action logic.
- Do not treat borrowing the nearest-height clip as solved adaptation. Re-solve its measured contact and joint constraints.
- Do not impose absolute `step_in` points or fixed global head heights. World-space destinations explicitly requested by a command remain valid inputs.
- Do not make “taller goes over” an unconditional hug law; shoulder height, arm length, width and requested topology can contradict it.
- Do not permit arm/chest penetration because the hand touches, or label that penetration merely a hand-shape gap.
- Do not loosen touch bands, joint limits, facing or ground thresholds to turn red cells green. Physical-fixed tolerances are legitimate when registered and justified; they are not automatically tailoring.
- Do not use mirror RMS as the success criterion for unequal bodies. Preserve simultaneous semantics and correct contacts; asymmetric anatomy should produce asymmetric poses.
- Do not use a camera or FX to conceal an invalid contact. Apply visibility tests after geometric validity, with restaging if needed.

**4. Pre-mortem: third-body failure modes.**

| Failure | Prevention and falsification test |
|---|---|
| F’s coat or a wide torso collides despite shoulder-width spacing | Use posed garment envelopes and swept arm clearance; test F with arms moving through preparation, contact and release. |
| Short arms plus a large head leave no valid hug/high-five configuration | Test independent ratio variants; require an explicit infeasible result with the conflicting constraints. No limb stretch or hidden fallback. |
| Role choice flips abruptly near equal height | Score full feasible role assignments, use deterministic tie-breaking and retain the selected role through the action. Test neighbouring variants across the tie. |
| Wrist axes differ between Manny and VRoid | Calibrate semantic palm/knuckle frames during intake; test palm-normal alignment and wrist ROM on every hand shape. |
| Root motion is correct while feet skate | Solve support-aware root and foot trajectories together; test final sole contact and planted-foot speed, not just pelvis continuity. |
| Valid contact endpoints hide an intersecting swing | Use continuous collision detection or conservative swept bounds between solved samples; plant an intermediate forearm-through-head failure. |
| Timing/cloth/correctives reintroduce penetration after solve | Run final-FK and rendered-surface checks after all timing, hand, cloth and corrective stages, including holds. |
| Optimiser stalls or changes answers between runs | Deterministic initialisations, bounded retries and explicit residual reports. Record time and failure status; never publish a partial solution as PASS. |

## 4. Ask 5 — CORE-GOAL ALIGNMENT and plan critique

| Action | Proposed classification now | Formula/proportions providing generality | Proof required before GENERAL |
|---|---|---|---|
| Hug | **GENERAL-UNPROVEN** | Bilateral wrap reach, torso/head surfaces, landmark-defined back zones, feasible role assignment and swivel search. | Original two partners, twins, F, role reversals and independent arm/head/width variants; zero prohibited overlap throughout wrap/hold/release. |
| Single cross | **GENERAL-UNPROVEN** | Segment-length/elbow equation, posed knuckle offset, measured face zone, legal attacker height adjustment and facing. | Same stamped solve across partners and variants; face contact plus 152–162° elbow and ≤30° facing, with valid reaction. |
| Mutual cross | **GENERAL-UNPROVEN** | Two independent contact constraints sharing an event; each body’s reach/ROM and collision corridor. | Both face contacts succeed simultaneously on every feasible cell; planted fist-on-forearm and no-contact reactions fail. |
| High five | **GENERAL-UNPROVEN** | Intersection of both reach envelopes, measured palm frames, explicit height policy and support-based schedule. | First-beat case plus original partners/twins/variants; aligned palms in band after preparation, no cramped stance. |
| Pat | **GENERAL-UNPROVEN** | Measured acromion patch, legal arm elevation, collision-aware swivel, root placement and forearm-scaled lift. | Original partners and reversed roles; no chin/neck intrusion; exact shoulder zone retained unless fallback is explicitly allowed. |
| Walk side by side | **GENERAL-UNPROVEN** | Terminal-state composition, garment-aware lane gap, shared speed with body-specific stride/cadence. | Original partners/twins/F/variants and chained actions; no stale-state jumps, skating or formation breakup. |

**Critique of move-gen’s plan, link 3:** the stale-mark diagnosis, first-beat initialisation, measured stance work and shared schema address observed failures. However, “taller over” is a heuristic, not a feasibility proof. “Within a few cm” needs a registered rule or a continuous feasible-role score. A high-five spacing derived only from the shorter arm discards the other shoulder/arm geometry. “Step closer” can worsen a shoulder-height problem and cannot be assumed to lower Manny’s acromion. Upper-arm fallback silently changes a shoulder pat unless explicitly authorised. “Elbow below hand” must be an action preference inside anatomical constraints, not an overriding rule that forces a chin collision. The proposed 4–6 cm pat lift should become one dimensionless forearm fraction; the draft currently mixes absolute and scaled language.

The plan’s example 0.15 m clearance is not automatically tailored: a physical-fixed clearance may be valid. Its adequacy must be tested against actual garments and trajectories. CAM-CONTACT should require the important contact/outcome to read; demanding every palm and chest point be unoccluded can make a normal embrace impossible to frame.

**Critique of the generality inventory, link 4:** measured core geometry is valuable, but the audit identifies real tailored dependencies: named clip IDs, nearest-height borrowing, default cast templates, Darkness-calibrated allowances and hand-entered ankle values. Turning ratio scaling on does not prove correct contacts. Conversely, replacing every centimetre tolerance with stature scaling would be a mistake: classify physical-fixed tolerances separately from body-derived geometry. The claim that scaled variants “need per-body clips” should mean reusable motion retargeted and re-solved through measured constraints, not a fresh hand-authored library for each new body.

**Critique of the queue/schema, link 5:** mirror-as-initialisation, measured-contact reactions, posed hand surfaces and final-FK exports are the correct direction. Missing binding requirements are: infeasibility semantics, exact target-zone identity, simultaneous-constraint validation, whole-path collision checks, and final revalidation after all pose-changing stages. The queued head-top ±5 cm high-five condition is ambiguous across unequal heights; resolve the reference landmark before implementation. JOINTS-FK-01 must run after the final writer and invalidate dependent verdicts when it fails. The fresh-but-failed canary cannot support release acceptance.

**Critique of other reviewers v39–v46:** those answers are absent, so I cannot attribute tailored proposals to Grok, Claude or earlier ChatGPT answers. Only the excerpts and plans reproduced here can be assessed. Any earlier recommendation using a fixed root spacing, copied mirror solution, named-body exception or untested “general” label would fail GOAL’s gate; that is an evaluation rule, not a claim about missing text.

The final evidence package should contain all cells, including failures, final-FK measurements, release/profile hashes, solve times and renders. Review FX-off contacts and releases at normal speed after the numerical sweep. Keep the accepted canyon and locked character look fixed during this gate so the result answers Neco’s actual question: how far one command-driven engine generalises across bodies.

**FINAL**
