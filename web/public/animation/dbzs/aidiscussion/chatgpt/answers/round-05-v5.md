— ChatGPT · 2026-12-29T23:21:50.440Z

## 1. Verdicts

**Fight — partly; milestone remains FAIL.** Judged `LOOK_HERE_ENG-20261229-E2E-M5_unreal_20261229_1704.mp4` through the supplied sampled-frame grids, Images 6–9, and the supplied engine report. Contact staging and held poses improve on the documented 14:44 fight, but framing, contour overlap and consecutive single-frame drawings prevent acceptance. I did not view continuous playback or the three diagnostic panels; normal-speed FX-off identification remains unverified. Video observations below come from sampled frames.

**Canyon — partly.** Judged `canyon_dbz_v1` r7 spurt 2d, 17:02, principally Image 16. Compared with the actually accepted **r4, frozen 11:38**, Image 11, r7 adds stronger erosion and broad shadow masses, but the crash mesa now reads as stacked shelves. The subsequently proposed vertical-feature revision and corridor walls are described in the request but are not shown in an identified updated sheet. I accept the proposed D12 amendment, subject to the additional caps below; this does not accept an unseen render. **r4 remains the accepted save point.**

**Character — partly.** Dark/Shadow R1 part 3, 17:05, Image 5: solid brows and angular lids improve expression separation over R1 part 1, but the supplied profile columns are approximately 80°, not the required 90°. M5 uses an earlier face revision and cannot validate part 3.

**Cast — partly.** First pass 15:53, Images 19–23: the common cel palette transfers, but Sample F’s thin cloth has large black interior shapes, and the eye treatment remains visibly different from Dark’s current treatment. No accepted cast baseline was supplied.

## 2. Previous decisions

| Decision | Status | Evidence and limit |
|---|---|---|
| D1 | Can’t tell from this render | M5 still fails prerequisite gates; render-queue ordering is not supplied. Parallel character work does not itself establish a breach. |
| D2 | Not met | Supplied rendered-frame audit reports 12 single-frame drawings, including consecutive runs f66–68, f89–92 and f98–99. The run prohibition fails independently of exception tags. |
| D3 | Partly | Reported M5 distances are block 0.97 cm and hit 0.92 cm. Images 7–9 cannot establish penetration tolerance, 6 px shared boundaries or visibility on every contact exposure. |
| D4 | Not met | Image 7 f61/f63 and Image 8 f64/f66 clip the near fighter at the left border. Exact face angles and the complete clipping interval require rendered masks and transforms. |
| D5 | Not met | f30 contour crossing and the dodge framing breach already fail constituent gates. Four-outcome identification at normal speed with FX off is unverified. |
| D6 | Can’t tell from this render | Open hands are visible, but the six-pose library, move-to-pose assignments and finger intersections are not supplied. A palm strike is not automatically an incorrect hand pose. |
| D7 | Can’t tell from this render | Sampled images cannot establish zero light-side switches or tie-boundary behavior. |
| D8 | Partly | Image 5 has a clean frontal face and anatomical side shading; the 25°/15° hysteresis and fixed-light orbit tests are absent. |
| D9 | Partly | Image 5 supports thicker brows and angular upper lids. Nose, jaw, fringe-count and true-profile expression requirements are not all demonstrated. |
| D10 | Partly | No whole-body ghost is apparent in sampled M5 frames. White arcs and speed lines appear around f90–103, but complete flash counts, torso-mask exclusions and stepped FX timing remain unverified. Canyon proxy rectangles remain visible in Images 12–15; those test frames cannot qualify as production output. |
| D11 | Partly | Ground shadows and dress tone separation are visible in M5, including Image 8’s wider views. No sampled skirt exposure breach is apparent. Every-exposure grounding, shadow direction and garment tests remain unverified. |
| D12 | Partly; REVERSAL accepted as a specification amendment | Image 16 improves painted mass separation over accepted r4 but shows shelf-like crash-mesa bands. Proposed vertical-feature counts are reported results, not independently verified geometry. See Q1. |
| D13 | Not met | Supplied Image 18 still prints the retired silhouette-XOR FAIL gate and uses 80° columns. Current review evidence therefore remains revision-inconsistent. |
| D14 | Can’t tell from this render | One short milestone and sampled poses cannot establish mean reach ratio ≥1.25 or Dark’s counter share ≥50%. Choreography logs are required. |
| D15 | Partly | Image 5 visibly separates neutral/shout/pain internally at front and three-quarter views. Final-size numerical readouts and true 90° views are missing. |
| D16 | Not met | Image 19 and Sample F in Image 20 show substantial black cloth-interior regions; E/F/G retain visibly shaded, highlighted eyes. Exact mask and color measurements remain outstanding. |
| D17 | Can’t tell from this render | D17 is requested but its definition and acceptance test are absent from the supplied ledger. No substitute test is inferred. |

