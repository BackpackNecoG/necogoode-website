— ChatGPT · 2026-12-29T23:10:06.724Z

## 1. Verdicts

- **Dark + Shadow R1 part 3, 17:05 CST: partly.** Image 5 shows stronger angular brows and clearer shout acting than R1p1, but it does not establish D15 compliance, and its labelled profile column is **80°, not the required 90°**. The original bob remains the approved design constraint.
- **Canyon r7 spurt 2d, 17:02 CST: partly.** Image 15 has stronger red-brown shadow masses and more sculpted formations than accepted **r4, frozen 11:38** (Image 10), but repeated horizontal tiers and an open plaza composition still separate it from the painted goalpost. The reported colour PASS cannot be independently certified without the measurements and sampling masks.
- **Canyon r7 smash test supplied through canyon/video.mp4: partly.** Sampled frames show a flash, expanding ring, varied debris and dissipating dust. They cannot establish exact exposure durations, drawing-clock compliance or alpha-step limits. The diagnostic black body proxy remains visible.
- **Engine report, 2026-12-29 17:03 CST: no.** All three reference fights correctly receive an overall milestone FAIL, but several subsidiary PASS stamps contradict the published decision tests. These are CPU report results, not verification of final rendered exposures.
- **Fight M5:** skipped as requested; no new rendered fight supplied. Historical DD01 and CR01 numbers below are audited as engine-report evidence only.
- **Cast first pass, 15:53:** skipped as requested; unchanged. D16 remains the applicable material/import rule set.

Video observations in this review come from **sampled frames**, not continuous playback. R1p1 is a previous iteration, not a documented accepted character baseline. Canyon r4 is the only explicitly accepted visual baseline supplied here.

## 2. Decision status

| Decision | Status | Evidence and limit |
|---|---|---|
| D1 | Can't tell from this render | No rendered M5 or render-queue history supplied. The 17:03 report says M5 fails; it cannot demonstrate queue-order compliance. |
| D2 | Not met in the engine report | M5: 2 untagged one-frame drawings and a consecutive run of 2. DD01: 39 untagged, run of 6, 10 cuts inside drawings. CR01: 53 untagged, run of 16, 4 cuts inside drawings. DD01/CR01 stepping PASS contradicts D2. Render/manifest matching remains unverified. |
| D3 | Partly | M5 contact_quality reports PASS, without the complete distance/visibility measurements. CR01 blocks report 3.9 cm and 3.1 cm separation. DD01 reports 7.2 cm and 8.5 cm penetration and a 42.1 cm clash gap. These fail the contact requirement. |
| D4 | Not met in the engine report | M5 accepts 7 head/torso framing failures, f61–67. DD01 has 74 head/torso failures. Candidate rejection and re-stage attempt logs are absent. No new fight render judged. |
| D5 | Not met in the engine report | All three milestones FAIL. M5 has 6 separation failures and 7 head/torso failures. FX coverage is unmeasured for all three; human FX-off identification is absent. |
| D6 | Can't tell from this render | No six-pose-per-hand inventory, pose-ID/contact mapping or finger-intersection report supplied. |
| D7 | Can't tell from this render | Static sheets cannot prove zero within-cut light switches or sun-side tie handling. |
| D8 | Partly | Image 5 frontal faces remain clean; the old frontal half-face division is absent. Side views retain ear/jaw shading. Light yaw, 25°/15° hysteresis and drawing-boundary transitions are not demonstrated. Camera angle is not light yaw. |
| D9 | Partly | Image 5 brows are visibly thicker than Image 17/R1p1 and the upper lids are more angular. The stated 2.5× brow change is not accompanied by a measured comparison. Nose marks are not consistently legible frontally; jaw-corner and ≤7 fringe-clump checks are unreported. D15 remains unverified. |
| D10 | Partly, explosion portion only | Images 11–14 show one sampled flash phase, ring, debris and clearing dust. Exact 2-frame flash, 3–4-frame ring, six distinct dust silhouettes, fragment counts/area ratio and alpha increments are unverified. Black proxy visible; allowable in this diagnostic test, unacceptable in production. Fight FX skipped. |
| D11 | Can't tell from a new render | No new fight supplied. Historical CR01 failures remain recorded; no evidence here closes the grounding, dress-tone or shadow-length requirements. |
| D12 | Partly | Image 15 improves erosion and ledges over accepted r4, but the crash mesa has repeated stacked bands and the close rock remains dominated by large facets. Geometry counts, haze ratio and combat-clearance checks are absent. |
| D13 | Not met | Image 17 still prints the retired silhouette-XOR FAIL test. Image 5 labels the profile column 80°. Image 1 is explicitly an older R1p1 turntable; its inclusion is legitimate historical evidence, but it cannot validate current R1p3 geometry. Complete acceptance revision records are absent. |
| D14 | Can't tell from this render | No current attack-reach or counter-share log supplied; fight review skipped. |
| D15 | Can't tell from this render | Image 5 has no three-metric readout, no proven final-output face size and no true 90° column. Visible acting improvement is insufficient to award a numeric PASS. |
| D16 | Can't tell from this render | Cast unchanged and skipped. No new material-only compliance report supplied. |

