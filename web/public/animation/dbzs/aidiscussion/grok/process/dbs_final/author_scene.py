import json, copy, os, subprocess, time
P="/workspace/goodolgaming/necogoode-website/web/public/animation/dbzs/aidiscussion/grok/process/"
src=json.load(open(P+"engine_fight_feel/scene_script.json"))
old=src["beats"]
s={k:copy.deepcopy(v) for k,v in src.items() if k!="beats"}
s["scene_id"]="dbs_canyon_reversal_v2"
beats=[]
def add(i,bid,label,act,**kw):
 b=copy.deepcopy(old[i]) if isinstance(i,int) else dict(i)
 b.update(beat_id=f"b{len(beats):02d}_{bid}",label=f"{len(beats)}. {label}",act=act)
 b.update(kw)
 beats.append(b)
 return b

add(0,"standoff","Standoff: rivals circle and lock eyes","standoff",
 move_id="move.capture.dodge_slip_R_v1",src_start=4,src_end=38,target_frames=40,blend_frames=0,sep_scale=1.85,contact_label=None)
add(0,"dark_power_up","Dark draws on his ki","power_up",
 move_id="move.capture.guard_block_high_v1",src_start=0,src_end=39,target_frames=48,blend_frames=6,sep_scale=1.7,contact_label=None,intent="power_up")
add(5,"shadow_probes","First trade: Shadow dashes in","trades",
 src_start=4,src_end=32,target_frames=32)
beats[-1]["defender"]["force"]="light"
add(0,"trade_slip","Dark and Shadow reset, testing range","trades",
 move_id="move.capture.dodge_sway_back_v1",src_start=18,src_end=38,target_frames=24,blend_frames=6,sep_scale=1.25,contact_label=None)
add(1,"dark_returns_trade","Dark returns a punch to Shadow","trades",target_frames=34)

add(7,"dark_leap_turns_fight","Dark takes over with a leaping punch","dark_pressure",target_frames=44)
add(2,"dark_clinch","Dark grabs Shadow's collar","dark_pressure",target_frames=28)
add(3,"dark_knee","Dark drives a knee into Shadow","dark_pressure",target_frames=30)

add(4,"shadow_breaks","Shadow breaks free and shoves Dark away","shadow_counter",target_frames=30)
add(6,"shadow_counter_elbow","Shadow counter: back elbow","shadow_counter",target_frames=38)
add(8,"shadow_counter_knee","Shadow completes the comeback with a jumping knee","shadow_counter",target_frames=44)

add(9,"palm_blast_clash","Both fighters fire palm blasts that collide","palm_clash",
 target_frames=54,effect="palm_blast_clash",sep_scale=1.0)

add(10,"dark_finisher","Dark closes in and finishes with a spinning backfist","finisher",target_frames=64)
s["beats"]=beats
s["substitutions"]=[
 {"beat":"standoff","requested":"moving face-off","used":"move.capture.dodge_slip_R_v1","note":"Paired footwork substitute so both fighters keep moving."},
 {"beat":"power_up","requested":"power_up_aura","used":"move.capture.guard_block_high_v1","note":"power_up_aura clips are tagged catalogue_rejected and solo charge moves align to a contact. Paired bracing guard keeps both fighters moving at range while the aura builds."},
 {"beat":"palm_blast_clash","requested":"paired palm clash","used":"move.mocap.keyframes_proc_chibi_lunge_palm","note":"Closest library palm move; DBS effects draw opposing blasts from both fighters."}
]
os.makedirs("/workspace/dbs-final/v2",exist_ok=True)
json.dump(s,open("/workspace/dbs-final/scene_script.json","w"),indent=2)
print("estimated",sum(b["target_frames"] for b in beats)-8*(len(beats)-1))
