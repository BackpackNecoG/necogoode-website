
r"""
dbs_prepare_scene.py
Generic, backward-compatible DBS event-driven scene wrapper.
Accepts ANY compiled styled scene JSON (e.g. engine_both_active, engine_fight_feel_v1, etc.)
and reads beats, contact_frames, fx_events, and world_bones_cm dynamically (no hardcoded scene-2 IDs).
Does NOT modify scene_compile.py.

Usage:
  python dbs_prepare_scene.py [--input <scene_compiled_styled.json>] [--output <scene_compiled_dbs.json>]
                              [--scene-id <id>] [--power-up-frames 30]
"""
import argparse, json, math, os, re, time

HEAVY_RE = re.compile(r"(heavy|tornado|kick|blast|backfist|smash|knockdown|finisher|slam|uppercut|beam|power)", re.I)

EFF_MAP = {
    "both_hands": "LeftHand", "l_fist": "LeftHand", "r_fist": "RightHand",
    "l_hand": "LeftHand", "r_hand": "RightHand",
    "l_foot": "LeftFoot", "r_foot": "RightFoot",
    "l_knee": "LeftLowerLeg", "r_knee": "RightLowerLeg",
    "both_forearms": "RightHand",
}
TGT_MAP = {
    "head": "DynamicHead", "neck": "DynamicHead", "chest": "Chest",
    "torso": "Chest", "abdomen": "LowerTorso", "body_face": "Chest",
}

