— ChatGPT · 2026-12-31T16:21:30.233Z

## 1. Shoulder pat

**Verdict: not met.** The supplied measurement of only **0.05–0.36 cm separation** during the lifts describes a sustained touch, not two visible pats. CONTACT-02 passing does not establish two separate contact events. The farewell sheet (Image 1) provides positional plots, not enough rendered detail to measure the hand’s pixel clearance. The values below are proposed engineering defaults, requiring validation at the actual farewell framing.

**1(a) Lift source — animation direction / rigging.** Generate the palm trajectory first, then solve the arm. Use **elbow flexion as the primary contributor**, with modest shoulder rotation when available; preserve the cupped hand rather than flicking the wrist.

Starting allocation of **palm displacement along the lift direction**, not percentages of joint angles:

- Elbow flexion: **75%**.
- Shoulder rotation: **20%**.
- Wrist adjustment: **5% maximum**.

At the shoulder-elevation cap, redistribute to approximately **95% elbow / 0% shoulder elevation / 5% wrist**, only if the complete trajectory remains feasible. Shoulder axial rotation can assist without increasing elevation. Do not force these ratios when the arm geometry requires another legal solution. A moving elbow alone does not guarantee palm clearance; measure the resulting hand surface.

**1(b) Height and screen visibility.** Retain the script’s **κ = 0.25**, measured against the patter’s elbow-to-wrist bone length, Lf. For Lf = 24 cm, the requested lift is **6 cm**, approximately 17–120 times the reported current separation.

Require **at least 12 px clear hand-to-shoulder silhouette gap at 1920×1080**, with **16–20 px preferred**. These are proposed acceptance thresholds, not measurements from Image 1. Scale thresholds with output height: 12 × H/1080 px.

Define the palm-centre path as:

`p(t) = contact_palm_centre(t) + h(t) × d(t)`

Here d points outward from the receiver’s shoulder surface, predominantly upward for a shoulder-top pat. At the lift apex require both:

`hand_surface_clearance >= 0.25 × Lf`

`projected_silhouette_gap >= 12 × H/1080 px`

Account for the cupped fingers when converting palm-centre displacement into surface clearance. If the physical lift passes but its projection fails, change the reusable camera selection or legal lift direction. Do not enlarge the motion without a bound simply to rescue an unsuitable view.

**1(c) Timing at 24 fps.** Use 2-frame drawings through the pat motion and 3-frame drawings for the approach or recovery. A practical contact-to-contact interval is **18 frames / 0.75 s**:

- Descend: **6 frames**, three drawings on 2s.
- First contact: **4-frame hold**, two drawings on 2s.
- Lift: **6 frames**, three drawings on 2s.
- Clear apex: **2-frame hold**.
- Descend to the next contact: **6 frames**.

The first contact onset to the second is therefore **18 frames**, including **14 non-contact frames** after the first hold. The second contact also holds **4 frames**, followed by a 6-frame release. “Down–up–down” spans two contact arrivals; do not count the initial hand placement as an additional pat.

An example schedule inside the existing 13.3–15.2 s window is: apex **f324–325**, descent **f326–331**, contact 1 **f332–335**, lift **f336–341**, apex **f342–343**, descent **f344–349**, contact 2 **f350–353**, release **f354–359**. These are proposed zero-based frame assignments, not observed frames.

**1(d) Shoulder-cap rule — general across bodies.** **Keep the approved acromion-top contact.** Moving to the upper arm changes the scripted gesture and is not the default repair. Moving closer can reduce extension demand, but cannot by itself make a shoulder target below a short patter’s available vertical reach.

Measure upper-arm length Lu, forearm length Lf, wrist-to-palm offset, shoulder position, joint limits and both actors’ collision surfaces. Choose the smallest legal stance adjustment for which **every sampled drawing of contact → lift → contact** has a collision-free arm solution:

`q(t) within measured joint limits`

`shoulder_elevation(q(t)) <= elevation_cap − reserve`

`elbow_flexion(q(t)) >= 15° at contact`

`reach_to_palm(t) <= 0.95 × measured_max_reach_in_that_direction`

Use **5° elevation reserve** as an initial default. The directional reach test must include the palm offset and joint limits; Lu + Lf alone is insufficient. Preflight the complete trajectory before stepping in. If no legal stance supports the shoulder-top gesture, return **PAT_UNREACHABLE** rather than silently lowering the target, violating ROM or reporting success.

**1(e) Canary.** Plant a two-touch sequence with **1 cm maximum clearance and 4 px maximum projected gap**. It must FAIL the lift gate even if both contacts pass. For an ordinary 24 cm forearm, the production thresholds remain **6 cm and 12 px**, not merely the canary values.

Require exactly **two contact-entry events**, separated by a fully released interval containing the qualifying apex. Use contact hysteresis and geometric tolerances to prevent surface jitter from manufacturing extra events. Check every held exposure for penetration and forbidden shared space.

