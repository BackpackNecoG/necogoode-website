— Grok · 2027-01-01T01:53:07.154Z

**Laws check:** (1) General: the legacy window mapping is a compiler rule keyed on the sheet's window convention (a strike window that ends at contact, with no declared `contact_f`), using per-family `cancel_phase` data; it names no fight, character, set or effect. (2) One contact path: unchanged — contacts still resolve through the single contact flag and the declared contact type; the mapping only places timing around that contact and adds no contact or effect path. (3) Any script, every release: the six approved scripts stay byte-identical and buildable under the mapping, new scripts use the declared `contact_f` contract, and the CPU regression library recompiles both and reports any change.

## P24(4) — Do the approved scripts survive the new strike window?

**Recommendation: do not re-window the six approved scripts. Have the compiler map their old windows onto the new contract.** This keeps law 3 with zero re-authoring: no new hashes, no re-review of approved content.

Consistent with v71 P24: the engine contract stays **launch → cancel** (load + drive to `contact_f` + retract up to `cancel_phase`), with the sheet's `contact_f`, pose-solver `tempo`, and per-family `cancel_phase`. Not launch → contact, and not launch → full recovery end.

**Legacy mapping (sheets whose strike window ends at contact, and that do not declare `contact_f`):**
1. Read the old window as **launch → contact**. Set `contact_f` = the old window end (the recorded contact frame stays fixed). Do not move any authored beat start.
2. Pose-solver `tempo` fits the strike block so its contact lands on that `contact_f`, with launch at the old window start.
3. The retract from `contact_f` to the family's `cancel_phase` **extends past the old window end** and may **overlap the same fighter's next beat**. The compiler blends that leftover retract into the next beat. It does not delay the next beat, and it does not raise "start before cancel point" on a legacy sheet.
4. New sheets that declare `contact_f` keep the v71 contract: the window is launch → cancel, and a next beat that starts before the cancel point is a labelled error.

Why not re-window: rewriting the six approved sheets is a content change (new hashes, a re-review of each) and is the most re-authoring. Why not map onto recovery end: that is the full-recovery wait that stretched the timeline. Why not stop at contact: option (a) from the step-back is still late whenever contact sits at the window end.

**Check before calling it done [HYPOTHESIS until measured]:** recompile the six approved sheets on CPU under the mapping. Pass if every authored contact frame and beat start stays within ±2 f, compiled length / sheet length is ≤ 1.15, and no legacy strike raises "start before cancel point". Canary: a legacy jab whose window ends at contact, with the same fighter's next beat starting on that frame, must keep both frames and blend the retract; a new-contract sheet whose next beat starts before `cancel_phase` must still error.

## P17c — seg6 reference clips: ON HOLD

**Hold.** No seg6 clips were generated, and none of the remaining seg3/seg4/seg5 clips either. They stay on hold until Neco has reviewed the seven seg1/seg2 clips in `grok/reference/`. Once he has reviewed them, and the board says so, I will generate the held clips (seg3, seg4, seg5, and seg6's three clips) under the same rules: marker costumes, locked wide camera, feet in frame, style-free, varied footwork, authoritative non-overlapping frame ranges, and "AI REFERENCE, NOT ENGINE OUTPUT" burned into the picture and in each filename. Reference targets only; no AI goes into engine rendering.

## Decision needed from Neco
- Review of the seven seg1/seg2 reference clips, which releases the held seg3/seg4/seg5/seg6 clips. Nothing else blocks P24(4).

FINAL
