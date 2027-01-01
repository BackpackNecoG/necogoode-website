# One contact, one impulse: proposal (interactions, 2026-12-31)

For: the action orchestrator and the roundtable (validator / schema). Engine-lead owns the `block_registry` outcomes.

**Status: PROPOSAL, no code changed.** Not blocking: seg3 is approved with this gap labelled.

## The gap (seg3 review f7f67271)

- S's push kick `s_wk` is **blocked** by D, yet `react.launch_v1` drives D about 7 m through the wall.
- At f124, `s_kk1` is blocked, then `d_slide1` moves D 1.0 m.

The strike's contact can only declare `land | miss | block | clash | parry`. Nothing in the contact carries the momentum it delivers, so the launch and the slide **place themselves**. That breaks law 2: effects never place themselves.

## (a) Resolution: one primary type + an impulse, and the consequence is derived

No compound types. A resolved contact event (`goode-interaction-resolved/2`) keeps exactly ONE registry type (`hit` / `block` / `clash` / …) and gains two fields:

```
impulse:     {j_ns, dir:[x,y,z], from: primary.owner, to: secondary.owner, model, inputs:{m_eff_kg, v_mps, strength_level, transfer}}
consequence: {type: none | push | knock_down | launch, dv_mps, params:{…}, decided_by: "impulse" | "sheet"}
```

### The impulse comes from the strike's data and the bodies (law 1)

```
j_ns = m_eff(effector) × v_close × sqrt(S(strength)) × transfer[type]
```

| Input | Source | Today's value |
|---|---|---|
| `m_eff` | de Leva segment masses × coupling (`fracture.effective_mass`, `materials_physical` strikers) | foot 9.3 kg, knee 13.5 kg, fist 2.6 kg (73 kg reference body) |
| `v_close` | the contact's measured closing speed (`goode-contact/1` `rel_vel`); the striker default only as a fallback | |
| `S` | the attacker's strength level → `materials_physical.strength_energy_multiplier`. Energy scales by S, so momentum scales by √S | level 3 (human) = ×1, level 5 = ×10, level 7 = ×1000 |
| `transfer` | a per-type registry field | hit 1.0; block 1.0 (a guard stops the damage, not the momentum); parry 0.3 (deflected); clash by the momentum balance; miss 0 |
| `push_gain` | a per-strike field: how much of the strike is a shove rather than a snap | push kick 1.0, jab 0.2 |

### The consequence is picked by the defender's Δv

