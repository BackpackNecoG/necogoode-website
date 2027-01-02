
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
MAP_PATH = f"{DBS_ROOT}/L_DBSStage_v2"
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
    aname = f"AS_dbs_v2_{slot}"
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

# V2: hard-edged localized animation effects. All keys are constant per frame,
# preventing interpolation streaks when effects appear or disappear.
RULES = json.load(open(r"C:\AI\Tools\anim-studio\grok_engine\dbs\final\dbs_style_rules.json", encoding="utf-8"))
VERTICAL = (90.0, 0.0, 0.0)
tracks_v2 = {}

def put(label, fi, loc, sx, sy, rot=VERTICAL):
    if label not in by_label:
        return
    if label not in tracks_v2:
        tracks_v2[label] = {}
    if 1 <= int(fi) < n_frames:
        tracks_v2[label][int(fi)] = (tuple(loc), tuple(rot), (max(.001, sx), max(.001, sy), 1.0))

key_pp_weight(by_label.get("PP_DBS_Impact"), [(0, 0.0)])
heavy_contacts = [c for c in contacts if c.get("severity") == "heavy"]

# Speed lines only for major moments, and much weaker than the previous pass.
spd_keys = {0: 0.0}
if use_pp:
    for fi in range(1, n_frames):
        val = 0.0
        for c in heavy_contacts:
            dt = fi - int(c["global_frame"])
            if -2 <= dt <= 4:
                val = 0.0  # Full-screen speed lines obscure the approved daylight palette.
        spd_keys[fi] = val
key_pp_weight(by_label.get("PP_DBS_SpeedLines"), sorted(spd_keys.items()))

# Power-up aura stays behind Dark so his face and costume remain readable.
if use_aura:
    for pu in dbs_ev.get("power_up", []):
        start, end = int(pu["start_frame"]), int(pu["end_frame"])
        for rec in pu["samples"]:
            fi = int(rec["frame"])
            u = (fi-start)/float(max(1,end-start))
            grow = min(1.0, .35+u*3.0) * min(1.0, max(.0,(1.0-u)*8.0+.15))
            g=rec["ground_cm"]
            h=195.0*grow
            put("FXV2_Aura_0",fi,(g[0],g[1]-120.0,h*.48),1.30*grow*(1+.035*math.sin(fi*1.7)),h/100.0)
            cr=.30+1.8*min(1.0,u*1.8)
            put("FX_GroundCrack_A",fi,(g[0],g[1],2.0),cr,cr,(0,0,0))
            for si in range(6):
                ang=si*math.pi/3.0+fi*.13
                z=12.0+((fi*8.0+si*31.0)%175.0)
                ss=.07+.05*math.sin(math.pi*u)
                put(f"FX_AuraSpark_{si}",fi,(g[0]+math.cos(ang)*62.0,g[1]-100.0,z),ss,ss*1.7)
        # Short ground shockwave at the surge.
        peak=int((start+end)*.5)
        rec=pu["samples"][min(len(pu["samples"])-1,max(0,peak-start))]
        for dt in range(5):
            g=rec["ground_cm"]
            rr=.65+dt*.38
            put("FXV2_Ring_2",peak+dt,(g[0],g[1],3.0),rr,rr,(0,0,0))

# Contacts: two-frame star, then one four-frame thick ring.
if use_impacts:
    for idx,c in enumerate(contacts):
        cf=int(c["global_frame"])
        loc=c["impact_world_cm"]
        heavy=c.get("severity")=="heavy"
        if c.get("kind") in ("grab",):
            continue
        pool=idx%3
        size=.82 if heavy else .55
        if "finisher" in str(c.get("beat_id","")) or "backfist_ko" in str(c.get("beat_id","")).lower():
            size=1.00
        is_clash="clash" in str(c.get("beat_id",""))
        if not is_clash:
            for dt in range(2):
                put(f"FXV2_Star_{pool}",cf+dt,(loc[0],loc[1]+65.0,loc[2]),size*(1 if dt==0 else .88),size*(1 if dt==0 else .88),(90,0,0))
            for dt in range(4):
                rr=size*(.85+.16*dt)
                put(f"FXV2_Ring_{idx%2}",cf+2+dt,(loc[0],loc[1]+55.0,loc[2]),rr,rr)

