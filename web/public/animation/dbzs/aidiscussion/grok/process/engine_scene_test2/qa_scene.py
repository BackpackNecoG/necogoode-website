
#!/usr/bin/env python3
"""Supplementary geometric QA for the compiled scene."""
import argparse,json,sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scene_compile as c

ap=argparse.ArgumentParser()
ap.add_argument("--compiled",required=True)
ap.add_argument("--out",required=True)
ap.add_argument("--skel-info",default=c.DEFAULT_SKEL_INFO)
args=ap.parse_args()
d=json.load(open(args.compiled))
sk=json.load(open(args.skel_info))
world={}
for actor in d["cast"]:
 s=actor["slot"];solver=c.UESkeletonSolver(sk[actor["body"]])
 tr=d["actors"][s]["tracks"];frames=[]
 for fi in range(d["n_frames"]):
  pos={};qs={}
  for bn in solver.order:
   if bn in tr:
    lp=np.array(tr[bn]["pos"][fi]);lq=np.array(tr[bn]["rot"][fi])
   else:
    lp=solver.rest_local_pos[bn];lq=solver.rest_local_q[bn]
   p=solver.parent[bn]
   if p not in pos:pos[bn]=lp;qs[bn]=lq
   else:
    pos[bn]=pos[p]+c.q_rot(qs[p],lp)
    qs[bn]=c.q_mul(qs[p],lq)
  frames.append(pos)
 world[s]=frames

sep=[]
torso_overlap=[]
for fi in range(d["n_frames"]):
 a=world["A"][fi];b=world["B"][fi]
 dx=float(b["pelvis"][0]-a["pelvis"][0])
 sep.append(dx)
 hit=False
 for src,dst in [(a,b),(b,a)]:
  p0=dst["pelvis"];p1=dst["neck_01"]
  axis=p1-p0
  for bn in ["spine_03","head","pelvis"]:
   v=src[bn]
   t=float(np.clip(np.dot(v-p0,axis)/max(float(np.dot(axis,axis)),1e-6),0,1))
   if np.linalg.norm(v-(p0+t*axis))<12.0:hit=True
 if hit:torso_overlap.append(fi)

feet={}
for s in ["A","B"]:
 steps=[];fast=0
 for bn in ["foot_l","foot_r"]:
  for fi in range(1,d["n_frames"]):
   p0=world[s][fi-1][bn];p1=world[s][fi][bn]
   if p0[2]<9.5 and p1[2]<9.5 and world[s][fi]["pelvis"][2]>55:
    dist=float(np.hypot(*(p1-p0)[:2]))
    steps.append(dist)
    if dist>=5:fast+=1
 feet[s]={"near_floor_samples":len(steps),"median_cm_per_frame":round(float(np.median(steps)),2),
          "p95_cm_per_frame":round(float(np.percentile(steps,95)),2),
          "max_cm_per_frame":round(float(np.max(steps)),2),"samples_at_or_above_5cm":fast}

out={
 "minimum_pelvis_x_separation_cm":round(min(sep),1),
 "minimum_separation_frame":int(np.argmin(sep)),
 "pelvis_crossing_frames":[i for i,x in enumerate(sep) if x<10],
 "torso_core_overlap_frames":torso_overlap,
 "torso_core_overlap_note":"Frames where a pelvis, spine_03 or head joint comes within 12 cm of the opponent's pelvis-to-neck axis. Limbs are not included.",
 "near_floor_foot_motion_unfiltered":feet,
 "unfiltered_note":"Includes running, stepping and spins; complements the existing planted-foot metric, which excludes steps of 5 cm/frame or more."
}
json.dump(out,open(args.out,"w"),indent=2)
print(json.dumps(out,indent=2))
