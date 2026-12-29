— ChatGPT · 2026-12-29T22:34:13.069Z

## 1. Verdicts

- **Fight — CR01 r6dev, `LOOK_HERE_ENG-20261229-E2E-CR01-r6dev_unreal_20261229_1623.mp4`: partly.** Stepped exposure is a substantial improvement over the earlier DD01 14:44 diagnostic, but contact placement and camera readability still prevent approval against Dragon Ball Super TV. Video observations below come from supplied sampled frames, not continuous playback. DD01 14:44 is an earlier diagnostic, not an identified accepted baseline.
- **Dark — R1p1 face corrections, with the topic update dated 16:25 CST: partly.** The clean frontal face and open shout improve expression, but brows, nose vocabulary and profile acting remain insufficient. Image 17 explicitly depicts the shorter-bob test; the topic says that test is disabled. I do not treat its haircut as the current approved design. No accepted Dark save point is supplied.
- **Canyon — r6, frozen 15:16 CST: partly.** Compared with the actually accepted **canyon_dbz_v1 r4, frozen 11:38**, r6 adds painted erosion, ground variation and stronger depth cues, but the crash mesa and close boulder retain conspicuously polygonal silhouettes. The approved goalpost is a style reference, not evidence that r6 has been accepted.
- **Cast — E/F/G shared Dark v2 layer, first pass 15:53 CST: partly.** Flat fills and contour treatment transfer, but facial styling, pale-material separation and thin-cloth outlines do not read equally across the three samples. This is a first pass without a supplied accepted cast baseline.
- **Engine topic: not reviewed.** No Engine topic, complete gate report or stamp table is present in the supplied evidence. Implementation notes and ledger claims are not a substitute for those results.

## 2. Decision status

| Decision | Status | Evidence and limit |
|---|---|---|
| **D1** | **Can't tell from this render** | M5 and the render-queue record are absent. CR01 cannot establish the required M5 scheduling order or its D3–D5 pass. |
| **D2** | **Partly** | The supplied CPU report gives **177/324 held pairs, 54.6%**, versus the reported DD01 failure. However, the gate applies after the establishing shot, and that result is not supplied separately. The **43 one-frame drawings** have no frame-index/event mapping. Images 6–9 sample too sparsely to classify them. No specific one-frame contact violation can honestly be named from this evidence. |
| **D3** | **Not met** | CR01 16:23 notes explicitly report blocks stopping short of the **1.0 cm** rule. Images 7–8 cannot establish centimeter distances. M5's reported **0.97 cm block / 0.92 cm hit** does not certify CR01. |
| **D4** | **Not met** | Image 6 retains the opening extreme-wide composition through sampled **f45**, changing by **f49**; the opening therefore exceeds **24 frames**. Images 9–10 show the crash without a readable fighter at the burst. Exact camera-cut boundaries require the full sequence. |
| **D5** | **Can't tell from this render** | D5 is the M5 acceptance gate; M5 is absent. As a separate observation, CR01's tiny crash participant in image 9 would fail the intended contact-readability standard. No masks, final-size measurements or four-outcome playback test are supplied. |
| **D6** | **Can't tell from this render** | Raised open hands appear in image 8 around **f205–217**, but neither the twelve authored hand poses nor contact pose IDs and finger-intersection results are supplied. |
| **D7** | **Can't tell from this render** | Sampled cuts do not provide the fixed-light orbit, tie-boundary sweep or chosen cut-light vectors needed to verify zero flips and the sun-side tie rule. |
| **D8** | **Partly** | Image 3's frontal R1p1 face is clean; images 17–18 show localized jaw/neck shading rather than the old full-face split. The **25° entry / 15° exit**, fixed-light orbit and drawing-boundary switching tests are absent. |
| **D9** | **Partly** | Image 3 shows smaller eyes and an open shout with teeth. Images 3 and 17–18 still show fine brows, little nose structure and numerous fine hair divisions. Brow-width doubling, nose marks at all specified angles and the expression gate are unverified. Preserve the bob; the shorter-bob experiment is not approval to change it. |
| **D10** | **Partly** | Canyon r6 image 4 shows one starburst event at **f24–25**, followed by a ring at **f26–28**; differently sized fragments are visible. The black stand-in remains visible through the flash. Fight image 8 shows impact graphics around **f196–200**, but samples cannot certify every flash, absence of all whole-body ghosts or smear-mask clipping. Dust reaches the end of image 15 still visible at **f149**; terminal fade is unverified. |
| **D11** | **Partly** | CR01 images 6–8 show ground ellipses and purple dress shade regions, improving on the earlier diagnostic. They do not verify three tone regions, planted/airborne classification, light-relative shadow direction or all fallen poses. The long black ground streak remains visible around **f53–94** in images 6–7. |
| **D12** | **Partly** | Against accepted r4 in image 11, r6 image 5 has more surface variation and ground detail. Its **CLOSE ROCK** remains a largely single faceted mass, and **CRASH MESA** has broad slab faces rather than three readable ledges/undercuts. The specified luminance difference has not been measured. |
| **D13** | **Partly** | The supplied sheets have useful version labels, but image 17 is a shorter-bob test while the current Dark notes say that test is disabled. The supplied accepted r4 record also lacks the complete asset/solver/camera/exposure/render revision tuple. This does not independently establish the ledger's full “met” condition. |
| **D14** | **Can't tell from this render** | No actor-labelled choreography log establishes Shadow's **1.25×** mean reach or Dark's **50%** counter share. |
| **D15** | **Partly** | Images 3 and 17–18 show mouth and eyelid changes, particularly in pain. The supplied columns are **0°/45°/80°**, whereas the gate requires **0°/45°/90°**. No final-output landmark measurements demonstrate two passing measures for each expression and angle. Whole-head silhouette XOR remains correctly retired. |