# Dust and debris.
if use_smear_dust:
    debris=EAL.load_asset("/Game/Sets/CanyonDBZ_v1_dev3/Meshes/SM_Boulder_D")
    dsize=100.0
    if debris:
        bb=debris.get_bounding_box()
        dsize=max(1.0,bb.max.x-bb.min.x,bb.max.y-bb.min.y,bb.max.z-bb.min.z)
    for idx,ev in enumerate(dbs_ev.get("dust_debris",[])):
        f0=int(ev["frame"]);dur=int(ev.get("duration",14));loc=ev["loc_cm"]
        pool=idx%4
        for dt in range(dur):
            u=dt/float(max(1,dur-1))
            env=min(1.0,(dt+1)/3.0)*(1.0-max(0.0,(u-.55)/.45))
            for side,group in [(-1,"DustL"),(1,"DustR")]:
                ss=(.40+.65*u)*env*float(ev.get("scale",1.0))
                put(f"FXV2_{group}_{pool}",f0+dt,(loc[0]+side*(30+65*u),loc[1]-45.0,10+18*ss+8*u),ss,ss*.65)
        for pi in range(3):
            pidx=(idx*3+pi)%6
            vx=(pi-1)*9.0+(3.0 if idx%2==0 else -3.0)
            for dt in range(min(dur,12)):
                z=max(4.0,12.0+(12.0+pi*3.0)*dt-1.35*dt*dt)
                ps=(7.0+2.0*pi)/dsize
                label=f"FX_DebrisPebble_{pidx}"
                put(label,f0+dt,(loc[0]+vx*dt,loc[1]+35.0,z),ps,ps,(dt*28.0,dt*35.0,0))
                if label in tracks_v2 and f0+dt in tracks_v2[label]:
                    ll,rr,ssc=tracks_v2[label][f0+dt]
                    tracks_v2[label][f0+dt]=(ll,rr,(ps,ps,ps))

# Palm energy: Dark and Shadow fire opposing blasts into a central collision.
if use_blast:
    for ev in fx_events:
        if ev.get("type")!="palm_blast":continue
        cf=int(ev["contact_frame"])
        frs=list(ev["frames"])
        if ev.get("clash"):
            # Fire during the widest approach, before the fighters close into melee range.
            beat=next((b for b in data.get("beats",[]) if b.get("beat_id")==ev.get("beat_id")),None)
            b0=int(beat["global_frames"][0]) if beat else max(1,cf-22)
            candidates=list(range(max(1,b0+2),cf+1))
            def separation_at(f):
                return actors_data["B"]["world_bones_cm"][f]["LowerTorso"][0]-actors_data["A"]["world_bones_cm"][f]["LowerTorso"][0]
            wide=max(candidates,key=separation_at) if candidates else cf
            fire=max(1,wide-3)
            end=cf+5
            for fi in range(max(1,fire-4),min(n_frames-1,end)+1):
                aa=actors_data["A"]["world_bones_cm"][fi]
                bb=actors_data["B"]["world_bones_cm"][fi]
                ac,bc=aa["Chest"],bb["Chest"]
                # Origins follow the fighters' hands when distinct, otherwise extend from chest.
                ah=max([aa["LeftHand"],aa["RightHand"]],key=lambda v:v[0])
                bh=min([bb["LeftHand"],bb["RightHand"]],key=lambda v:v[0])
                xa=max(ac[0]+18.0,min(ah[0],ac[0]+55.0))
                xb=min(bc[0]-18.0,max(bh[0],bc[0]-55.0))
                yy=max(ac[1],bc[1],ah[1],bh[1])+45.0
                zz=115.0
                t=fi-fire
                if t<0:
                    orb=.16+.07*(t+4)
                    put("FXV2_CoreA_0",fi,(xa,yy+3,zz),orb,orb)
                    put("FXV2_CoreB_0",fi,(xb,yy+3,zz),orb,orb)
                    continue
                mid0=.5*(xa+xb)
                if fi<cf:
                    mid=mid0+math.sin(t*.9)*min(8.0,max(0.0,(xb-xa)*.08))
                    travel=min(1.0,(t+1)/3.0)
                    left_end=xa+(mid-xa)*travel
                    right_end=xb+(mid-xb)*travel
                    thick=.25+.035*math.sin(t*2.0)
                    if xb-xa>12:
                        put("FXV2_BeamA_0",fi,((xa+left_end)*.5,yy,zz),max(.01,(left_end-xa)/100.0),thick)
                        put("FXV2_BeamB_0",fi,((xb+right_end)*.5,yy,zz),max(.01,(xb-right_end)/100.0),thick)
                    if t>=2:
                        pulse=min(.72,max(.38,(xb-xa)/100.0*.48))+.06*math.sin(t*1.7)
                        put("FXV2_Clash_0",fi,(mid,yy+5,zz),pulse,pulse*1.2)
                else:
                    dt=fi-cf
                    if dt<2:
                        put("FXV2_Clash_1",fi,(mid0,yy+8,zz),.65,.65)
                    else:
                        rr=.55+.13*dt
                        put("FXV2_Ring_2",fi,(mid0,yy+4,zz),rr,rr)
            continue