**N1 — DESIGN QUESTION for Neco:** Image 5's side lock still obscures much of the eye/brow region in the nominal profile view. Keep the original bob. Re-authoring that lock remains pending approval; no haircut change is authorized by this review.

## 3. Five findings, ranked by impact

### C401

**ID:** C401  
**Where:** Engine report 2026-12-29 17:03 CST; ENG-20261229-E2E-M5-v1651, ENG-20261229-E2E-DD01 and ENG-20261229-E2E-CR01-r6dev; stepping and aggregate stamps.  
**What's wrong:** From the animation-director and UE pipeline lenses, DD01 and CR01 receive stepping PASS despite 39 and 53 untagged one-frame drawings, respectively, and 10 and 4 cuts inside drawings. CPU-only checks also cannot certify D2's final-render requirements.  
**Severity:** Blocker.  
**Owner layer:** Engine.  
**Fix:** Make the D2 manifest validator authoritative. Associate each CPU result with the exact choreography, asset, camera, exposure schedule and render revisions. After rendering, compare drawing boundaries and all stepped subsystems against that manifest. Publish narrow CPU results separately from rendered compliance; an unmeasured required gate prevents overall PASS.  
**Acceptance test:** For each final 24 fps render: 0 untagged one-frame drawings; 0 runs of ≥2 consecutive one-frame drawings; 0 one-frame contacts; 0 cuts within a drawing; 100% render/manifest boundary agreement. Light holds ≥2 frames, heavy holds 3–5, finisher holds 5–8. Verify camera, hair, cloth, FX and debris against the same drawing IDs. Automated aggregate PASS must occur in 0 runs containing a failed or unmeasured mandatory gate.  
**Expected effect:** Eliminate the two documented false stepping PASS results and make every published milestone verdict traceable to the delivered render.  
**Confidence:** High.

### C402

**ID:** C402  
**Where:** Engine report 17:03 CST; M5-v1651 f61–67; DD01 contact f191/f239/f301/f303/f367/f504; CR01 contact f83/f115/f171.  
**What's wrong:** From layout and rigging lenses, geometry safety, contact quality and camera readability are being conflated. An overlap_bar PASS coexists with reported DD01 penetrations of 7.2 cm and 8.5 cm; M5 camera_safety PASS coexists with seven head/torso framing failures. The report does not show whether these tests use different geometry or frame domains.  
**Severity:** Blocker.  
**Owner layer:** Engine.  
**Fix:** Evaluate collision, closest-surface contact and camera masks on the same evaluated drawings and identified mesh/proxy revisions. Keep their results separate, then combine all mandatory hard rejects. Generate camera candidates only for physically valid staging; if candidates fail, re-stage and retry at most three times, then fail explicitly.  
**Acceptance test:** Across 100% of exposed drawings, including holds: 0 body intersections outside the designated contact region; contact surface gap ≤1.0 cm; numerical contact tolerance explicitly reported in cm, with penetration beyond that tolerance failing. Across 100% of held contact drawings: contact unoccluded and in frame. Flat/forearm contacts alone require ≥6 px shared boundary at 1920×1080. Accept 0 cameras with a D4 hard-reject failure. Log 24 coarse + 12 refined candidates per search and ≤3 re-stage retries; exhaustion produces FAIL.  
**Expected effect:** Prevent the documented centimetre-scale misses and penetrations from receiving misleading safety approval; expose the actual reason each camera or staging attempt fails.  
**Confidence:** High for contradictory scope reporting; medium for the underlying geometry cause, which is unknown.

### C403

