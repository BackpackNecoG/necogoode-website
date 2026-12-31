— ChatGPT · 2026-12-31T18:58:45.939Z

PART C — EXCHANGE beat sheet and component check

The supplied inventory supports planning this exchange, but does **not** establish that every required component exists. The main gaps are the clash, kick-driven rock collision, airborne knockdown and sustained downed state. Those remain explicit dependencies below; a reference clip or written specification does not count as an engine implementation.

**Core goal:** the sequence consists of independent blocks solved in measured body units, so it runs on any supported pair without per-pair tuning. Dark and Shadow are the requested cast, not inputs to character-specific choreography. Characters and canyon remain locked.

### 1. Component-existence check

“Exists” below means supported by the supplied engine inventory or recorded engine demonstration, **not** independently verified or certified across bodies. “Spec only” includes measured reference candidates without supplied implementation evidence. Proposed IDs are clearly marked and must be registered before execution. A substitute changes the action and must never be reported as the original action passing.

| Block used in sheet | Status from supplied evidence | Nearest existing substitute / limitation |
|---|---|---|
| `locomotion.walk_v1` | Exists in engine; walk–run render recorded | None needed; combat entry and stopping still require transition validation. |
| `locomotion.run_pixar_v1` | Exists in engine; explicitly retained under this name | Use as requested. Preserve its recorded faults; do not label it a natural run. |
| `pair.clash_forearm_v1` **[proposed ID]** | Missing as an independently listed block | Existing fight has a clash outcome, but no reusable clash block is identified. Reciprocal golden jabs would be an exchange, **not a clash**. |
| `combo.jab_alternating_5_v1` | Exists as baseline run `111342`; inventory calls the family `combo.jab_alternating` | Expand into golden lead/rear jabs if necessary. Preserve approved alternation/rhythm; baseline overlap and identity failures remain unresolved. |
| `punch.lead_straight.jab_v1` | Exists; GOLDEN | None. Keep the approved 3-frame launch and mouth/chin contact patch. |
| `punch.rear_straight.jab_v1` | Exists; GOLDEN | None. Keep it distinct from the full cross. |
| `punch.rear_straight.cross_v1` | Exists as prototype; elbow-pump fix pending | Golden rear jab, explicitly labelled **rear-jab substitute**, with reduced trunk commitment. |
| `head.slip_L` | Exists according to inventory; implementation and approval not demonstrated here | Neutral head pose. That removes the slip rather than proving it. |
| `head.slip_R` | Exists according to inventory; implementation and approval not demonstrated here | Neutral head pose; no defensive-clearance claim. |
| `head.bob` | Exists according to inventory; parameterized in spec | Neutral recovery; no bob claim. |
| `head.weave` | Listed in inventory, but spec says reference still needed; implementation unverified | `head.bob` is the nearest listed movement, but lacks the lateral U-path and is **not a weave**. |
| `dodge.sway_slip_vs_jab_v1` | Spec only / kept candidate; no engine run supplied | Listed `head.slip_L/R`, **only if** final swept-surface clearance proves a miss. Otherwise omit the attack–dodge pairing. |
| `react.roll_with_punch_v1` | Spec only / kept candidate; alias `head.roll_with_punch` | Existing golden straight-hit response. It is a hit reaction, not a certified roll. |
| `face.reaction.straight` | Exists within the golden jab behavior; standalone dispatch unverified | Retain the golden jab’s existing receiver response. |
| `kick.front_push_v1` | Spec only | `kick.mid_L/R` are measured reference candidates, not evidence of an existing front-push implementation. No verified equivalent supplied. |
| `react.driven_back_v1` **[proposed ID]** | Missing as a reusable block | Existing scenery-crash scene path is the nearest demonstrated behavior; reusable extraction and cross-body checks are still needed. A walking retreat is not kick-driven displacement. |
| `environment.rock_fracture_v1` **[proposed dispatch ID]** | Rock fracture/FX system exists in accepted canyon r7; library dispatch ID missing | Bind to the existing prefractured rock and its event clock. Do not author another canyon or substitute a flash for fracture. |
| `react.stagger_recover_v1` **[proposed ID]** | Missing as a standalone block | Golden straight response plus `locomotion.walk_v1` recovery steps is a **limited substitute**, not a validated rock-impact recovery. |
| `punch.rear_uppercut_v1` | Spec only for the rebuilt version; prototype pending | Golden rear jab is executable but cannot provide the required upward launch. Knockdown beat remains dependent on the uppercut. |
| `face.reaction.uppercut` | Spec only; provisional | Golden straight response is not an upward reaction and cannot certify this beat. |
| `react.knockdown_airborne_back_v1` **[proposed ID]** | Missing; v59 two-person reference pending | Earlier fights demonstrate a knockdown outcome, but do not establish a reusable uppercut → lift → backward flight → back landing block. No verified equivalent supplied. |
| `posture.downed_supine_v1` **[proposed ID]** | Missing as an independently listed sustained posture | Existing fallen scene pose is the nearest evidence; extract and validate it before use. Standing crouch is not a substitute. |
| `posture.crouch_v1` | Spec only / reusable layer defined; engine implementation not demonstrated here | Existing crouched scene pose, if available, is only a diagnostic substitute; do not claim reusable posture support. |
| `punch.crouch_down` | Spec only / measured candidate; Neco accepted the reference movement as “great” | No supplied existing block reproduces a downward strike to a downed target. A standing jab is not equivalent. |

