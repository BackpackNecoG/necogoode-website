import json, sys
sys.argv=['x']
exec(open('/workspace/ga64/tools/validate_and_chain.py').read().split('THRESH_MEAN =')[0])
idx={m['move_id']:i for i,m in enumerate(moves)}
r=json.load(open('/workspace/ga64/lib/scene_authoring/scene_resolution_example_trade_punches.json'))
out=[]
for a,items in r['tracks'].items():
    for k in range(len(items)-1):
        i,j=idx[items[k]['move_id']],idx[items[k+1]['move_id']]
        g=limb_gap(i,j)
        out.append({'actor':a,'from':items[k]['move_id'],'to':items[k+1]['move_id'],'base_compatible':can_chain(moves[i],moves[j]),'mean_limb_gap_H':round(g[0],4) if g else None,'max_limb_gap_H':round(g[1],4) if g else None,'limb_reachable_at_0.25H': (g[0]<=0.25) if g else None})
for o in out: print(o)
r['limb_aware_chain_checks']=out
r['all_links_limb_reachable_at_0.25H']=all(o['limb_reachable_at_0.25H'] is not False for o in out)
json.dump(r, open('/workspace/ga64/lib/scene_authoring/scene_resolution_example_trade_punches.json','w'), indent=1)
print('all reachable', r['all_links_limb_reachable_at_0.25H'])