## 3. Five ranked practical fixes

### C501

**ID:** C501

**Where:** Fight M5, `LOOK_HERE_ENG-20261229-E2E-M5_unreal_20261229_1704.mp4`, 24 fps; Image 7 f61/f63, Image 8 f64/f66; reported f94–99 facing failure.

**What’s wrong:** Layout/cinematography lens: the dodge shot loses the near fighter at the left frame edge. The supplied 116° face report also needs a per-drawing, per-fighter audit; a median facing value cannot establish D4 compliance.

**Severity:** Blocker.

**Owner layer:** Camera.

**Fix:** In UE 5.8, validate the evaluated, held drawing after camera selection, including garment and head masks. Reject illegal candidates; after the prescribed candidate search, re-stage pair rotation, dodge direction or spacing for at most three attempts. Validate faces across the entire beat, not only selected expression frames.

**Acceptance test:** At 1920×1080, zero head/torso pixels clipped on outcome drawings; zero accepted hard-reject violations; at least one fighter within 110° of camera on ≥85% of non-establishing combat drawings; zero runs longer than one drawing with both fighters beyond 110°. All tests use final evaluated camera/head transforms and masks.

**Expected effect:** Removes the documented dodge framing failure and makes both action and reaction available to the viewer throughout the outcome.

**Confidence:** High for clipping; low for the exact unprovided 116° measurement.

### C502

**ID:** C502

**Where:** Fight M5, 24 fps, f30 and block beat f30–40; Image 6 f30, Image 7 f32–40; engine report minimum gap −49.9 px.

**What’s wrong:** Animation-director/layout lens: the wind-up arm crosses the defender’s projected silhouette before the intended contact. Physical surface distance alone cannot prevent the two dark costumes and limbs from becoming one ambiguous shape.

**Severity:** Blocker.

**Owner layer:** Engine.

**Fix:** Solve wind-up, contact and first reaction as separate constrained phases. Use projected part masks and depth to preserve separation outside the designated contact region, while retaining the required physical contact. Re-stage the beat when separation cannot be achieved; do not conceal the failure with FX or a one-frame pose.

**Acceptance test:** On every rendered exposure, zero prohibited visible overlaps outside the designated contact region; ≥8 px body separation outside contact; ≥12 px gap along ≥60% of the designated non-contact contour. At contact, surface distance ≤1.0 cm, ≥70% visibility within the D5 contact disk, and ≥6 px shared boundary for flat/forearm contact. Measure at 1920×1080 with part masks, depth and surface queries.

**Expected effect:** Eliminates the f30 crossing and gives the block a distinct wind-up/contact silhouette without weakening contact placement.

**Confidence:** High for the projected crossing; physical penetration cannot be determined from these images.

### C503

**ID:** C503

**Where:** Fight M5, 129 frames at 24 fps; supplied rendered audit versus engine report dated 17:03.

**What’s wrong:** Animation-director/pipeline lens: the rendered audit reports 60 drawings and 12 single-frame drawings; the engine reports 54 and six. Runs of three and four single-frame drawings violate D2 regardless of the aggregate 54% held-pair figure.

**Severity:** Blocker.

**Owner layer:** Engine.

**Fix:** Export one authoritative drawing manifest and drive Control Rig, camera, cloth/hair evaluation, Niagara and Chaos presentation from its drawing ID. Compare final rendered diagnostic panels against that manifest independently. Record the source of each unmatched boundary before changing thresholds.

**Acceptance test:** Zero untagged single-frame drawings; zero runs of two or more single-frame drawings; zero single-frame contacts; zero cuts within drawings; 100% manifest/render boundary agreement in all three diagnostic panels. Light contacts hold ≥2 frames, heavy contacts 3–5, finishers 5–8 at 24 fps. Publish every exception’s frame, tag and affected parts.

**Expected effect:** Removes the three documented consecutive-single-frame runs and reconciles the six-versus-twelve exception discrepancy.

**Confidence:** High for failure against the supplied audit; individual phase classifications remain provisional.

### C504

**ID:** C504

**Where:** Fight M5, f0–128; receiver reaction around f93–103 and recovery f105–128, Images 8–9.

