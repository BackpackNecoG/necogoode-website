# ACTION PIPELINE: PROPOSAL v0 to GROK (action orchestrator, 2027-01-01 ~00:50; Neco's decision 2026-12-31 ~19:00)
**STATUS: PROPOSAL, not final.** Neco (~19:05): Grok LEADS the action pipeline's design (the layering, the director's method, the review criteria, the styling); Claude + ChatGPT support. Design questions go to Grok first via the roundtable board; a discrepancy resolves in Grok's favour, or is presented to Neco (through the strategy orchestrator) if serious. Until Grok's answer lands, this v0 runs as the INTERIM process for seg1 (reversible: drafts only, nothing styled or rendered on it). Ask: `review/action/GROK_ASK_pipeline_v0.md`.

Owner: the action orchestrator (the "Action orchestrator" session, started by and reporting to the strategy orchestrator `local_079fcd24…`). Only the strategy orchestrator talks to Neco.
Every layer has a narrow context and a fixed boundary. A layer that needs something outside its boundary FILES A REQUEST to the action orchestrator; it never edits another layer's output.

## ENGINE LAWS (quoted in every brief of this pipeline)
1. **Nothing specific but style.** Nothing the engine builds may be tied to one fight, character, set, effect or show. Only STYLE is specific ("DBZ-style hit spark" = one skin of the general "hit" outcome). Content lives in data (sheets, set and material files), never in code. Hard-coded ids, per-fight thresholds, per-character branches = DEFECTS.
2. **One contact rule for everything.** Any two things meeting in the same space raise ONE contact flag, resolved by the sheet into an interaction type from the OPEN registry (support/step, hit, block, pierce, break, launch, push, grab/attach → release, …). The visible response = contact type × MATERIAL. Effects never place themselves.

## The layers
| # | Layer | Session | Writes | May touch | Must NOT touch |
|---|---|---|---|---|---|
| 0 | ACTION ORCHESTRATOR | this session | `00_brief.md`, `STATUS.md`, the ledger line to the strategy orchestrator | routing, scheduling, the brief (story beat, contracts, cast, set, criteria version) | scene content, cameras, style, engine code |
| 1 | ACTION DIRECTOR (general, style-free) | `action-director` local_d1a6417c-1d0a-4889-99f6-92fa46df6e17 | `10_generic.json` (+ `10_generic.notes.md`) | WHO does WHAT to WHOM, WHEN (story frames), WHERE (marks, travel), the OUTCOME (contact type from the open registry), responses, footwork layers, build-up slots (existence + duration), the fight script minus camera/lighting | cameras, pace/remap/holds, grade, fx, drawing cadence (1s/2s), any franchise reference |
| 2 | INDEPENDENT ACTION REVIEWER | `action-reviewer` local_cb5cb514-1da6-4249-a193-be6679873ec3 | `20_review.json` + `20_review.md` (R1, the sheet); `50_review.json` + `.md` (R2, the compiled motion) | reading + running measuring tools (read-only) | never writes or edits a scene, never proposes replacement beats as files (findings only, by beat id) |
| 3 | STYLER (one per franchise) | DBZ/Toriyama = `anime-choreographer` local_5d5f5019-fd77-4690-a311-371bbc5b53b2; later JJK, … | `30_styled_<style>.json` (+ notes) | camera, pace (timing 1s/2s/3s, holds, remap, impact inserts, build-up shots), grade, fx (the style skin of each contact outcome: hit spark, aura, speed lines), `scene.screen_frames`, `script[].camera`, `script[].lighting` | beats, actors, events, outcomes, marks, timing in story frames, who does what (checked by `content_lock.py compare`: must PASS) |
| 4 | ENGINE | `engine-lead` local_9cf92fa4-2a88-4f15-b6ec-eb1692684f5f | `40_compile/` (run id, gate manifest, CPU preview, projected joints, M1–M9 on the compile) | compile, gates (`gates_once.py` ONCE), metrics on the compiled joints, the unreal-target queue | the sheet (a compile failure is reported, the sheet is not patched) |
| — | ROUNDTABLE (trio) | `ai-roundtable` local_e12aa7a9-b498-4a67-8242-52c76b83f8ee | the criteria spec + bars, `validate_beat_sheet.py` (V-checks), trio reviews | the validator and the bar files | scenes |