# First-class Engine Ki Physics: animate every projectile along its simulated trajectory + clashes/explosions
ki_phys = data.get("ki_physics") or {}
if use_blast and ki_phys:
    for idx_p, proj in enumerate(ki_phys.get("projectiles", [])):
        lbl = "FXV2_CoreA_0" if proj.get("shooter") == "A" else "FXV2_CoreB_0"
        rad_s = max(0.22, float(proj.get("radius_cm", 16.0)) / 36.0)
        for tr in proj.get("trajectory", []):
            fi = int(tr["frame"])
            p = tr["pos_cm"]
            put(lbl, fi, (p[0], p[1] + 55.0, p[2]), rad_s, rad_s)
    for idx_e, ex in enumerate(ki_phys.get("explosions", [])):
        f0 = int(ex["frame"])
        dur = int(ex.get("duration_frames", 8))
        p = ex["pos_cm"]
        sc_e = float(ex.get("scale", 1.1))
        for dt in range(dur):
            if dt < 3:
                put(f"FXV2_Clash_{idx_e % 2}", f0 + dt, (p[0], p[1] + 62.0, p[2]), sc_e * (0.75 + 0.15 * dt), sc_e * (0.85 + 0.12 * dt))
                put(f"FXV2_Star_{idx_e % 3}", f0 + dt, (p[0], p[1] + 68.0, p[2]), sc_e * 0.90, sc_e * 0.90)
            rr = sc_e * (0.55 + 0.18 * dt)
            put(f"FXV2_Ring_{idx_e % 3}", f0 + dt, (p[0], p[1] + 58.0, p[2]), rr, rr)

for label,frames in tracks_v2.items():
    keys=[(0,HIDE,VERTICAL,HSCL)]
    for fi in range(1,n_frames):
        if fi in frames:
            keys.append((fi,*frames[fi]))
        elif fi-1 in frames or fi==1:
            keys.append((fi,HIDE,VERTICAL,HSCL))
    key_transform(by_label[label],keys,constant_interp=True)

