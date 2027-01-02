import cv2, numpy as np, json, os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
G = "/workspace/aidiscussion-clinch/deliver/clinch_knee_break_clip1_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4"
comp = json.load(open(os.path.join(D, "compiled_interaction_v1.json")))

def read_all(path):
    c = cv2.VideoCapture(path)
    out = []
    while True:
        ok, f = c.read()
        if not ok: break
        out.append(f)
    c.release()
    return out

golden = read_all(G)
ours = read_all(os.path.join(D, "interaction_v1_1.mp4"))
assert len(ours) == len(comp["frames"]), (len(ours), len(comp["frames"]))

def label(im, text, size=0.65):
    bar=np.full((36,im.shape[1],3),25,np.uint8)
    cv2.putText(bar, text, (10,25), cv2.FONT_HERSHEY_SIMPLEX, size, (245,245,245), 1, cv2.LINE_AA)
    return np.vstack([bar,im])

pairs = []
W,H=960,540
# The last UE frame had severe temporal blur; hold the preceding rendered frame.
ours[-1]=ours[-2].copy()

for i,fr in enumerate(comp["frames"]):
    gi=int(fr["golden_frame"]) if "golden_frame" in fr else None
    if gi is None:
        raise KeyError(str(fr.keys()))
    g=golden[gi]
    # Fit golden reference without distorting its aspect ratio.
    gh,gw=g.shape[:2]
    scale=min(W/gw,H/gh)
    gr=cv2.resize(g,(round(gw*scale),round(gh*scale)),interpolation=cv2.INTER_CUBIC)
    left=np.full((H,W,3),30,np.uint8)
    y=(H-gr.shape[0])//2; x=(W-gr.shape[1])//2
    left[y:y+gr.shape[0],x:x+gr.shape[1]]=gr
    right=cv2.resize(ours[i],(W,H),interpolation=cv2.INTER_AREA)
    names={"shot2_clinch":"Shot 2 - clinch","shot4_kick":"Shot 4 - kick","shot2_hand_closeup":"Hand grip close-up (replay)"}
    left=label(left,f"GOLDEN AI REFERENCE | f{gi}")
    right=label(right,f"UE INTERACTION v1.1 | {names[fr['segment_id']]} | f{gi}")
    pairs.append(np.hstack([left,right]))

raw=os.path.join(D,"_sbs_raw.mp4")
vw=cv2.VideoWriter(raw,cv2.VideoWriter_fourcc(*"mp4v"),24,(W*2,H+36))
for p in pairs: vw.write(p)
vw.release()
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",os.path.join(D,"side_by_side.mp4")],check=True)
os.remove(raw)

def main_idx(gf):
    for i,fr in enumerate(comp["frames"]):
        if fr["golden_frame"]==gf and fr["segment_id"]!="shot2_hand_closeup": return i
    raise KeyError(gf)
indices=[main_idx(80),main_idx(182),112]
cv2.imwrite(os.path.join(D,"side_by_side.jpg"),np.vstack([pairs[i] for i in indices]),[cv2.IMWRITE_JPEG_QUALITY,94])
for i in indices:
    cv2.imwrite(os.path.join(D,f"_check_{i}.jpg"),ours[i],[cv2.IMWRITE_JPEG_QUALITY,93])
extra=[0,60,61,70,101,102,121]
tiles=[]
for i in extra:
    t=cv2.resize(ours[i],(640,360))
    label(t,f"{i}: {comp['frames'][i]['segment_id']} f{comp['frames'][i]['golden_frame']}")
    tiles.append(t)
tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(os.path.join(D,"_extra.jpg"),np.vstack([np.hstack(tiles[j:j+2]) for j in range(0,8,2)]))
print("frames",len(pairs),"selected",indices)
