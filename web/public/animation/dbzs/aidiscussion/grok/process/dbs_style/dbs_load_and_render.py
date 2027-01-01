
r"""
dbs_load_and_render.py
Loads scene_compiled_dbs.json onto /Game/GrokEngineScene/DBS/L_DBSStage,
writes AS_dbs_dark & AS_dbs_shadow AnimSequences, builds LS_dbs_scene with all 9
event-driven DBS FX systems + Sequencer Time Dilation hit-stops + PostProcess impact frames
& speed lines + camera shake, and configures MRQ_dbs_scene (1920x1080 @ 30fps).

Supports env vars for benchmarking:
  DBS_MODE = full | baseline | no_pp | no_aura | no_blast | no_smear_dust
  DBS_RANGE = "start,end" (optional frame range for short GPU benchmark runs)
"""
import json, math, os, time
import unreal

t_start = time.time()
DBS_ROOT = "/Game/GrokEngineScene/DBS"
MAP_PATH = f"{DBS_ROOT}/L_DBSStage"
SCENE_JSON = os.environ.get("DBS_SCENE_JSON", r"C:\AI\Tools\anim-studio\grok_engine\dbs\scene_compiled_dbs.json")
MODE = os.environ.get("DBS_MODE", "full").strip().lower()
RANGE_STR = os.environ.get("DBS_RANGE", "").strip()
RENDER_BASE = r"C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\Saved\MovieRenders"
TIMING_OUT = os.environ.get("DBS_TIMING_OUT", r"C:\AI\Tools\anim-studio\grok_engine\dbs\dbs_load_timing.json")

EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()

def log(msg):
    unreal.log(f"[DBSLoad] {msg}")

data = json.load(open(SCENE_JSON, encoding="utf-8"))
scene_id = data["scene_id"] if MODE == "full" and not RANGE_STR else f"{data['scene_id']}_{MODE}"
fps = int(data.get("fps", 30))
n_frames = int(data["n_frames"])
actors_data = data["actors"]
contacts = data.get("contact_frames", [])
fx_events = data.get("fx_events", [])
dbs_ev = data.get("dbs_events", {})

if RANGE_STR:
    range_start, range_end = [int(x) for x in RANGE_STR.split(",")]
else:
    range_start, range_end = 1, n_frames - 1

# Feature flags based on MODE
use_pp = MODE not in ("baseline", "no_pp")
use_aura = MODE not in ("baseline", "no_aura")
use_blast = MODE not in ("baseline", "no_blast")
use_smear_dust = MODE not in ("baseline", "no_smear_dust")
use_impacts = MODE != "baseline"
use_hitstop = MODE != "baseline"
use_camshake = MODE != "baseline"

# 1. Load L_DBSStage
t_map0 = time.time()
lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
lvl_sub.load_level(MAP_PATH)
t_map = time.time() - t_map0

actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
by_label = {a.get_actor_label(): a for a in actor_sub.get_all_level_actors()}

# Fix FX_GroundCrack_A and FX_EyeGlow_A materials to clean additive FX (no opaque black planes)
mat_ring_fx = EAL.load_asset("/Game/ChoreoLive/FX/M_Ring")
mat_spark_fx = EAL.load_asset("/Game/ChoreoLive/FX/M_Spark")
if mat_ring_fx and "FX_GroundCrack_A" in by_label:
    by_label["FX_GroundCrack_A"].static_mesh_component.set_material(0, mat_ring_fx)
if mat_spark_fx and "FX_EyeGlow_A" in by_label:
    by_label["FX_EyeGlow_A"].static_mesh_component.set_material(0, mat_spark_fx)

# Fix pebble material to working MI_PaintedRockFar_Debris
mat_rock = EAL.load_asset("/Game/Sets/CanyonDBZ_v1_r8/Materials/MI_PaintedRockFar_Debris")
if mat_rock:
    for i in range(6):
        pa = by_label.get(f"FX_DebrisPebble_{i}")
        if pa:
            pa.static_mesh_component.set_material(0, mat_rock)