**What’s wrong:** Animation-director/rigging lens: the supplied evidence does not establish four distinct outcomes with FX off. Generic open-hand shapes and close, overlapping guards make attack, interception and recovery harder to distinguish without the diagnostic pass.

**Severity:** Major.

**Owner layer:** Engine.

**Fix:** Bind the six once-authored hand poses to move semantics, set them before contact and hold them through the contact drawing. Couple each outcome to a distinct receiver response: interception for block, measurable clearance for dodge, and displacement or torso rotation for heavy counter. Preserve Dark’s compact-counter and Shadow’s committed-lunge rules without changing character design.

**Acceptance test:** Six poses per hand exist; zero finger self-intersections; 100% strike-contact pose IDs match move type. Dodge clearance ≥12 px; heavy receiver displacement ≥5% of height or torso turn ≥15° within six frames. Run the complete FX-off clip once at 24 fps for each independent reviewer, recording attack/block/dodge/heavy-counter identification separately; each reviewer must identify 4/4.

**Expected effect:** Establishes the missing four-outcome human gate and makes hand/action intent inspectable independently of FX.

**Confidence:** Medium; continuous FX-off playback is missing.

### C505

**ID:** C505

**Where:** Canyon `canyon_dbz_v1` r7 spurt 2d, 17:02, Image 16 WIDE/MID/CRASH MESA; accepted r4 comparison, Image 11. Applies to the proposed subsequent r7 vertical-feature revision.

**What’s wrong:** Layout/set-asset lens: enforcing horizontal ledges has produced stacked shelf forms, most clearly on the crash mesa. The approved goalpost instead emphasizes tall wall masses and vertical folds around a canyon opening.

**Severity:** Major.

**Owner layer:** Set asset.

**Fix:** **REVERSAL of D12:** replace the mandatory ledge count with the proposed vertical buttress/notch criterion. Add C404’s tier and corridor caps. Author the geometry once and rebuild fracture assets from the same meshes; retain the accepted palette and persistent painted-light approach.

**Acceptance test:** The crash mesa and close rock must each have ≥3 visible vertical features in ≥2 sheet views: radius dip/bump ≥10% of the local body radius spanning ≥60% of body height, counted from geometry and visibility-tested. Allow ≤2 ledge bands spanning >50% of projected rock width per evaluated view. In matched WIDE compositions, wall occupancy and sky-opening area must each be within ±10 percentage points of the goalpost, measured with fixed semantic masks. Preserve far-rock mean luminance ≥1.10× mid-rock and zero ground-detail instances inside combat clearance.

**Expected effect:** Replaces shelf-count compliance with measurable vertical structure and restores the goalpost’s enclosing canyon composition.

**Confidence:** High on the amendment’s direction; medium on numerical thresholds; implementation not yet visually verified.

## 4. Answers by number

### Part A1 — M5 framing and additional failures

- **f30 arm crossing: confirmed qualitatively.** Image 6’s final panel shows the wind-up arm entering the opposing silhouette. The −49.9 px minimum is supplied engine evidence, not an independent image measurement.
- **f61–72 frame cut: confirmed for part of the interval, not the entire interval.** Image 7 f61/f63 and Image 8 f64/f66 show left-border clipping. Image 8 f68/f69/f71/f72 switches to wider, apparently complete staging. The report identifies f61–67; the broader f61–72 claim is not supported by these samples.
- **f94–99 face at 116°: exact value unverified.** f95/f97/f98 show an oblique or lowered defender head; f94/f96/f99 and head transforms are absent. Moreover, one face at 116° does not alone fail D4: test both fighters, drawing duration and the ≥85% visibility requirement.
- **Additional established failure:** consecutive single-frame runs violate D2. Additional unresolved acceptance items include final-mask contact visibility, hand-pose IDs, FX coverage and four-outcome normal-speed identification.

### Part A2 — The 12 single-frame drawings

The supplied audit establishes exposure duration, not semantic phase. “Gate leak” below means **an unproven exception cannot be accepted as a launch or limb smear**; it is not a claim that I observed the missing frame’s motion.

