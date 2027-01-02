#!/usr/bin/env python3
"""V1.1: rebuild arm and wrist tracks against actual hierarchical FK."""
import json, math, copy, runpy, os
import numpy as np
from fk_check import *

O=os.path.dirname(os.path.abspath(__file__))+'/'
ns=runpy.run_path(O+'compile_interaction_v1.py')
scene=ns['scene']; comp=ns['compiled']
def unit(v):
 v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-12)
def aa(axis,ang):return ns['q_axis_angle'](unit(axis),ang)
def two(u,v):return ns['q_from_two_vecs'](unit(u),unit(v))
def basis(f,p):
 f=unit(f);p=np.asarray(p,float)-f*np.dot(p,f);p=unit(p)
 return np.column_stack([f,p,np.cross(f,p)])
def matq(m):
 t=np.trace(m)
 if t>0:
  s=math.sqrt(t+1)*2;w=.25*s;x=(m[2,1]-m[1,2])/s;y=(m[0,2]-m[2,0])/s;z=(m[1,0]-m[0,1])/s
 elif m[0,0]>m[1,1] and m[0,0]>m[2,2]:
  s=math.sqrt(1+m[0,0]-m[1,1]-m[2,2])*2;w=(m[2,1]-m[1,2])/s;x=.25*s;y=(m[0,1]+m[1,0])/s;z=(m[0,2]+m[2,0])/s
 elif m[1,1]>m[2,2]:
  s=math.sqrt(1+m[1,1]-m[0,0]-m[2,2])*2;w=(m[0,2]-m[2,0])/s;x=(m[0,1]+m[1,0])/s;y=.25*s;z=(m[1,2]+m[2,1])/s
 else:
  s=math.sqrt(1+m[2,2]-m[0,0]-m[1,1])*2;w=(m[1,0]-m[0,1])/s;x=(m[0,2]+m[2,0])/s;y=(m[1,2]+m[2,1])/s;z=.25*s
 return unit([x,y,z,w])
R={b['name']:np.array(b['comp_loc'],float) for b in sk}
RQW={b['name']:unit(b['comp_quat']) for b in sk}
hands={}
for s in 'lr':
 f=unit(R['middle_01_'+s]-R['hand_'+s])
 across=R['index_01_'+s]-R['pinky_01_'+s]
 p=unit(np.cross(f,across))
 inward=np.array([-1.,0,0]) if s=='l' else np.array([1.,0,0])
 if np.dot(p,inward)<0:p=-p
 p=unit(p-f*np.dot(p,f))
 hands[s]=(f,p)

def active(gf):
 return [c for c in scene['interaction_constraints'] if c['golden_start']<=gf<=c['golden_end']]