### 2. Beat sheet — 25 seconds, 600 frames at 24 fps

All intervals are **zero-based, start-inclusive/end-exclusive presentation frames**. Overlapping rows are independently scheduled layers, not additional elapsed time. `D` = Dark; `S` = Shadow. Proposed IDs retain the status above.

Contact, miss and transition events must be exported by the solver. The windows below reserve staging and recovery time; they do not stretch a golden jab to fill the window. Preserve native strike phases. Neco’s accepted **2-frame presentation hitstop** is scheduled separately from advancing physical contact; do not add it twice when expanding the combo.

| Frames | Block ID | Actor → target | Beat and camera intent |
|---|---|---|---|
| 0–48 | `locomotion.walk_v1` | D + S → encounter lanes | Both start walking toward a body-scaled meeting region. First 18 frames establish the corridor; then a readable full-body two-shot. D stays screen-left, S screen-right. |
| 48–96 | `locomotion.run_pixar_v1` | D + S → approach endpoints | Walk accelerates into the current upright run. Side/three-quarter full-body staging keeps feet visible. Endpoints come from measured reach and garment clearance, not a fixed pelvis gap. |
| 96–120 | `pair.clash_forearm_v1` | D ↔ S, forearm contact patches | Brake before contact, then forearm clash and separation to guard. Stable three-quarter two-shot shows the meeting surfaces. **Missing block: do not fake this with intersecting run cycles.** |
| 120–168 | `combo.jab_alternating_5_v1` | D → S, mouth/chin | D delivers lead–rear–lead–rear–lead. Preserve approved baseline contact rhythm; do not concatenate five isolated nine-frame clips. Medium two-shot, contact hands separated from faces in projection. |
| 120–168 | `face.reaction.straight` | S ← D’s landed jabs | Schedule the golden receiver responses against actual contacts. The combo owns cumulative stagger; do not stack five unrestricted head offsets. |
| 168–216 | `combo.jab_alternating_5_v1` | S → D, mouth/chin | S answers with the same five-hit library phrase. Same screen axis and comparable scale make the reversal unmistakable. |
| 168–216 | `face.reaction.straight` | D ← S’s landed jabs | Golden receiver responses, contact-linked and collision checked. Neither fighter receives automatic weaving just because a punch fires. |
| 216–240 | `punch.lead_straight.jab_v1` | D → S’s launch-intent face corridor | Single jab intended to miss. Keep the camera on both faces and the fist corridor. |
| 216–240 | `dodge.sway_slip_vs_jab_v1` | S → outside D’s jab corridor | Begin by jab launch; peak at crossing, then recover. Freeze attack intent at launch so the fist does not chase the escaping head. |
| 240–264 | `punch.rear_straight.cross_v1` | S → D, chin | First full cross, visibly more trunk-driven than the rear jab. Stable medium three-quarter view exposes the rear shoulder and contact. |
| 240–264 | `react.roll_with_punch_v1` | D ← S’s cross | A **landed hit**, followed by riding the impulse. Start no earlier than contact; separate the final surfaces before holding a drawing. |
| 264–288 | `punch.rear_straight.cross_v1` | D → S, chin | D counters with a full cross. Keep the same axis; no camera cut inside launch/contact/reaction. |
| 264–288 | `react.roll_with_punch_v1` | S ← D’s cross | S rides the landed counter. This is not the earlier pre-contact dodge. |
| 288–300 | `head.bob` | D → own guard frame | A knee-supported dip and return between combinations. Keep hands in guard and retain the opponent in the eyeline. |
| 288–302 | `head.weave` | S → own guard frame | A continuous U-path and lateral exit while D resets. No incoming strike is claimed here; this demonstrates movement without inventing a dodge outcome. |
| 302–318 | `punch.rear_straight.jab_v1` | S → D’s launch-intent face corridor | Quick rear jab, not another cross. Medium two-shot retains the visible miss gap. |
| 302–318 | `head.slip_L` | D → own left, outside jab corridor | Independent defensive-scale slip. Size and direction must be selected from the swept-clearance solve. If clearance fails, this is not a miss. |
| 318–336 | `punch.lead_straight.jab_v1` | D → S’s launch-intent face corridor | D answers with the golden lead jab. Preserve its local launch/retraction. |
| 318–336 | `head.slip_R` | S → own right, outside jab corridor | Independent slip in the opposite actor’s local frame. Preserve screen direction rather than mirroring camera positions. |
| 336–360 | `kick.front_push_v1` | D → S, declared torso patch | Clear knee chamber → forward sole/heel drive → recoil. Cut between actions to a wider side/three-quarter view showing support foot, kicking foot and receiver. |
| 360–384 | `react.driven_back_v1` | S → selected breakable rock | S is driven backward into a small rock at the combat-area edge. Keep S upright enough to recover; this is **not yet the floor knockdown**. Rock impact is scheduled at f372. |
| 372–408 | `environment.rock_fracture_v1` | Rock → S’s resolved impact event | One fracture event: crack, burst, fragments and dust. Side view keeps S and the struck rock face visible; camera remains outside rock geometry. The same shot continues through recovery. |
| 384–408 | `react.stagger_recover_v1` | S → standing guard | S regains a supported stance beside the fractured rock. Reject a recovery that leaves S inside debris or requires a hidden teleport. |
| 408–432 | `punch.rear_uppercut_v1` | D → S, under-chin | D closes only within solved reach, loads through legs/hips and drives upward. Side/three-quarter full-body shot makes under-chin contact and subsequent lift readable. |
| 408–432 | `face.reaction.uppercut` | S ← D’s uppercut | Contact-linked upward head response, handed off once to whole-body knockdown. Do not add a second independent launch displacement. |
| 432–480 | `react.knockdown_airborne_back_v1` | S → floor landing region | Lift → backward flight → land on back. Camera keeps the full airborne envelope and landing surface in frame. Flight begins from the uppercut’s solved separation state, not a new pose reset. |
| 480–600 | `posture.downed_supine_v1` | S → floor/support contacts | Maintain the downed state through the final beat, including garment, hair and floor clearance. Reaction offsets must preserve support rather than repeatedly resetting the fall. |
| 480–504 | `locomotion.walk_v1` | D → reachable downward-strike stance | D takes measured approach steps beside S. Side view shows the standing/downed relationship without shooting along the skirt opening. Stop before the strike begins. |
| 504–552 | `punch.crouch_down` | D → S, declared upper-torso surface patch | Three alternating downward punches, approximately 12–15 physical frames each plus presentation holds. Solve floor-level reach from the crouched shoulder; no forced straight-knee root drop. Medium-wide side view keeps each contact readable. |
| 504–576 | `posture.crouch_v1` | D → deep supported stance, then guard | Reuse the posture layer beneath the downward strikes. Strike owns arms; posture owns lower-body support and trunk base. Recover upright over f552–576. |
| 552–600 | `face.reaction.straight` | S ← final resolved downward contacts | **Limited reuse only:** use the existing response driver with the resolved impulse direction and downed support constraints. A standing head-back response pasted onto a supine body is unsupported. End on separation and visible breathing/settling, not an extra hit. |

