# P26 strawman: CONNECTABILITY score (NOT a law). interactions, 2026-12-31

Owner idea (via strategy): per frame, every pair gets "can A's move reach B in time". A strike reads it as threat; hug/kiss read it as "can it connect".

**Status:** a proposal only; nothing is built.
**Hard boundary:** the score NEVER gates, places or resolves anything. The one contact flag (engine law 2) stays the only thing that resolves an interaction.

## 1. Registry: an optional field per type (interaction_types.json)
```json
"connect_envelope": {
  "reach_part": "hand",            // part_sizes.json / guard_contact part names
  "reach_frac_H": [0.25, 0.55],    // the reach band as a fraction of the actor's height H (body-scaled: law 1, no per-character numbers)
  "window_f": 8,                   // frames the move needs from start to contact
  "closing_mps_max": 3.0,          // how fast the actor can close the gap during the window (step / lunge)
  "needs_facing_deg": 90           // optional: B must be within this cone of A's facing
}
```
- A type with no envelope gets no score (absent ≠ 0).
- The numbers are placeholders for the reviewers and are measured later from the move library (the L-layer reach data).

## 2. Powers: grants.json multipliers, never per type
```json
"dash":     {"connect": {"closing_mps_max": 2.0}},
"stretchy": {"connect": {"reach_frac_H": 1.6}}
```

## 3. Per-frame pair row (world-state's pair board; the owner is world-state)
```json
{"f": 120, "a": "D", "b": "S", "type": "hit", "gap_m": 1.10, "reach_m": 0.98, "closing_mps": 3.0,
 "t_to_contact_f": 6, "score": 0.87, "facing_ok": true}
```
- `reach_m` = reach_frac_H[1] × H_a (× power multiplier).
- `score = clamp((reach_m + closing_mps × window_f / fps − gap_m) / reach_m, 0, 1)`, and 0 if `facing_ok` is false.
- `t_to_contact_f` = the frames to close (gap − reach) at closing_mps (0 if already in reach).

## 4. Consumers (all read-only)
- Sheet validator (V29-style): WARN when a scripted strike's score at its start frame is < 0.5, meaning "this can't connect in time: add an approach" (the range-then-approach rule).
- Camera and staging: threat as a tension cue. Drama: "can the hug connect".
- Never: auto-placing a move, auto-resolving a hit, or changing a block's outcome.

## 5. Canaries (when built)
- A pair 5 H apart with no dash power → score 0.
- The same pair with dash ×2 → score > 0 only if closing × window covers the gap.
- Facing away with needs_facing_deg → 0.
- A type with no envelope → no row (not 0).
