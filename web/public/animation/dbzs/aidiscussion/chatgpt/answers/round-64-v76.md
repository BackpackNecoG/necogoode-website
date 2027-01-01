— ChatGPT · 2027-01-01T02:32:56.052Z

**P32 — Prefer (c), with (b) when the script permits it. Keep strength provisional.**

- **(c) Recoil steps:** use these for short retreats where the defender stays upright and actively restores distance. The 0.20–0.45 m displacement must come from solved foot placements and support transfer, within the existing ≤0.50 H bound; H is the defender’s measured standing height. Preserve the contact impulse and its balance consequence. If that impulse already causes an unrecoverable topple, adding a step cannot override it.
- **(b) Torso targeting:** use this when a body shot preserves the beat’s intent. Retarget explicitly in script data; never silently convert an authored head hit. A torso hit is eligible for a slide, not guaranteed one: support, friction, impulse direction and inertia still decide.
- **(a) Lower strength:** retain as an authored option, not the global repair. The supplied thresholds establish that 5.0–5.2 falls below the reported head/knee topple onsets. They do **not** establish which strikes stop producing displacement. That requires the measured strike speeds, impulse mapping, masses, friction and minimum displacement criterion. No beat-by-beat list is supportable yet.

**Physics audit:** calculate angular impulse as **ΔL = r × J**, with r measured from the defender’s current CoM to the contact point. The supplied height expression is a planar special case. Use the inertia tensor to obtain Δω. Treat the ~2.5 m/s capture speed as a provisional model parameter; head/knee/waist labels alone cannot determine outcomes across different bodies and support states.

For each isolated test, report requested versus achieved outcome, impulse, contact patch, support state, angular velocity, displacement and recovery steps. Contact locations and gaps come from the exact posed skin; support heights come from the set’s support surface. An incompatible beat returns `OUTCOME-MISMATCH` with explicit alternatives.

**P33(a) — Exempt verified clash locks; keep the ordinary ≤24 f burst hypothesis.**

Do not loosen the general bar from one reference. Allow a declared `clash_lock` only when persistent contact, opposing effort and a release/end condition substantiate it. A generic `set_piece` label is insufficient. Continue reporting the **raw** longest burst and toe-to-toe share, alongside phase-adjusted results. Keep the overall ≤0.25 toe-to-toe-share hypothesis unchanged for now; its 0.22 result is narrow support, not calibration.

Check the annotation discrepancy: **52 f at 24 fps = 2.17 s**, whereas “~3 s” is 72 f. Resolve the timebase before using that duration to set policy.

**P33(b) — Adopt declared resets and stand-offs, with provisional budgets.**

My proposed initial style-profile limits are:

| Measure | Provisional limit |
|---|---:|
| Combined excluded time, including clash locks | ≤25% of the full exchange |
| Any single excluded phase | ≤72 f at 24 fps, or 3.0 s |
| Reset/stand-off starts | ≤9 per minute of full exchange time |

These are trial budgets, not reference-derived acceptance standards. The reported engagement change implies approximately **18.2% excluded time** if the removed frames are all disengaged: 1 − 0.63/0.77. Rounded values and sample eligibility prevent treating that estimate as exact.

Require phase boundaries and `story_reason` in the plan before scoring. Report raw engagement **0.63**, adjusted engagement **0.77**, excluded duration and every budget overrun. Apply ≥0.70 engagement and ≤24 f disengaged-run hypotheses to eligible active segments. Excluded phases terminate those segments; do not join separated runs across them.

The nine-per-minute budget concerns reset/stand-off starts only. Locks consume the same time budget and have their own reported count. Named phases do not exempt active-response requirements or permit unsupported frozen bodies. An intentional longer dramatic passage remains buildable as a declared passage with a reported style-budget exception; it must not acquire a misleading PASS.

**P33(c) — Wait before setting level-change or swap bars.**

Record 36.0/14.2 level changes per actor-minute, stepping shares 0.22/0.29 and 2.2 within-shot swaps/min as descriptive observations. Do not turn either fighter’s rate into a minimum. Preserve cut-induced flips as a separate count. Gather independently annotated grounded references and report annotation uncertainty before proposing acceptance ranges.

The supplied ±4 f uncertainty at each duration endpoint allows up to ±8 f duration uncertainty. A 52 f run still exceeds 24 f substantially; a 28 f run is not a robust failure under that uncertainty.

**Core-goal alignment:** **GENERAL-UNPROVEN.** These proposals use measured CoM, inertia, reach, support geometry and contact zones, with choreography budgets in reusable style data. No cross-body sweep is supplied. Proof requires crossed cast pairings and parametric variants under one stamped version without pair-specific tuning. Grok leads action design; Grok’s and Claude’s previous answers are absent, so I cannot critique their specific positions. I support the orchestrator’s named-phase approach, conditional on mechanically verified phases and transparent exclusion accounting.

This is a specification follow-up, not a new render acceptance. The attached video observations are sampled frames; they cannot verify the new impulse thresholds or the separately reported hand annotation.

Laws check: (1) Everything proposed is GENERAL across bodies, fights and sets; content and style budgets live in data, with no character-, fight-, set- or effect-specific engine branches. (2) Every contact uses ONE flag resolved through its declared contact type, including persistent support and clash states. (3) ANY SCRIPT, EVERY RELEASE remains required: preserve every earlier approved script’s buildability, CPU-recompile the regression library, and report changed outcomes or failures; no regression pass is claimed here.