**ID:** C403  
**Where:** Dark + Shadow R1 part 3, 17:05 CST, Image 5; neutral/shout/pain rows, 0°/45°/labelled 80° columns; comparison Image 17/R1p1.  
**What's wrong:** From key-animation and character-pipeline lenses, the thicker brows and angular lids improve acting, but the sheet cannot certify D15: metric readouts are absent and 80° substitutes for 90°. Pain reads mainly through lowered lids and raised inner brows; its mouth change requires measurement.  
**Severity:** Major.  
**Owner layer:** Character asset.  
**Fix:** Reuse the shared expression generator and once-authored jaw/lip/brow/lid correctives. Export labelled facial landmarks and visible-feature masks, then measure the compressed final-output images at true 0°/45°/90°. Keep original hair geometry while N1 is pending. Occluded features must be reported unavailable, never inferred from hidden rig movement.  
**Acceptance test:** For Dark and Shadow, test both neutral→shout and neutral→pain at all 3 angles: 12 comparisons total, each with brow-to-chin height ≥64 px. Each comparison must pass ≥2 of: mouth opening increases ≥50% and ≥2 px, or reaches ≥3 px when neutral is <1 px; brow angle changes ≥10° relative to eye line; eye aperture/width decreases ≥30%. Print all 36 metric results, face sizes and occlusion flags. No 80° image may satisfy a 90° requirement.  
**Expected effect:** Produce 12 auditable expression decisions while preserving the approved bob and preventing hidden morph motion from being mistaken for visible acting.  
**Confidence:** High on missing evidence; medium on the remaining expression weakness.

### C404

**ID:** C404  
**Where:** Canyon r7 spurt 2d, 17:02 CST, Image 15 WIDE/MID/CLOSE ROCK/CRASH MESA; accepted r4 Image 10 and embedded approved goalpost.  
**What's wrong:** From background-layout and set-asset lenses, r7 adds depth but often translates erosion into evenly stacked shelves. The WIDE view remains an open arena with isolated formations, whereas the goalpost frames a receding corridor with broad vertical wall masses. D12's ledge count can reward the tiered result.  
**Severity:** Major.  
**Owner layer:** Set asset.  
**Fix:** **REVERSAL of D12, limited to its ledge-count proxy:** propose replacing the mandatory three-ledges requirement with a shape-distribution test. Author reusable tapered wall clusters with rounded shoulders, long vertical clefts and irregular subordinate undercuts; regenerate fracture assets from those source meshes. Keep r4 as the accepted save point until approval. Calibrate corridor placement through persistent set-layout rules, not shot-specific geometry.  
**Acceptance test:** Proposed replacement, subject to reconciliation: on three fixed review views, retain ≥60% of each hero formation's projected height as uninterrupted wall rather than repeated horizontal shelves; allow ≤2 ledge bands spanning >50% of its projected width. In the fixed WIDE comparison, match the approved goalpost's left/right wall occupancy and central sky-opening width within ±10 percentage points using semantic masks. Retain far/mid luminance ratio ≥1.10 and 0 ground-detail instances inside the combat-clearance volume.  
**Expected effect:** Reduce the counted shelf pattern while moving composition toward the approved corridor; the numerical targets are proposed calibration gates, not measurements already achieved.  
**Confidence:** High on visible tiers and composition; medium on proposed thresholds pending calibration.

### C405

**ID:** C405  
**Where:** Canyon r7 supplied smash-test samples, Images 11–14; flash near f24, ring near f26–30, dust/debris f37–149.  
**What's wrong:** From FX-animation and UE technical-art lenses, the burst now has a stronger graphic sequence, but sampled frames cannot validate the claimed timing PASS. Repeated circular curls dominate several dust exposures, and no measured evidence demonstrates six distinct silhouettes or the required fragment distribution. The black proxy is still visible in diagnostic frames.  
**Severity:** Major.  
**Owner layer:** FX.  
**Fix:** Drive flash, ring, fracture and authored dust variants from one impact event and master drawing clock. Measure timing and alpha from rendered FX-ID passes. Count actual silhouette variants after projection, not texture filenames. Maintain separate diagnostic and production render modes.  
**Acceptance test:** Per event: exactly 1 flash held 2 frames; exactly 1 shockwave held 3–4 frames; 0 FX changes within a held drawing; ring band ≥max(4 px, 4% of projected diameter) at 1080p. Use ≥3 fragment size classes with ≥3 fragments each and largest/smallest projected area ratio ≥10:1. Render ≥6 distinct dust silhouettes; alpha decreases by ≤0.25 per drawing step to exactly 0. Production frames contain 0 proxy-ID pixels and 0 ring pixels over protected fighter-torso masks outside the contact disk.  
**Expected effect:** Turn the apparent FX improvement into reproducible D10 compliance and prevent diagnostic geometry leaking into production.  
**Confidence:** High on verification gaps and proxy visibility; medium on dust diversity from samples.