## 3. Five ranked practical fixes

### 1
**ID:** C301  
**Where:** Fight CR01 r6dev 16:23 CST; image 6, f0–49; image 9, f246–266; CR01 block-contact notes.  
**What's wrong:** **Animation director/layout lens:** the opening spends more than one second on tiny figures, and the mesa burst loses the fighter whose impact should explain the destruction. CR01's reported block gaps additionally prevent a camera change alone from producing credible contact.  
**Severity:** blocker.  
**Owner layer:** engine (motion, contact, timing).  
**Fix:** In UE 5.8, solve designated contact surfaces before evaluating reusable per-beat camera candidates. Reject candidates that hide the contact or receiver reaction. For scenery crashes, score the fighter–mesa contact before the debris burst, then permit an event-driven wide cut after the contact hold. Apply collision checks to every rendered held pose, including hair and costume; FX must never conceal an invalid solve.  
**Acceptance test:** For **100% of CR01 contact events**, first-contact surface separation is **≤1.0 cm**, with **0 intersecting surface pairs outside the designated contact patch**. At 1920×1080, show **≥70%** of the contact surface within the D5 disk, receiver height **≥324 px**, head height **≥48 px**, and both heads/torso regions in frame on contact and first reaction. Establishing wide **≤24 frames at 24 fps**. Measure using rendered geometry IDs, depth and masks; require **0 hard-reject violations**.  
**Expected effect:** Eliminate the reported short blocks and make every crash identifiable as a fighter contacting a specific surface before destruction begins.  
**Confidence:** high for the framing failures and reported misses; medium for the unmeasured geometry.

### 2
**ID:** C302  
**Where:** Fight CR01 r6dev 16:23 CST; supplied 325-frame CPU exposure report and images 6–9.  
**What's wrong:** **Key animator/pipeline lens:** the global held-pair percentage demonstrates stepping but cannot establish whether any of the **43 one-frame drawings** are prohibited contact or ordinary acting drawings. A long static hold can also improve the percentage without improving action timing.  
**Severity:** blocker.  
**Owner layer:** engine (motion, contact, timing).  
**Fix:** Export one event-linked exposure manifest containing drawing ID, start frame, duration, beat phase, contact ID and permitted smear/launch classification. In UE 5.8, step poses, camera and attached visual elements from that schedule. Compare the manifest against the rendered sequence, and preserve no-shared-space validation on held geometry.  
**Acceptance test:** After establishment, retain D2's **≥45% held-pair** requirement, but additionally require **100%** of one-frame runs to carry a verified launch or limb-smear classification and **0** to contain contact. Light contacts hold **≥2 frames**, heavy contacts **3–5**, finishers **5–8**, at **24 fps**. Require **100% manifest/render boundary agreement**, accounting explicitly for cuts and independently animated FX. Publish frame numbers for all **43** reported one-frame runs; accept **0 unclassified runs**.  
**Expected effect:** Resolve all 43 exceptions explicitly and prevent aggregate hold statistics from approving mistimed contacts.  
**Confidence:** high; the identities of the current exceptions remain unknown.

