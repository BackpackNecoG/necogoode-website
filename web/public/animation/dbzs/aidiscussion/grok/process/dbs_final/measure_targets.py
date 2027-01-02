
import os, json, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw

BASE="/workspace/goodolgaming/necogoode-website/web/public/animation/dbzs/aidiscussion"
OUT="/workspace/dbs-final/research"

def rgb(h):
 h=h.lstrip("#")
 return np.array([int(h[i:i+2],16) for i in (0,2,4)],dtype=np.float32)
def hx(c):
 return "#"+"".join(f"{int(round(float(v))):02X}" for v in c[:3])
def srgb_to_linear(x):
 x=np.asarray(x,dtype=np.float32)
 return np.where(x<=0.04045,x/12.92,((x+0.055)/1.055)**2.4)
def lin(h):
 return [round(float(v),6) for v in srgb_to_linear(rgb(h)/255)]+[1.0]
def lab(a):
 x=srgb_to_linear(np.asarray(a,dtype=np.float32)/255.0)
 m=np.array([[.4124564,.3575761,.1804375],[.2126729,.7151522,.0721750],[.0193339,.1191920,.9503041]],dtype=np.float32)
 xyz=x@m.T
 xyz=xyz/np.array([.95047,1,1.08883],dtype=np.float32)
 f=np.where(xyz>.008856,np.cbrt(xyz),7.787*xyz+16/116)
 return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],axis=-1)

def load(p,size=None):
 im=Image.open(p).convert("RGB")
 if size: im=im.resize(size,Image.Resampling.LANCZOS)
 return np.asarray(im)

def dominant(a,k=8):
 im=Image.fromarray(a.astype(np.uint8))
 im.thumbnail((320,320))
 q=im.quantize(colors=k,method=Image.Quantize.MEDIANCUT)
 pal=q.getpalette()
 cols=sorted(q.getcolors(),reverse=True)
 arr=np.asarray(q)
 src=np.asarray(im)
 total=arr.size
 res=[]
 for n,i in cols:
  res.append({"hex":hx(np.median(src[arr==i],axis=0)),"pct":round(100*n/total,2)})
 return res

def palette_match(a,pal,threshold=12):
 # Quantify how close pixels are to the approved palette; same metric for target and render.
 im=Image.fromarray(a.astype(np.uint8))
 im=im.resize((480,270),Image.Resampling.BILINEAR)
 L=lab(np.asarray(im)).reshape(-1,3)
 out={}
 for name,h in pal.items():
  d=np.linalg.norm(L-lab(rgb(h)),axis=1)
  out[name]=round(float(100*np.mean(d<threshold)),3)
 return out

def nearest_pixels(a,h,threshold=15):
 L=lab(a)
 d=np.linalg.norm(L-lab(rgb(h)),axis=-1)
 m=d<threshold
 if m.sum()<5: return {"hex":None,"pixels":int(m.sum()),"delta_e":None}
 med=np.median(a[m],axis=0)
 return {"hex":hx(med),"pixels":int(m.sum()),"pct":round(float(100*m.mean()),3),
         "delta_e":round(float(np.linalg.norm(lab(med)-lab(rgb(h)))),2)}

def image_metrics(a):
 x=a.astype(np.float32)
 y=.2126*x[...,0]+.7152*x[...,1]+.0722*x[...,2]
 mx=x.max(axis=2); mn=x.min(axis=2)
 sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1),0)
 gx=np.abs(np.diff(y,axis=1))
 gy=np.abs(np.diff(y,axis=0))
 return {
  "mean_luma_0_255":round(float(y.mean()),2),
  "mean_saturation":round(float(sat.mean()),3),
  "near_black_pct":round(float(100*np.mean(y<25)),2),
  "near_white_pct":round(float(100*np.mean(mn>240)),2),
  "blue_sky_pct":round(float(100*np.mean((x[...,2]>x[...,0]+25)&(x[...,2]>140)&(x[...,1]>120))),2),
  "warm_orange_pct":round(float(100*np.mean((x[...,0]>150)&(x[...,0]>x[...,2]+55)&(x[...,1]>x[...,2]+20))),2),
  "flat_pixel_pct":round(float(100*np.mean((gx[:-1,:]<3)&(gy[:,:-1]<3))),2),
  "hard_edge_pct":round(float(100*np.mean(gx>35)),2),
  "soft_gradient_pct":round(float(100*np.mean((gx>=3)&(gx<12))),2),
 }

def edge_density(a,box):
 x0,y0,x1,y1=box
 h,w=a.shape[:2]
 c=a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)].astype(np.float32)
 y=.2126*c[...,0]+.7152*c[...,1]+.0722*c[...,2]
 gx=np.abs(np.diff(y,axis=1))[:-1,:]
 gy=np.abs(np.diff(y,axis=0))[:,:-1]
 g=np.hypot(gx,gy)
 return {"edge_pct_gt15":round(float(100*np.mean(g>15)),2),
         "mean_gradient":round(float(g.mean()),2),
         "vertical_edge_fraction":round(float(np.sum((gx>15)&(gx>gy))/max(1,np.sum(g>15))),3)}