# Tracking camera: follow the pair midpoint and zoom according to their separation.
camera_records=[]
cam=by_label.get("Engine_StyledCam")
if cam:
    cfgcam=RULES["camera"]
    fmin,fmax=cfgcam["focal_range_mm"]
    dist=float(cfgcam["distance_cm"])
    cc=cam.get_cine_camera_component()
    try:
        fsensor=cc.get_editor_property("filmback")
        sw=float(fsensor.sensor_width);sh=float(fsensor.sensor_height)
    except Exception:
        sw,sh=36.0,20.25
    sx=sy=sz=focal=None
    cam_keys=[]
    for fi in range(n_frames):
        pts={"A":actors_data["A"]["world_bones_cm"][min(fi,len(actors_data["A"]["world_bones_cm"])-1)],
             "B":actors_data["B"]["world_bones_cm"][min(fi,len(actors_data["B"]["world_bones_cm"])-1)]}
        aa=pts["A"]["LowerTorso"];bb=pts["B"]["LowerTorso"]
        xs=[float(v[0]) for bones in pts.values() for k,v in bones.items() if isinstance(v,(list,tuple)) and len(v)>=3]
        zs=[float(v[2]) for bones in pts.values() for k,v in bones.items() if isinstance(v,(list,tuple)) and len(v)>=3]
        separation=abs(bb[0]-aa[0])
        tx=.5*(aa[0]+bb[0])
        # Include extended limbs, especially during the knockdown.
        tx=.65*tx+.35*(.5*(min(xs)+max(xs)))
        ty=.5*(aa[1]+bb[1])
        needed_w=max(separation+175.0,max(xs)-min(xs)+115.0,300.0)
        needed_h=max(265.0,max(zs)+110.0)
        target_f=min(fmax,dist*sw/needed_w,dist*sh/needed_h)
        target_f=max(fmin,target_f)
        if sx is None:
            sx,sy,sz,focal=tx,ty,float(cfgcam["height_cm"]),target_f
        elif fi>0:
            sx+=.22*(tx-sx)
            sy+=.15*(ty-sy)
            focal+=(.28 if target_f<focal else .12)*(target_f-focal)
        ox=oz=roll=0.0
        if use_camshake:
            for ev in dbs_ev.get("camera_shakes",[]):
                dt=fi-int(ev["frame"])
                dur=int(ev.get("duration",6))
                if 0<=dt<dur:
                    decay=(1.0-dt/float(dur))**1.3*float(cfgcam.get("shake_scale",.35))
                    ox+=float(ev.get("amp_cm",4))*decay*math.sin((dt+1)*2.6)
                    oz+=float(ev.get("amp_cm",4))*decay*.6*math.cos((dt+1)*2.6)
                    roll+=float(ev.get("amp_deg",.4))*decay*math.sin((dt+1)*2.6)
        # Slight upward framing reveals sky; compensate by lowering camera rather than cropping feet.
        pitch=float(cfgcam["pitch_deg"])
        loc=(sx+ox,dist+ty,sz+oz)
        rot=(roll,pitch,-90.0)
        cam_keys.append((fi,loc,rot,(1,1,1)))
        camera_records.append({"frame":fi,"location":[round(v,3) for v in loc],"rotation":[round(v,3) for v in rot],"focal_mm":round(focal,4),"separation_cm":round(separation,3)})
    key_transform(cam,cam_keys,constant_interp=True)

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

    cc = cam.get_cine_camera_component()
    cb = seq.add_possessable(cc)
    cb.set_parent(cam_binding)
    ft = cb.add_track(unreal.MovieSceneFloatTrack)
    ft.set_property_name_and_path("CurrentFocalLength", "CurrentFocalLength")
    fs = ft.add_section()
    fs.set_range(0, n_frames)
    fch = fs.get_all_channels()[0]
    for fi, rec in enumerate(camera_records):
        fch.add_key(unreal.FrameNumber(fi), float(rec["focal_mm"]), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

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
with open(os.path.join(os.path.dirname(TIMING_OUT), "camera_track_v2.json"), "w", encoding="utf-8") as cfout:
    json.dump(camera_records, cfout)
with open(TIMING_OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2)
log(f"SUCCESS {scene_id} mode={MODE} range={range_start}..{range_end} in {t_total:.2f}s")