### 3
**ID:** C303  
**Where:** Dark R1p1 expression sheet, image 3; Dark shorter-bob diagnostic, image 17; Shadow shared-layer sheet, image 18; cast E/F/G first pass 15:53 CST, image 20.  
**What's wrong:** **Character TD/3D-anime pipeline lens:** Dark's facial corrective work has not become a shared cast rule. E retains round glossy eyes, F has different eye and hair value behavior, and G's pale face/hair/outfit provide weaker internal separation; Dark and Shadow still lack decisive brow and profile expression changes.  
**Severity:** major.  
**Owner layer:** character asset.  
**Fix:** Author a reusable semantic import profile for eye, brow, skin, hair and mouth regions, with normalized facial landmarks and expression/yaw correctives. Generate derived assets once at import, preserving each character's colours, proportions and hairstyle. Treat additional eye-shape or proportion changes beyond already authorized work as a **DESIGN QUESTION for Neco**. Use the material and outline tests in answer Q1 for every imported character.  
**Acceptance test:** Run neutral/shout/pain at **0°/45°/90°**, after final AA and compression, with brow-to-chin height **≥64 px**. For every character and angle, each expression pair must change **≥2 of 3** measures: mouth opening **+50%**, brow angle **≥10°**, eye openness **−30%**. For a near-closed neutral mouth, use the proposed absolute floor described in section 5. Require **100% semantic-slot assignment**, **0 manual per-character overrides**, and report all Q1 measurements separately for E, F and G.  
**Expected effect:** Extend the same expression and material standard to all **three** cast samples without redesigning them individually.  
**Confidence:** high on visible inconsistency; medium on causes until material-slot inspection.

### 4
**ID:** C304  
**Where:** Canyon r6 15:16 CST, image 5 **MID / CLOSE ROCK / CRASH MESA**; accepted canyon_dbz_v1 r4 11:38, image 11.  
**What's wrong:** **Background/layout lens:** r6's painted marks improve surface detail, but the close boulder and crash mesa still read as broad planar solids. The approved goalpost gets much of its character from changing shoulders, layered ledges and irregular vertical contours, which paint alone cannot supply.  
**Severity:** major.  
**Owner layer:** set asset.  
**Fix:** Once-author reusable eroded butte and boulder meshes with rounded shoulders, ledges, recessed bands and irregular silhouette breaks. Carry painted strata across those forms, retain uninked standing scenery, and rebuild the corresponding prefractured assets from the same source meshes. Keep accepted r4 as the save point until replacement approval.  
**Acceptance test:** On the six-angle validation sheet, the crash mesa and close boulder each expose **≥3 distinct ledges/undercuts** in **≥2 views**. Count mesh features from geometry and verify each projects to **≥4 px at 1080p**. Measure D12's far-rock mean luminance as **≥1.10×** comparable mid-rock shadow-region luminance, using fixed exposure. Reject **100%** of ground-detail instances intersecting the designated combat clearance volume.  
**Expected effect:** Replace the two most conspicuous block-like asset silhouettes while retaining r6's improved paint and reusable stage layout.  
**Confidence:** high.