# Toggle PP_DBS_Bloom for baseline / no_pp
pp_bloom = by_label.get("PP_DBS_Bloom")
if pp_bloom:
    pp_bloom.blend_weight = 1.0 if use_pp else 0.0

# 2. Write AnimSequences (reuse if already written for benchmark modes to keep bench fast)
t_anim0 = time.time()
anims_dir = f"{DBS_ROOT}/Anims"
seq_dir = f"{DBS_ROOT}/Seq"
EAL.make_directory(anims_dir)
EAL.make_directory(seq_dir)

def get_or_create_anim(anim_name, skeleton):
    anim_path = f"{anims_dir}/{anim_name}"
    if EAL.does_asset_exist(anim_path):
        anim = EAL.load_asset(anim_path)
        if anim and anim.get_skeleton() == skeleton:
            return anim
        EAL.delete_asset(anim_path)
    fac = unreal.AnimSequenceFactory()
    fac.target_skeleton = skeleton
    return AT.create_asset(anim_name, anims_dir, unreal.AnimSequence, fac)

def write_anim_tracks(anim, tracks_dict):
    ctrl = anim.controller
    ctrl.open_bracket("DBSLoadTracks", False)
    try:
        ctrl.remove_all_bone_tracks(False)
        ctrl.set_frame_rate(unreal.FrameRate(fps, 1), False)
        ctrl.set_number_of_frames(unreal.FrameNumber(max(1, n_frames - 1)), False)
        ones = [unreal.Vector(1.0, 1.0, 1.0)] * n_frames
        hundreds = [unreal.Vector(100.0, 100.0, 100.0)] * n_frames
        for bname, td in tracks_dict.items():
            pos_keys = [unreal.Vector(p[0], p[1], p[2]) for p in td["pos"]]
            rot_keys = [unreal.Quat(q[0], q[1], q[2], q[3]) for q in td["rot"]]
            ctrl.add_bone_track(bname, False)
            scl_keys = hundreds if bname == "Darkness" else ones
            ctrl.set_bone_track_keys(bname, pos_keys, rot_keys, scl_keys, False)
    finally:
        ctrl.close_bracket(False)
    EAL.save_loaded_asset(anim)

skip_anim_write = os.environ.get("DBS_SKIP_ANIM_WRITE", "0") == "1"
bound_pairs = []
anim_by_slot = {}
for slot, actor_lbl, hull_lbl in [("A", "Fighter_A", "Hull_A_dark_v17e"), ("B", "Fighter_B", "Hull_B_shadow_v17e")]:
    act = by_label[actor_lbl]
    skc = act.skeletal_mesh_component
    skel = (skc.get_skinned_asset() if hasattr(skc, "get_skinned_asset") else skc.skeletal_mesh).skeleton
    aname = f"AS_dbs_{slot}"
    anim = get_or_create_anim(aname, skel)
    if not skip_anim_write:
        write_anim_tracks(anim, actors_data[slot]["tracks"])
    anim_by_slot[slot] = anim
    bound_pairs.append((act, anim))
    if hull_lbl in by_label:
        bound_pairs.append((by_label[hull_lbl], anim))

if "FX_AuraShell_A" in by_label and use_aura:
    bound_pairs.append((by_label["FX_AuraShell_A"], anim_by_slot["A"]))

t_anim = time.time() - t_anim0

# 3. Build LevelSequence
t_fx0 = time.time()
seq_name = f"LS_{scene_id}"
seq_path = f"{seq_dir}/{seq_name}"
if EAL.does_asset_exist(seq_path):
    EAL.delete_asset(seq_path)