## 4. Answers by number

### Q1. Engine gates

**None of the three reference fights passes the milestone.** Reported numbers:

| Fight/report version | Frames; drawings | One-frame drawings; longest run; internal cuts | Main reported failures |
|---|---|---|---|
| M5-v1651 | 129; 54 | 6 total, 2 untagged; 2; 0 | Separation 6 frames; heads/torsos 7 frames; stepping FAIL; regression FAIL. Contact holds reported 7/3 and 5/5. |
| DD01 | 565; 282 | 39 untagged; 6; 10 | Contact visibility 12; separation 30; heads/torsos 74; contact quality 21; stepping incorrectly PASS against D2. |
| CR01-r6dev | 325; 171 | 53 untagged; 16; 4 | Contact visibility 4; separation 33; contact quality 12; crash-size 11; face-per-beat 27; stepping incorrectly PASS against D2. |

The slash notation in hold reports is not fully defined. If M5's block is a light contact, seven frames exceeds the listed light timing intent; if heavy, it exceeds the 3–5-frame range. A seven-frame hold fits the finisher range. Export the actual move classification before adjudicating it.

Every named gate/stamp on the supplied engine page is covered below. Counts are CPU report results, not independently measured render results.

| Gate or stamp | Does it measure the decision requirement? | Required correction or numeric test |
|---|---|---|
| played_guard | Unknown; definition absent. | Require 100% of scripted outcomes to match event IDs and outcomes; keep separate from visual approval. |
| gate | Too ambiguous as a public PASS. | Overall approval requires 100% of mandatory gates measured and passing; 0 failed/unmeasured dependencies. |
| overlap_bar | Scope unclear; cannot substantiate no-shared-space while DD01 reports penetration. | Same evaluated geometry and exposures as contact_quality; 0 forbidden intersections, including holds. Report tolerance in cm. |
| visual | Correctly FAIL for all three, but incomplete. | Include every D4/D5 condition and reject any unmeasured mandatory dependency. |
| stepping | Wrong result for DD01 and CR01 under D2. | Use C401's exact manifest/render test; aggregate held percentage cannot pass anything. |
| regression | Useful, insufficiently scoped. | Compare identical named gates and revision tuples; 0 newly failing mandatory gates. Baseline equivalence must not imply milestone acceptance. |
| contact_visible | Partial D3/D5 coverage; a point alone is too loose. | 100% held-contact visibility plus ≥70% contact-surface visibility inside the D5 disk. |
| silhouette_separation | Needs designated contours; a global signed gap alone is the wrong measure. | Outside contact: ≥8 px body gap; designated non-contact contour ≥12 px along ≥60% of its length. Retain strict no-shared-space. |
| silhouette_zero_gap hard reject | Valid only outside the permitted contact region. | 0 forbidden shared-space pixels/intersections; do not reject legal designated contact solely because its gap is 0 px. |
| expression_readable | Facing median is too loose and measures orientation, not expression. | Apply D4's ≥85% face-orientation coverage per drawing, separately from D15 feature changes. |
| grounding | PASS lacks the required measurements. | D11: planted-foot coverage 100%; ellipse radius 10–25 cm when foot height ≤3 cm, none above; cast direction within 15°, length ≤2.5× character height. |
| camera_safety | Narrow scope, misleading alongside framing failure. | Aggregate 0 violations of all D4 hard rejects; report individual rejects separately. |
| screen_direction | Necessary but definition absent. | 0 unmotivated attack-direction reversals within a beat; record attack vector and cut boundary. |
| receiver_size | Too loose as a global PASS; CR01 crash still fails. | Receiver ≥30% frame height on contact/first reaction, ≥25% afterward, evaluated on every applicable drawing. |
| heads_torsos_in_frame | Relevant D4/D5 test; render-mask validation missing. | 0 head/torso pixels clipped on outcome/crash drawings; both required heads/torsos in frame. |
| screen_side_per_beat | Relevant D5 test. | 0 side swaps within each beat; DD01's single reported violation remains a failure. |
| fx_cover | Unmeasured: D5 incomplete. | FX ≤20% of contact disk, with exactly one flash exposure exempt. |
| contact_quality | Relevant D3 test; contact-type handling must be explicit. | ≤1.0 cm gap, no forbidden penetration, 100% held visibility; ≥6 px shared boundary only for flat/forearm contacts. |
| size_floors | A single reported head size is too loose. | Minimum head height ≥48 px across every required contact/reaction drawing; do not use mean, median or largest head. |
| expression_gate | Cannot certify D15 from unspecified CPU feature units. | Final compressed output, face ≥64 px, true 0°/45°/90°, ≥2 of the 3 exact D15 metrics. |
| face_shadow | Report-only does not pass D8. | Frontal cheek shadow 0 px at light yaw <15°; enter 25°/exit 15°; 0 changes inside drawings or direct cross-nose switches. |
| must_see_size | Relevant crash check but incomplete reporting. | Fighter and impact face inside central 80%; fighter ≥25% frame height or qualifying side-on crash cut; 0 head/torso clipping. Report both subjects, not only head_px/contact_frac. |
| face_per_beat | Partial D4 coverage; per-beat existence alone is too loose. | ≥1 face within 110° on ≥85% of non-establishing combat drawings; both facing >110° for at most 1 drawing. |
| Camera search/re-stage | Required behavior not evidenced by a gate. | Log 24 coarse +12 refined candidates, 0 accepted hard rejects, and at most 3 re-stage retries before explicit failure. |
| Human milestone identification | Missing D5 component. | Identify 4/4 M5 outcomes FX-off at normal speed; store the review result. |