**Implementation boundaries and acceptance**

- **Golden preservation:** compare generated lead/rear jabs against runs `100854` and `100949`; preserve the approved three-frame launch, contact patch and guard return. Combo run `111342` supplies accepted alternation/rhythm only; its recorded overlap/identity failures are not accepted behavior.
- **Independent composition:** export ownership for root, feet, pelvis/trunk, head and hands. Defensive head layers and hit reactions are scheduled by the planner. Reject conflicting owners or unreachable combinations instead of silently blending away strike identity.
- **Contact and misses:** landed straight contacts use the supplied 0–0.5 cm final-surface gap; all other body surfaces remain separated, including hair/skirts and held exposures. The sway-slip uses the specified swept-surface margin of at least `0.05 D`. Resolve the spec’s conflicting `0.05 L` canary before certifying that block. A miss must be measured against launch-frozen intent, not a retargeted escaping head.
- **Rock and knockdown:** fracture triggers from the resolved body–rock collision, once. Use the existing once-authored Geometry Collection and FX assets. Airborne motion and landing use measured body/support geometry; the downed posture persists into the downward punches. Zero camera-inside-rock exposures and zero production proxy pixels.
- **Reusable proof:** stamp one engine/config version; run Dark–Shadow, a second supported pair and crossed proportions without pair-specific tuning. Every gate must catch its planted fault; unavailable or unrun checks remain `NOT RUN`. Export FX-off contact views and final rendered exposures before calling the exchange complete.