seq = AT.create_asset(seq_name, seq_dir, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
seq.set_display_rate(unreal.FrameRate(fps, 1))
seq.set_playback_start(range_start)
seq.set_playback_end(range_end)

for actor, anim in bound_pairs:
    binding = seq.add_possessable(actor)
    trk = binding.add_track(unreal.MovieSceneSkeletalAnimationTrack)
    sec = trk.add_section()
    sec.set_range(0, n_frames)
    pr = sec.get_editor_property("params")
    pr.set_editor_property("animation", anim)
    sec.set_editor_property("params", pr)

HIDE = (0.0, 0.0, -600.0)
HSCL = (0.001, 0.001, 0.001)

def key_transform(actor, keys, constant_interp=False):
    if not actor or not keys:
        return
    # Sort and deduplicate by frame
    by_f = {}
    for fi, loc, rot_rpy, scl in keys:
        by_f[int(fi)] = (loc, rot_rpy, scl)
    binding = seq.add_possessable(actor)
    trk = binding.add_track(unreal.MovieScene3DTransformTrack)
    sec = trk.add_section()
    sec.set_range(0, n_frames)
    ch = sec.get_all_channels()
    for fi in sorted(by_f.keys()):
        loc, rot_rpy, scl = by_f[fi]
        fn = unreal.FrameNumber(fi)
        vals = [loc[0], loc[1], loc[2], rot_rpy[0], rot_rpy[1], rot_rpy[2], scl[0], scl[1], scl[2]]
        for ci in range(9):
            k = ch[ci].add_key(fn, float(vals[ci]), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)
            if constant_interp and hasattr(k, "set_interpolation_mode"):
                k.set_interpolation_mode(unreal.RichCurveInterpMode.RCIM_CONSTANT)

def key_pp_weight(pp_actor, keys):
    if not pp_actor:
        return
    binding = seq.add_possessable(pp_actor)
    trk = binding.add_track(unreal.MovieSceneFloatTrack)
    trk.set_property_name_and_path("BlendWeight", "BlendWeight")
    sec = trk.add_section()
    sec.set_range(0, n_frames)
    ch = sec.get_all_channels()[0]
    by_f = {}
    for fi, val in keys:
        by_f[int(fi)] = float(val)
    for fi in sorted(by_f.keys()):
        ch.add_key(unreal.FrameNumber(fi), by_f[fi], 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

# Keep old L_StyledStage palm blast hidden
for old_lbl in ("FX_PalmBlast_Core", "FX_PalmBlast_Beam", "FX_PalmBlast_Ring"):
    if old_lbl in by_label:
        key_transform(by_label[old_lbl], [(0, HIDE, (0, 0, 0), HSCL)])

# A. Impact Frames (PP_DBS_Impact)
imp_keys = [(0, 0.0)]
if use_pp and use_impacts:
    for ev in dbs_ev.get("impact_frames", []):
        f0 = int(ev["frame"])
        dur = int(ev.get("duration", 2))
        imp_keys.append((max(0, f0 - 1), 0.0))
        for df in range(dur):
            imp_keys.append((f0 + df, 1.0))
        imp_keys.append((min(n_frames - 1, f0 + dur), 0.0))
key_pp_weight(by_label.get("PP_DBS_Impact"), imp_keys)

# B. Speed Lines (PP_DBS_SpeedLines)
spd_keys = [(0, 0.0)]
if use_pp:
    for ev in dbs_ev.get("speed_lines", []):
        s0, pk, s1 = int(ev["start"]), int(ev["peak"]), int(ev["end"])
        inten = float(ev.get("intensity", 0.8))
        spd_keys.append((max(0, s0 - 1), 0.0))
        spd_keys.append((s0, inten * 0.45))
        spd_keys.append((pk, inten))
        spd_keys.append((s1, inten * 0.35))
        spd_keys.append((min(n_frames - 1, s1 + 1), 0.0))
key_pp_weight(by_label.get("PP_DBS_SpeedLines"), spd_keys)

# C. Hit-Stop (MovieSceneSlomoTrack)
if use_hitstop:
    try:
        add_trk = getattr(seq, "add_track", None) or getattr(seq, "add_master_track")
        slomo_trk = add_trk(unreal.MovieSceneSlomoTrack)
        slomo_sec = slomo_trk.add_section()
        slomo_sec.set_range(0, n_frames)
        sch = slomo_sec.get_all_channels()[0]
        slomo_by_f = {0: 1.0}
        for ev in dbs_ev.get("hit_stops", []):
            f0 = int(ev["frame"])
            dur = int(ev.get("duration", 2))
            dil = float(ev.get("dilation", 0.08))
            slomo_by_f[max(0, f0 - 1)] = 1.0
            for df in range(dur):
                slomo_by_f[f0 + df] = dil
            slomo_by_f[min(n_frames - 1, f0 + dur)] = 1.0
        for fi in sorted(slomo_by_f.keys()):
            k = sch.add_key(unreal.FrameNumber(fi), float(slomo_by_f[fi]), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)
            if hasattr(k, "set_interpolation_mode"):
                k.set_interpolation_mode(unreal.RichCurveInterpMode.RCIM_CONSTANT)
        log(f"Keyed MovieSceneSlomoTrack ({len(dbs_ev.get('hit_stops', []))} hit-stops)")
    except Exception as e:
        log(f"Slomo track warning: {e}")

# D. Aura Power-Up (Dark, frames 1..30)
if use_aura:
    pu_list = dbs_ev.get("power_up", [])
    if pu_list:
        pu = pu_list[0]
        s_f, e_f = int(pu["start_frame"]), int(pu["end_frame"])
        samples = pu["samples"]
        # Aura shell hugs Fighter_A at origin with pulsating scale
        aura_keys = [(0, HIDE, (0, 0, 0), HSCL)]
        crack_keys = [(0, HIDE, (0, 0, 0), HSCL)]
        eye_keys = [(0, HIDE, (90, 0, 0), HSCL)]
        spark_keys = [[(0, HIDE, (90, 0, 0), HSCL)] for _ in range(6)]
        for rec in samples:
            fi = int(rec["frame"])
            u = (fi - s_f) / float(max(1, e_f - s_f))
            pulse = 1.05 + 0.05 * math.sin(fi * 1.4) * math.sin(u * math.pi)
            aura_keys.append((fi, (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (pulse, pulse, pulse)))
            g = rec["ground_cm"]
            cs = 0.25 + 2.1 * min(1.0, u * 1.5)
            crack_keys.append((fi, (g[0], g[1], 2.5), (0.0, 0.0, 0.0), (cs, cs, 1.0)))
            h = rec["head_cm"]
            if 7 <= fi <= e_f - 2:
                es = 0.22 + 0.14 * math.sin((fi - 7) * 0.5)
                eye_keys.append((fi, (h[0] + 6.0, h[1] + 16.0, h[2] + 3.0), (90.0, 0.0, 0.0), (es, es, 1.0)))
            else:
                eye_keys.append((fi, HIDE, (90, 0, 0), HSCL))
            for si in range(6):
                ang = fi * 0.45 + si * (math.pi / 3.0)
                rad = 38.0 + 18.0 * math.sin(fi * 0.3 + si)
                z = ((fi * 11.0 + si * 33.0) % 185.0) + 8.0
                sx = g[0] + math.cos(ang) * rad
                sy = g[1] + math.sin(ang) * rad
                sc = 0.24 * math.sin(u * math.pi) + 0.08
                spark_keys[si].append((fi, (sx, sy, z), (90.0, 0.0, 0.0), (sc, sc * 1.8, 1.0)))
        aura_keys.append((e_f + 1, HIDE, (0, 0, 0), HSCL))
        crack_keys.append((min(n_frames - 1, e_f + 22), HIDE, (0, 0, 0), HSCL))
        eye_keys.append((e_f + 1, HIDE, (90, 0, 0), HSCL))
        for si in range(6):
            spark_keys[si].append((e_f + 1, HIDE, (90, 0, 0), HSCL))
            key_transform(by_label.get(f"FX_AuraSpark_{si}"), spark_keys[si])
        key_transform(by_label.get("FX_AuraShell_A"), aura_keys)
        key_transform(by_label.get("FX_GroundCrack_A"), crack_keys)
        key_transform(by_label.get("FX_EyeGlow_A"), eye_keys)
else:
    for lbl in ["FX_AuraShell_A", "FX_GroundCrack_A", "FX_EyeGlow_A"] + [f"FX_AuraSpark_{i}" for i in range(6)]:
        key_transform(by_label.get(lbl), [(0, HIDE, (0, 0, 0), HSCL)])

# E. Contact Bursts (Impact Star + Shockwave Ring + Spark on all 7 contacts)
star_keys = [[(0, HIDE, (90, 0, 0), HSCL)] for _ in range(2)]
ring_keys = [[(0, HIDE, (90, 0, 0), HSCL)] for _ in range(2)]
ispk_keys = [[(0, HIDE, (90, 0, 0), HSCL)] for _ in range(2)]
if use_impacts:
    for idx, c in enumerate(contacts):
        pool = idx % 2
        cf = int(c["global_frame"])
        loc = c["impact_world_cm"]
        heavy = c.get("severity") == "heavy"
        s_mul = 1.45 if heavy else 0.90
        star_keys[pool].append((max(0, cf - 1), HIDE, (90, 0, 0), HSCL))
        ring_keys[pool].append((max(0, cf - 1), HIDE, (90, 0, 0), HSCL))
        ispk_keys[pool].append((max(0, cf - 1), HIDE, (90, 0, 0), HSCL))
        for dt in range(6):
            fi = min(n_frames - 1, cf + dt)
            # Place slightly toward camera (+Y) so impact star is never occluded by torso
            p = (loc[0], loc[1] + 22.0, loc[2])
            st_s = s_mul * (0.55 + 0.35 * dt) * (1.0 - dt / 7.5)
            rg_s = s_mul * (0.35 + 0.32 * dt)
            sp_s = s_mul * (0.45 + 0.28 * dt) * (1.0 - dt / 7.0)
            star_keys[pool].append((fi, p, (90.0, 0.0, dt * 18.0), (max(0.05, st_s), max(0.05, st_s), 1.0)))
            ring_keys[pool].append((fi, (loc[0], loc[1] + 18.0, loc[2]), (90.0, 0.0, 0.0), (rg_s, rg_s, 1.0)))
            ispk_keys[pool].append((fi, (loc[0], loc[1] + 25.0, loc[2]), (90.0, 0.0, -dt * 22.0), (max(0.05, sp_s), max(0.05, sp_s), 1.0)))
        end_f = min(n_frames - 1, cf + 6)
        star_keys[pool].append((end_f, HIDE, (90, 0, 0), HSCL))
        ring_keys[pool].append((end_f, HIDE, (90, 0, 0), HSCL))
        ispk_keys[pool].append((end_f, HIDE, (90, 0, 0), HSCL))
for pool in range(2):
    key_transform(by_label.get(f"FX_ImpactStar_{pool}"), star_keys[pool])
    key_transform(by_label.get(f"FX_ImpactRing_{pool}"), ring_keys[pool])
    key_transform(by_label.get(f"FX_ImpactSpark_{pool}"), ispk_keys[pool])

# F. Limb Smears (velocity-driven translucent motion arcs)
smear_keys = {"A": [(0, HIDE, (90, 0, 0), HSCL)], "B": [(0, HIDE, (90, 0, 0), HSCL)]}
if use_smear_dust:
    active_f = {"A": set(), "B": set()}
    for rec in dbs_ev.get("limb_smears", []):
        sl = rec["slot"]
        fi = int(rec["frame"])
        active_f[sl].add(fi)
        p = rec["mid_cm"]
        d = rec["dir"]
        spd = float(rec["speed_cm_f"])
        # Angle in XZ screen plane (camera looks along -Y)
        ang_deg = math.degrees(math.atan2(d[2], d[0]))
        length_s = min(1.35, max(0.35, spd / 36.0))
        width_s = 0.24
        smear_keys[sl].append((fi, (p[0], p[1] + 14.0, p[2]), (90.0, ang_deg, 0.0), (length_s, width_s, 1.0)))
    # Hide on frames immediately before/after non-smear gaps
    for sl in ("A", "B"):
        for fi in range(1, n_frames):
            if fi not in active_f[sl] and ((fi - 1) in active_f[sl] or (fi + 1) in active_f[sl]):
                smear_keys[sl].append((fi, HIDE, (90, 0, 0), HSCL))
key_transform(by_label.get("FX_LimbSmear_A"), smear_keys["A"], constant_interp=True)
key_transform(by_label.get("FX_LimbSmear_B"), smear_keys["B"], constant_interp=True)

# G. Dust & Debris Kick-up
dust_keys = [[(0, HIDE, (90, 0, 0), HSCL)] for _ in range(3)]
peb_keys = [[(0, HIDE, (0, 0, 0), HSCL)] for _ in range(6)]
if use_smear_dust:
    for idx, ev in enumerate(dbs_ev.get("dust_debris", [])):
        dp = idx % 3
        f0 = int(ev["frame"])
        dur = int(ev.get("duration", 14))
        loc = ev["loc_cm"]
        sc0 = float(ev.get("scale", 1.2))
        dust_keys[dp].append((max(0, f0 - 1), HIDE, (90, 0, 0), HSCL))
        for dt in range(dur):
            fi = min(n_frames - 1, f0 + dt)
            u = dt / float(max(1, dur - 1))
            s = sc0 * (0.45 + 1.35 * u) * (1.0 - 0.55 * u)
            dust_keys[dp].append((fi, (loc[0], loc[1] + 20.0, 28.0 + 35.0 * u), (90.0, 0.0, 0.0), (s, s * 0.75, 1.0)))
        dust_keys[dp].append((min(n_frames - 1, f0 + dur), HIDE, (90, 0, 0), HSCL))

        # Launch 3 pebbles per heavy dust event
        for pi in range(3):
            pidx = (idx * 3 + pi) % 6
            vx = (pi - 1) * 14.0 + (6.0 if idx % 2 == 0 else -6.0)
            vy = (pi - 1) * 5.0
            vz0 = 18.0 + pi * 5.0
            peb_keys[pidx].append((max(0, f0 - 1), HIDE, (0, 0, 0), HSCL))
            for dt in range(min(dur, 14)):
                fi = min(n_frames - 1, f0 + dt)
                x = loc[0] + vx * dt
                y = loc[1] + vy * dt
                z = max(4.0, 10.0 + vz0 * dt - 1.6 * dt * dt)
                ps = 0.06 + 0.02 * (pi % 3)
                peb_keys[pidx].append((fi, (x, y, z), (dt * 28.0, dt * 35.0, dt * 20.0), (ps, ps, ps)))
            peb_keys[pidx].append((min(n_frames - 1, f0 + min(dur, 14)), HIDE, (0, 0, 0), HSCL))
for dp in range(3):
    key_transform(by_label.get(f"FX_DustBurst_{dp}"), dust_keys[dp])
for pi in range(6):
    key_transform(by_label.get(f"FX_DebrisPebble_{pi}"), peb_keys[pi])

# H. Upgraded Palm Energy Blast (Core + Beam + Outer Sheath + 2 Shockwave Rings + Impact Explosion)
b_core = [(0, HIDE, (0, 0, 0), HSCL)]
b_beam = [(0, HIDE, (0, 0, 0), HSCL)]
b_sheath = [(0, HIDE, (0, 0, 0), HSCL)]
b_ring1 = [(0, HIDE, (90, 0, 0), HSCL)]
b_ring2 = [(0, HIDE, (90, 0, 0), HSCL)]
b_expl = [(0, HIDE, (0, 0, 0), HSCL)]
if use_blast:
    for ev in fx_events:
        if ev.get("type") != "palm_blast":
            continue
        cf = int(ev["contact_frame"])
        frs = ev["frames"]
        f_first, f_last = frs[0]["frame"], frs[-1]["frame"]
        b_core.append((max(0, f_first - 1), HIDE, (0, 0, 0), HSCL))
        b_beam.append((max(0, cf - 1), HIDE, (0, 0, 0), HSCL))
        b_sheath.append((max(0, cf - 1), HIDE, (0, 0, 0), HSCL))
        b_ring1.append((max(0, cf - 1), HIDE, (90, 0, 0), HSCL))
        b_ring2.append((max(0, cf - 1), HIDE, (90, 0, 0), HSCL))
        b_expl.append((max(0, cf - 1), HIDE, (0, 0, 0), HSCL))
        for rec in frs:
            fi = int(rec["frame"])
            t = fi - cf
            hp = rec["palm_cm"]
            tp = rec["target_cm"]
            if t < 0:
                u = (t + 7.0) / 7.0
                r = 0.10 + 0.24 * u
                b_core.append((fi, hp, (0, 0, 0), (r, r, r)))
            else:
                fade = 1.0 if t <= 5 else max(0.06, 1.0 - (t - 5.0) / 6.0)
                rc = 0.30 * fade
                b_core.append((fi, hp, (0, 0, 0), (rc, rc, rc)))
                dx = max(35.0, (tp[0] - hp[0]) + 22.0 + 9.0 * t)
                mid = (hp[0] + 0.5 * dx, 0.5 * (hp[1] + tp[1]), hp[2])
                rad = 0.14 * fade
                b_beam.append((fi, mid, (0.0, 90.0, 0.0), (rad, rad, dx / 100.0)))
                b_sheath.append((fi, mid, (t * 25.0, 90.0, 0.0), (rad * 1.85, rad * 1.85, dx / 100.0)))
                rx = tp[0] + 3.5 * t
                r1 = 0.55 + 0.22 * t
                r2 = 0.32 + 0.18 * t
                b_ring1.append((fi, (rx, tp[1] + 14.0, hp[2]), (90.0, 0.0, 0.0), (r1, r1, 1.0)))
                b_ring2.append((fi, (hp[0] + 12.0, hp[1] + 12.0, hp[2]), (90.0, 0.0, 0.0), (r2, r2, 1.0)))
                ex_s = (0.35 + 0.18 * min(t, 4)) * fade
                b_expl.append((fi, (tp[0] + 4.0, tp[1] + 6.0, hp[2]), (0, 0, 0), (ex_s, ex_s, ex_s)))
        ef = min(n_frames - 1, f_last + 1)
        for arr, rot in [(b_core, (0,0,0)), (b_beam, (0,0,0)), (b_sheath, (0,0,0)), (b_ring1, (90,0,0)), (b_ring2, (90,0,0)), (b_expl, (0,0,0))]:
            arr.append((ef, HIDE, rot, HSCL))

key_transform(by_label.get("FX_DBS_BlastCore"), b_core)
key_transform(by_label.get("FX_DBS_BlastBeam"), b_beam)
key_transform(by_label.get("FX_DBS_BlastSheath"), b_sheath)
key_transform(by_label.get("FX_DBS_BlastRing1"), b_ring1)
key_transform(by_label.get("FX_DBS_BlastRing2"), b_ring2)
key_transform(by_label.get("FX_DBS_BlastExplosion"), b_expl)

# I. Camera Cut + Procedural Damped Camera Shake
cam = by_label.get("Engine_StyledCam")
if cam:
    base_loc = cam.get_actor_location()
    base_rot = cam.get_actor_rotation()
    bx, by, bz = float(base_loc.x), float(base_loc.y), float(base_loc.z)
    br, bp, byaw = float(base_rot.roll), float(base_rot.pitch), float(base_rot.yaw)
    if use_camshake:
        cam_keys = [(0, (bx, by, bz), (br, bp, byaw), (1, 1, 1))]
        for ev in dbs_ev.get("camera_shakes", []):
            f0 = int(ev["frame"])
            dur = int(ev.get("duration", 6))
            acm = float(ev.get("amp_cm", 7.0))
            adeg = float(ev.get("amp_deg", 0.9))
            cam_keys.append((max(0, f0 - 1), (bx, by, bz), (br, bp, byaw), (1, 1, 1)))
            for dt in range(dur):
                fi = min(n_frames - 1, f0 + dt)
                decay = (1.0 - dt / float(max(1, dur))) ** 1.3
                s1 = math.sin((dt + 1) * 2.6)
                s2 = math.cos((dt + 1) * 3.4)
                cam_keys.append((fi, (bx + acm * decay * s1, by, bz + acm * 0.7 * decay * s2), (br + adeg * decay * s1, bp + adeg * 0.5 * decay * s2, byaw), (1, 1, 1)))
            cam_keys.append((min(n_frames - 1, f0 + dur), (bx, by, bz), (br, bp, byaw), (1, 1, 1)))
        key_transform(cam, cam_keys)
    cam_binding = seq.add_possessable(cam)
    add_trk = getattr(seq, "add_track", None) or getattr(seq, "add_master_track")
    cut_trk = add_trk(unreal.MovieSceneCameraCutTrack)
    cut_sec = cut_trk.add_section()
    cut_sec.set_range(-10, n_frames)
    if hasattr(cam_binding, "get_binding_id"):
        cut_sec.set_camera_binding_id(cam_binding.get_binding_id())
    else:
        bid = unreal.MovieSceneObjectBindingID()
        bid.set_editor_property("guid", cam_binding.get_id())
        cut_sec.set_editor_property("camera_binding_id", bid)

EAL.save_loaded_asset(seq)
t_fx = time.time() - t_fx0

# 4. Configure MRQ_dbs_scene (1920x1080 @ 30fps)
mrq_name = f"MRQ_{scene_id}"
mrq_path = f"{seq_dir}/{mrq_name}"
if EAL.does_asset_exist(mrq_path):
    EAL.delete_asset(mrq_path)
cfg = AT.create_asset(mrq_name, seq_dir, unreal.MoviePipelinePrimaryConfig, unreal.MoviePipelinePrimaryConfigFactory())
out_dir = os.path.join(RENDER_BASE, scene_id)
os.makedirs(out_dir, exist_ok=True)
out_set = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
out_set.output_directory = unreal.DirectoryPath(out_dir)
out_set.file_name_format = f"{scene_id}.{{frame_number}}"
out_set.output_resolution = unreal.IntPoint(1920, 1080)
out_set.use_custom_frame_rate = True
out_set.output_frame_rate = unreal.FrameRate(fps, 1)
out_set.override_existing_output = True
out_set.use_custom_playback_range = True
out_set.custom_start_frame = range_start
out_set.custom_end_frame = range_end
cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
aa = cfg.find_or_add_setting_by_class(unreal.MoviePipelineAntiAliasingSetting)
aa.spatial_sample_count = 1
aa.temporal_sample_count = 1
aa.override_anti_aliasing = True
aa.anti_aliasing_method = unreal.AntiAliasingMethod.AAM_TSR
EAL.save_loaded_asset(cfg)

# Save updated map (in case PP_DBS_Bloom / pebble mat changed)
lvl_sub.save_current_level()

t_total = time.time() - t_start
res = {
    "scene_id": scene_id,
    "mode": MODE,
    "frame_range": [range_start, range_end],
    "n_render_frames": range_end - range_start,
    "fps": fps,
    "map_path": MAP_PATH,
    "seq_path": seq_path,
    "mrq_path": mrq_path,
    "output_dir": out_dir,
    "map_load_s": round(t_map, 3),
    "anim_write_s": round(t_anim, 3),
    "fx_seq_build_s": round(t_fx, 3),
    "total_in_ue_s": round(t_total, 3),
}
with open(TIMING_OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2)
log(f"SUCCESS {scene_id} mode={MODE} range={range_start}..{range_end} in {t_total:.2f}s")

