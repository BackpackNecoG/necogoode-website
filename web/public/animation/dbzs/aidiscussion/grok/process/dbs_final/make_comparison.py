
import sys,json
import numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont
sys.path.insert(0,"/workspace/dbs-final/research")
from measure_targets import rgb,hx,lab,image_metrics,edge_density

BASE="/workspace/goodolgaming/necogoode-website/web/public/animation/dbzs/aidiscussion/grok/targets"
D="/workspace/dbs-final/v2"
T=json.load(open("/workspace/dbs-final/dbs_style_targets.json"))
P={k:v["palette"] for k,v in T["assets"].items()}
def im(p):return Image.open(p).convert("RGB")
target={w:im(f"{BASE}/{w}/sheet_body.png") for w in ["dark","shadow"]}
target["canyon"]=im(f"{BASE}/canyon/mid.png")
render=im(D+"/finaldata/dbs_canyon_reversal_v2.0120.png")
impact=im(D+"/finaldata/dbs_canyon_reversal_v2.0365.png")

def crop(a,b):
 h,w=a.shape[:2]
 return a[int(b[1]*h):int(b[3]*h),int(b[0]*w):int(b[2]*w)]
def delta(a,b):
 return round(float(np.linalg.norm(lab(rgb(a) if isinstance(a,str) else a)-lab(rgb(b) if isinstance(b,str) else b))),2)

