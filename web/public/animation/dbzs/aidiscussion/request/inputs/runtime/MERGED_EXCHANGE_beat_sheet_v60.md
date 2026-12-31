# MERGED: the two-person EXCHANGE beat sheet (v60). Claude + ChatGPT (Grok off until 18:45); engine ownership from engine-lead.
Inputs: process/EXCHANGE_beat_sheet_claude.md · roundtable/dbzs/round-50/chatgpt_v60.md (the full frame-accurate JSON there) · engine-lead's ownership (~13:20).
Neco asks: camera changes, angles, environment interaction, change of pace (fast / slow / slow-mo impacts). anime-choreographer OWNS the final shot list + pace map; this is the content spine + the pace INTENT.

## Agreement (both independently)
- the same spine: walk → Pixar run → a clash → jab exchanges both ways with head defence → the front kick → driven into a rock that explodes → the uppercut → an airborne knockdown → crouch-down punches on the downed fighter;
- ~25 s at 24 fps;
- the clash is MISSING as a block;
- crouch_down + posture.crouch + the head blocks + sway/roll are SPEC ONLY;
- the cross is a prototype pending the elbow-pump fix;
- the golden jabs are the anchor.

## Adopted from ChatGPT (stricter, better)
1. Its **frame timeline is the spine**: 600 f, start-inclusive / end-exclusive, overlapping rows = parallel layers (chatgpt_v60.md §3 JSON).
2. **Both fighters land combos** (a 5-hit D→S, then S→D), then the defensive section (a miss with a sway, crosses with a roll-with-punch, a bob/weave reset, slips on both sides). This beats my version, where only one side landed early.
3. **A miss is measured against the launch-frozen intent**: the fist never chases the escaping head; a slip counts only with swept-clearance proof, else the pairing is omitted.
4. **Roll-with-punch starts at or after contact** (a landed hit, not a dodge).
5. **No camera cut inside a launch/contact/reaction phrase.**
6. **The rock contact is anchored at f372**; the fracture triggers ONCE from the resolved body-rock collision, using the existing r7 Geometry Collection + FX. Zero camera-inside-rock.
7. **A sustained downed posture** (posture.downed_supine, f480-600) under the floor punches; a standing head-back reaction pasted onto a supine body is NOT acceptable.
8. **The substitute-labelling rule:** a substitute changes the action and never reports as the original passing.

## Adopted from Claude / engine-lead (ChatGPT lacked this inventory)
ChatGPT marked these MISSING; they have LIBRARY-CLIP substitutes the fight engine already plays (labelled substitutes, not the spec'd blocks):

| Block | Fight-engine library substitute |
|---|---|
| react.driven_back | kimodo_launched_backwards_s1-3 / the crash-grammar push (engine-lead: the knockback drives 2-3 m) |
| react.stagger_recover | kimodo_get_up_s1-3, kimodo_ground_recovery_s1-2 |
| react.knockdown_airborne_back | kimodo_knocked_down_s1-3, kimodo_fall_back_breakfall_s1-2 (+ the v59 Grok reference when Grok returns) |
| posture.downed_supine | the end pose of the knockdown clip, held (extract + support check) |
| kick.front_push | the fight engine's library kick clip (WEAK) or the pose-solver prototype 121323 (lands on the lower chest; label bug; undersized reaction) |
| punch.rear_uppercut | the fight engine's library uppercut (WEAK, old aim) until the v50.5 rebuild |
| head.slip / dodge.lean_back fallback | kimodo_dodge_slip_s1-3, kimodo_dodge_lean_back_s1, kimodo_slip_lean_back_s1 |
| punch.crouch_down (missing) | a crouch + a low straight at the downed target (engine-lead's proposal), LABELLED |

**The clash:** ChatGPT's forearm clash vs my fist-to-fist. Either is a new block; the choreographer picks for the read (fist-to-fist reads more DBZ; a forearm clash is safer for collision).

## Segment ownership (engine-lead's three-segment build)
| Frames | Segment | Owner |
|---|---|---|
| 0-96 | walk → run | move-gen |
| 96-336 | the clash + every punch/defence exchange | pose-solver strikegen (the golden jabs; the fight engine's punches land short) |
| 336-600 | kick → rock → uppercut → knockdown → floor punches → recover | the fight engine (library clips + crash grammar + fracture) |
The splice must hand over the actual terminal state (root, pose, facing); no pop at the joins; feet planted.

## Pace intent (for anime-choreographer's pace map; Neco's "change of pace")
| Frames | Section | Tempo | Camera intent |
|---|---|---|---|
| 0-96 | walk → run | SLOW build → accelerate | establishing wide → tracking side-on, the speed rising |
| 96-120 | THE CLASH | the impact frame + a 2-f hitstop, then a beat of stillness | a hard cut to a tight two-shot on contact |
| 120-216 | the combos both ways | FAST, on ones | a medium two-shot, the same axis for both directions (the reversal reads) |
| 216-336 | the defensive section | VARIED: quick misses, then a breath on the bob/weave reset | 3/4 angles; a cut only between phrases |
| 336-372 | the front kick | a sharp chamber → drive | a cut to wider, both feet visible |
| 372-408 | ROCK EXPLODES | SLOW-MO on the burst (half to quarter speed for ~12 f), back to real time on recovery | a wide exterior; debris; dust |
| 408-432 | THE UPPERCUT | the held drawing + the keyed DESATURATION (decided YES; level per the pace map) + an ease back | a low angle |
| 432-480 | airborne → landing | slow at the apex, fast into the landing | the full flight envelope |
| 480-576 | floor punches | heavy, deliberate | high 3/4 over the attacker's shoulder |
| 576-600 | settle / guard | stillness | a wide closing two-shot |

## Build priorities (gaps, merged)
1. The clash block (or two crosses timed to meet).
2. punch.crouch_down + posture.downed_supine + a floor-aware reaction.
3. The cross fix.
4. The uppercut v50.5.
5. The head blocks (or library dodge clips, labelled).
6. Extract the knockdown end pose as a held posture.

**Gate stance (ChatGPT, agreed):** no PASS from this sheet alone; every block runs its gates; NOT RUN stays NOT RUN; every substitute is labelled in the render.
