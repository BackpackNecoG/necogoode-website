# GOAL: read before EVERY task, brief, review or report (Neco's words + rules; owned by the orchestrator, audited by alignment-auditor)

## The product
A GENERAL animation engine and toolbox: someone brings ANY rigged character, gives a command ("these two hug", "she punches him", "they kiss"), and the engine generates the finished, checked animation IN MINUTES, from mathematical rules based on the BASE HUMANOID body frame plus that character's measured proportions (bone lengths, reach, heights, contact zones). Zero AI in rendering. Nothing is tailored to one character or one pair; a tailored result is not a result.

## The levels (Neco 12-30 19:15)
- **LEVEL 1 (now): inside Unreal's characters.** Using the proven Unreal-side cast (UE Manny/Quinn + the VRoid CC0 cast: Dark, Shadow, D_0, E, F, G, Shino), prove that each action (punch, hug, kiss, pat, high five, walk…) works:
  1. on one pair,
  2. on another set of characters,
  3. CROSSED between different characters and proportions (incl. parametric variants), with one stamped engine version and no per-pair tuning.
  Only then is the action "done", and it must animate in minutes.
- **LEVEL 2 (later): external characters.** Ingest non-Unreal rigs (e.g. Ant, Adalena, in-house characters) through intake and repeat the same proof. This is the real test of a true external engine. On hold until Level 1 is checked off; not out of scope.

## How every piece of work is judged
1. Does it work for ANY body? Which formula / which profile measurements drive it?
2. Was it tested across DIFFERENT bodies with one stamped version (sweep), or is it single-body only (= NOT done)?
3. Are the checks trustworthy (each catches a planted fault; nothing that didn't run reads PASS)?
4. Is the answer measured from data (one measuring tool), not assumed or relayed?

## Standing process (details: CURRENT_STATE.md, CHECKLISTS.md)
Plan first (spec + pre-mortem) → one build → measured checks → cross-body sweep → render → independent verification → Neco. Max 3 cycles per item, then a step-back. Every video goes to Neco, failures labelled.
