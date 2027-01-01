# Studio Capture Plan — From Reference Video to Verified UE 5.8 Data

**Date:** 2027-01-01 (America/Chicago)  
**Goal:** Capture all 14 layers of `grok/process/unreal_per_frame_data_dictionary.md` cleanly, legally (commercial-safe path), and reproducibly, ending with a closed-loop **UE 5.8 round-trip verification test**.

---

## 1. Box Hardware Reality (Verified 2027-01-01)
- **Current Linux Box:** **8 vCPU, 15 GiB RAM, NO NVIDIA GPU (CPU-only)**.
- **What runs on this box today:** `rtmlib` (YOLOX + RTMPose-m via `onnxruntime` CPU — ~2–3 min for two 217-frame clips), OpenCV multi-view triangulation, `jsonschema`, `validate_beat_sheet.py`, ffmpeg rendering, and kinematic math.
- **What needs a CUDA GPU (8–16 GB VRAM — Neco's local workstation or a cloud GPU worker):** Monocular 3-D mesh recovery (GVHMR, WHAM, TRAM, 4D-Humans) and 3-D hand recovery (HaMeR).

---

## 2. Candidate 3-D Body & Hand Recovery Tools — Verified Repos & Licence Audit

All 6 repositories were verified directly via GitHub API on **2027-01-01**:

| Tool | Verified GitHub Repo | Code Licence | Underlying Body/Hand Model Licence | Commercial Studio Usability | Hardware Needed |
|---|---|---|---|---|---|
| **GVHMR** | `zju3dv/GVHMR` (2,482 ★) | **PRL v1.0** (ZJU3DV Project Registration License) | Requires **SMPL / SMPL-X** (MPI Non-Commercial) | **NO FOR COMMERCIAL ENTERTAINMENT.** PRL v1.0 explicitly states: *"We do not currently license other commercial uses, including general-purpose motion capture services and animation production for entertainment."* R&D / personal evaluation only; any org project requires registration. | CUDA GPU (>= 12 GB VRAM) |
| **WHAM** | `yohanshin/WHAM` (1,230 ★) | **MIT** | Requires **SMPL** (MPI Non-Commercial) | **BLOCKED BY SMPL LICENCE** unless a commercial SMPL licence is purchased from Meshcapade / MPI. Code itself is MIT. | CUDA GPU (>= 8 GB VRAM) |
| **TRAM** | `yufu-wang/tram` (653 ★) | **MIT** | Requires **SMPL** (MPI Non-Commercial) | **BLOCKED BY SMPL LICENCE** unless commercial SMPL licence is purchased. Strong world-space camera SLAM (`DROID-SLAM`). | CUDA GPU (>= 12 GB VRAM) |
| **4D-Humans / HMR2** | `shubham-goel/4D-Humans` (1,764 ★) | **MIT** | Requires **SMPL** (MPI Non-Commercial) | **BLOCKED BY SMPL LICENCE** unless commercial SMPL licence is purchased. | CUDA GPU (>= 8 GB VRAM) |
| **SMPL-X** | `vchoutas/smplx` (2,809 ★) | **MPI Non-Commercial Scientific Research License** | Body + hands + face parametric mesh | **NON-COMMERCIAL ONLY.** Commercial studio production requires a paid commercial licence from **Meshcapade / Max Planck Institute**. | PyTorch CPU/GPU |
| **HaMeR** | `geopavlakos/hamer` (1,255 ★) | **MIT** | Requires **MANO** (MPI Non-Commercial) | **BLOCKED BY MANO LICENCE** unless commercial MANO licence is purchased from Meshcapade / MPI. | CUDA GPU (>= 8 GB VRAM) |

### Key Legal Takeaway & Commercially Clean Path
1. **For internal R&D / non-commercial prototyping today:** WHAM / TRAM + HaMeR (on a GPU) can immediately extract 3-D world-space trajectories, full bone rotations, twist, and hand poses from measurement clips. (Avoid GVHMR for any entertainment studio pipeline due to its explicit PRL v1.0 exclusion.)
2. **For commercial studio production (zero licence risk):** Choose one of two clean paths:
   - **Path A (Zero-SMPL 3-D Capture):** **Two-Phone Calibrated Stereo Capture** (two synced 60 fps iPhones at ~60°–90° separation) running **RTMPose-WholeBody (133 keypoints: body + hands + face + feet, Apache-2.0)** + OpenCV/DLT 3-D triangulation + analytical bone-rotation/twist IK solver directly onto the UE 5.8 Mannequin/MetaHuman rig. **100% commercially clean, zero SMPL/MANO dependency, and gives true metric 3-D world coordinates & exact two-body contact points!**
   - **Path B (Licensed SMPL / Commercial Mocap):** Purchase a commercial Meshcapade SMPL-X/MANO licence to unlock WHAM/TRAM/HaMeR commercially, OR use commercial mocap (Move.ai, Rokoko, OptiTrack) exporting clean FBX/USD directly into UE 5.8.

---

## 3. Layer-by-Layer Capture Plan (Today vs New Tooling)

| Layer(s) | Available Today (This Box, CPU) | Needs GPU / New Tooling or Capture |
|---|---|---|
| **1. World/Scene, 9. Script Semantics, 11. Style, 12. VFX, 13. Audio** | **100% Ready Today** — authored directly in beat sheets & styler JSON. | None (wire directly to UE 5.8 Sequencer Python importer). |
| **2. Skeleton (2-D 17-joint), 8. Timing/Dynamics, 14. Provenance** | **Ready Today** — RTMPose COCO-17 + velocity/accel/M2/M2b pipeline already proven on Golden Clips 1 & 2. | **3-D 55+ joints, bone quaternions, twist, fingers, toes:** Needs GPU 3-D recovery (TRAM/WHAM + HaMeR for R&D) or **2-Phone RTMPose-WholeBody stereo triangulation** (commercial-clean). |
| **3. Physics/Balance, 4. Two-Body Contact, 6. Environment Contact** | **Partial Today** — 2-D contact timing & approximate distances. | **Exact 3-D COM, foot lock, `<= 0.08 H` contact point & `<= 0.5 cm` floor/seat penetration:** Needs 3-D skeleton + UE Control Rig contact solver. |
| **5. Props & Attachments** | **Script Authored Today** — socket attach/release frames. | **Dynamic prop trajectories:** 2-phone AprilTag / ArUco marker tracking or UE Chaos physics simulation. |
| **7. Face & Dialogue** | **Audio Phoneme Timing Today** — viseme sync markers. | **ARKit-52 curves + eye gaze:** iPhone TrueDepth **Live Link Face** (native UE 5.8, commercial-clean) or NVIDIA Audio2Face. |
| **10. Camera** | **2-D Phase-Correlation Shift Today.** | **Full 6-DoF CineCamera path:** Authored in UE Sequencer (preferred for clean studio shots) or `TRAM`/`DROID-SLAM` when matching a reference shot. |

---

## 4. The Locked-Wide Measurement-Copy Plan (Fixing AI Clip Dropouts)

On Golden Clips 1 & 2, RTMPose achieved **100% validity on wide clean shots** (circling, low sweep, scramble-up, reset) but dropped to **26.5%–50.0%** during close-up clinches, blinding impact flashes, 360° spin smears, and supine dirt slams.

To measure future AI choreography cleanly without losing limbs:
1. **Generate Two Paired Versions of Any Reference Beat:**
   - **Hero Look Clip:** Full DBZ camera zoom, impact flashes, smears, dust (used to design the **Style Layer** and **VFX Layer**).
   - **Locked-Wide Measurement Twin:** Same choreography prompt, but explicitly locked to: **(a) static wide tripod camera showing head-to-toe of both fighters + floor plane**, **(b) zero impact flashes / zero speed smears / zero dust clouds**, **(c) high-contrast matte training outfits (distinct solid colours for Fighter A vs Fighter B, no overlapping black dresses)**.
2. **Expected Result:** Pushes RTMPose-WholeBody & 3-D mesh recovery validity from ~65–74% up to **>= 95%**, drastically shrinking `filled` spans and capturing clean foot-plant, clinch-grip, and hip-fulcrum geometry.

---

## 5. Closed-Loop Round-Trip Verification Pipeline

Before trusting any captured skill in production, every per-frame JSON file must pass a **UE 5.8 Round-Trip Test**:
1. **Ingest:** Import `fight_frame_schema.json` instance into UE 5.8 via Python Sequencer + FBX/UsdSkel + Control Rig IK targets + CineCamera + Niagara/MetaSound events.
2. **Simulate & Bake:** Run Control Rig contact pinning and Physics Asset collision check in UE 5.8 for all frames.
3. **Export Back:** Read back the actual evaluated UE 5.8 world-space bone transforms, contact points, prop transforms, and event timestamps into a `*_roundtrip_eval.json`.
4. **Automated Gate Check (Pass/Fail Tolerances):**
   - Root & pelvis world position RMSE: **`<= 0.006 H` (`~1.0 cm`)**
   - Primary bone rotations: **`<= 1.5°`** (twist `<= 2.0°`, fingers `<= 3.0°`)
   - Two-body strike contact error at `contact_frame`: **`<= 0.08 H`** (target `<= 0.03 H` after UE Control Rig lock)
   - Grapple/clinch hand-to-`collar_neck` error: **`<= 0.10 H`**
   - Floor/seat/furniture penetration or float: **`<= 0.5 cm`**
   - Event, VFX, and audio sync drift: **`0 frames`**
   - Motion fluidity gates: **`M2_regions_per_active >= 3.5`**, **`M2_blocky_strike <= 0.10`**, **`arm-before-pelvis == 0`**.