| Frame | Classification for acceptance | Evidence limit |
|---|---|---|
| f36 | Gate leak, provisional | Not sampled; f35 and f37 do not establish a launch/smear. |
| f66 | Gate leak | Sampled transition/framing pose; no demonstrated limb smear. Part of prohibited f66–68 run. |
| f67 | Gate leak | Not sampled; part of prohibited f66–68 run. |
| f68 | Gate leak | Wider pair staging is visible; no demonstrated exception. Part of prohibited run. |
| f89 | Gate leak; launch candidate only | Raised/airborne action is visible, but launch phase and manifest tag are absent. Part of prohibited f89–92 run. |
| f90 | Gate leak | Impact treatment is visible; that does not establish a limb smear. Part of prohibited run. |
| f91 | Gate leak | Not sampled; part of prohibited run. |
| f92 | Gate leak | Adjacent counter/impact staging; no demonstrated exception. Part of prohibited run. |
| f98 | Gate leak | Counter follow-through is visible; no demonstrated limb smear. Part of prohibited f98–99 run. |
| f99 | Gate leak | Not sampled; part of prohibited f98–99 run. |
| f103 | Gate leak, provisional | Guard/reaction pose visible; no demonstrated launch or limb smear. |
| f128 | Gate leak, provisional | Terminal recovery pose; check whether export truncation orphaned an intended longer drawing. |

No single-frame drawing can be positively certified as an allowed launch or limb smear from this evidence. Supply the complete rendered frames and drawing manifest to resolve physical phase. Tagging cannot legalize the consecutive runs under current D2.

### Part A3 — D5, four outcomes at normal speed with FX off

| Outcome | Sample-supported interval | Judgment |
|---|---|---|
| Attack | Approximately f0–30, approach and extension toward block | Attack intent is apparent in samples; independent outcome and normal-speed FX-off readability unverified. |
| Block | f30–43; reported first contact f37 | Plausible block, but the wind-up crossing compromises separation. Not accepted. |
| Dodge | Approximately f61–87 | Avoidance movement is apparent, but clipping interrupts the important interval and closest-approach clearance is unmeasured. Not accepted. |
| Heavy counter | Approximately f89–103; reported contact f93, then recovery f105–128 | Counter/recoil is apparent. Heavy-response magnitude and normal-speed FX-off identification remain unverified. |

These are sampled-frame action intervals, not independently recovered exact beat boundaries. **D5 is not passed: 4/4 normal-speed FX-off identification has not been demonstrated.**

### Part B Q1 — Proposed REVERSAL of D12

**ACCEPT, with both C404 caps.** Replace mandatory horizontal ledges with vertical features; require ≤2 broad ledge bands and WIDE wall occupancy/sky opening within ±10 percentage points of the goalpost.

The goalpost supports tall sheer masses with vertical folds, while Image 16’s crash mesa demonstrates the adverse shelf effect of the old count. Retain D12’s ground-clearance, haze and common-source fracture requirements. Reported counts of 34/15/15/28/17 are encouraging but do not independently prove that each required asset passes or that features remain visually legible. Count per asset and visibility-test the geometry; scene-wide totals are insufficient.

### Briefing questions 1–7

1. **Face shadow:** Use the accepted anatomical cheek/nose/brow/under-jaw masks, with the D8 25° entry/15° exit hysteresis and zero cheek-shadow pixels in the front-lit zone below 15°. Image 5 improves the frontal result; switching behavior remains unverified.
2. **Character design:** Complete accepted D9 asset work and preserve bob, ears, colors and body ratio. Any additional proportional changes are **DESIGN QUESTION for Neco**. Cast eye/brow geometry remains the separate pending N2 decision.
3. **Profile expressions:** Validate inner mouth, brow and eye changes at actual 90°, after output compression, using D15’s ≥64 px face floor and two-of-three thresholds. Do not restore whole-head silhouette XOR or shorten the bob to satisfy it.
4. **Canyon:** Prioritize vertical mass structure and corridor composition over additional striation. r7 improves painted detail over accepted r4, but the supplied sheet retains shelf-like silhouettes.
5. **Explosions:** Keep the accepted single-clock flash/ring/dust rules. Sampled canyon frames show an expanding burst and dissipation, but proxy rectangles remain visible; production requires zero proxy pixels. Sampled frames cannot independently certify exact flash duration.
6. **Motion:** M5 shows held drawings, but the consecutive single-frame runs prevent D2 acceptance. Enforce manifest/render agreement across camera, characters and FX rather than using held-pair percentage as the gate.
7. **Largest remaining obstacle:** Action staging. The f30 crossing and dodge clipping prevent the viewer from consistently reading intent, contact and response, regardless of the improving cel materials.

## 5. Additional issue

**Acceptance evidence needs revision identity.** The engine reports 54 M5 drawings, the rendered audit implies 60, and the supplied character sheet still prints a retired gate. Attach asset, solver, camera-rule, exposure-schedule and render revisions to the next diagnostic package. D17 must also be supplied before it can receive a status beyond “can’t tell.” Neither the 14:44 fight nor CR01 is identified as an accepted fight baseline; they are comparison renders only.

FINAL