palm_dots=[]
for fi,rec in enumerate(comp['frames']):
 gf=rec['golden_frame']
 P={};W={}
 for a in 'AB':P[a],W[a]=fk(comp,a,fi)
 cons={(c['source_actor'],c['source_bone'][-1]):c for c in active(gf)}
 for a in 'AB':
  chest=unit(rec['ori'][a]['chest'])
  fwd=rot(chest,[0,1,0]);fwd[2]=0;fwd=unit(fwd)
  for s in 'lr':
   ua,la,ha='upperarm_'+s,'lowerarm_'+s,'hand_'+s
   con=cons.get((a,s))
   if con:
    target=P[con['target_actor']][con['target_bone']]+np.array(con['target_offset_cm'],float)
   else:
    target=np.array(rec['pts'][a][ha],float)
    # Opening of shot 4: left fighter counter-punches toward right fighter.
    if rec['segment_id']=='shot4_kick' and gf<176:
      punch=math.exp(-((gf-170)/5.0)**2)
      if a=='B' and s=='l':
        target=P[a]['upperarm_'+s]+fwd*(25+26*punch)+np.array([0,-8,5+8*punch])
      elif a=='A':
        target=P[a]['upperarm_'+s]+fwd*22+np.array([0,0,10])
   outward=P[a][ua]-P[a]['spine_05'];outward[2]=0;outward=unit(outward)
   pole=np.array([0.,0.,-.8])+outward*.35
   if con and con['target_bone']=='neck_02':
     pole+=np.array([0.,np.sign(con['target_offset_cm'][1])*.35,0.])
   elbow,hand,bend=ns['solve_2bone_ik'](P[a][ua],target,ns['L_UA'],ns['L_LA'],pole,5,148)
   # Upper arm
   d0=W[a][by[ua]['parent']]
   parent_delta=mul(d0,conj(RQW[by[ua]['parent']]))
   rv=rot(parent_delta,R[la]-R[ua])
   delta_u=mul(two(rv,elbow-P[a][ua]),parent_delta)
   W[a][ua]=unit(mul(delta_u,RQW[ua]))
   rv=rot(delta_u,R[ha]-R[la])
   delta_l=mul(two(rv,hand-elbow),delta_u)
   W[a][la]=unit(mul(delta_l,RQW[la]))

   f0,p0=hands[s]
   if con and con.get('palm_inward',True):
     center=P[con['target_actor']][con['target_bone']].copy()
     f=unit(con['finger_direction'])
     palm_center=hand+f*5.5
     toward=center-palm_center
     p=unit(toward-f*np.dot(toward,f))
     delta_h=matq(basis(f,p)@basis(f0,p0).T)
     palm_dots.append(float(np.dot(p,unit(toward))))
   else:
     delta_h=delta_l

   W[a][ha]=unit(mul(delta_h,RQW[ha]))
   # Propagate unchanged hand children, then curl fingers toward the palm.
   hp=ns['get_hand_pose_params'](a,s,gf)
   local={}
   for bn in [ua,la,ha]:
    local[bn]=unit(mul(conj(W[a][by[bn]['parent']]),W[a][bn]))
   # metacarpal inheritance
   hand_bones=[b['name'] for b in sk if b['name'] in comp['tracks'][a] and b['name'].endswith('_'+s) and b['name'].startswith(('thumb','index','middle','ring','pinky'))]
   # Compute desired world rotations for every descendant, including metacarpals.
   in_hand={ha}
   for b in sk:
    n=b['name'];pn=b['parent']
    if pn not in in_hand:continue
    in_hand.add(n)
    if n in hand_bones:
      fname=n.split('_')[0];joint=n.split('_')[1]
      curl=float(hp['curl_'+fname])
      parent_delta_f=mul(W[a][pn],conj(RQW[pn]))
      if n.endswith('01_'+s):
        child=fname+'_02_'+s
      elif n.endswith('02_'+s):
        child=fname+'_03_'+s
      else:
        child=None
      direction=parent_delta_f
      finger_dir=unit(rot(parent_delta_f, (R[child]-R[n]) if child else (R[n]-R[pn])))
      palm=unit(rot(delta_h,p0))
      axis=np.cross(finger_dir,palm)
      if np.linalg.norm(axis)<1e-5:axis=np.cross(rot(delta_h,f0),palm)
      angles=(25,35,30) if fname=='thumb' else (58,68,48)
      idx={'01':0,'02':1,'03':2}[joint]
      q=aa(axis,math.radians(angles[idx]*curl))
      W[a][n]=unit(mul(q,mul(W[a][pn],RQ[n])))
      if con and con['target_bone']=='neck_02' and joint=='01' and fname!='thumb':
        spread={'index':1.0,'middle':.3,'ring':-.4,'pinky':-1.1}[fname]*float(hp.get('spread_deg',0))
        toward_index=unit(rot(delta_h,R['index_01_'+s]-R['pinky_01_'+s]))
        desired=unit(finger_dir+toward_index*math.tan(math.radians(spread)))
        W[a][n]=unit(mul(two(finger_dir,desired),W[a][n]))
    else:
      W[a][n]=unit(mul(W[a][pn],RQ[n]))
   for bn in hand_bones:
    local[bn]=unit(mul(conj(W[a][by[bn]['parent']]),W[a][bn]))

   # Keep supporting feet level with the ground.
   fn='foot_'+s
   if not (rec['segment_id']=='shot4_kick' and a=='A' and s=='l'):
      W[a][fn]=unit(mul(np.array(rec['ori'][a]['pelvis'],float),RQW[fn]))
      local[fn]=unit(mul(conj(W[a][by[fn]['parent']]),W[a][fn]))
   for bn,q in local.items():
      comp['tracks'][a][bn]['rot'][fi]=[round(float(x),7) for x in q]
   rec['arm_bends'][a][s]=bend

 # Synchronize reported joints and measurements with final animation tracks.
 final={a:fk(comp,a,fi)[0] for a in 'AB'}
 for a in 'AB':
  for n in rec['pts'][a]:
   if n in final[a]:rec['pts'][a][n]=[round(float(x),4) for x in final[a][n]]
 rec['constraint_errors']=[]
 for c in active(gf):
  t=final[c['target_actor']][c['target_bone']]+np.array(c['target_offset_cm'])
  rec['constraint_errors'].append({'id':c['id'],'err_cm':round(float(np.linalg.norm(final[c['source_actor']][c['source_bone']]-t)),4)})
 rec['max_penetration_cm']=0.0
 for cn,ca in scene['collision']['capsules'].items():
  dist=ns['seg_seg_dist'](final['A'][ca['a']],final['A'][ca['b']],final['B'][ca['a']],final['B'][ca['b']])[0]
  rec['max_penetration_cm']=max(rec['max_penetration_cm'],round(max(0.,2*ca['r_cm']-dist),4))

# Append a dedicated close-up replay of the clinch into the same render.
src_index={r['golden_frame']:i for i,r in enumerate(comp['frames'])}
for seg in scene['segments']:
 if not seg.get('repeat_of'):continue
 for gf in range(seg['golden_start'],seg['golden_end']+1):
  i=src_index[gf]
  r=copy.deepcopy(comp['frames'][i]);r['segment_id']=seg['segment_id']
  comp['frames'].append(r)
  for a in 'AB':
   for bn,td in comp['tracks'][a].items():
    td['pos'].append(td['pos'][i]);td['rot'].append(td['rot'][i])

# Quaternion hemisphere continuity
for a in 'AB':
 for td in comp['tracks'][a].values():
  for i in range(1,len(td['rot'])):
   if np.dot(td['rot'][i-1],td['rot'][i])<0:td['rot'][i]=[-x for x in td['rot'][i]]

comp['n_frames']=len(comp['frames'])
comp['schema_version']='compiled_interaction_v1_1'
comp['stage']=scene['stage']
json.dump(comp,open(O+'compiled_interaction_v1.json','w'))
print('Final frames',comp['n_frames'],
 'max grip',max(e['err_cm'] for r in comp['frames'] for e in r['constraint_errors']),
 'max penetration',max(r['max_penetration_cm'] for r in comp['frames']),
 'min palm alignment',min(palm_dots))
for s in 'lr':print('palm',s,hands[s])
fi=32
for a,s in [('B','r'),('A','l')]:
 p,_=fk(comp,a,fi);b='A' if a=='B' else 'B';pp,_=fk(comp,b,fi)
 print(a,s,'neck',np.round(pp['neck_02'],1),'hand',np.round(p['hand_'+s],1),
       {f: [np.round(p[f+'_'+j+'_'+s],1).tolist() for j in ['01','03']] for f in ['index','middle','pinky','thumb']})
