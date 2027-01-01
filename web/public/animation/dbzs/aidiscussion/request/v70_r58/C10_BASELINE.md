# C10 STANCE / FOOTWORK VARIETY: baseline (reviewer, report-only until Grok P12 sets targets)
Tool: review/action/reviewer/c10.py (canaries: a static toe-to-toe pair must read toe to toe; a circling, level-changing pair must not; all FIRE). Body fractions only.
Definitions: planted = root < 0.05 H AND each foot < 0.03 H moved over 0.5 s; low = pelvis > 0.08 H below the fighter's own guard median; air = lower foot > 0.08 H above standing; toe-to-toe = both planted AND roots < 0.65 x mean H apart.

| measure | seg1 SHEET (D / S) | dense seg2 SHEET | dense seg2 COMPILE, exact 3-D (D / S) | refs (masks, exchange-only) | ours (same masks) |
|---|---|---|---|---|---|
| level changes / min | 0 / 0 (100 % guard) | 12.9 / 8.6 (air 20-23 %) | 6.9 / 3.4 (guard 89-91 %) | NOT RUN (cuts/zooms) | NOT RUN |
| feet planted share | 0.75 / 0.69 (no footwork beat) | 0.64 / 0.70 | 0.48 / 0.41 | indicative 0.16-0.27 (validity 0.31-0.46 < 0.5: NOT RUN) | 0.39 / 0.40 |
| root path (H/s) | NOT RUN on sheet | NOT RUN | 0.08 / 0.11 | indicative 0.67-1.11 | 0.39 / 0.41 (masks over-read travel ~4x vs exact) |
| area covered (H^2) | — | — | 0.05 / 0.07 | — | — |
| bearing change / swaps | circling declared 122 / 392 deg/min | 194 / 86 deg/min | 299 deg/min, 0 swaps | NOT RUN | — |
| in strike range | — | — | 100 % of frames | — | — |
| toe-to-toe share / longest | both planted 0.57 / 28 f | 0.61 / 106 f | 0.19 / 51 f (f741, 30.9 s) | NOT RUN | — |
| longest static stance | D 80 f (f286-366: d_hk2, d_up2, d_cr3, d_rj1, d_b4, d_b5) / S 60 f (f146-206: s_b1, s_bob1, s_co1, s_j2) | D 106 f / S 136 f | D 93 f (18.4 s) / S 76 f (21.9 s) | — | — |
| READS TOE TO TOE | **YES** | **YES** | **YES** | — | — |

Honest limits: the refs' planted share and travel are below the validity rule (anime cuts + ECUs), so they're indicative only. Still, by the SAME instrument, the refs travel 1.7-2.7x more per second than ours and are planted about half as often. Level changes and swaps have no reference measurement (they need per-shot hand annotation; P12).