def main():
    t0 = time.time()
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=r"C:\AI\Tools\anim-studio\grok_engine\engine_both_active\scene_compiled_styled.json")
    ap.add_argument("--output", default=r"C:\AI\Tools\anim-studio\grok_engine\dbs\scene_compiled_dbs.json")
    ap.add_argument("--rules", default=r"C:\AI\Tools\anim-studio\grok_engine\dbs\dbs_style_rules.json")
    ap.add_argument("--scene-id", default="")
    ap.add_argument("--script", default="", help="Optional authored script; restores story/effect metadata omitted by the compiler")
    ap.add_argument("--power-up-frames", type=int, default=-1, help="Prepend power_up beat if none exists (0=disable, -1=from rules)")
    args = ap.parse_args()

    data = json.load(open(args.input, encoding="utf-8"))
    rules = json.load(open(args.rules, encoding="utf-8"))

    fps = int(data.get("fps", 30))
    orig_n = int(data["n_frames"])
    beats_in = data.get("beats", [])

    # Check if the scene already has an explicit power_up beat
    existing_pu = [b for b in beats_in if str(b.get("intent", "")).lower() == "power_up" or "power_up" in str(b.get("beat_id", "")).lower()]
    if existing_pu:
        PU_N = 0
    else:
        PU_N = int(rules["fx_thresholds"]["power_up_frames"]) if args.power_up_frames < 0 else args.power_up_frames

    new_n = orig_n + PU_N
    new_actors = {}
    for slot, ad in data["actors"].items():
        if PU_N > 0:
            new_tracks = {}
            for bname, td in ad["tracks"].items():
                pos, rot = td["pos"], td["rot"]
                span = min(8, max(0, len(pos) - 1))
                intro_pos, intro_rot = [], []
                for i in range(PU_N):
                    u = i / float(max(1, PU_N - 1))
                    src_f = 0 if i >= PU_N - 4 else int(round((0.5 - 0.5 * math.cos(u * math.pi * 4.0)) * span))
                    p = list(pos[src_f])
                    if slot == "A" and bname == "pelvis":
                        p[2] = p[2] - math.sin(u * math.pi) * 2.5
                    intro_pos.append(p)
                    intro_rot.append(list(rot[src_f]))
                new_tracks[bname] = {"pos": intro_pos + pos, "rot": intro_rot + rot}
            wb = ad.get("world_bones_cm", [])
            span_wb = min(8, max(0, len(wb) - 1))
            intro_wb = [wb[0 if i >= PU_N - 4 else int(round((0.5 - 0.5 * math.cos((i / float(max(1, PU_N - 1))) * math.pi * 4.0)) * span_wb))] if wb else {} for i in range(PU_N)]
            new_actors[slot] = {**ad, "tracks": new_tracks, "world_bones_cm": intro_wb + wb}
        else:
            new_actors[slot] = ad

    # Shift beats if PU_N > 0
    new_beats = []
    if PU_N > 0:
        new_beats.append({
            "beat_index": 0, "beat_id": "b0_power_up", "label": "0. Ki Power-Up",
            "intent": "power_up", "actor": "A", "global_frames": [1, PU_N],
        })
    for b in beats_in:
        nb = dict(b)
        nb["beat_index"] = int(b.get("beat_index", len(new_beats))) + (1 if PU_N > 0 else 0)
        gf = b.get("global_frames", [0, 0])
        nb["global_frames"] = [int(gf[0]) + PU_N, int(gf[1]) + PU_N]
        new_beats.append(nb)

    # Shift contact_frames & classify severity generically
    new_contacts = []
    for c in data.get("contact_frames", []):
        nc = dict(c)
        gf = int(c["global_frame"]) + PU_N
        nc["global_frame"] = gf
        if "closest_frame" in nc:
            nc["closest_frame"] = int(nc["closest_frame"]) + PU_N
        aslot = c.get("attacker_slot", "A")
        dslot = c.get("defender_slot", "B")
        awb = new_actors[aslot].get("world_bones_cm", [])
        dwb = new_actors[dslot].get("world_bones_cm", [])
        fi = min(max(0, gf), max(0, len(awb) - 1))
        eb = EFF_MAP.get(str(c.get("effector", "")).lower(), "RightHand")
        tb = TGT_MAP.get(str(c.get("target_region", "")).lower(), "Chest")
        p_att = (awb[fi].get(eb) or awb[fi].get("Chest") or [0.0, 0.0, 110.0]) if awb else [0.0, 0.0, 110.0]
        p_def = (dwb[fi].get(tb) or dwb[fi].get("Chest") or [40.0, 0.0, 110.0]) if dwb else [40.0, 0.0, 110.0]
        nc["impact_world_cm"] = [round(0.5 * (p_att[j] + p_def[j]), 2) for j in range(3)]
        if "severity" in c:
            nc["severity"] = c["severity"]
        else:
            kind = str(c.get("kind", "")).lower()
            text = f"{c.get('beat_id', '')} {c.get('label', '')} {c.get('move_id', '')}"
            is_heavy = (kind in ("heavy_hit", "knockdown", "energy_impact")) or (kind == "hit" and bool(HEAVY_RE.search(text)) and "backhand" not in text.lower())
            nc["severity"] = "heavy" if is_heavy else "normal"
        new_contacts.append(nc)

    # Shift fx_events generically
    new_fx_events = []
    for ev in data.get("fx_events", []):
        nev = dict(ev)
        if "contact_frame" in nev:
            nev["contact_frame"] = int(nev["contact_frame"]) + PU_N
        if "frames" in nev:
            nev["frames"] = [{**rec, "frame": int(rec["frame"]) + PU_N} for rec in nev["frames"]]
        new_fx_events.append(nev)


    # Restore authored metadata and derive energy events that retargeting may omit.
    authored = {}
    if args.script:
        authored = {b["beat_id"]: b for b in json.load(open(args.script, encoding="utf-8")).get("beats", [])}
    beat_by_id = {}
    for b in new_beats:
        src = authored.get(b.get("beat_id"), {})
        for k in ("act", "effect", "intent"):
            if k in src:
                b[k] = src[k]
        beat_by_id[b.get("beat_id")] = b
    existing_blasts = {int(e["contact_frame"]) for e in new_fx_events if e.get("type") == "palm_blast" and "contact_frame" in e}
    for c in new_contacts:
        b = beat_by_id.get(c.get("beat_id"), {})
        text = (str(c.get("beat_id", "")) + " " + str(c.get("label", ""))).lower()
        effect = str(b.get("effect", "")).lower()
        force = str((b.get("defender") or {}).get("force", "")).lower()
        if "tornado" not in text and (force in ("heavy", "finisher") or "knockdown" in str((b.get("defender") or {}).get("move_id", "")).lower()):
            c["severity"] = "heavy"
        if effect in ("palm_energy", "palm_blast", "palm_blast_clash") or "palm blast" in text or "palm_blast" in text:
            cf = int(c["global_frame"])
            c["severity"] = "heavy"
            if cf in existing_blasts:
                continue
            clash = effect == "palm_blast_clash" or "clash" in text
            gf = b.get("global_frames", [cf - 8, cf + 18])
            first = max(1, cf - 8)
            last = min(new_n - 2, cf + (22 if clash else 12), max(cf + 4, int(gf[1])))
            recs = []
            for fi in range(first, last + 1):
                aa = new_actors["A"]["world_bones_cm"][fi]
                bb = new_actors["B"]["world_bones_cm"][fi]
                ac = aa.get("Chest") or aa["LowerTorso"]
                bc = bb.get("Chest") or bb["LowerTorso"]
                ah = max([aa.get("LeftHand") or ac, aa.get("RightHand") or ac], key=lambda v: v[0])
                bh = min([bb.get("LeftHand") or bc, bb.get("RightHand") or bc], key=lambda v: v[0])
                # Keep both origins between the fighters and leave a readable energy gap.
                left = ac[0] + 12.0
                right = bc[0] - 12.0
                if right - left < 70.0:
                    mid0 = 0.5 * (ac[0] + bc[0])
                    left, right = mid0 - 35.0, mid0 + 35.0
                xa = min(max(ah[0], left), left + 0.30 * (right-left))
                xb = max(min(bh[0], right), right - 0.30 * (right-left))
                zz = 0.5 * (ac[2] + bc[2]) + 4.0
                yy = max(ac[1], bc[1]) + 32.0
                midpoint = [0.5 * (xa + xb), yy, zz]
                recs.append({
                    "frame": fi,
                    "palm_cm": [round(xa, 2), yy, round(zz, 2)],
                    "counter_palm_cm": [round(xb, 2), yy, round(zz, 2)],
                    "target_cm": [round(v, 2) for v in midpoint],
                })
            new_fx_events.append({"type": "palm_blast", "clash": clash, "beat_id": c.get("beat_id"), "contact_frame": cf, "frames": recs, "source": "dbs_prepare_scene"})
            for rec in recs:
                if rec["frame"] == cf:
                    c["impact_world_cm"] = list(rec["target_cm"])

    # 1. Power-up events from beats with intent == power_up
    power_up_events = []
    for b in new_beats:
        if str(b.get("intent", "")).lower() == "power_up" or "power_up" in str(b.get("beat_id", "")).lower():
            sl = b.get("actor", "A")
            wb = new_actors[sl].get("world_bones_cm", [])
            s0, s1 = int(b["global_frames"][0]), min(new_n - 1, int(b["global_frames"][1]))
            samples = []
            for fi in range(max(1, s0), s1 + 1):
                lt = (wb[fi].get("LowerTorso") if fi < len(wb) else None) or [0.0, 0.0, 90.0]
                hd = (wb[fi].get("DynamicHead") if fi < len(wb) else None) or [0.0, 0.0, 150.0]
                samples.append({"frame": fi, "ground_cm": [round(lt[0], 2), round(lt[1], 2), 1.5], "head_cm": [round(hd[0], 2), round(hd[1], 2), round(hd[2], 2)]})
            power_up_events.append({"actor": sl, "start_frame": s0, "peak_frame": int(0.6 * (s0 + s1)), "end_frame": s1, "samples": samples})

    # 2. Impact frames & Hit-stops
    impact_frames, hit_stops = [], []
    for c in new_contacts:
        if c["severity"] == "heavy":
            gf = c["global_frame"]
            impact_frames.append({"frame": gf, "duration": int(rules["fx_thresholds"]["impact_frame_duration"]), "label": c.get("label", "HEAVY"), "invert_mode": 1.0})
            hit_stops.append({"frame": gf, "duration": int(rules["fx_thresholds"]["hit_stop_frames"]), "dilation": float(rules["fx_thresholds"]["hit_stop_dilation"]), "label": c.get("label", "HEAVY")})

    # 3. Speed lines
    speed_lines = []
    for pu in power_up_events:
        speed_lines.append({"start": max(1, pu["start_frame"] + 8), "peak": pu["peak_frame"], "end": pu["end_frame"], "intensity": 0.75, "reason": "power_up_surge"})
    for c in new_contacts:
        gf = c["global_frame"]
        if c["severity"] == "heavy":
            speed_lines.append({"start": max(1, gf - 6), "peak": gf, "end": min(new_n - 1, gf + 8), "intensity": 0.92, "reason": c.get("beat_id", "heavy")})
        elif c.get("kind") == "hit":
            speed_lines.append({"start": max(1, gf - 3), "peak": gf, "end": min(new_n - 1, gf + 4), "intensity": 0.55, "reason": c.get("beat_id", "hit")})

    # 4. Limb smears (per-frame bone velocity > threshold)
    smear_thresh = float(rules["fx_thresholds"]["limb_smear_speed_cm_per_frame"])
    limb_smears = []
    for slot in new_actors:
        wb = new_actors[slot].get("world_bones_cm", [])
        for fi in range(1, min(new_n, len(wb))):
            best_spd, best_rec = 0.0, None
            for bn in ("LeftHand", "RightHand", "LeftFoot", "RightFoot"):
                p0, p1 = wb[fi - 1].get(bn), wb[fi].get(bn)
                if not p0 or not p1:
                    continue
                dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
                spd = math.sqrt(dx * dx + dy * dy + dz * dz)
                if spd >= smear_thresh and spd > best_spd:
                    best_spd = spd
                    best_rec = {
                        "frame": fi, "slot": slot, "bone": bn, "speed_cm_f": round(spd, 2),
                        "mid_cm": [round(0.5 * (p0[0] + p1[0]), 2), round(0.5 * (p0[1] + p1[1]), 2), round(0.5 * (p0[2] + p1[2]), 2)],
                        "dir": [round(dx / spd, 3), round(dy / spd, 3), round(dz / spd, 3)],
                    }
            if best_rec:
                limb_smears.append(best_rec)

    # 5. Dust & debris (power-up, heavy hits, and automatic knockdown ground crash detection on any fighter)
    dust_debris = []
    for pu in power_up_events:
        if pu["samples"]:
            mid_s = pu["samples"][min(len(pu["samples"]) - 1, len(pu["samples"]) // 2)]
            dust_debris.append({"frame": mid_s["frame"], "duration": 16, "loc_cm": mid_s["ground_cm"], "scale": 1.35, "reason": "power_up_shockwave"})
    for c in new_contacts:
        if c["severity"] == "heavy":
            loc = c["impact_world_cm"]
            dust_debris.append({"frame": c["global_frame"], "duration": 14, "loc_cm": [loc[0], loc[1], 8.0], "scale": 1.15, "reason": c.get("beat_id", "heavy")})
    # Detect any fighter dropping below LowerTorso Z < 48 cm (knockdown crash)
    for slot in new_actors:
        wb = new_actors[slot].get("world_bones_cm", [])
        in_crash = False
        for fi in range(PU_N + 5, min(new_n, len(wb))):
            lt = wb[fi].get("LowerTorso", [0, 0, 90])
            if lt[2] < 48.0 and not in_crash:
                dust_debris.append({"frame": fi, "duration": 18, "loc_cm": [round(lt[0], 2), round(lt[1], 2), 6.0], "scale": 1.65, "reason": f"knockdown_ground_crash_{slot}"})
                in_crash = True
            elif lt[2] > 65.0:
                in_crash = False

    # 6. Camera shake impulses
    camera_shakes = []
    for pu in power_up_events:
        camera_shakes.append({"frame": pu["peak_frame"], "duration": 10, "amp_cm": 5.5, "amp_deg": 0.65, "reason": "power_up_peak"})
    for c in new_contacts:
        if c["severity"] == "heavy":
            camera_shakes.append({"frame": c["global_frame"], "duration": 8, "amp_cm": 9.5, "amp_deg": 1.15, "reason": c.get("beat_id", "heavy")})
        elif c.get("kind") == "hit":
            camera_shakes.append({"frame": c["global_frame"], "duration": 5, "amp_cm": 4.0, "amp_deg": 0.45, "reason": c.get("beat_id", "hit")})

    out_id = args.scene_id or f"dbs_{data.get('scene_id', 'scene')}"
    out = {
        **data,
        "scene_id": out_id,
        "n_frames": new_n,
        "power_up_offset": PU_N,
        "beats": new_beats,
        "actors": new_actors,
        "contact_frames": new_contacts,
        "fx_events": new_fx_events,
        "dbs_events": {
            "power_up": power_up_events,
            "impact_frames": impact_frames,
            "hit_stops": hit_stops,
            "speed_lines": speed_lines,
            "limb_smears": limb_smears,
            "dust_debris": dust_debris,
            "camera_shakes": camera_shakes,
        },
    }
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(out, f)
    dt = time.time() - t0
    print(f"[dbs_prepare_scene] {out_id} -> {args.output} in {dt:.3f}s | n_frames={new_n}, pu={len(power_up_events)}, contacts={len(new_contacts)}, heavy={len(impact_frames)}, smears={len(limb_smears)}, dust={len(dust_debris)}")

if __name__ == "__main__":
    main()

