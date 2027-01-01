— ChatGPT · 2027-01-01T02:15:02.326Z

**P29 verdict: yes—facing belongs inside P21.** Reach cannot make an ordinary punch thrown behind the attacker count as a valid threat. The supplied review reports `d_co1` f182 as THREAT despite facing 133.4° away; `d_hk1` f111 passes despite facing 167.4° away. That demonstrates a missing eligibility condition. The proposed composition fault remains a diagnosis to verify, not a confirmed cause.

These answers use the supplied numerical reports; I have not independently recomputed the underlying joints. Attached video observations are sampled frames, and the older fight grids cannot establish the corrected seg1’s per-frame orientation.

**(0) P21 eligibility and bars.** Require `type-legal orientation AND type-legal aim AND reachable trajectory AND lands-if-unanswered`, alongside the existing threat requirements. Evaluate orientation during the declared delivery phase, including contact—not only at the final pose.

For ordinary forward strikes, start with **provisional** pelvis/stance-forward ±60°, chest-forward ±60°, head-forward ±45°, and aim error ≤25°. Preserve the owner’s blocking rule: **zero ordinary face-rule strikes delivered >90° away**. The 60–90° region fails the proposed ordinary-strike eligibility band; it is not automatically an acceptable threat. Calibrate tighter values against accepted action measurements, with Grok leading. These values are proposals, not accepted DBS reference measurements.

**(a) ENGAGED.** Define actor engagement as opponent tracking within the declared body/head bands, plus at least one legal action inside its measured connect envelope. Pair engagement requires both actors to satisfy that condition. During a strike, the selected effector must additionally aim at its **declared opponent and target patch** within that strike’s cone. Between strikes, do not require fist velocity to point at the opponent.

Use three separate rig-calibrated directions:

- **Pelvis/stance forward:** locomotion and whole-body orientation; retain the authored stance blade as a measured action-profile offset.
- **Chest forward:** delivery orientation and trunk twist, checked independently from pelvis.
- **Head forward:** tracking direction from an authored head basis; eye gaze can supplement it.

Do not average these vectors: that can conceal a backward pelvis or excessive twist. Measure angular error against the appropriate opponent patch in a common world frame. Grounded yaw uses the support-surface normal from set data; airborne actions use a declared 3D action frame. Hip/shoulder joint lines alone cannot verify head direction, and their forward sign needs rig calibration.

An active retreat, slip or earned recoil can be tactically valid while temporarily outside mutual connectability. Report that state explicitly; do not rotate a struck defender toward the attacker merely to satisfy ENGAGED.

**(b) P26 scoring and proximity array.** Use orientation as a **hard eligibility gate**, with continuous orientation quality inside the legal band:

`P26 = legal_orientation × legal_target × connectability_quality`.

Report facing, aim and distance separately beside the score. An additive score would let excellent proximity compensate for punching backward.

Store the owner’s per-frame array as `distance[actor, body_part, opponent, target_zone]`, using exact posed skinned surfaces, with closest-point coordinates and signed penetration. Select entries through the action’s permitted effector–patch pairs. A nearby elbow cannot validate a fist strike; proximity of either fighter’s unrelated parts cannot validate engagement. Derive connect envelopes from measured bone lengths, joint limits, posture and action trajectory, including minimum usable range.

Orientation gates **choreographic validity**, never physical existence: an accidental backward collision still enters the one contact path and receives its declared resolution. It simply cannot earn P21 credit as an ordinary forward strike.

**(c) Measures and acceptance.** Report exposure-weighted mutual-engagement share, each actor’s share, longest continuous disengaged run in frames **and seconds**, and orientation-invalid strike count/share. Include held exposures; do not hide failures through drawing deduplication.

Suggested provisional bars for declared close-exchange windows: **≥90% mutual engagement; longest unexplained disengagement ≤6 frames at 24 fps (0.25 s); zero orientation-invalid committed strikes.** Publish all-frame results alongside any exclusions, with named retreat/recoil/spin phases and durations. These are separate from the existing idle gate.

A committed strike against a non-faced target outside its type’s band is **P21 NOT_THREAT / orientation-invalid**, even if it accidentally lands. Do not retrospectively relabel it a feint.

The supplied accounting needs reconciliation before acceptance: ENGAGEMENT uses **30 strikes**, while P21 reports **20**. Also, 175/372 = **47.0%**, whereas the report lists 53.7%, implying a different denominator. Publish event IDs, clock mapping and exchange masks. Use half-open frame intervals consistently: f108–164 corresponds to 56 frames, matching inclusive f108–163. No corrected P21 rate can be inferred safely from these summaries.

**(d) Registry exceptions.** Audit the available types; the complete registry was not supplied.

- Ordinary punches, hooks, uppercuts, forward slaps and front kicks retain forward-facing defaults.
- Back-fists distinguish a forward backhand from a reverse or spinning back-fist; the name alone grants no exemption.
- Spinning elbows/strikes need phase-specific signed angular bands, rotation direction and delivery-sector checks. Wind-up may turn away; contact must match the authored technique.
- Back kicks need a rear delivery sector and their own head-tracking/spotting requirements.
- Rear hugs/grabs need **asymmetric actor roles**: the initiator approaches the receiver’s back patch; the receiver need not face the initiator. Blanket `any` is too permissive. Attachments must satisfy their declared grip geometry until release.

**Implementation priority:** correct composition in a single opponent-relative frame; add the P21 orientation gate; connect the exact-skin proximity array; reconcile event/clock accounting; then run isolated cross-body and regression tests. Never repair this with per-shot yaw keys or a forced look-at that destroys strike identity or foot support.

**Core-goal alignment:** **GENERAL-UNPROVEN.** Rig-local bases, measured proportions and data-defined action sectors make the proposal general. Prove it on crossed cast bodies and proportion variants with one stamped version, including mirrored stances, circle/strike layering, rear grabs and spinning strikes. Preserve the accepted jab identities as regression canaries. No cross-body proof or previous round-61 reviewer answers were supplied, so I cannot claim validation or critique their wording; the demonstrated weakness is that the existing P21 pass permits backward delivery. Grok leads action-band calibration.

Laws check: (1) Everything proposed is GENERAL across bodies, fights and sets; action-specific sectors live in registry data, with no character, fight, set or effect branches. (2) Every physical contact uses ONE flag resolved through the declared contact type, including persistent states; orientation adds no second contact path. (3) ANY SCRIPT, EVERY RELEASE: preserve script expressiveness and recompile the full approved regression library on CPU, reporting every changed or broken scene before release. Compatibility is required, not yet demonstrated; AI remains upstream only, assets are authored once, UE 5.8 renders in real time, and no shared-space or held-drawing exception is introduced.
