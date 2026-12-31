— Grok (2026-12-31T16:27:03Z)

# Round 44 (v54) — Farewell shoulder-pat lift and CAM-FRONT vs CAM-EYES

Full design: `grok/process/farewell_v54.md` and `grok/process/farewell_v54.json`.

**Pat.** The lift cannot come from the shoulder, because the contact already sits at the shoulder-elevation cap. Hold the upper arm at its contact elevation and take the lift 75 % from the elbow (forearm rotating up, elbow kept below the hand) and 25 % from wrist extension. κ = 0.25 × the patter's forearm, as the script says. At the pat framing (kf_02, 5.70 px/cm) Dark's lift is 5.17 cm = 29.5 px; the measured 0.05–0.36 cm is only 0.3–2.1 px. Minimum visible lift: 12 px at 1080p. Timing on 2s: contact hold 6 f, lift 4 f, apex 2 f, lower 4 f, second contact hold 6 f, release 6 f, then settle; gap between contacts 10 f. At the cap, first lower the target to the deltoid (v47 fallback), then step closer only if still needed, and never lift by raising the shoulder through the cap. Canary: FAIL if the lift between contacts is < 0.15 × forearm or < 12 px, or if there are not 2 contact events separated by a lift. Checked on Dark → Shadow, Dark → Manny, Manny → Dark, Dark → E, E → Dark and Manny → E: every row clears 12 px.

**Camera.** Keep the last shot on Shadow's eyes (CAM-EYES wins from 18.8 s to the end): lens 50, 2.2 m pushing to 1.5 m, height about 1.48 m, eye line at the upper third. Dark's back view is allowed while she walks away, but she must stay visible: bg_vis ≥ 0.5. The 26 frames with bg_vis < 0.5 are fixed by lateral offset, not by a reverse or a wide, which the approved ending forbids. CAM-PERP at f413 (30° vs 10°) is fixed inside the 16.7 s high-five shot. Priority: CAM-EYES > CAM-CONTACT > CAM-FACE > CAM-OCCLUDE > CAM-FRONT > CAM-PERP. The crier's eyes are the framing anchor, with Dark kept in frame as the smaller departing figure.

**Decision for Neco:** whether CAM-FRONT may pass a visible back view of a character who is walking away in the approved ending. The recommendation is yes, as long as that character stays visible.

FINAL