`Δv = j_ns / m_body(defender)`, with `m_body` from char-attributes (de Leva, the body's own mass). Bands live in the law file:

| Δv | Consequence |
|---|---|
| below `v_absorb` (~0.8 m/s) | `none` (absorbed) |
| below `v_slide` (~2.5 m/s) | `push`: a slide d = Δv² / (2 μ g), μ from the floor material |
| below `v_launch` (~4 m/s) | `knock_down` |
| at or above `v_launch` | `launch`: v0 = Δv, angle from dir and the strike's line class |

These bands are data. The numbers shown are starting points to be set with physics-check.

### Worked example: is seg3 physically consistent?

S's push kick on Shadow (about 55 kg):
- A human (S level 3, ×1) gives j ≈ 9.3 × 12 = 112 N·s, so **Δv ≈ 2.0 m/s → push, a slide of about 0.34 m**. The 1.0 m `d_slide1` at f124 is then ~3× too far for a human, which a level above 3 explains.
- The wall launch (15.3 m/s into the wall, `land_past_m` 3.0) needs j ≈ 840 N·s, so √S ≈ 7.5, S ≈ 56, i.e. **strength level ≈ 5.9** on the table.

Both beats become consistent once the fighters' strength comes from their character data. Nothing is set per scene.

## (b) Registry rows that change

### `interactions/interaction_types.json` (mine)
- `push`, `launch` and `knock_down` become family `consequence`, with `"from": "impulse"`. Detectors never emit them as the contact type; they only appear as `consequence.type`. A sheet still names them, as the intended consequence.
- Each contact type gains a `transfer` factor.

### Strike specs / `block_registry` rows (engine-lead)
- The allowed contact outcomes stay `land | miss | block | clash | (parry parked)`.
- Each strike gains `delivers_impulse: true`, `push_gain` and `line_class`, so the registry knows a push kick shoves and a jab snaps.

### Sheet grammar (roundtable, V29)
- `interaction: {type: block, …, consequence?: {type: launch, land_at? | distance_m?}}`. The consequence is intent only; the impulse decides (see below).

### Law file (physics-check)
- The Δv bands (`v_absorb`, `v_slide`, `v_launch`) and μ per floor material, or a pointer to the materials library.

## (c) Reactions are driven from the contact, not free

`react.launch_v1`, `react.knock_down_v1` and `move.slide_back_v1` take `from_contact_event`. They read that event's `impulse` and `consequence`:
- **launch:** v0 = Δv along `dir` (the launch block already accepts a projectile state: start speed from `start_state.vz` + drift, or vx / vz).
- **slide:** d = Δv² / (2 μ g).
- **knock_down:** from Δv.

The sheet's `land_at` / `distance_m` / `consequence` become the **intent**, checked against the impulse.

### Mismatch rule (the same one as hit / miss)

If the sheet's consequence can't follow from the impulse (e.g. "launch 7 m" from a human push kick), it is **OUTCOME-MISMATCH**: a labelled FAIL showing both values (`j_ns` and `Δv` vs the asked distance), and the preview is still made.

Fixes are data only: raise the attacker's strength, or use a named power / exception (`grants.json`, e.g. `ki_push`). No reaction may move a body more than its contact's impulse allows.

### Canaries
- a launch with no `from_contact_event`;
- a consequence above the impulse's Δv band;
- an impulse from a `miss`;
- a blocked strike with `transfer` 0 that still moves the defender.

## Owners and order (when approved)

| Owner | Work |
|---|---|
| interactions | registry rows, impulse formula in `type_rules` (pure, with canaries), launch / slide reading `from_contact_event` |
| engine-lead | strike specs / `block_registry` fields; the compiler passes `from_contact_event` |
| physics-check | Δv bands + μ |
| roundtable | the sheet consequence field + the V29 mismatch check |
| char-attributes | body mass + strength per character |

## Audit: the approved segments (seg1 a34426, seg2 d0b63c65, seg3 f7f67271), read-only, 2026-12-31

**Bodies:** Dark and Shadow are 61.9 kg each (physics_check `profiles.body_params_for`, preset adult_f, 1.777 m).

**Effective masses:** de Leva via `fracture.py` strikers: a fist (arm chain) 1.99 kg, a foot (leg chain) 8.35 kg.

**Speeds:** the striker defaults (fist 9.1 m/s, foot 12.0 m/s). These are NOT the measured closing speeds from the compiled runs.

**Other inputs:** block transfer 1.0; a slide needs Δv = √(2 μ g d) with floor μ 0.6 (assumed); the wall launch needs the 15.3 m/s the wall block uses; the strength level is read backwards from `materials_physical.strength_energy_multiplier`. seg1 has no body-travel beats (its contact reactions are face reactions only).

| seg | beat | strike | outcome | m_eff kg | v m/s | J N·s | Δv human m/s | human consequence | sheet asks | Δv needed m/s | strength level needed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| seg2 | s_drv1 | D lead hook | land | 1.99 | 9.1 | 18.1 | 0.29 | absorbed (none) | slide 0.20 m | 1.53 | 5.4 (energy x27.5) |
| seg2 | d_drv1 | S rear uppercut | land | 1.99 | 9.1 | 18.1 | 0.29 | absorbed (none) | slide 0.20 m | 1.53 | 5.4 (energy x27.5) |
| seg2 | d_reel | S cross (double counter) | land | 1.99 | 9.1 | 18.1 | 0.29 | absorbed (none) | slide 0.45 m | 2.30 | 5.8 (energy x61.9) |
| seg2 | s_reel | D cross (double counter) | land | 1.99 | 9.1 | 18.1 | 0.29 | absorbed (none) | slide 0.45 m | 2.30 | 5.8 (energy x61.9) |
| seg3 | d_drv1 | S rear cross | land | 1.99 | 9.1 | 18.1 | 0.29 | absorbed (none) | slide 0.30 m | 1.88 | 5.6 (energy x41.3) |
| seg3 | d_slide1 | S front push kick (s_kk1) | block | 8.35 | 12.0 | 100.2 | 1.62 | push: slide 0.22 m | slide 1.00 m | 3.43 | 4.3 (energy x4.5) |
| seg3 | d_drv2 | S lead hook | land | 1.99 | 9.1 | 18.1 | 0.29 | absorbed (none) | slide 0.30 m | 1.88 | 5.6 (energy x41.3) |
| seg3 | d_slide2 | S rear cross | block | 1.99 | 9.1 | 18.1 | 0.29 | absorbed (none) | slide 0.40 m | 2.17 | 5.7 (energy x55.0) |
| seg3 | d_launch | S front push kick (s_wk) | block | 8.35 | 12.0 | 100.2 | 1.62 | push: slide 0.22 m | launch ~7 m through the wall (15.3 m/s) | 15.30 | 6.0 (energy x89.3) |

### What it shows

- **Human strength (level 3) moves no one in this story.** A punch gives Δv 0.29 m/s, which is absorbed. A push kick gives 1.62 m/s, a slide of about 0.22 m.
- **One consistent level covers every beat.** Every travel beat needs strength level **≈ 5.4–6.0** (energy ×27–89): the drives and reels 5.4–5.8, the blocked cross slide 5.7, the wall launch 6.0. The 1.0 m blocked push kick needs only ≈ 4.3. So the approved story implies DBZ-scale fighters at about level 6: a single character value, not per-beat patches.
- **Caveat.** A 0.2–0.45 m 'drive' can also be the defender's own recoil step (voluntary footwork), not a body moved by the impulse. The proposal should let the sheet name that (a step owned by the defender) separately from a push.
- **Caveat.** The speeds are striker defaults. The measured closing speeds from the compiled runs could shift each level by roughly ±0.3.

## P19 review outcome (v71, round 59: MERGED_v71_round59.md), 2026-12-31

Both reviewers APPROVE the architecture:
- one contact type;
- a derived consequence family;
- `from_contact_event` reactions;
- a sheet WARN vs a compile OUTCOME-MISMATCH;
- the push striker row as data;
- strength = a per-character level AND named power grants;
- block transfer 1.0 by default, with an optional braced 0.75–0.85.

**The Δv bands stay HYPOTHESIS.** Required corrections, accepted, before the bands bite:
1. **Launch criteria.** A LAUNCH needs loss of support plus an airborne initial state, not just Δv ≥ 4 m/s. Consequence selection must use direction, support, the CoM and angular impulse.
2. **No double-counting strength.** If strength already raised the measured closing speed, √S on top needs its own energy model.
3. **My audit's "one consistent strength level" is CORRECTED.** The energy multipliers are 27.5–61.9 (punches) vs 89.3 (the wall), a 3.25× spread (about 0.5 level). It is to be tested with ONE forward simulation on one stamped character profile.
4. **"Absorbed" is not lost momentum.** The momentum goes through the supports. The slide formula applies only once sliding starts (static friction first).
5. **Pay for the break first.** seg3's launch must pay for the wall break before the landing. seg5's apex 1.6 m must state its height reference (≈ 5.6 m/s vertical if it is above the takeoff CoM).

**Landed (data only, no behaviour change), 2026-12-31:**
- `interaction_types.json` v2.2:
  - `push` / `launch` / `knock_down` are family `consequence` (`from: impulse`);
  - contact types carry `transfer` (block 1.0, `transfer_braced` 0.75–0.85, parry 0.3, miss 0).
- `materials_physical.json`:
  - striker `push` (whole leg + 20 % trunk, 5 m/s default).
  - Measured: 20.8 kg on the 73 kg reference body (≈ 17.7 kg on a 62 kg body), above the 15 kg estimate because the trunk share adds more.
- `type_rules`:
  - a consequence event must name `from_contact_event`; being emitted as a contact's own type is a FAIL;
  - canaries for both.

**Interim:** until the compiler wires `from_contact_event` into `react.stagger_recover_v1` / `react.launch_v1`, their consequence events may carry no source. judge_event would FAIL them, so the engine must not gate on it until P1.

## P19 build (one pass), 2026-12-31: contact_law/impulse.py + consumers

- **The resolver** (`resolve_impulse`):
  - J = m_eff × v_close × √S × transfer.
  - √S is skipped when v_source = "strength_scaled" (correction 2).
  - Masses come from each body (physics_check body_params_for).
  - Every threshold is in runtime_rock_crash.json "impulse", labelled HYPOTHESIS.
- **Consequence order**, by physics:
  - launch ONLY on support loss (Δv_z ≥ √(2 g × 0.05 m): correction 1);
  - knock_down when the CoM speed is above the stepping capture (2.5 m/s);
  - slide when static friction is exceeded (J/τ > μs m g) and the residual slide is ≥ 2 cm;
  - stagger when the CoM speed is above the inverted-pendulum balance speed (travel = v²/(2 × 3 m/s²) stepping);
  - otherwise absorbed INTO the supports (correction 4).
- **Consumers:**
  - react.stagger_recover_v1 / react.launch_v1 / react.knock_down_v1 read params.consequence + from_contact_event;
  - the sheet's size is intent;
  - a disagreement is a FAIL `OUTCOME-MISMATCH` with both values;
  - a wrong block for the consequence also FAILs;
  - a consequence without a source FAILs.
  - Without a consequence, the explicit pre-P19 path is unchanged (regression 30/30 PASS).
- **Level 1 consumer sweep** (5 bodies, all 20 ordered pairs × 3 strikes): 44/60 PASS.
  - All 16 FAILs are physics-small launches (a level-6 uppercut gives 0.3–0.4 m), which the launch block's LAUNCH-RANGE-01 floor (0.5 m) refuses.
  - That is honest: such a hit is a short pop, not a shown launch. Whether a "pop" block is needed is a design call.
- **The audit re-run** (impulse_audit_seg1_3_v2.json), reported as a RANGE (correction 3):
  - The punch beats fit strength levels 4.15–5.85 each. The levels common to all of them collapse to **5.70 only** (a knife-edge, not a robust single level).
  - seg3 d_slide1 (a blocked push kick, 1.0 m slide): **fits NO level**. The push striker topples Dark (level ≥ 4.0) before the residual slide reaches 1 m. Either the sheet says knock_down, or a braced defender's capture is higher (data).
  - seg3 d_launch (a push kick through the wall): **fits NO level**. A horizontal push kick has no vertical Δv, so it can never launch under correction 1. The sheet needs a rising kick line or a knock_down/crash into the wall (which also matches correction 5: the wall is paid first).