### 5
**ID:** C305  
**Where:** Canyon r6 explosion, image 4 f24–30 and images 13–15 f37–149; Fight CR01 r6dev images 6–7 f53–94.  
**What's wrong:** **FX/UE technical-art lens:** the explosion has a clearer single burst, but a black stand-in remains through its flash, the ring becomes a thin ellipse, and dust repeatedly presents curled motifs. CR01 also contains a long black ground streak whose ownership is unknown.  
**Severity:** major.  
**Owner layer:** FX.  
**Fix:** Drive flash, expanding ring, fragment release and dust from one impact clock in UE 5.8 Niagara/Sequencer. Author a shared library of solid graphic ring bands and varied dust silhouettes, with stepped shape changes and a controlled terminal fade. Exclude diagnostic proxy meshes from production renders. Identify the ground streak by render-object ID before correcting its generator; do not conceal it with another effect.  
**Acceptance test:** Exactly **1 flash event**, lasting **2 frames at 24 fps** for canyon r6's event profile; **0 diagnostic-proxy pixels** in production frames. Ring-band thickness **≥4 px at 1080p** while visible. Debris spans **≥3 size classes**, with **≥3 fragments per class**. Use **≥6 distinct dust silhouettes** per burst; terminal opacity reaches **0**, with opacity reduction **≤0.25 per drawing step**. Whole-body ghost count **0**; smear intrusion into the other fighter's **8 px-dilated mask is 0 outside the contact disk**, using depth-aware testing. The CR01 ground streak must have an identified object ID and **0 unexplained diagnostic pixels**.  
**Expected effect:** Preserve the single-impact improvement while removing proxy artifacts, strengthening the ring and making dust variation and disappearance measurable.  
**Confidence:** high on visible artifacts; medium on the streak's cause and terminal dust behavior.

## 4. Answers by number

### Request Part B — Q1: shared cast material rules

The actual UE material-slot names are **unknown** from these images. The following are semantic categories for inspection, not invented slot identifiers. The tests are proposed shared thresholds, not measurements already obtained.

| Material/rule | Precise visual evidence | General reusable rule and numeric test |
|---|---|---|
| **Eyes / iris / highlights** | Image 20: E has rounded blue eyes with bright layered reflections; F has green/cyan heterochromia; G has large blue eyes. None demonstrates Dark's full R1 corrective vocabulary. | Preserve iris colours and heterochromia. Classify iris, pupil, sclera and highlight separately during automatic import. For each iris, allow **≤1 highlight region covering ≤5% of iris area** in the proposed DBS profile; report iris/eye aperture ratios within **±5% of a Neco-approved normalized style target**. Eye-shape changes require approval. |
| **Brow, lid and mouth rules** | Image 20's shout/pain rows change mouths and eyelids, but brows remain fine and expression strength varies. The notes confirm Dark-only corrective shapes and missing face-part hide keys. | Retarget expression semantics from normalized landmarks; author reusable fallback part-hiding support. Apply D15 to **all 3 characters × 3 angles × 2 expression comparisons**: **18/18 comparisons** must pass when the face is large enough. Require **0 missing expression-control bindings**. |
| **Skin / anatomical face shadow** | E/F/G have different native skin values; image 20's oblique views show differing cheek, jaw and neck shade shapes. A static sheet cannot establish common switching behavior. | Separate base skin colour from shared anatomical shadow masks. At chosen-light yaw **<15°**, require **0 cheek-shadow pixels**; enter at **25°**, exit at **15°**. A camera-only orbit at fixed head/light produces **0 shadow-state changes**. Preserve authored skin colours. |
| **Hair mass / highlights** | E's brown bob remains legible as a mass; F's white hair has many bright strand divisions; G's pale hair loses separation against pale skin and clothing. See image 20's front and profile columns. | Preserve hairstyles and colour. Generate a shared mass/underside/highlight treatment with **≤3 tone labels per hair material**. Proposed adjacent lit/shade separation: **CIELAB ΔL* ≥10**. Exclude intentional highlights when measuring. Any clump-topology redesign is a **DESIGN QUESTION for Neco**. |
| **Outline / thin sleeves and hems** | F has conspicuous black regions around thin sleeve openings in images 19, 20 and 22; smaller black wedges appear under G's hem in image 23. E's thicker garment reads more consistently. | Classify thin/two-sided cloth and prevent inverted-hull backfaces from filling openings. At 1080p, ordinary outer contours target **1–3 px**; require **0 outline-only patches with local thickness >4 px** inside sleeve openings or garment interiors, excluding authored dark fabric. Validate all **36 turntable views per sample**. |
| **Cloth shade / pale-material separation** | F's lavender suit, turquoise trim and black cape regions separate strongly; E retains green/cream pattern separation; G's pale upper garment, hair and skin merge more readily in image 20. | Quantize shading independently from decorative base-colour patterns. Preserve costume colours. Allow **≤3 shading labels per cloth material**, and require **CIELAB ΔL* ≥10** between adjacent lit/shade regions where a shadow is intended. Detect material boundaries with **≥1 px continuous contour coverage along ≥95%** of the designated visible boundary at 1080p. Do not add a uniform dark outline to every decorative pattern. |