## 2. Farewell camera

**Verdict: partly met.** CAM-EYES passes in the supplied manifest; CAM-FRONT fails on **69 scattered frames**, not continuously throughout f453–718. The most decisive evidence is **f503–506: bg_vis = 0**. Conversely, f453 has bg_vis = 0.784, so the entire failure set cannot be described as complete hiding. The meaning of the logged `angle` must be documented before interpreting 1–48° as a conventional front-facing angle.

**2(a) Staging and frame schedule — layout.** Use the existing cut to the final setup, with a **solver-selected lateral track offset**, rather than an orbit around the crying actor. Preserve the approved ending: Shadow crying in front, Dark walking away, no look-back or final wide.

- **f401–422:** establish the high-five camera before contact. At **f413**, solve `abs(dot(camera_direction, live_pair_direction)) <= sin(10°)` using the pair’s actual positions. The supplied 30° deviation fails. Validate the full contact hold, not only its first frame.
- **f430–451:** establish the separating paths and their screen directions. Select their permitted lateral offset from projected garment/body hulls; the script’s **1.8 m lane separation is a candidate, not a visibility guarantee**.
- **f452–719:** retain the final Shadow-facing setup. Before committing, evaluate the entire walk and push-in, including the previously fully hidden **f503–506** interval. Choose camera lateral offset and permitted path offset together. Require Dark to remain a separate visible departing silhouette with **at least 12 px contour clearance** from Shadow and **at least 80% of Dark’s projected body mask visible**. Preserve the eye framing throughout.
- **From f456:** keep the lower-lid tear origins visible; **from approximately f478:** preserve the overflow-to-stream transition. Tears must not cover either iris.

Those visibility thresholds are proposed targets and need a feasibility check against the approved framing. Do not declare the camera solved from the existing manifest: CAM-OCCLUDE passes despite bg_vis reaching zero, demonstrating a coverage or semantics mismatch that needs explanation.

**There is no camera that guarantees frontal views of both actors walking in opposite directions.** Satisfying CAM-EYES and a universal “Dark must remain frontal” rule would require changing blocking or the approved ending. The appropriate general solution is to scope frontal-face requirements to the actor carrying the beat, while keeping the departing actor legible from behind.

This is an **explicit proposed amendment to farewell CAM-FRONT applicability**, requiring reconciliation with the current rule. Record Dark’s departure as a named exemption; do not silently turn the 69 failures into passes. If Dark’s frontal view remains mandatory, report the approved final-shot constraints as infeasible.

**2(b) Deterministic priority.** First enforce non-negotiable geometry: no penetration, forbidden shared space or camera inside scenery. Then activate camera rules by beat and actor role. Among the six requested rules, use this order:

1. **CAM-CONTACT**, during a contact beat: show the narrative action.
2. **CAM-EYES**, during an eye or tear beat: show the emotional change.
3. **CAM-OCCLUDE**, for required actors and action regions: keep the necessary information visible.
4. **CAM-FACE**, for the active speaker or reacting actor: retain expression readability and size.
5. **CAM-PERP**, during a specified contact setup: preserve the intended contact presentation.
6. **CAM-FRONT**, for secondary actors: prefer a readable front or three-quarter view when compatible with their action.

Inactive rules are **N/A with a reason**. Priority orders candidate selection and escalation; it does not authorize hidden contacts or cropped tear origins. If active hard constraints conflict, re-stage or report infeasibility. The DBS TV staging principle is to preserve the contact or reaction carrying the beat; a departing back can communicate separation clearly.

**2(c) Crier framing.** Frame **Shadow’s eyes as the primary subject**. Both faces are unnecessary. For this approved script, use a **single-dominant composition with Dark’s separate departing silhouette in the background**. A pure single that removes Dark would change the specified ending. Avoid a reverse cut after f452 because the approved last setup holds to the end.

## Core-goal alignment

**Pat:** the rule uses the patter’s measured forearm, direction-dependent reachable workspace, receiver shoulder surface, joint limits and projected clearance. It applies to short-on-tall and tall-on-short pairs through the same solver; it does not promise that every shoulder-top gesture is physically reachable. Completion requires one stamped version tested across crossed cast pairs and proportion extremes, with no pair-specific constants. No such sweep is supplied here.

**Camera:** the priority system is general for two-person scenes because it uses semantic roles—contact participants, speaker, emotional subject, departing actor—rather than Dark/Shadow identities. Eligibility and exemptions must be explicit in the shot contract.

The locked characters and accepted canyon r7 remain the baseline. These recommendations use reusable UE 5.8 Control Rig constraints, once-authored hand poses, stepped drawing schedules and projected-mask camera checks. They require no per-shot hand corrections or AI painting of rendered frames. Other supplied video evidence consists of sampled frames; it does not establish the farewell’s continuous motion or lift readability.