## Hand-off folder + formats
`C:\AI\Tools\anim-studio\review\action\scenes\<scene_id>\` (one folder per scene; `<scene_id>` lowercase `[a-z0-9_.-]`):
| File | By | Format | Gate to pass on |
|---|---|---|---|
| `00_brief.md` | orchestrator | story beat, START/END contracts (xy, facing, posture, velocity), cast + profiles, set, **criteria version**, inputs (non-binding) | — |
| `10_generic.json` | director | `beat_sheet/1` with `camera`, `pace`, `grade`, `fx` ABSENT or empty, `scene.screen_frames` absent, every `script[].camera` / `script[].lighting` = `"STYLER"` | `content_lock.py generic` PASS + `validate_beat_sheet.py --table --canaries` run (V-results attached in `10_generic.validation.json`; camera-only checks V10–V13/V16 and V23's camera fields read N/A at this stage) |
| `20_review.json` | reviewer | `{"reviewed": "10_generic.json", "content_hash": <content_lock hash>, "criteria_version": "...", "scores": {criterion: {"value", "bar", "verdict": PASS/FAIL/NOT_RUN, "evidence": [beat ids, frames]}}, "verdict": "APPROVE" / "RETURN", "findings": [...]}` | APPROVE, or the cycle cap (below) |
| `30_styled_<style>.json` | styler | the approved sheet + camera/pace/grade/fx/screen_frames/script camera+lighting | `content_lock.py compare 10_generic.json 30_styled_<style>.json` = LOCK PASS, then `validate_beat_sheet.py` full (incl. V10–V16, V23) |
| `40_compile/` | engine | the run folder (or a `RUN.txt` pointing to `engine/runtime/runs/<run_id>`), with `gate_manifest`, `cpu_preview.mp4`, `projected_joints.json`, `metrics_M.json` | `gates_once.py` verdict burned into the label |
| `50_review.json` | reviewer | R2: the compiled metrics vs the bars (same schema as 20_review) | reported, never blocks delivery |
| `STATUS.md` | orchestrator | one line per step: time, step, who, file, verdict | — |
Compile command: `python engine/runtime/compile.py review/action/scenes/<id>/30_styled_<style>.json`.

## Who owns which check (no overlaps, nothing un-owned)
- **Roundtable validator (V-checks, `validate_beat_sheet.py`):** schema, registry/substitutes, V20 idle cap, V21 pairing, V22 clean-hit share, V25 travel, V26 moonwalk, V27 dry plan, V28 density, V29 contact type; plus the NEW sheet-checkable M3 (relevant response, both-idle, lag) and M4 (step-then-strike, footwork under strikes) once written. The director runs it; failures are facts in the hand-off, not hidden.
- **Reviewer criteria scoring (R1, on the sheet):** the per-fighter criteria (`MERGED_v67_per_fighter_criteria.md` + `CRITERIA_SPEC_per_fighter_motion.md`) as predicted from the sheet: relevant response on every attack (C1), opposite motion (C2), both-idle in exchanges (C3), whole-body strikes = strike blocks with lower-body channels + chain order (C4), footwork layered under strikes, no step-stop-punch (C5), longest still outside held beats (C6), pace vs the 30-fight research (exchange density 1.3–2.0 strikes/s combined, held beat every 4–6 s, build-ups before punctuation) (C7), the contracts START/END + stitch (C8), Laws 1–2 (C9: content in data, every contact one flag with a registry type). Plus a plain-words read: "does this read as a fight or a training ground?" with beat ids.
- **Engine gates (`gates_once.py`) + compile metrics:** bodies, contacts, teleports, M1/M2/M2b/M6/M7 on the compiled joints (engine-lead), the CPU preview.
- **Reviewer R2 (on the compile):** reads the engine's metrics against the bars and says whether the sheet's intent survived the compile. Report only.
- **Styler self-check:** content_lock PASS + the style V-checks (V10–V16, V23) + its own style bible (cinema_anime.json, anime_fx skins).

## Rules of flow
1. **One pass per step; deliver before retry.** Director ↔ reviewer: at most **2 RETURN cycles** per scene (the 3-cycle cap counts the first draft); after that the sheet goes forward with the reviewer's open FAILs burned into the label. Never held for quality.
2. **Honest labels** on every artefact: criteria version, V-verdicts, reviewer verdict, content hash, substitutes, gates (FAIL and UNSUPPORTED included).
3. **CPU preview before any GPU.** GPU render only per CURRENT_STATE (runtime scene-compiler fights render only if `gates_once.py` PASSES; the CPU preview is always made and labelled).
4. **Zero AI in rendering.**
5. **Lego blocks only:** the director composes registry blocks (base + overlays); a missing block goes on the build list (registry `spec`/`missing` + a labelled substitute), never a hand-keyed one-off.
6. **Criteria version is pinned** in the brief. Current: **per-fighter v1 + MERGED v67 (provisional bars)**. When spec v2 / frozen bars land, the NEXT scene uses them; a scene in flight is not re-opened.
7. **Routing:** every finished video path → the action orchestrator → the strategy orchestrator + unreal-target. No layer reports to Neco.
8. **A new style plugs in** by adding a styler session with its own style bible; the generic scene and its approval are reused unchanged (same content hash).

## First scene
`dark_shadow_90s_r8` (canyon r8, Dark D vs Shadow S, 6 segments ≈ 15 s each). Folder `review/action/scenes/dark_shadow_90s_r8/` holds the scene brief `00_brief.md` + `STATUS.md`; each segment is a sub-folder `seg1/` … `seg6/` holding its own `10_generic.json`, `20_review.*`, `30_styled_dbz.json`, `40_compile/`, `50_review.*` (sheet `scene.id` = `dark_shadow_90s_r8.seg<N>`). Pipelined: the director writes seg N+1 while the reviewer scores seg N and the styler styles seg N−1. Inputs (not constraints): `REAL_FIGHT_90s_STORY_AND_CONTRACTS.md` (the v2 geometry table + the story arc), `FIGHT_SCRIPT_dense_seg1..6.md`. The director may keep or re-write any beat; the END contracts (punctuations: the double punch, the wall, the boulder, the launch, the finish) and the stitch rule hold.