def outline_widths(a):
 # Silhouette of character sheet on neutral grey. Horizontal scan from background into character.
 x=a.astype(np.float32)
 bg=np.median(np.concatenate([x[:5].reshape(-1,3),x[:,0]],axis=0),axis=0)
 widths=[]
 for yy in range(2,x.shape[0]-2,4):
  row=x[yy]
  diff=np.linalg.norm(row-bg,axis=1)
  y=row.mean(axis=1)
  for xx in range(2,x.shape[1]-12):
   if diff[xx-1]<8 and diff[xx]>=8:
    # Follow dark outline until it reaches a lighter interior or returns to background.
    w=0
    while xx+w<len(row)-1 and w<12:
      if y[xx+w]<105: w+=1
      else:
       if w==0 and w<2:
         w+=1
         continue
       break
    if 1<=w<=10 and y[xx:xx+w].min()<100:
      widths.append(w)
 return widths

if __name__=="__main__":
 specs={}
 for name in ["dark","shadow","vroid_e","vroid_f","vroid_g","canyon"]:
  specs[name]=json.load(open(f"{BASE}/grok/targets/{name}/spec.json"))
 result={
  "version":2,
  "authority":"Approved Round 6 targets/index.html, accepted by Neco 2026-12-29 17:58 CT. DBS face rules apply to all characters. Canyon uses Grok's richer hatching and cracks.",
  "color_convention":"Hex values are display sRGB; Unreal LinearColor values are converted to linear RGB.",
  "assets":{},
  "measurements":{}
 }
 for name,s in specs.items():
  result["assets"][name]={k:s.get(k) for k in ["palette","proportions","shadows","outline_rules","composition"]}
  for fn in s["images"] if name!="canyon" else ["wide.png","mid.png","low.png","high.png","close_rock.png","crash_mesa.png"]:
   p=f"{BASE}/grok/targets/{name}/{fn}"
   a=load(p)
   m={"size":[a.shape[1],a.shape[0]],"dominant":dominant(a),"image":image_metrics(a)}
   if name!="canyon":
     a1080=load(p,(1920,int(round(a.shape[0]*1920/a.shape[1]))))
     ws=outline_widths(a1080)
     m["outline_scan_at_1920_width_px"]={"median":float(np.median(ws)) if ws else None,"p25":float(np.percentile(ws,25)) if ws else None,"p75":float(np.percentile(ws,75)) if ws else None,"samples":len(ws)}
     if name in ["dark","shadow"]:
       m["palette_pixels"]={k:{t:nearest_pixels(a,h) for t,h in v.items() if h} for k,v in s["palette"].items() if k in ["skin","hair","eye_iris","dress_bodice"]}
   else:
     m["palette_pixels"]={k:{t:nearest_pixels(a,h,18) for t,h in v.items() if h} for k,v in s["palette"].items()}
     boxes={"wide.png":[.0,.15,.27,.7],"mid.png":[.2,.15,.8,.7],"close_rock.png":[.2,.2,.8,.8],"crash_mesa.png":[.05,.1,.95,.8]}
     m["rock_detail"]=edge_density(load(p,(1920,1080)),boxes.get(fn,[.1,.1,.9,.7]))
   result["measurements"][f"{name}/{fn}"]=m

 golden={}
 sheet=Image.new("RGB",(1920,1080),(20,20,20))
 dr=ImageDraw.Draw(sheet)
 picks=[("clinch_knee_clip1_t2",10),("clinch_knee_clip1_t2",115),("clinch_knee_clip1_t2",186),
        ("sweep_throw_clip2_t2",10),("sweep_throw_clip2_t2",57),("sweep_throw_clip2_t2",115),
        ("sweep_throw_clip2_t2",172)]
 tiles=[]
 for clip in ["clinch_knee_clip1_t2","sweep_throw_clip2_t2"]:
  video=f"/workspace/aidiscussion-clinch/raw/{clip}.mp4"
  raw=subprocess.check_output(["ffmpeg","-v","error","-i",video,"-vf","scale=368:200","-f","rawvideo","-pix_fmt","rgb24","-"])
  fr=np.frombuffer(raw,dtype=np.uint8).reshape(-1,200,368,3)
  wf=[]
  cyan=[]
  yellow=[]
  for i,f in enumerate(fr):
   x=f.astype(np.int16)
   wf.append(float(np.mean(x.min(axis=2)>225)))
   cy=(x[...,2]>160)&(x[...,1]>150)&(x[...,0]<120)
   yl=(x[...,0]>220)&(x[...,1]>180)&(x[...,2]<110)
  cy_frames=[]; yl_frames=[]
  cy_pix=[]; yl_pix=[]
  for i,f in enumerate(fr):
   x=f.astype(np.int16)
   cy=(x[...,2]>170)&(x[...,1]>160)&(x[...,0]<140)&(x[...,1]-x[...,0]>65)
   yl=(x[...,0]>230)&(x[...,1]>190)&(x[...,2]<120)
   cy_frames.append(float(cy.mean())); yl_frames.append(float(yl.mean()))
   if cy.sum()>50: cy_pix.append(f[cy][::5])
   if yl.sum()>50: yl_pix.append(f[yl][::5])
  golden[clip]={
   "frames":len(fr),"source_resolution":[736,400],"fps":24,
   "median_metrics":{k:round(float(np.median([image_metrics(f)[k] for f in fr[::12]])),3) for k in image_metrics(fr[0])},
   "brightest_white_frames":[{"frame":int(i),"white_pct":round(100*wf[i],2)} for i in np.argsort(wf)[::-1][:6]],
   "cyan_effect_candidate":{"median_hex":hx(np.median(np.concatenate(cy_pix),axis=0)) if cy_pix else None,"max_frame_pct":round(100*max(cy_frames),2)},
   "yellow_effect_candidate":{"median_hex":hx(np.median(np.concatenate(yl_pix),axis=0)) if yl_pix else None,"max_frame_pct":round(100*max(yl_frames),2)},
  }
 for clip,i in picks:
  p=f"{OUT}/{clip}_{i:03d}.png"
  subprocess.run(["ffmpeg","-v","error","-y","-i",f"/workspace/aidiscussion-clinch/raw/{clip}.mp4","-vf",f"select=eq(n\\,{i})","-frames:v","1",p],check=True)
  tiles.append((p,f"{clip} f{i}",dominant(load(p),6)))
 for j,(p,label,dom) in enumerate(tiles):
  im=Image.open(p).convert("RGB").resize((480,261))
  x=(j%4)*480; y=(j//4)*300
  sheet.paste(im,(x,y)); dr.text((x+5,y+265),label,fill="white")
 for j,fn in enumerate(["f00.png","f04.png","f10.png","f14.png"]):
  p=f"{BASE}/grok/targets/canyon/break_v2/{fn}"
  im=Image.open(p).convert("RGB").resize((480,261))
  x=j*480;y=600
  sheet.paste(im,(x,y));dr.text((x+5,y+265),"break_v2 "+fn,fill="white")
  golden["break_v2/"+fn]={"dominant":dominant(load(p),8)}
 sheet.save(f"{OUT}/golden_fx.jpg",quality=92)
 result["golden_and_fx_measurements"]=golden
 result["shading_rules"]={
   "character_shadow_bands":2,
   "character_shadow_edge":"hard; transition approximately 1-2 px at 1080p",
   "rim_light":"No broad glowing rim in approved sheets; separation is provided by thin ink and distinct flat colours.",
   "highlight_shapes":"Stepped crescent band across upper hair; small white eye catchlights; no broad skin or cloth specular.",
   "eyes":"Angular tapered eyes, thick dark upper lid, thin lower lid; two-tone flat iris, black pupil and one small white highlight.",
   "outline_px_1080p":{"body_outer":2.2,"body_inner":1.2,"hair_outer":1.5,"environment":0,"flying_debris":4},
   "outline_colors":{"body":"#1A1724","flying_debris":"#2B140E"}
 }
 result["fx_rules"]={
  "impact":"Single localized white-core, golden-yellow asymmetric hard-edged starburst, 2 frames; no full-screen whiteout.",
  "impact_colors":{"core":"#FFFFFF","outer":"#FFD23F","edge":"#F5A623"},
  "shockwave":"One thick hard-edged ring, approximately 3-5 frames, after the impact star.",
  "dust":"Two-tone lumpy beige/ochre clouds with warm brown shading; expand, rise and shrink gradually.",
  "hit_stop_frames_30fps":[2,3,4],
  "ki":{"Dark":{"core":"#FFFFFF","inner":"#BDEFFF","outer":"#35B6F2"},"Shadow":{"core":"#FFFFFF","inner":"#F2D5FF","outer":"#A866E8"}},
  "ki_note":"The approved target sheets do not specify a ki palette. Ki colours below are implementation choices for distinguishing the fighters unless supported by measured golden-frame candidates.",
  "glow":"Mostly flat hard-edged colour layers with a narrow, low-intensity glow; preserve character readability.",
  "sources":["grok/answers/round-02-v1.md","grok/answers/round-02-v2.md","grok/answers/round-03-v3.md","grok/answers/round-04-v4.md","grok/answers/round-11-v21.md","/workspace/aidiscussion-golden/library_proposals/styler_layer_golden.json"]
 }
 with open("/workspace/dbs-final/dbs_style_targets.json","w") as f: json.dump(result,f,indent=2)
 for k,v in result["measurements"].items():
  print(k,json.dumps({x:v[x] for x in v if x not in ["palette_pixels"]}))
 print("GOLDEN",json.dumps(golden,indent=1))
