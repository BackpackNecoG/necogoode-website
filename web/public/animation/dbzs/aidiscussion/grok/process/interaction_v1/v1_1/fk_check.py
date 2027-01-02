import json, numpy as np, sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
D=os.path.dirname(HERE)+'/'
SKEL=os.path.join(HERE,'quinn_skeleton.json')
if not os.path.exists(SKEL): SKEL=os.path.join(D,'quinn_skeleton.json')
sk=next(iter(json.load(open(SKEL)).values()))['bones']
by={b['name']:b for b in sk}
def mul(a,b):
 ax,ay,az,aw=a; bx,by,bz,bw=b
 return np.array([aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz],float)
def conj(q): return np.array([-q[0],-q[1],-q[2],q[3]],float)
def rot(q,v): return mul(mul(q,[*v,0]),conj(q))[:3]
RL={};RQ={}
for b in sk:
 n,p=b['name'],b['parent']
 if p not in by: RL[n]=np.array(b['comp_loc'],float);RQ[n]=np.array(b['comp_quat'],float)
 else:
  pq=np.array(by[p]['comp_quat'],float)
  RL[n]=rot(conj(pq),np.array(b['comp_loc'])-np.array(by[p]['comp_loc']))
  RQ[n]=mul(conj(pq),b['comp_quat'])
def fk(c,a,fi,sign=1):
 P={};Q={}
 for b in sk:
  n,p=b['name'],b['parent']
  l,q=RL[n],RQ[n]
  if n in c['tracks'][a]:
   l=np.array(c['tracks'][a][n]['pos'][fi],float);q=np.array(c['tracks'][a][n]['rot'][fi],float)
   if sign<0:q=conj(q)
  if p not in P: P[n]=l;Q[n]=q
  else:
   P[n]=P[p]+rot(Q[p],l);Q[n]=mul(Q[p],q)
 return P,Q
if __name__=='__main__':
 c=json.load(open(sys.argv[1] if len(sys.argv)>1 else D+'compiled_interaction_v1.json'))
 print('root',by['root'])
 for fi in [0,32,83]:
  for a in 'BA':
   P,Q=fk(c,a,fi)
   errs={n:float(np.linalg.norm(P[n]-np.array(c['frames'][fi]['pts'][a][n]))) for n in c['frames'][fi]['pts'][a] if n in P and 'ball' not in n}
   worst=sorted(errs.items(),key=lambda x:-x[1])[:6]
   print(fi,a,'worst FK',[(n,round(e,2)) for n,e in worst])
   print(' ', {n:[round(float(x),1) for x in P[n]] for n in ['pelvis','head','neck_01','upperarm_l','hand_l','hand_r','foot_l']})
 for n in ['root','pelvis','spine_01','spine_02','spine_03','spine_04','spine_05','neck_01','neck_02','head','clavicle_l','upperarm_l','lowerarm_l','hand_l','index_metacarpal_l','index_01_l','index_02_l','index_03_l','middle_01_l','middle_02_l','middle_03_l','pinky_01_l','thumb_01_l','thumb_02_l','thumb_03_l']:
  print(n,by[n]['parent'],by[n]['comp_loc'],by[n]['comp_quat'])
