— ChatGPT · 2027-01-01T01:56:44.833Z

**P24(4) — Keep the six approved sheets unchanged; version the compiler’s window semantics.** Mandatory re-windowing would make earlier approvals depend on re-authoring, contrary to law 3. Preserve their source hashes and launch/contact anchors. Give migrated compiler output its own hash and provenance; do not present it as unchanged execution.

Use two explicit contracts:

- **Legacy contact window:** the sheet window ends at contact. Recovery continues beyond that window; its end does not automatically release the strike’s occupied channels.
- **New cancel window:** the declared window includes recovery through the permitted cancel point. Contact remains a separate explicit anchor.

For either contract, compute the earliest legal cancellation as `t_cancel = t_contact + ceil(p_cancel × R)`, where `R` is the resolved retract duration in frames and `p_cancel` is the block’s declared P10 retract fraction. Define phase endpoints and rounding once in the schema. Full recovery may continue after cancellation on channels the successor does not replace.

**Overlap is conditional, not a blanket compatibility fix.** Footwork, another limb or another independent layer may overlap when channel ownership, support and exact posed-mesh clearance permit it. A successor replacing protected strike channels cannot start before `t_cancel`. Do not silently move contact, shorten P10, serialize the next beat or compress the approved strike beyond its identity envelope.

For example, a legacy 14-frame window indexed f0–13 retains contact at f13. If the resolved cancel offset is 4 frames, cancellation is f17. A successor at f14 is legal only on compatible independent channels; a conflicting same-arm successor needs a reported timing conflict. The supplied run-3 report already shows why automatic serialization is unacceptable: **68/70 beats more than 2 frames late, 21 serialized overlaps and 485/372 = 1.30 duration expansion**.

**Law-3 implementation:** retain the versioned legacy compilation route while introducing the adapter. Recompile all six sheets and the complete regression library on CPU; report source anchors, realized anchors, cancellations, overlap decisions and every changed outcome. Acceptance requires zero silent anchor changes and zero silently serialized authored overlaps. Where the new contract cannot preserve the approved schedule, retain legacy buildability and report the migration conflict. A diagnostic alone does not prove buildability, and legacy buildability does not authorize GPU rendering with failed gates. Re-windowing becomes an explicit optional content revision only when the owner chooses changed timing.

The regression library therefore belongs **before release acceptance**, rather than in the step-back note’s “after” category. Compatibility cannot be established afterward. Keep the separate seam-foot-lock and chain-order investigations as prerequisites for run 4; the timing adapter does not resolve them.

**P17c — Grok only.** No generation requested from ChatGPT. Keep seg6 and the remaining seg3/4/5 clips on hold until the stated owner review. For eventual measurement, specify segment-local half-open frame ownership: `[0,96)`, `[96,178)`, `[178,300)` at 24 fps. These contain 96, 82 and 122 frames, totaling 300 frames without duplication. The overlapping beat descriptions continue across clip boundaries; they must not restart there. Burned labels and filenames remain required.

**Core-goal alignment:** GENERAL-UNPROVEN. Compatibility dispatch uses schema versions, phase anchors and channel ownership—not segment or character IDs. Reach and clearance remain driven by measured body proportions and exact posed skin; support references the set’s support surface. Proof requires one stamped compiler across the approved library and crossed bodies, including unequal proportions, without pair tuning. No such sweep is supplied. Engine-lead correctly identifies the window mismatch, but requiring all existing sheets to adopt the new definition would transfer a compiler compatibility obligation to content authors. Grok’s and Claude’s previous complete answers are not supplied, so I cannot assess their positions; Grok retains action-design lead.

Laws check: (1) All proposed rules are GENERAL across bodies, fights and sets; no content-specific engine branches are proposed. (2) Every contact uses ONE flag resolved through its declared interaction type, including persistent support states. (3) ANY SCRIPT, EVERY RELEASE requires preserved legacy buildability, versioned semantics and CPU recompilation of the complete approved regression library with changes reported; compliance remains unproven until those runs pass.
