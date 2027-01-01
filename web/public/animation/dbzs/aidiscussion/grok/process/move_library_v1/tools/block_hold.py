import json, glob, gzip, math
LIB='/workspace/ga64/lib/moves'; SH='/workspace/ga64/fk/out_sh'
def load(p):
    return json.load(gzip.open(p,'rt')) if p.endswith('.gz') else json.load(open(p))
out=[]
for p in sorted(glob.glob(LIB+'/*')):
    m=load(p); mid=m['move_id']
    txt=(mid+' '+' '.join(m.get('tags',[]))).lower()
    if 'block' not in txt or any(k in txt for k in ('staff','shield','weapon')): continue
    fp=f'{SH}/{mid}.fk.json'
    if not __import__('os').path.exists(fp): continue
    fk=json.load(open(fp))
    slot='A' if 'A' in fk['slots'] else (sorted(fk['slots'])[0] if fk['slots'] else None)
    if not slot: continue
    fs=fk['slots'][slot]; fr=fs['frames']; H=float(fs.get('stature_m') or 1.75)
    if not fr or fr[0].get('shoulder_l') is None: continue
    flags=[]
    zs=[]
    for f in fr:
        pel=f['pelvis']
        shz=((f['shoulder_l'][2]+f['shoulder_r'][2])/2-pel[2])/H
        fz=[((f['hand_'+s][2]+f['elbow_'+s][2])/2-pel[2])/H for s in 'lr']
        ok=all(0.08<=z<=0.18 for z in fz) and all(z < shz-0.07 for z in fz)
        flags.append(ok); zs.append(fz)
    best=cur=0; end=0
    for i,v in enumerate(flags):
        cur=cur+1 if v else 0
        if cur>best: best=cur; end=i
    if best>=4:
        st=end-best+1
        midf=(st+end)//2
        out.append((best, mid, m.get('quality','ok'), st, end, [round(z,3) for z in zs[midf]], m.get('scene_role')))
for r in sorted(out, reverse=True): print(r)
print('count',len(out))