The supplied older fight frames show why these boundaries matter: Image 3, f198–216, loses the fighters and approaches the wall; Image 4, f220–290, is dominated by close/interior rock geometry. These are observations from **sampled frames**, not a newly watched continuous video. Accepted canyon r7 remains the baseline; neither the rock beat nor its camera requires redesigning the locked set.

### 3. Machine-readable schedule

`t0` and `t1` are presentation-frame indices at 24 fps; `t1` is exclusive. `frames` is the interval duration. Concurrent entries intentionally overlap. Event f372 is the proposed rock-contact anchor; the solver must validate it and regenerate dependent timing if infeasible.

```json
{
  "beats": [
    {"t0":0,"t1":48,"block":"locomotion.walk_v1","actor":"Dark+Shadow","target":"body-scaled encounter lanes","frames":48,"camera":"18f corridor establishment, then full-body two-shot; Dark left"},
    {"t0":48,"t1":96,"block":"locomotion.run_pixar_v1","actor":"Dark+Shadow","target":"reach-and-clearance approach endpoints","frames":48,"camera":"side-three-quarter full bodies and feet"},
    {"t0":96,"t1":120,"block":"pair.clash_forearm_v1","actor":"Dark+Shadow","target":"reciprocal declared forearm patches","frames":24,"camera":"stable three-quarter contact view; proposed missing block"},
    {"t0":120,"t1":168,"block":"combo.jab_alternating_5_v1","actor":"Dark","target":"Shadow mouth/chin","frames":48,"camera":"medium two-shot; preserve approved combo rhythm"},
    {"t0":120,"t1":168,"block":"face.reaction.straight","actor":"Shadow","target":"Dark resolved jab contacts","frames":48,"camera":"same combo shot; cumulative response ownership"},
    {"t0":168,"t1":216,"block":"combo.jab_alternating_5_v1","actor":"Shadow","target":"Dark mouth/chin","frames":48,"camera":"same screen axis and comparable contact scale"},
    {"t0":168,"t1":216,"block":"face.reaction.straight","actor":"Dark","target":"Shadow resolved jab contacts","frames":48,"camera":"same reverse-exchange shot"},
    {"t0":216,"t1":240,"block":"punch.lead_straight.jab_v1","actor":"Dark","target":"Shadow launch-frozen face corridor; miss","frames":24,"camera":"both faces and fist corridor visible"},
    {"t0":216,"t1":240,"block":"dodge.sway_slip_vs_jab_v1","actor":"Shadow","target":"outside Dark jab swept corridor","frames":24,"camera":"same shot; readable lateral clearance"},
    {"t0":240,"t1":264,"block":"punch.rear_straight.cross_v1","actor":"Shadow","target":"Dark chin","frames":24,"camera":"stable medium three-quarter; rear shoulder visible"},
    {"t0":240,"t1":264,"block":"react.roll_with_punch_v1","actor":"Dark","target":"Shadow landed cross impulse","frames":24,"camera":"same shot; roll starts at or after contact"},
    {"t0":264,"t1":288,"block":"punch.rear_straight.cross_v1","actor":"Dark","target":"Shadow chin","frames":24,"camera":"same axis; no cut inside contact phrase"},
    {"t0":264,"t1":288,"block":"react.roll_with_punch_v1","actor":"Shadow","target":"Dark landed cross impulse","frames":24,"camera":"same shot; visible separation before hold"},
    {"t0":288,"t1":300,"block":"head.bob","actor":"Dark","target":"own guard frame","frames":12,"camera":"medium two-shot; knee-supported dip"},
    {"t0":288,"t1":302,"block":"head.weave","actor":"Shadow","target":"own guard frame; non-contact movement","frames":14,"camera":"same shot; continuous U-path"},
    {"t0":302,"t1":318,"block":"punch.rear_straight.jab_v1","actor":"Shadow","target":"Dark launch-frozen face corridor; miss","frames":16,"camera":"medium two-shot; visible miss gap"},
    {"t0":302,"t1":318,"block":"head.slip_L","actor":"Dark","target":"own left outside Shadow jab corridor","frames":16,"camera":"same shot; defensive clearance validated"},
    {"t0":318,"t1":336,"block":"punch.lead_straight.jab_v1","actor":"Dark","target":"Shadow launch-frozen face corridor; miss","frames":18,"camera":"same axis; native golden launch"},
    {"t0":318,"t1":336,"block":"head.slip_R","actor":"Shadow","target":"own right outside Dark jab corridor","frames":18,"camera":"same shot; local-frame direction"},
    {"t0":336,"t1":360,"block":"kick.front_push_v1","actor":"Dark","target":"Shadow declared torso patch","frames":24,"camera":"wider side-three-quarter; chamber and both feet visible"},
    {"t0":360,"t1":384,"block":"react.driven_back_v1","actor":"Shadow","target":"selected breakable rock; contact f372","frames":24,"camera":"side view contains victim and rock face"},
    {"t0":372,"t1":408,"block":"environment.rock_fracture_v1","actor":"selected rock","target":"resolved Shadow-rock collision","frames":36,"camera":"same exterior shot through burst and recovery"},
    {"t0":384,"t1":408,"block":"react.stagger_recover_v1","actor":"Shadow","target":"supported standing guard beside rock","frames":24,"camera":"same shot; no hidden teleport"},
    {"t0":408,"t1":432,"block":"punch.rear_uppercut_v1","actor":"Dark","target":"Shadow under-chin","frames":24,"camera":"full-body side-three-quarter; leg drive and contact visible"},
    {"t0":408,"t1":432,"block":"face.reaction.uppercut","actor":"Shadow","target":"Dark resolved uppercut impulse","frames":24,"camera":"same shot; single handoff to whole-body launch"},
    {"t0":432,"t1":480,"block":"react.knockdown_airborne_back_v1","actor":"Shadow","target":"resolved back-landing floor region","frames":48,"camera":"full flight envelope and floor landing visible"},
    {"t0":480,"t1":600,"block":"posture.downed_supine_v1","actor":"Shadow","target":"floor and sustained support contacts","frames":120,"camera":"side view retains downed body and garment clearance"},
    {"t0":480,"t1":504,"block":"locomotion.walk_v1","actor":"Dark","target":"reachable downward-strike stance beside Shadow","frames":24,"camera":"side view shows standing-downed relationship"},
    {"t0":504,"t1":552,"block":"punch.crouch_down","actor":"Dark","target":"Shadow declared upper-torso surface patch; three alternating strikes","frames":48,"camera":"medium-wide side view; each contact readable"},
    {"t0":504,"t1":576,"block":"posture.crouch_v1","actor":"Dark","target":"deep supported stance; recover upright f552-576","frames":72,"camera":"same shot; lower-body support visible"},
    {"t0":552,"t1":600,"block":"face.reaction.straight","actor":"Shadow","target":"remaining downward-contact response and settling; support constrained","frames":48,"camera":"same shot; limited substitute requiring downed validation"}
  ],
  "components": [
    {"block":"locomotion.walk_v1","status":"exists in engine; inventory evidence","substitute":null},
    {"block":"locomotion.run_pixar_v1","status":"exists in engine; current upright run","substitute":null},
    {"block":"pair.clash_forearm_v1","status":"missing; proposed ID","substitute":"existing scene clash requires reusable extraction; reciprocal golden jabs are an exchange, not a clash"},
    {"block":"combo.jab_alternating_5_v1","status":"exists as baseline 111342; rhythm approved; gates unresolved","substitute":"golden lead/rear jab expansion preserving approved rhythm"},
    {"block":"punch.lead_straight.jab_v1","status":"exists in engine; golden","substitute":null},
    {"block":"punch.rear_straight.jab_v1","status":"exists in engine; golden","substitute":null},
    {"block":"punch.rear_straight.cross_v1","status":"exists in engine; prototype with elbow-pump fix pending","substitute":"punch.rear_straight.jab_v1; explicitly rear-jab substitute"},
    {"block":"head.slip_L","status":"exists according to inventory; implementation and approval unverified","substitute":"neutral head; no slip or dodge claim"},
    {"block":"head.slip_R","status":"exists according to inventory; implementation and approval unverified","substitute":"neutral head; no slip or dodge claim"},
    {"block":"head.bob","status":"exists according to inventory; implementation and approval unverified","substitute":"neutral recovery; no bob claim"},
    {"block":"head.weave","status":"inventory-listed; spec/reference incomplete; implementation unverified","substitute":"head.bob; not equivalent to a weave"},
    {"block":"dodge.sway_slip_vs_jab_v1","status":"spec only; kept reference candidate","substitute":"head.slip_L or head.slip_R only after swept-clearance proof"},
    {"block":"react.roll_with_punch_v1","status":"spec only; kept reference candidate","substitute":"golden straight-hit response; not a certified roll"},
    {"block":"face.reaction.straight","status":"exists within golden jabs; standalone and downed dispatch unverified","substitute":"retain golden receiver response; downed adaptation remains unsupported until checked"},
    {"block":"kick.front_push_v1","status":"spec only","substitute":null},
    {"block":"react.driven_back_v1","status":"missing reusable block; proposed ID","substitute":"existing scene scenery-crash path requires extraction and cross-body validation"},
    {"block":"environment.rock_fracture_v1","status":"engine fracture system exists in accepted r7; proposed dispatch ID","substitute":"bind existing prefractured rock and single FX event clock"},
    {"block":"react.stagger_recover_v1","status":"missing standalone block; proposed ID","substitute":"golden straight response plus locomotion.walk_v1 recovery; limited substitute"},
    {"block":"punch.rear_uppercut_v1","status":"spec only for rebuilt version; prototype pending","substitute":"golden rear jab cannot satisfy upward launch"},
    {"block":"face.reaction.uppercut","status":"spec only; provisional","substitute":null},
    {"block":"react.knockdown_airborne_back_v1","status":"missing reusable block; proposed ID; v59 reference pending","substitute":"earlier scene knockdown is extraction evidence only, not a verified equivalent"},
    {"block":"posture.downed_supine_v1","status":"missing sustained library posture; proposed ID","substitute":"existing fallen scene pose requires extraction and support validation"},
    {"block":"posture.crouch_v1","status":"spec only; implementation unverified","substitute":"existing crouched scene pose only as labelled diagnostic"},
    {"block":"punch.crouch_down","status":"spec only; measured candidate with accepted reference movement","substitute":null}
  ]
}
```

The authored plan is complete. Production execution remains dependent on the explicitly missing and unverified components; none should receive a PASS from this beat sheet alone.