def mode(a,mask=None):
 pix=a.reshape(-1,3)
 if mask is not None:pix=pix[mask.reshape(-1)]
 if len(pix)<8:return None,int(len(pix))
 q=(pix//4).astype(np.int32)
 keys=(q[:,0]<<16)|(q[:,1]<<8)|q[:,2]
 vals,inv,cnt=np.unique(keys,return_inverse=True,return_counts=True)
 center=np.median(pix[inv==np.argmax(cnt)],axis=0)
 nearby=np.abs(pix.astype(float)-center).max(1)<=5
 return hx(np.median(pix[nearby],axis=0)),int(len(pix))

def channel(a):
 x=a.astype(np.int16)
 return x[:,:,0],x[:,:,1],x[:,:,2]

# Regions are normalized coordinates. Hair and skirt use the same semantic colour masks
# in both images; the reported colour is the most frequent colour in that region.
regions={
"dark":{"t_hair":(.555,.025,.64,.19),"t_body":(.555,.30,.67,.68),"t_face":(.55,.10,.61,.21),
        "r_hair":(.335,.175,.415,.31),"r_body":(.285,.39,.405,.65),"r_face":(.37,.22,.42,.32)},
"shadow":{"t_hair":(.555,.035,.64,.18),"t_body":(.55,.30,.67,.68),"t_face":(.55,.10,.61,.21),
        "r_hair":(.638,.17,.725,.32),"r_body":(.655,.40,.79,.65),"r_face":(.64,.235,.705,.31)}
}
rows=[]
def color_row(name,approved,t,r,note=""):
 th,tn=t;rh,rn=r
 rows.append({"metric":name,"approved":approved,"target":th,"render":rh,
 "delta_e_target_render":delta(th,rh) if th and rh else None,
 "delta_e_approved_render":delta(approved,rh) if approved and rh else None,
 "target_candidate_pixels":tn,"render_candidate_pixels":rn,"note":note})

def hair(a,w):
 R,G,B=channel(a)
 if w=="dark":
  base=(R>150)&(G>145)&(B>175)&(B-R>=-3)&(B-R<55)&(B-G>=3)
 else:
  base=(R>60)&(R<195)&(G>55)&(G<190)&(B>80)&(B<215)&(B-G>8)&(B-R<35)&(B>=R-5)
 return base

def cloth(a):
 R,G,B=channel(a)
 return (R>25)&(R<90)&(G>24)&(G<85)&(B>40)&(B<115)&(B>=R+8)&(B>=G+8)

arrays={k:np.asarray(v) for k,v in target.items()}
A=np.asarray(render)
for w in ["dark","shadow"]:
 reg=regions[w]
 title=w.capitalize()
 th=crop(arrays[w],reg["t_hair"]);rh=crop(A,reg["r_hair"])
 tm=hair(th,w);rm=hair(rh,w)
 # Split each hair region into lit and shadow by luminance, independent of target colours.
 split=180 if w=="dark" else 103
 tl=th.mean(2);rl=rh.mean(2)
 color_row(title+" hair, lit",P[w]["hair"]["lit"],mode(th,tm&(tl>=split)),mode(rh,rm&(rl>=split)))
 shsplit=0 if w=="dark" else 72
 color_row(title+" hair, shadow",P[w]["hair"]["shadow"],mode(th,tm&(tl<split)&(tl>=shsplit)),mode(rh,rm&(rl<split)&(rl>=shsplit)))
 tb=crop(arrays[w],reg["t_body"]);rb=crop(A,reg["r_body"])
 tc=cloth(tb);rc=cloth(rb)
 color_row(title+" dress, lit",P[w]["dress_skirt"]["lit"],mode(tb,tc&(tb.mean(2)>=49)),mode(rb,rc&(rb.mean(2)>=49)))
 color_row(title+" dress, shadow",P[w]["dress_skirt"]["shadow"],mode(tb,tc&(tb.mean(2)<49)&(tb.mean(2)>=34)),mode(rb,rc&(rb.mean(2)<49)&(rb.mean(2)>=34)))
 tf=crop(arrays[w],reg["t_face"]);rf=crop(A,reg["r_face"])
 def skin(a):
  R,G,B=channel(a)
  return (R>175)&(G>140)&(B>125)&(R-G>=7)&(R-G<65)&(R-B>=12)&(R-B<110)&(G>=B-3)
 color_row(title+" skin, lit",P[w]["skin"]["lit"],mode(tf,skin(tf)&(tf.mean(2)>210)),mode(rf,skin(rf)&(rf.mean(2)>210)))

C=arrays["canyon"]
def sky(a):
 R,G,B=channel(a)
 return (B>R+40)&(B>160)&(G>140)
ts=crop(C,(.38,0,.55,.06));rs=crop(A,(.35,0,.65,.06))
color_row("Sky, upper",P["canyon"]["sky_top"]["lit"],mode(ts,sky(ts)),mode(rs,sky(rs)))

tg=crop(C,(0,.90,1,1));rg=crop(A,(0,.88,1,.98))
def orange(a):
 R,G,B=channel(a)
 return (R>140)&(R-G>40)&(G-B>35)&(R>G)&(G>B)
color_row("Ground, lit",P["canyon"]["ground"]["lit"],mode(tg,orange(tg)&(tg[:,:,0]>210)),mode(rg,orange(rg)&(rg[:,:,0]>210)))
tg2=crop(C,(0,.77,1,1));rg2=crop(A,(0,.55,1,.88))
color_row("Ground, shadow",P["canyon"]["ground"]["shadow"],mode(tg2,orange(tg2)&(tg2[:,:,0]>=180)&(tg2[:,:,0]<=210)&(tg2[:,:,1]>85)),mode(rg2,orange(rg2)&(rg2[:,:,0]>=180)&(rg2[:,:,0]<=210)&(rg2[:,:,1]>85)))

trockbox=(.04,.12,.27,.70)
rrockbox=(.005,.10,.14,.49)
tr=crop(C,trockbox);rr=crop(A,(0,.02,.10,.50))
def warm(a):
 R,G,B=channel(a)
 return (R>G+20)&(G>B)&(R>45)
color_row("Rock, lit",P["canyon"]["rock_lit_near"]["lit"],mode(tr,warm(tr)&(tr[:,:,0]>185)),mode(rr,warm(rr)&(rr[:,:,0]>185)))
color_row("Rock, dark recess",P["canyon"]["rock_shadow"]["lit"],mode(tr,warm(tr)&(tr[:,:,0]<150)),mode(rr,warm(rr)&(rr[:,:,0]<150)))

# Horizontal silhouette scan at skirt height. Count the antialiased transition by
# integrating darkness relative to the adjacent background and dress colours.
def outlines(img,box,side):
 img=img.resize((1920,round(img.height*1920/img.width)),Image.Resampling.LANCZOS)
 a=crop(np.asarray(img),box).astype(float)
 y=a.mean(2)
 widths=[]
 for row in y[::3]:
  if side=="right":row=row[::-1]
  for i in range(8,len(row)-12):
   bg=np.median(row[i-7:i-2])
   if bg<100 or row[i]>=bg-12:continue
   seg=row[i:i+10]
   inside=np.median(row[i+8:i+13])
   if not (30<inside<76): 
    continue
   dark=seg.min()
   if dark>inside-7:continue
   # Count pixels distinctly darker than the interior dress; add partial weights
   # for antialiasing. Stop after the first line.
   val=0
   started=False
   for v in row[i-1:i+10]:
    if v<inside-3:
      val+=min(1.0,(inside-v)/max(1.0,inside-dark))
      started=True
    elif started and val>.4:
      break
   if .5<=val<=10:widths.append(val)
   break
 if not widths:return {"median":None,"samples":0}
 return {"median":round(float(np.median(widths)),2),"p25":round(float(np.percentile(widths,25)),2),"p75":round(float(np.percentile(widths,75)),2),"samples":len(widths)}

outlines_res={}
for w in ["dark","shadow"]:
 tb=(.555,.43,.66,.64);rb=(.255,.43,.36,.63) if w=="dark" else (.70,.43,.83,.63)
 to=outlines(target[w],tb,"left");ro=outlines(render,rb,"left" if w=="dark" else "right")
 outlines_res[w]={"target":to,"render":ro}
 rows.append({"metric":w.capitalize()+" outer outline, px","approved":"2.2","target":to["median"],"render":ro["median"],"note":"Estimated weighted horizontal width at 1920 px image width"})

tn=np.asarray(target["canyon"].resize((1920,1080),Image.Resampling.LANCZOS))
rwall=(0,.03,.10,.49)
te=edge_density(tn,trockbox);re=edge_density(A,rwall)
def black(a):
 return round(float(100*(a.max(2)<65).mean()),3)
rows.extend([
 {"metric":"Rock detail edges, %","approved":"—","target":te["edge_pct_gt15"],"render":re["edge_pct_gt15"],"note":"Pixels with luminance gradient >15; different canyon views"},
 {"metric":"Rock near-black pixels, %","approved":"0 ink","target":black(crop(tn,trockbox)),"render":black(crop(A,rwall))},
])
I=np.asarray(impact)
white=(I.min(2)>245);yellow=(I[:,:,0]>225)&(I[:,:,1]>175)&(I[:,:,1]<235)&(I[:,:,2]<130)
defs=T["fx_rules"]["impact_colors"]

result={
 "render_frame":120,
 "render_source":"Lossless Unreal PNG, 1920x1080",
 "method":"Most frequent colours in corresponding image regions. Delta E is CIE76; lower is closer. Target profiles are mirrored where needed to face the same direction. No identical combat pose exists in the approved turnaround sheets.",
 "sources":{"dark":"grok/targets/dark/sheet_body.png","shadow":"grok/targets/shadow/sheet_body.png","canyon":"grok/targets/canyon/mid.png"},
 "rows":rows,
 "outline_measurements":outlines_res,
 "canyon_image_metrics":{"target":image_metrics(tn),"render":image_metrics(A)},
 "impact_frame_365":{"yellow_mode":mode(I,yellow)[0],"white_mode":mode(I,white)[0],"approved":defs},
 "limitations":[
 "The procedural canyon has a visible horizontal seam and a repeated pattern of rock formations.",
 "The fight uses a side camera and guards often hide the eyes; facial detail is less visible than in the target portraits.",
 "Outline values are estimates from antialiased horizontal scans and differ from exact screen-space geometry.",
 "The power-up aura sits behind Dark but is offset slightly ahead of his torso."
 ]
}
json.dump(result,open("/workspace/dbs-final/comparison_metrics.json","w"),indent=2)

F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(n,b=False):return ImageFont.truetype(FB if b else F,n)
W=1920
rowh=31
top=100
panelh=570
tabletop=top+panelh+55
H=tabletop+48+(len(rows)+1)*rowh+125
canvas=Image.new("RGB",(W,H),(246,245,241))
dr=ImageDraw.Draw(canvas)
dr.text((30,18),"DBS style: approved targets and corrected Unreal render",font=font(36,True),fill="#1A1724")
dr.text((30,64),"Left image of each pair: approved target profile. Right image: render frame 120. Character heights are normalized; poses differ.",font=font(21),fill="#514C60")

def pcrop(img,b,mirror=False):
 w,h=img.size
 c=img.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h)))
 return ImageOps.mirror(c) if mirror else c

