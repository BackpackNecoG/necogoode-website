import json, glob, gzip, math, os
LIB='/workspace/ga64/lib/moves'; SH='/workspace/ga64/fk/out_sh'
def load(p):
    return json.load(gzip.open(p,'rt')) if p.endswith('.gz') else json.load(open(p))
def sub(a,b): return [a[i]-b[i] for i in range(3)]
def dot(a,b): return sum(a[i]*b[i] for i in range(3))
def nrm(a): return math.sqrt(dot(a,a))
def ang(a,b,c):
    u=sub(a,b); v=sub(c,b)
    return math.degrees(math.acos(max(-1,min(1,dot(u,v)/(nrm(u)*nrm(v))))))
rows=[]
for p in sorted(glob.glob(LIB+'/*')):
    m=load(p); mid=m['move_id']
    if mid.startswith('move.capture.'): continue
    fp=f'{SH}/{mid}.fk.json'
    if not os.path.exists(fp): continue
    fk=json.load(open(fp))
    slot='A' if 'A' in fk['slots'] else (sorted(fk['slots'])[0] if fk['slots'] else None)
    if not slot: continue
    fr=fk['slots'][slot]['frames']
    if len(fr)<5 or fr[0].get('shoulder_l') is None: continue
    H=float(fk['slots'][slot].get('stature_m') or 1.75)
    intent=m.get('intent') or {}
    if intent.get('action')!='strike' and 'hook' not in mid and 'punch' not in mid: continue
    c=m.get('contact') or {}
    cf=c.get('frame')
    if cf is None: cf=((m.get('phases') or {}).get('contact') or {}).get('frame')
    if cf is None: continue
    cf=max(2,min(len(fr)-1,int(cf)))
    for s in 'lr':
        seq=[]; ok=True
        for f in fr:
            if any(f.get(k) is None for k in ('shoulder_'+s,'elbow_'+s,'hand_'+s,'foot_l','foot_r')): ok=False; break
            lat=sub(f['foot_l'],f['foot_r']); lat[2]=0; L=nrm(lat) or 1; lat=[x/L for x in lat]; fwd=[-lat[1],lat[0],0]
            sh=sub(f['hand_'+s],f['shoulder_'+s]); sg=1 if s=='l' else -1
            seq.append((sg*dot(sh,lat)/H, dot(sh,fwd)/H, sh[2]/H, ang(f['shoulder_'+s],f['elbow_'+s],f['hand_'+s])))
        if not ok: continue
        # swing portion: last frames before contact where hand is already near head height
        best=None
        for w in range(max(0,cf-10), cf-1):
            seg=seq[w:cf+1]
            if min(x[2] for x in seg) < 0.0: continue
            lat_travel=seg[-1][0]-min(x[0] for x in seg[:-1])
            up_change=abs(seg[-1][2]-min(seg, key=lambda x:x[0])[2])
            if best is None or lat_travel>best[0]: best=(lat_travel, up_change, w)
        if not best: continue
        rows.append(dict(mid=mid,q=m.get('quality','ok'),side=s,cf=cf,eff=c.get('effector'),elbow=round(seq[cf][3],1),
            lat_travel=round(best[0],3),up_change=round(best[1],3),w=best[2],end_up=round(seq[cf][2],3),end_fwd=round(seq[cf][1],3),
            strike=intent.get('strike_type'),target=intent.get('target')))
c=[r for r in rows if 70<=r['elbow']<=110 and r['lat_travel']>=0.12 and r['up_change']<=0.08]
print('rows',len(rows),'cands',len(c))
for r in sorted(c,key=lambda r:(r['side']!='l', -r['lat_travel'])): print(r)
