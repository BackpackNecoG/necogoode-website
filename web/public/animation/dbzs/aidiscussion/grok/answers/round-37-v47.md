— Grok 2026-12-31T03:52:02Z

# Round 37 (v47) — STEP 4 Baseline Gate Round (Plan + Pre-Mortem)

Full deliverables:
- Plan & Pre-Mortem: `grok/process/baseline_v47.md`
- Structured JSON: `grok/process/baseline_v47.json`

Locked items respected (Dark v1.7e 1.777 m, zero AI in rendering, one stamped engine with no per-pair tuning). Guardrail noted: Dark and Shadow are twin sisters; none of the 6 baseline actions is romantic, and in any sweep including romantic actions (e.g., Ren x Hana kiss), the twins pairing is exercised only on non-romantic actions.

## Key Findings & Summary

1. **Why height scaling alone fails (from verified baseline data):** UE Manny (`1.81 m`) is only 1.9% taller than Dark (`1.777 m`), yet his arm reach (`0.645 m`) is **34.4% longer** than Dark's (`0.480 m`). Meanwhile VRoid E's full arm (`0.418 m`) is shorter than the vertical gap from her standing shoulder to Dark's standing face (`~51 cm`). Exact standing `shZ`, `headBaseZ`, `shW`, `chestD`, and `legL` for Manny and E were not exported in `BASELINE_20261230.md`, so runtime formulas read `attributes.json` / rest JSON directly, and illustrative examples are flagged as estimates.
2. **The ONE Shared Change Set (ranked):**
   - **(1) Contact-Anchored Two-Body Stance & Reach-Feasibility Solver:** solves contact frame first from measured `R_i`, `shZ_i`, and `d_min_body`; applies taller-body stance drop + ordered `target_fallback` when `|dz| > 0.78*R_eff`; anchors mutual strikes to `min(h_A, h_B)` while the longer-armed fighter absorbs slack via reduced forward lean and wider power elbow (`135–162°`).
   - **(2) Single-Truth FK Pipeline + `JOINTS-FK-01` (`<=0.5 cm`):** fixes `fast_action_on_ones` stored-joint drift so physics checks read rendered FK.
   - **(3) Event-Anchored Timing, `marks` Persistence & Foot-Lock IK:** writes end `marks` back, keys f0 stands (fixes high-five r1 crash), schedules steps backwards from `legL_shorter` (`>=6 f` settle), locks planted feet (`<=0.15 m/s`), and gates reactions strictly on measured contact (`contact + 1..2 f`).
   - **(4) Clearance-Maximizing Swivel Pole Solver + Collision-Aware `target_fallback`:** eliminates hug forearm-in-chest (`10.4 cm`), arm-in-head (`9.1 cm`), self-torso (`3.8 cm`), and pat chin (`4.7 cm`) / `ARM-ELEV` (`108.8°`).
   - **(5) Dedicated `walk_side_by_side` Component & `LIB_RATIO_RULES=1` by Default:** parallel lanes `0.5*(shW_A+shW_B)+0.25 m`, shared speed `min(1.35*legL_i)`, planted 2-step turn, drop hardcoded `style_anime` absolute metres, unlock parametric variants.
   - **(6) Unified Action-Template Schema & Hand-Shape Layer:** evaluated at render-default shape keys.
3. **Top Pre-Mortem Risks:** extreme proportion ratios collapsing `d_pelvis` below chest clearance; missing/misaligned sockets at render-default shape keys; downstream stages reintroducing FK drift; frozen `build_base_humanoid.py` blocking parametric sweeps; garment/hair volume clipping; cube-scaled mass under-weighing short bodies (`31.4 kg` Hana).
4. **Core-Goal Alignment & Critique:** All 6 actions are **GENERAL-UNPROVEN** until the cross-body + parametric sweep passes under one release stamp. Critiqued Grok's own v41 (twins-tailored clip 4m numbers) & v39–v40 (absolute mm), ChatGPT's v40 (absolute Darkness coords) & v46 (prose-only without unequal-reach math + "Ren x Dark" casting slip), move-gen's 4 boundary gaps, and engine-lead's off-by-default ratio rules / frozen variant builder.

**Decision for Neco:** Confirm whether unequal-height mutual strikes (e.g., 1.41 m VRoid E vs 1.78 m Dark) should prefer (a) taller fighter crouching deeper + shorter fighter targeting `sternum` via `target_fallback` (recommended, physically honest), or (b) scripting an upward jump/leap strike for the shorter fighter; and approve unlocking parametric body variants (`build_base_humanoid.py`) before STEP 4 sign-off.

FINAL
