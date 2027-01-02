import json, math
T=json.load(open("/workspace/dbs-final/dbs_style_targets.json"))
R=json.load(open("/workspace/dbs-style/dbs_style_rules.json"))
R["version"]="2.0"
R["style_name"]="Dragon Ball Super — approved round-6 targets"
R["targets_file"]="dbs_style_targets.json"
R["map_path"]="/Game/GrokEngineScene/DBS/L_DBSStage_v2"
C=R["classes"]
for k,bands in [("character_skin",2),("character_hair",2),("character_clothing",2),("character_eyes",2)]:
 c=C[k]
 c["shading_model"]={"cel_bands":bands,"ShadeThreshold":-0.10,"WarmBounce":0,"InkInShadow":1,"Cloth3Tone":0,"Hair3Tone":0,"FaceMarks":1 if k=="character_skin" else None}
 c["shading_model"]={a:b for a,b in c["shading_model"].items() if b is not None}
 c["rim_light"]={"enabled":False,"SkinRim":0,"SkyRimWidth":0,"SkyRimAlpha":0}
 c["specular"]={"type":"none"}
C["character_skin"]["description"]="Flat approved skin palette, one hard shadow band; preserves face marks and costume leg bands."
C["character_clothing"]["description"]="Flat two-tone costume; white trim uses its own approved shadow colour."
C["character_hair"]["description"]="Flat two-tone hair with one hard stepped highlight crescent."
C["character_hair"]["specular"]={"type":"stepped_crescent","start":0.80,"end":0.88}
C["character_eyes"]["description"]="Flat two-tone iris, dark pupil and white catchlight; unshaded eye white."
cm=480.0*(36.0/35.0)/1920.0
C["character_outline"]["outline"]={"WidthCm_body":round(2.2*cm,5),"WidthCm_hair":round(1.5*cm,5),"ScreenScale":1,"RefDistCm":480,"outer_px_1080p":2.2,"inner_px_1080p":1.2,"hair_px_1080p":1.5,"color_hex":"#1A1724"}
for k in ["environment_canyon","buildings_props"]:
 C[k]["description"]="Bright golden-orange daylight canyon; hard cel masses, vertical buttresses, warm hatching and cracks, no black ink."
 C[k]["shading_model"]={"cel_bands":2,"hard_edges":True,"hatching":True}
 C[k]["rim_light"]={"enabled":False}
 C[k]["outline"]={"weight_cm":0,"LinesOn":0}
 C[k]["specular"]={"type":"hard_flat_patches"}
 C[k]["depth_fade"]={"enabled":True,"color_hex":"#F2D5A7","max_amount":0.45}
C["sky"]["description"]="Cyan daylight sky fading to pale yellow horizon with flat two-tone cumulus clouds."
C["sky"]["shading_model"]={"top":"#73BFE3","horizon":"#FCF3C2","cloud_tones":2}
C["fx"]["description"]="Hard-edged masked anime FX with limited glow and readable fighters."
C["fx"]["shading_model"]={"unlit":True,"EmissiveGain_energy":1,"EmissiveGain_impact":1,"EmissiveGain_dust":1}
R["characters"]={k:T["assets"][k]["palette"] for k in ["dark","shadow","vroid_e","vroid_f","vroid_g"]}
R["canyon_palette"]=T["assets"]["canyon"]["palette"]
R["fx_rules"]=T["fx_rules"]
R["fx_thresholds"]["limb_smear_speed_cm_per_frame"]=26
R["fx_thresholds"]["power_up_frames"]=30
R["camera"]={"tracking":True,"midpoint_follow":1.0,"distance_cm":480,"height_cm":94,"base_focal_mm":35,"focal_range_mm":[30,40],"pitch_deg":-1.0,"shake_scale":0.35}
R["per_frame_touchups_as_rules"]={
 "impact_frames":"Localized two-frame white-core golden starburst; full-screen inversion disabled.",
 "hit_stop":"Compiler already brakes each hit; preserve contiguous 30 fps frames without Sequencer slomo.",
 "speed_lines":"Fullscreen speed lines disabled to preserve the approved palette; localized impact effects provide emphasis.",
 "limb_smear":"Disabled wide smear planes; fast limbs remain readable.",
 "impact_burst":"One hard-edged starburst followed by one thick shockwave ring.",
 "dust_debris":"Two-tone lumpy ochre dust and small flying rock fragments.",
 "camera_shake":"Small damped camera shake on power-up and heavy hits.",
 "aura_power_up":"Hard-edged cyan flame card behind Dark, rising sparks and ground cracks.",
 "palm_blast_upgrade":"Two opposing hard-edged beams meet midway, hold at the collision, then burst."
}
json.dump(R,open("/workspace/dbs-final/v2/dbs_style_rules.json","w"),indent=2)