These categories cover the visible differences I can support. Additional slot-specific faults require the material manifest; they cannot be inferred reliably from a rendered sheet.

### Request Part B — Q2: Engine gates

**Skipped:** no Engine topic or gate/stamp results are supplied. I cannot report its per-fight numbers or claim to have challenged unpublished gates. C302 separately challenges the documented aggregate timing metric.

### Briefing Q1 — face shadow

Use anatomical cheek, nose, fringe/brow and under-jaw masks driven by the **chosen character-space light**, not camera yaw. Preserve D8's clean frontal zone: **0 cheek-shadow pixels below 15°**, entry **25°**, exit **15°**, changes only on drawing boundaries. The supplied front views improve; hysteresis and orbit behavior remain unverified.

### Briefing Q2 — character design

Finish the already recorded brow, lid, nose-mark and expression work before considering proportion changes. Verify D9's **2× R1p1 brow width** and nose marks at **0°/45°/90°**. Keep body ratio, ears, colours and bob. Any further eye-proportion, jaw-shape or hairstyle change is a **DESIGN QUESTION for Neco**.

### Briefing Q3 — profile expressions

Use once-authored yaw-dependent jaw, lip, mouth-corner, lid and brow correctives. Test at an actual **90°**, not only the supplied **80°**. At face height **≥64 px**, require two D15 channels to pass; do not demand a whole-head silhouette change or alter the side lock without Neco's approval.

### Briefing Q4 — canyon

Against accepted r4, r6 improves paint and depth cues. The largest remaining gap is mesh silhouette: image 5's crash mesa and close rock need the measurable ledges and undercuts in C304. Preserve clustered ground detail and atmospheric separation rather than increasing uniform texture noise.

### Briefing Q5 — explosions

The strongest supplied improvement is the single starburst event at **f24–25**. Next priorities are a readable fighter–surface contact, **0 proxy pixels**, a substantial ring band, three fragment scales and dust that demonstrably reaches zero opacity. Sampled frames cannot establish the complete terminal fade.

### Briefing Q6 — timing

CR01's reported **54.6% held pairs** is real progress, but it does not classify the **43 one-frame drawings**. Their frame numbers and permissibility are **unknown** from the samples. Publish the exposure/event manifest and evaluate contacts individually; keep camera changes between actions and the opening at **≤24 frames**.

### Briefing Q7 — biggest limitation

**Contact causality and staging.** A viewer must see who attacks, where contact occurs and how the receiver reacts. CR01's short blocks and unreadable mesa impact remain more consequential than further face polish.

## 5. Additional matters

**Proposed amendment to D15:** percentage mouth growth is unstable when the neutral mouth is nearly closed. Retain the accepted two-of-three expression structure, but define the mouth channel as **≥50% growth and ≥2 px absolute change**, measured at the final face-size floor. For a neutral opening **<1 px**, use **≥3 px shout opening** instead of a percentage. Measure brow rotation relative to the eye line and eye openness as aperture divided by eye width, avoiding head-motion contamination. This is a proposed measurement clarification, not a declaration that the existing gate passed.

The CPU report and page notes also need a shared definition of “distinct drawing”: **177 held pairs among 324 pairs imply 148 image runs**, matching the supplied run histogram, while the fight page says **170 distinct frames**. Those may describe different measurements, but acceptance records must name the metric and publish the same frame-index manifest.

No sampled-frame review can certify zero shared space across every rendered exposure. Require geometry and rendered-mask results for every held drawing, including costume, hair and smear extensions, before marking that rule met.

FINAL
