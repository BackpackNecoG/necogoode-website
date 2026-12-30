— ChatGPT · 2026-12-30T04:08:59.790Z

**Round 11 / v21 — close-rock break rules**

Use **`r7_close_rock.png` (Image 1)**. Preserve the accepted r7 camera, standing silhouette and painted palette. Its large vertical lobes provide useful primary fracture boundaries; the fine surface striations should not each become separate fragments. Image 6 is the accepted painted style reference, not a replacement composition.

The canyon video evidence is **sampled frames**: Images 12–15 show flash, outlined fragments and dust, but cannot establish exact holds or velocities. The following numbers are proposed engine settings, not measurements of DBS footage.

**Scale convention:** let **H** be the boulder’s original world-space height. Speeds below assume **H = 3 m**; multiply every linear speed by **H / 3 m** for other sizes. Keep durations and angular speeds unchanged.

### 1. Drawings and holds — animation director / FX

| Phase | Drawings at 24 fps | Hold | Rule and reason |
|---|---|---|---|
| Impact | f0 | f0–1: 2 frames | One flash drawing, one flash event; establishes a single contact accent. |
| Crack growth | f2, f4, f6 | 2 frames each | Reveal approximately 35%, 70%, then 100% of the final crack paths; delayed separation gives the impact weight. |
| Primary separation | f8, f10, f12 | 2 frames each | Three readable arrangements of the same chunks; preserve identity instead of producing an immediate gravel cloud. |
| Secondary breakup | f14, f16 | 2 frames each | Shed small pieces in two pulses while retaining the primary silhouettes. |

Through **f7**, all rock geometry remains stationary: **0 cm translation, 0° rotation**. Author one trunk with **3 branches**, terminating at authored fracture boundaries. Reveal those same paths progressively; do not regenerate cracks between drawings.

### 2. Primary chunks — set asset / layout

Use **5 primary chunks**, with volume shares **32%, 25%, 18%, 15%, 10%** of the original rock. The largest three therefore retain **75%** of its volume. These are volume targets, not screen-area measurements.

Reason: a few unequal masses preserve the lobed boulder’s identity during a DBS-style destruction accent.

Choose the travel axis from the engine’s incoming impact vector. Every primary launch vector stays within **±25°** of that axis: maximum angular spread **50°**, below the requested 60° ceiling. Choose the camera generally so the axis projects clearly across the screen; do not redirect fragments separately for individual shots.

### 3. Travel and spin — engine / UE technical artist

| Phase | Translation speed, H = 3 m | Spin magnitude | Reason |
|---|---:|---:|---|
| f0–7 | 0 m/s | 0 rad/s | Separates crack recognition from movement. |
| f8–13, primary chunks | 2.4–3.6 m/s | 0.3–0.7 rad/s | Moves approximately 0.20–0.30 m per drawing, with only 1.4–3.3° rotation; shapes remain identifiable. |
| f14–17, surviving primary chunks | 2.0–3.0 m/s | 0.4–0.9 rad/s | Maintains directional momentum while allowing the secondary accent to lead. |
| f14 onward, secondary pieces | 4.0–6.0 m/s | 1.5–3.0 rad/s | Faster small fragments distinguish breakup from the heavier travelling masses. |

Evaluate physics between drawing boundaries, but display constant transforms for each two-frame exposure. Validate collisions throughout the underlying trajectories **and** on every held drawing: **zero chunk–fighter penetration and zero visible fragment interpenetration**. Use constrained launch velocities and collision resolution rather than unconstrained radial Chaos impulses.

### 4. Secondary pieces — FX / set asset

Each primary chunk sheds **6 pieces: 3 at f14 and 3 at f16**, giving **30 secondary pieces total**. Detach them from the **leading 25% of the chunk**, measured along its travel axis. Their launch directions remain within the same **±25° cone**.

Each parent loses **8–12% of its own volume total** across both pulses. Remove that volume from the parent mesh when the children appear; never duplicate intact parents beneath debris.

Reason: leading-edge shedding communicates continuing force without dissolving every large shape simultaneously.

### 5. Ground dust ring — FX

Start one **ground-hugging dust ring at f14**, distinct from any contact shockwave already belonging to the impact event.

- **Height:** target **0.08H**, hard cap **0.15H**—0.24 m target and 0.45 m cap for H = 3 m. This preserves the chunk silhouettes above it.
- **Radial expansion:** **1.2–1.8 m/s**, stepped on 2s. Use at least **6 authored silhouette variants**, distributed around a ground-plane annulus, to avoid a uniform smoke doughnut.
- **Fade:** hold peak opacity through f17; from **f18**, reduce opacity by **0.10 of peak per drawing**, reaching zero at **f36**. Also constrain the loss of rendered dust coverage to **≤15% of peak coverage per drawing**, including the final removal; opacity alone does not prove that coverage test passes.

Author fracture meshes, interior paint, crack masks and dust silhouettes once. Drive activation, transforms and material states from one impact clock in UE 5.8. Keep ink restricted to flying debris, preserving the accepted standing-scenery treatment. No rendered-frame painting or per-shot corrections are required.

**FINAL**