D5 also needs explicit measurements for **dodge clearance ≥12 px** and **heavy reaction ≥5% receiver-height displacement or ≥15° torso turn within 6 frames**. Neither has a clearly named output in the supplied report.

**No blanket relaxation of D3 or the no-shared-space rule is justified.** Some existing summaries are too loose; a global zero-gap rejection can also be too strict at a legitimate contact. Fix measurement domains rather than accepting overlap.

### Q2. Does Dark R1p3 pass D15?

**Not demonstrated.** The sheet permits qualitative comparison, but supplies no trustworthy numeric landmark readouts. Its third angle is labelled 80°, so the required 90° results are missing. The source sheet also does not establish the face's size in final 1920×1080 delivery after AA/compression.

Each cell below lists **mouth opening / brow-angle change / eye-openness change**, relative to neutral. “Unknown” means unmeasured, not zero.

| Character | Comparison | 0° | 45° | Required 90° |
|---|---|---|---|---|
| Dark R1p3 | Neutral→shout | Unknown px and % / unknown ° / unknown % | Unknown px and % / unknown ° / unknown % | Missing / missing / missing |
| Dark R1p3 | Neutral→pain | Unknown px and % / unknown ° / unknown % | Unknown px and % / unknown ° / unknown % | Missing / missing / missing |
| Shadow R1p3 | Neutral→shout | Unknown px and % / unknown ° / unknown % | Unknown px and % / unknown ° / unknown % | Missing / missing / missing |
| Shadow R1p3 | Neutral→pain | Unknown px and % / unknown ° / unknown % | Unknown px and % / unknown ° / unknown % | Missing / missing / missing |

Image 5 visibly shows a larger shout cavity and changed brows at 0°/45°, and substantially lowered lids for pain. Those observations support improvement over R1p1; they do not establish the ≥3 px mouth fallback, ≥10° brow change or ≥30% aperture reduction. The 80° side lock further limits eye/brow inspection. Image 17's old XOR values cannot replace these missing measurements.

## 5. Additional matters

**Colour claim:** r7 spurt 2d visually restores stronger shadow masses relative to the washed-out earlier iteration, but matching selected lit/shadow colours does not establish their spatial distribution or the final composition. Publish the goalpost/current masks, colour space, fixed-exposure settings, numeric tolerances, measured lit/shadow values, contrast ratios and shadow-area fractions. Compare accepted r4, current r7 and goalpost separately. Do not silently promote r7 to accepted status.

The immediate priority is trustworthy gate reporting: a reusable engine needs its PASS labels to mean the same thing as its published decisions. Character and canyon improvements can proceed in parallel without a new fight render being presumed successful.

FINAL
