— ChatGPT · 2026-12-30T04:03:32.658Z

### 1. Verdict

**Partly — `CR01_v15r7_2153.mp4`.** The fight has readable pose changes, but coupling camera movement to held poses compounds the staccato effect. Observations here come from **sampled frames**, not full-speed playback; exposure counts are Claude’s supplied measurements.

The accepted **canyon r7** remains the environment baseline; no environment redesign is needed for this timing problem. No accepted fight-motion baseline is supplied.

### 2. Previous decisions

- **D2: partly; REVERSAL of camera clause recommended.** Reported 59% held pairs establishes exposure repetition, not fluid motion. Six 1-frame drawings still need tag verification.
- **D4: not met.** Images 3–4 show fighters disappearing around 8.5 s, followed by wall/interior rock through the ending.
- **D5: cannot establish a pass.** Sampled frames cannot verify every contact or identify all outcomes with FX off.

Other decisions are outside this timing follow-up and are not re-certified.

### 3. Five ranked practical fixes

The numbers below are proposed engineering acceptance thresholds, not measured DBS production standards.

**ID: C1001 — Independent camera clock**  
**Where:** CR01, moving layouts around 1.0–2.0 s and 6.0–8.0 s; images 1–3.  
**What’s wrong:** D2 makes background motion stop whenever a character drawing holds. Camera and pose jumps then arrive together.  
**Severity:** major. **Owner layer:** camera. **Lens:** layout / UE technical art.  
**Fix:** Evaluate camera transforms at 24 Hz; evaluate character poses on their drawing clock. Use continuous-velocity tracking curves with short entry/exit ramps; do not ease every drawing separately.  
**Acceptance test:** During designated moving-camera intervals, 0 unintended repeated camera transforms; 0 velocity discontinuities at character drawing boundaries. Explicit cuts and impact accents are exempt.  
**Expected effect:** Removes 2–3-frame background plateaus during camera travel. **Confidence:** high about the mechanism; medium about its perceptual contribution without playback.

**ID: C1002 — Repair pose spacing**  
**Where:** CR01; reported 9 large image-change jumps; exchanges sampled around 3.5–5.5 s.  
**What’s wrong:** Holding drawings does not create acceleration, arcs or readable transitions. The reported jumps need separating into cuts, intentional accents and accidental pose discontinuities.  
**Severity:** major. **Owner layer:** engine. **Lens:** key animation.  
**Fix:** Sample reusable root/wrist/ankle trajectories by beat phase: compressed anticipation spacing, expanding attack spacing, exact contact, then recovery. Avoid uniform interpolation and automatic ease-in/out on every strike.  
**Acceptance test:** Classify all 9 reported jumps; 0 unexplained jumps remain. For ordinary travel, successive landmark displacement ratios stay within 0.5–2.0; tagged attacks, smears and cuts receive separate limits.  
**Expected effect:** Eliminates unplanned discontinuities while preserving attack snaps. **Confidence:** medium.

**ID: C1003 — Preserve crash continuity**  
**Where:** CR01, approximately 8.5–12.1 s; images 3–5.  
**What’s wrong:** Roughly the final 30% shows scenery without either fighter, disconnecting launch from outcome.  
**Severity:** blocker. **Owner layer:** camera. **Lens:** cinematography.  
**Fix:** Predict the victim’s trajectory through settle; reject camera paths entering intact or fractured scenery. Select a legal side view when tracking fails.  
**Acceptance test:** Victim and impact surface visible on 100% of crash/outcome exposures; victim height ≥25% of frame; 0 clipped head/torso pixels; 0 camera/scenery intersections.  
**Expected effect:** Restores the missing crash outcome. **Confidence:** high.

**ID: C1004 — Give holds a purpose**  
**Where:** CR01, reported 13-frame standstill near f60.  
**What’s wrong:** A neutral stall interrupts momentum differently from a deliberate contact hold.  
**Severity:** major. **Owner layer:** engine. **Lens:** animation direction.  
**Fix:** Require a phase tag for every extended hold. Start fast attacks with 1–2 anticipation drawings, usually 2 frames each; preserve established contact holds.  
**Acceptance test:** 0 untagged non-contact holds longer than 6 frames; 100% of attacks have anticipation or an explicit surprise-attack tag.  
**Expected effect:** Removes the unexplained 13-frame pause without flattening impact timing. **Confidence:** medium.

**ID: C1005 — Add staggered recovery**  
**Where:** CR01, sampled guard returns around 4.0–5.0 s and 7.5–8.0 s.  
**What’s wrong:** Samples suggest repeated compact guard shapes; recovery sequencing needs frame-level confirmation.  
**Severity:** major. **Owner layer:** engine. **Lens:** rigging / key animation.  
**Fix:** Author reusable recoil and recovery layers: torso leads, arms follow, hair/cloth settle 1–2 drawings later. Solve collisions after layering, including held poses.  
**Acceptance test:** On heavy hits, receiver displacement ≥5% of body height or torso rotation ≥15° within 6 frames; secondary settle lags 2–6 frames; 0 forbidden shared-space exposures.  
**Expected effect:** Adds a visible action–reaction–settle sequence. **Confidence:** medium.

### 4. Answers by number

**1. DBS TV camera timing:** Moving the camera and changing a character drawing are independent decisions. Useful references are **Goku–Jiren, episode 130**, for moving views following airborne exchanges, and **Hit–Dyspo, episode 104**, for lateral pursuit staging. These are shot-type references; I have not exposure-audited those episodes here and cannot certify every move as on 1s.

**Implementable rule:** Camera pans/trucks/follows normally evaluate on **1s**. Lock the camera for composed anticipation, readable contact and intentional held layouts. Step it only for an explicitly tagged impact jolt or stepped stylistic accent. A character impact hold does **not** automatically freeze the camera.

**2. Three biggest causes:** **(a)** synchronized camera/pose stepping, **(b)** insufficiently shaped pose spacing and hold/recovery rhythm, **(c)** lost framing continuity at the crash. C1001, C1002/C1004/C1005 and C1003 provide their engine rules and numeric tests. Two-frame drawings themselves are not the defect.

**3. Variant B: AGREE — REVERSAL of D2’s camera clause.** Keep character drawings on 2s/3s and existing tagged exceptions; move the camera independently on 1s. Condition: no camera-induced contact occlusion, silhouette overlap or scenery penetration, even while character poses hold.

### 5. Additional check

Make the first A/B change **camera timing only**, keeping poses, cuts, FX and duration identical. Test pose improvements separately. Otherwise Neco’s preference cannot identify which change helped. With a moving camera, validate character holds from pose/drawing IDs rather than identical full-frame pixels.

FINAL