def paste_fit(img,box,bg=(218,218,218)):
 x,y,w,h=box
 dr.rectangle((x,y,x+w-1,y+h-1),fill=bg)
 c=ImageOps.contain(img,(w,h),Image.Resampling.LANCZOS)
 canvas.paste(c,(x+(w-c.width)//2,y+(h-c.height)//2))

for i,w in enumerate(["dark","shadow"]):
 x=25+i*610
 dr.text((x,top),w.capitalize()+" — target",font=font(22,True),fill="#1A1724")
 dr.text((x+295,top),w.capitalize()+" — render",font=font(22,True),fill="#1A1724")
 t=pcrop(target[w],(.535,.02,.69,.98),mirror=(w=="dark"))
 rb=(.245,.175,.435,.858) if w=="dark" else (.615,.175,.81,.87)
 r=pcrop(render,rb)
 paste_fit(t,(x,top+35,285,panelh-35))
 paste_fit(r,(x+290,top+35,285,panelh-35),(218,218,218))
x=1245
dr.text((x,top),"Canyon — approved mid view",font=font(22,True),fill="#1A1724")
paste_fit(target["canyon"],(x,top+35,650,250))
dr.text((x,top+290),"Canyon — render and impact frames",font=font(22,True),fill="#1A1724")
paste_fit(render,(x,top+325,322,245))
beam=im(D+"/finaldata/dbs_canyon_reversal_v2.0307.png")
paste_fit(beam,(x+328,top+325,322,245))

cols=[35,510,700,940,1180,1530]
heads=["Metric","Approved spec","Target pixels","Render pixels","Delta E: target/render","Delta E: spec/render"]
for x,h in zip(cols,heads):dr.text((x,tabletop),h,font=font(21,True),fill="#1A1724")
y=tabletop+38
for i,row in enumerate(rows):
 if i%2==0:dr.rectangle((25,y-3,W-25,y+rowh-4),fill=(231,229,222))
 vals=[row["metric"],row["approved"],row["target"],row["render"],row.get("delta_e_target_render"),row.get("delta_e_approved_render")]
 for j,(x,v) in enumerate(zip(cols,vals)):
  txt=("not visible" if j in (2,3) else "—") if v is None else str(v)
  xx=x
  if txt.startswith("#") and len(txt)==7:
   dr.rectangle((x,y+2,x+23,y+23),fill=txt,outline="#777777");xx+=32
  dr.text((xx,y),txt,font=font(20),fill="#1A1724")
 y+=rowh
y+=15
dr.text((35,y),"Delta E: CIE 1976; lower means closer colour. Colours are measured most-frequent pixels, not brightness-adjusted.",font=font(19),fill="#514C60")
dr.text((35,y+28),"Remaining differences: canyon views and pose differ; a horizontal seam crosses the rendered canyon; guards often obscure the eyes.",font=font(19),fill="#514C60")
canvas.save("/workspace/dbs-final/dbs_side_by_side.jpg",quality=93)
canvas.save("/workspace/dbs-final/dbs_side_by_side.png")
for row in rows:print(row["metric"],row["approved"],row["target"],row["render"],row.get("delta_e_target_render"),row.get("delta_e_approved_render"))
print(outlines_res)
print(result["impact_frame_365"])
