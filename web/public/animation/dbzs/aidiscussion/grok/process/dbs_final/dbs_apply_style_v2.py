import unreal, json, os, time, math, traceback
t0=time.time()
HERE=r"C:\AI\Tools\anim-studio\grok_engine\dbs\final"
R=json.load(open(os.path.join(HERE,"dbs_style_rules.json"),encoding="utf-8"))
ROOT="/Game/GrokEngineScene/DBS"
MAT=ROOT+"/Materials/V2"
EAL=unreal.EditorAssetLibrary
MEL=unreal.MaterialEditingLibrary
AT=unreal.AssetToolsHelpers.get_asset_tools()
EAL.make_directory(MAT)
report={"materials":[],"warnings":[],"hidden":0}

def warn(s):
 report["warnings"].append(str(s))
 unreal.log_warning("[DBSV2] "+str(s))
def lin1(v):
 v=v/255.0
 return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
def lc(h):
 return [lin1(int(h[i:i+2],16)) for i in (1,3,5)]
def H(h):
 return "float3("+",".join("%.6f"%v for v in lc(h))+")"
def fresh(name,masked=False):
 p=MAT+"/"+name
 m=EAL.load_asset(p) if EAL.does_asset_exist(p) else AT.create_asset(name,MAT,unreal.Material,unreal.MaterialFactoryNew())
 if EAL.does_asset_exist(p):MEL.delete_all_material_expressions(m)
 m.set_editor_property("material_domain",unreal.MaterialDomain.MD_SURFACE)
 m.set_editor_property("blend_mode",unreal.BlendMode.BLEND_MASKED if masked else unreal.BlendMode.BLEND_OPAQUE)
 m.set_editor_property("shading_model",unreal.MaterialShadingModel.MSM_UNLIT)
 m.set_editor_property("two_sided",True)
 return m
def node(m,cls):
 return MEL.create_material_expression(m,cls,-500,0)
def scalar(m,name,val):
 n=node(m,unreal.MaterialExpressionScalarParameter);n.set_editor_property("parameter_name",name);n.set_editor_property("default_value",float(val));return n
def vector(m,name,h):
 n=node(m,unreal.MaterialExpressionVectorParameter);n.set_editor_property("parameter_name",name)
 n.set_editor_property("default_value",unreal.LinearColor(*(lc(h)+[1.0])));return n
def custom(m,code,inputs,typ=unreal.CustomMaterialOutputType.CMOT_FLOAT3):
 c=node(m,unreal.MaterialExpressionCustom)
 c.set_editor_property("output_type",typ)
 arr=[]
 for name,_,_ in inputs:
  i=unreal.CustomInput();i.set_editor_property("input_name",name);arr.append(i)
 c.set_editor_property("inputs",arr)
 c.set_editor_property("code",code)
 for name,n,pin in inputs:
  if not MEL.connect_material_expressions(n,pin,c,name):
   raise RuntimeError("connect failed "+name)
 return c
def finish(m):
 MEL.recompile_material(m);EAL.save_loaded_asset(m)
 report["materials"].append(m.get_path_name())
 return m
def surface(name,color,ins,mask=None,extra=None):
 m=fresh(name,mask is not None)
 inputs=[]
 cache={}
 for key,typ in ins.items():
  if typ=="wp":n=node(m,unreal.MaterialExpressionWorldPosition)
  elif typ=="uv":n=node(m,unreal.MaterialExpressionTextureCoordinate)
  elif typ=="n":n=node(m,unreal.MaterialExpressionVertexNormalWS)
  elif typ=="time":n=node(m,unreal.MaterialExpressionTime)
  elif typ=="cp":n=node(m,unreal.MaterialExpressionCameraPositionWS)
  else:raise ValueError(typ)
  inputs.append((key,n,""))
 for key,val in (extra or {}).items():
  if isinstance(val,str):inputs.append((key,vector(m,key,val),"RGB"))
  else:inputs.append((key,scalar(m,key,val),""))
 c=custom(m,color,inputs)
 MEL.connect_material_property(c,"",unreal.MaterialProperty.MP_EMISSIVE_COLOR)
 if mask is not None:
  c2=custom(m,mask,inputs,unreal.CustomMaterialOutputType.CMOT_FLOAT1)
  MEL.connect_material_property(c2,"",unreal.MaterialProperty.MP_OPACITY_MASK)
 return finish(m)
def instance(name,parent):
 p=MAT+"/"+name
 mi=EAL.load_asset(p) if EAL.does_asset_exist(p) else AT.create_asset(name,MAT,unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
 MEL.set_material_instance_parent(mi,parent)
 return mi
def set_s(mi,k,v):MEL.set_material_instance_scalar_parameter_value(mi,k,float(v))
def set_v(mi,k,h):
 a=lc(h) if isinstance(h,str) else h[:3]
 alpha=1.0 if isinstance(h,str) or len(h)<4 else h[3]
 MEL.set_material_instance_vector_parameter_value(mi,k,unreal.LinearColor(a[0],a[1],a[2],alpha))
def save_mi(mi):
 MEL.update_material_instance(mi);EAL.save_loaded_asset(mi);return mi

def build_character():
 dst=MAT+"/M_DBSV2_Character"
 if EAL.does_asset_exist(dst):
  prev=EAL.load_asset(dst)
  for n in MEL.get_material_expressions(prev):
   if isinstance(n,unreal.MaterialExpressionCustom) and n.get_editor_property("code").lstrip().startswith("float3 base = MT.rgb * C.rgb;"):
    if any(x is None for x in MEL.get_inputs_for_material_expression(prev,n)):
     dst=MAT+"/M_DBSV2_CharacterB"
 if EAL.does_asset_exist(dst):
  m=EAL.load_asset(dst)
 else:
  m=EAL.duplicate_asset("/Game/ChoreoLive/AnimeToon/Materials/M_AnimeToon",dst)
 nodes=list(MEL.get_material_expressions(m))
 c=None;marks=None
 for n in nodes:
  if isinstance(n,unreal.MaterialExpressionCustom):
   code=n.get_editor_property("code")
   if code.lstrip().startswith("float3 base = MT.rgb * C.rgb;"):c=n
   elif code.lstrip().startswith("float3 c = TC;"):marks=n
 if c is None:raise RuntimeError("character shader node missing")
 code=c.get_editor_property("code").split("// DBS V2 PALETTE")[0].rstrip()
 ins=list(c.get_editor_property("inputs"))
 names=[str(i.get_editor_property("input_name")) for i in ins]
 params=[
 ("V2Kind",None),("V2Base","#F6E2D5"),("V2Shade","#D9B9AA"),("V2High","#F7F4FC"),
 ("V2Trim","#F2F0F5"),("V2TrimShade","#C9C5D4"),("V2Cloth","#35304C"),("V2ClothShade","#222035"),
 ("V2Boot","#312C45"),("V2BootShade","#1E1B2E")]
 # Preserve existing connections by recording them before changing the input array.
 old_inputs=list(MEL.get_inputs_for_material_expression(m,c))
 if not all(p[0] in names for p in params):
  old_pins=[]
  for name in names:
   try:old_pins.append(str(MEL.get_input_node_output_name_for_material_expression(c,name)))
   except Exception:
    try:old_pins.append(str(MEL.get_input_node_output_name_for_material_expression(m,c,name)))
    except Exception:old_pins.append(None)
  for name,default in params:
   if name not in names:
    i=unreal.CustomInput();i.set_editor_property("input_name",name);ins.append(i)
  c.set_editor_property("inputs",ins)
  now=list(MEL.get_inputs_for_material_expression(m,c))
  for idx,name in enumerate(names):
   if idx<len(old_inputs) and old_inputs[idx] is not None:
    if idx<len(now) and now[idx]==old_inputs[idx]:continue
    if old_pins[idx] is not None:
     MEL.connect_material_expressions(old_inputs[idx],old_pins[idx],c,name)
    else:
     raise RuntimeError("Cannot preserve input "+name)
  for name,default in params:
   if name=="V2Kind":p=scalar(m,name,0);pin=""
   else:p=vector(m,name,default);pin="RGB"
   if not MEL.connect_material_expressions(p,pin,c,name):raise RuntimeError("new input "+name)

 tail=r"""
// DBS V2 PALETTE
float3 tex2=MT.rgb*C.rgb;
float mx2=max(tex2.r,max(tex2.g,tex2.b));
float mn2=min(tex2.r,min(tex2.g,tex2.b));
float lu2=dot(tex2,float3(0.2126,0.7152,0.0722));
float3 n2=normalize(N);
float3 light2=normalize(float3(-0.62,0.58,0.53));
float sh2=step(TH,dot(l,n2)*0.35+dot(light2,n2)*0.65);
float3 o2=lerp(V2Shade.rgb,V2Base.rgb,sh2);
if(V2Kind<0.5)return c;
if(V2Kind<1.5) { // body skin and costume bands
 if(SZ1>SZ0 && PP.z>SZ0 && PP.z<SZ1)o2=lerp(V2ClothShade.rgb,V2Cloth.rgb,sh2);
 if(BZ1>0 && PP.z<BZ1)o2=lerp(V2BootShade.rgb,V2Boot.rgb,sh2);
}
else if(V2Kind<2.5) { // face
 float f2=lit;
 if(FM<0.5)f2=step(-0.35,dot(light2,n2));
 o2=lerp(V2Shade.rgb,V2Base.rgb,f2);
 // Preserve dark painted facial features.
 if(lu2<0.10)o2=tex2;
 else if(lu2<0.38)o2=lerp(tex2,V2Shade.rgb,0.35);
}
else if(V2Kind<3.5) { // hair
 float hair2=step(-0.48,n2.z+0.30*dot(n2,light2));
 o2=lerp(V2Shade.rgb,V2Base.rgb,hair2);
 float hh2=dot(n2,normalize(normalize(V)+float3(0,0,0.65)));
 float step2=0.018*floor(sin(n2.x*13.0+n2.y*7.0)*2.0);
 float band2=step(0.80+step2,hh2)*step(hh2,0.885+step2)*hair2;
 o2=lerp(o2,V2High.rgb,band2);
}
else if(V2Kind<4.5) { // dress and trim
 float trim2=step(0.42,mx2);
 float3 cb=trim2>0.5?V2Trim.rgb:V2Base.rgb;
 float3 cs=trim2>0.5?V2TrimShade.rgb:V2Shade.rgb;
 o2=lerp(cs,cb,sh2);
 if(lu2<0.0025)o2=V2Shade.rgb*0.65;
}
else if(V2Kind<5.5) { // boots
 o2=lerp(V2Shade.rgb,V2Base.rgb,sh2);
 if(mx2>0.55)o2=lerp(V2TrimShade.rgb,V2Trim.rgb,sh2);
}
else if(V2Kind<6.5) { // iris
 o2=lerp(V2Shade.rgb,V2Base.rgb,step(0.10,lu2));
 if(lu2<0.018)o2=float3(0.010,0.008,0.018);
 else if(mn2>0.65)o2=float3(1,1,1);
}
else if(V2Kind<7.5) { // eye white
 o2=V2Base.rgb;
 if(lu2<0.10)o2=tex2;
}
else if(V2Kind<8.5) { // catchlight
 o2=float3(1,1,1);
}
return o2;
"""
 c.set_editor_property("code",code+"\n"+tail)
 try:MEL.set_material_usage(m,unreal.MaterialUsage.MATUSAGE_SKELETAL_MESH)
 except Exception as e:warn(e)
 return finish(m)

def rock_code(far=False):
 P=R["canyon_palette"]
 lit=P["rock_lit_far"]["lit"] if far else P["rock_lit_near"]["lit"]
 sh=P["rock_lit_far"]["shadow"] if far else P["rock_shadow"]["lit"]
 hi=P["rock_lit_far"]["lit"] if far else P["rock_lit_near"]["highlight"]
 mid=P["rock_lit_far"]["shadow"] if far else P["rock_lit_near"]["shadow"]
 deep=P["rock_lit_far"]["shadow"] if far else P["rock_shadow"]["shadow"]
 return r"""
float3 p=WP;
float3 n=normalize(cross(ddx(p),ddy(p)));
if(dot(n,CP-p)<0)n=-n;
float u=(p.x+p.y*.63)*.01;
float z=p.z*.01;
float f=frac(u/1.65 + .16*sin(z*.65+u*.21)+.07*sin(z*1.9));
float light=dot(n,normalize(float3(-.65,.55,.5)));
float3 col=LIGHT;
if(f>.76 || light<-.35)col=MID;
if(f>.88 || light<-.65)col=SHADE;
if(f>.96)col=DEEP;
if(f<.16 && light>-.08)col=HIGH;
float hx=u*3.5+z*.35;
float hatch=step(.88,frac(hx))*step(.42,frac(z*.85+floor(hx)*.37));
if(hatch>.5)col=lerp(col,SHADE,.65);
float crack=abs(frac(u/2.7+.10*sin(z*2.3)+.045*sin(z*7.1))-.5);
if(crack<.018 && frac(z/3.8+floor(u/2.7)*.31)<.62)col=DEEP;
float fade=saturate((length(CP-p)-2500)/10000)*.35;
return lerp(col,HAZE,fade);
""".replace("LIGHT",H(lit)).replace("MID",H(mid)).replace("SHADE",H(sh)).replace("DEEP",H(deep)).replace("HIGH",H(hi)).replace("HAZE",H(P["haze"]["lit"]))

def backdrop_code():
 P=R["canyon_palette"]
 out=[f"""
float x=WP.x/1000.0;
float z=WP.z/1000.0;
float3 col=lerp({H(P["sky_horizon"]["lit"])},{H(P["sky_top"]["lit"])},pow(saturate((z-.10)/.95),.85));
"""]
 clouds=[(-1.05,.98,1.0),(.95,1.08,.8),(.05,.73,.55),(2.4,.90,.9),(-2.8,.85,.8),(-4.4,1.0,1),(4.3,1.0,1)]
 for i,(cx,cz,s) in enumerate(clouds):
  out.append(f"""
{{
 float2 q=float2((x-({cx}))/{s},(z-({cz}))/{s});
 float d=length((q-float2(0,0))/float2(.32,.075));
 d=min(d,length((q-float2(-.16,.025))/float2(.14,.09)));
 d=min(d,length((q-float2(-.01,.065))/float2(.15,.13)));
 d=min(d,length((q-float2(.15,.035))/float2(.14,.095)));
 if(d<1.0 && q.y>-.045) col=q.y<.005?{H("#E8D99B")}:{H("#FFFFFF")};
}}
""")
 # back-to-front formations: center, half-width, height, layer
 forms=[]
 for i,cx in enumerate([-5.0,-3.8,-2.6,-1.4,-.25,.9,2.0,3.2,4.4,5.5]):
  forms.append((cx,.62+(i%3)*.12,.38+(i*7%5)*.075,0))
 for cx,w,h in [(-3.6,.8,.85),(-1.45,.62,.76),(-.48,.48,.69),(.30,.61,.83),(1.48,.66,.66),(3.5,.85,.9),(-5.2,1,.8),(5.1,1,.8)]:
  forms.append((cx,w,h,1))
 for cx,w,h in [(-2.55,.95,1.65),(2.55,1.0,1.55),(-4.65,1.0,1.7),(4.7,1.0,1.7),(1.95,.34,.48),(-1.95,.32,.42)]:
  forms.append((cx,w,h,2))
 for i,(cx,w,h,layer) in enumerate(forms):
  ph=(i*.731)%3.0
  if layer==0:
   lc0=P["rock_lit_far"]["lit"]; sc0=P["rock_lit_far"]["shadow"]; hi0=lc0; md0=sc0; dp0=sc0
  else:
   lc0=P["rock_lit_near"]["lit"];sc0=P["rock_shadow"]["lit"];hi0=P["rock_lit_near"]["highlight"];md0=P["rock_lit_near"]["shadow"];dp0=P["rock_shadow"]["shadow"]
  out.append(f"""
{{
 float zz=max(z,0.0);
 float taper=1.12-.25*saturate(zz/{h})+.025*sin(zz*29.0+{ph});
 float u=(x-({cx}))/({w}*taper);
 float top={h}-{h}*.22*pow(saturate(abs(u)),3.0)+.018*sin(x*24.0+{ph})+.012*sin(x*51.0+{ph*2});
 // stepped buttress shoulders
 top-=.045*step(.48,abs(u))+.055*step(.78,abs(u));
 if(abs(u)<1.0 && z<=top && z>-.2) {{
   float phase=(u+1.0)*3.0+.22*sin(zz*5.0+{ph})+.10*sin(zz*13.0+u*4.0)+.10*u*zz;
   float f=frac(phase);
   float3 rc={H(lc0)};
   if(f<.13)rc={H(hi0)};
   if(f>.57)rc={H(md0)};
   if(f>.72)rc={H(sc0)};
   if(f>.94)rc={H(dp0)};
   if(u>.72 && f>.35)rc={H(sc0)};
""")
  if layer>0:
   out.append(f"""
   float hx=(x+zz*.11)*68.0 + .35*sin(zz*8.0);
   float seg=frac(zz*7.0+floor(hx)*.414+{ph});
   if(frac(hx)>.87 && seg>.38 && (f>.40 || frac(floor(phase)*.618)>.45)) rc=lerp(rc,{H(sc0)},.72);
   float cr=abs(frac((u+1.0)*2.15+.10*sin(zz*15.0+{ph})+.045*sin(zz*39.0))-.5);
   if(cr<.035 && frac(zz*2.2+floor((u+1.0)*2.15)*.43+{ph})<.55)rc={H(dp0)};
   float ledge=abs(zz-({h}*.43+.035*sin(floor(phase)*2.1+{ph})));
   if(ledge<.009 && f<.64)rc={H(md0)};
   if(top-z<.018 && f<.68)rc={H(hi0)};
   rc=lerp(rc,{H(P["haze"]["lit"])},{(0.16 if layer==1 else 0.0)});
""")
  out.append("""
   col=rc;
 }
}
""")
 out.append("\nreturn col;\n")
 return "".join(out)

def ground_code():
 P=R["canyon_palette"]
 return f"""
float x=WP.x/100.0, y=WP.y/100.0;
float3 col={H(P["ground"]["lit"])};
float patch=sin(x*.31+sin(y*.23)*1.4)+sin(y*.47+x*.17)+.45*sin(x*.91-y*.63);
if(patch>1.35)col={H(P["ground"]["highlight"])};
if(patch<-1.55)col={H(P["ground"]["shadow"])};
// diagonal canyon cast shadows beyond the central fighting floor
float edge=abs(x+y*.22);
if(y<-7.0 && edge>7.0+(-y)*.10)col={H(P["ground"]["shadow"])};
float2 cell=floor(float2(x,y)/2.4);
float2 q=frac(float2(x,y)/2.4)-.5;
float seed=frac(sin(dot(cell,float2(12.9898,78.233)))*43758.5453);
float jag=q.y + .13*sin(q.x*13.0+seed*8.0)+.055*sin(q.x*31.0+seed*3.0);
if(seed>.48 && abs(jag)<.018 && abs(q.x)<.34)col={H(P["ground_detail"]["lit"])};
float branch=abs(q.y-q.x*.9-.02);
if(seed>.48 && branch<.014 && q.x>0.0 && q.x<.20)col={H(P["ground_detail"]["shadow"])};
float2 pc=floor(float2(x,y)*2.2);
float2 pq=frac(float2(x,y)*2.2)-.5;
float ps=frac(sin(dot(pc,float2(39.346,11.135)))*24634.6345);
float cluster=sin(x*.43+1.0)*sin(y*.37-.5);
if(ps>.91 && cluster>.05) {{
 float pd=length((pq-float2(.05,0))/float2(.20,.11));
 if(pd<1.0)col=pq.y>0?{H(P["ground_detail"]["lit"])}:{H(P["ground_detail"]["shadow"])};
}}
float dist=length(CP-WP);
float haze=saturate((dist-2200.0)/1900.0)*.28;
return lerp(col,{H(P["haze"]["lit"])},haze);
"""

FX_BASE=r"""
float2 p=(UV.xy-.5)*2.0;
float r=length(p);
float a=atan2(p.y,p.x);
float mask=0;
float core=0;
float shade=0;
"""
def fx_shape():
 return FX_BASE+r"""
if(Mode<.5) {
 float spikes=.48+.29*pow(abs(cos(a*3.5+.2)),5.0)+.15*pow(abs(sin(a*2.0+.6)),6.0);
 mask=step(r,min(spikes,.97));
 core=step(r,spikes*.53);
 shade=step(spikes*.88,r);
}
else if(Mode<1.5) {
 mask=step(.61,r)*step(r,.88);
 core=step(.75,r)*step(r,.86);
}
else if(Mode<2.5) {
 // Single vertical flame; V decreases upward on the upright plane.
 float y=(1.0-p.y)*.5;
 float bend=.22*sin(y*5.5+.7)*y;
 float w=.62*pow(saturate(sin(3.14159265*y)),.75)*(1.0-.35*y);
 mask=step(abs(p.x-bend),w)*step(.015,y)*step(y,.985);
 core=step(abs(p.x-bend),w*.43)*step(.04,y)*step(y,.72);
}
else if(Mode<3.5) {
 float d=length((p-float2(0,.10))/float2(.58,.43));
 d=min(d,length((p-float2(-.43,.19))/float2(.40,.30)));
 d=min(d,length((p-float2(.43,.18))/float2(.39,.31)));
 d=min(d,length((p-float2(-.17,-.16))/float2(.36,.39)));
 d=min(d,length((p-float2(.22,-.10))/float2(.34,.34)));
 mask=step(d,1.0)*step(p.y,.48);
 shade=step(.12+.09*sin(p.x*8.0),p.y);
}
else if(Mode<4.5) {
 float d=.0;
 float aa=a+.10*sin(r*19.0)+.045*sin(r*43.0);
 float spoke=abs(sin(aa*4.0));
 mask=step(spoke,.10*(1.0-r)+.018)*step(.08,r)*step(r,.94);
 float branch=abs(sin(a*7.0+r*3.0));
 mask=max(mask,step(branch,.035)*step(.35,r)*step(r,.70));
}
else if(Mode<5.5) {
 // Full aura behind the fighter: jagged rising tongues.
 float y=(1.0-p.y)*.5;
 float wave=.055*sin(y*17.0+T*19.0)+.035*sin(y*31.0-T*13.0);
 float ax=abs(p.x);
 float tongue=.10*sin(p.x*19.0+T*17.0)+.07*sin(p.x*37.0-T*23.0);
 float width=.83*sqrt(saturate(1.0-pow(abs(y-.43)/.59,2.5)));
 float top=.83+.08*cos(p.x*3.0)+tongue;
 mask=step(ax,width+wave)*step(.015,y)*step(y,top);
 float inner=.65*sqrt(saturate(1.0-pow(abs(y-.40)/.52,2.4)));
 core=step(ax,inner+.04*sin(y*21.0-T*15.0))*step(.04,y)*step(y,top-.12);
}
else if(Mode<6.5) {
 float w=.88+.06*sin(p.x*18.0-T*30.0);
 mask=step(abs(p.y),w);
 core=step(abs(p.y),.34+.05*sin(p.x*14.0+T*25.0));
 shade=step(.46,abs(p.y));
}
else {
 float d=abs(p.x)/.25+abs(p.y)/.85;
 mask=step(d,1.0);
 core=step(d,.45);
}
if(Mode<1.5 && r>.99)mask=0;
"""

def build_fx():
 shape=fx_shape()
 color=shape+r"""
float3 col=Outer.rgb;
if(Mode<.5){col=shade>.5?float3(.921,.376,.018):Outer.rgb;}
if(Mode>2.5 && Mode<3.5)col=shade>.5?Inner.rgb:Outer.rgb;
else if(core>.5)col=Inner.rgb;
if(Mode>5.5 && Mode<6.5){
 if(core>.5)col=float3(1,1,1);
 else if(shade<.5)col=Inner.rgb;
}
return col;
"""
 master=surface("M_DBSV2_Sprite",color,{"UV":"uv","T":"time"},mask=shape+"return mask;",extra={"Mode":0,"Outer":"#FFD23F","Inner":"#FFFFFF"})
 K=R["fx_rules"]["ki"]
 defs={
 "Star":(0,"#FFD23F","#FFFFFF"),
 "Ring":(1,"#F5A623","#FFF4CE"),
 "RingA":(1,K["Dark"]["outer"],K["Dark"]["inner"]),
 "Dust":(3,"#F2D5A7","#C97228"),
 "Crack":(4,"#713827","#4D2218"),
 "AuraA":(5,K["Dark"]["outer"],K["Dark"]["inner"]),
 "AuraB":(5,K["Shadow"]["outer"],K["Shadow"]["inner"]),
 "BeamA":(6,K["Dark"]["outer"],K["Dark"]["inner"]),
 "BeamB":(6,K["Shadow"]["outer"],K["Shadow"]["inner"]),
 "OrbA":(1,K["Dark"]["outer"],K["Dark"]["inner"]),
 "SparkA":(7,K["Dark"]["outer"],"#FFFFFF"),
 "SparkB":(7,K["Shadow"]["outer"],"#FFFFFF"),
 "Clash":(0,"#FFF0A8","#FFFFFF")
 }
 out={}
 for name,(mode,outer,inner) in defs.items():
  mi=instance("MI_DBSV2_"+name,master)
  set_s(mi,"Mode",mode);set_v(mi,"Outer",outer);set_v(mi,"Inner",inner)
  out[name]=save_mi(mi)
 return out

def hide(a):
 a.set_actor_hidden_in_game(True)
 for c in a.get_components_by_class(unreal.PrimitiveComponent):
  c.set_visibility(False,True)
  try:c.set_editor_property("hidden_in_game",True)
  except Exception:pass
 report["hidden"]+=1

def main():
 lvl=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
 ed=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
 sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
 dst=R["map_path"]
 if EAL.does_asset_exist(dst):
  lvl.load_level(dst)
 else:
  lvl.load_level(ROOT+"/L_DBSStage")
  if not unreal.EditorLoadingAndSavingUtils.save_map(ed.get_editor_world(),dst):
   raise RuntimeError("save new map failed")
 # Ensure current world is the v2 world before modifying anything.
 world_path=ed.get_editor_world().get_path_name()
 if not world_path.startswith(dst):
  lvl.load_level(dst)
 world_path=ed.get_editor_world().get_path_name()
 if not world_path.startswith(dst):raise RuntimeError("Wrong world: "+world_path)

 # The canyon is a shared streamed sublevel. Detach it from this v2 map only;
 # never edit or save the original shared canyon.
 for level in unreal.EditorLevelUtils.get_levels(ed.get_editor_world()):
  lp=level.get_path_name()
  if lp.startswith("/Game/Sets/"):
   result=unreal.EditorLevelUtils.remove_level_from_world(level)
   report.setdefault("detached_levels",[]).append({"level":lp,"result":str(result)})
 remaining=[l.get_path_name() for l in unreal.EditorLevelUtils.get_levels(ed.get_editor_world())]
 if any(l.startswith("/Game/Sets/") for l in remaining):
  raise RuntimeError("Could not detach shared canyon: "+str(remaining))

 by={a.get_actor_label():a for a in sub.get_all_level_actors()}
 char=build_character()
 for slot,who in [("A","dark"),("B","shadow")]:
  pal=R["characters"][who]
  a=by["Fighter_"+slot]
  mc=a.get_components_by_class(unreal.SkeletalMeshComponent)[0]
  for idx,src in enumerate(mc.get_materials()):
   if not src or not isinstance(src,unreal.MaterialInstanceConstant):continue
   name=src.get_name()
   if not (name.startswith("MI_DBS_Fighter_") or name.startswith("MI_DBSV2_Fighter_")):continue
   kind=None;region=None;cls="character_skin"
   if "_SKIN" in name:
    face=MEL.get_material_instance_scalar_parameter_value(src,"FaceMap")>.5
    kind=2 if face else 1;region="skin"
   elif "_HAIR" in name:kind=3;region="hair";cls="character_hair"
   elif "_CLOTH" in name:
    kind=5 if idx==2 else 4;region="boots" if idx==2 else "dress_bodice";cls="character_clothing"
   elif "_EYE" in name:
    cls="character_eyes"
    if idx==9:kind=6;region="eye_iris"
    elif idx==5:kind=7;region="eye_white"
    elif idx==10:kind=8;region="eye_white"
    else:continue
   if kind is None:continue
   label={"name":name}
   suffix=name.rsplit("_",1)[-1]
   mi=instance(f"MI_DBSV2_Fighter_{slot}_{idx}_{suffix}",char)
   for n in MEL.get_scalar_parameter_names(src):
    try:set_s(mi,n,MEL.get_material_instance_scalar_parameter_value(src,n))
    except Exception as e:warn((name,str(n),str(e)))
   for n in MEL.get_vector_parameter_names(src):
    try:
     v=MEL.get_material_instance_vector_parameter_value(src,n)
     MEL.set_material_instance_vector_parameter_value(mi,n,v)
    except Exception as e:warn((name,str(n),str(e)))
   for n in MEL.get_texture_parameter_names(src):
    try:
     v=MEL.get_material_instance_texture_parameter_value(src,n)
     if v:MEL.set_material_instance_texture_parameter_value(mi,n,v)
    except Exception as e:warn((name,str(n),str(e)))
   set_s(mi,"V2Kind",kind)
   cfg=R["classes"][cls]
   for group in ["shading_model","rim_light"]:
    for k,v in cfg.get(group,{}).items():
     if k not in ["cel_bands","enabled"] and isinstance(v,(int,float)):
      if k=="FaceMarks" and kind!=2:continue
      set_s(mi,k,v)
   set_v(mi,"V2Base",pal[region]["lit"]);set_v(mi,"V2Shade",pal[region]["shadow"])
   set_v(mi,"V2High",pal["hair"]["highlight"] or pal["hair"]["lit"])
   set_v(mi,"V2Trim",pal["trim"]["lit"]);set_v(mi,"V2TrimShade",pal["trim"]["shadow"])
   set_v(mi,"V2Cloth",pal["dress_skirt"]["lit"]);set_v(mi,"V2ClothShade",pal["dress_skirt"]["shadow"])
   set_v(mi,"V2Boot",pal["boots"]["lit"]);set_v(mi,"V2BootShade",pal["boots"]["shadow"])
   if kind==2:
    set_v(mi,"WedgeColor",lc(pal["skin"]["shadow"])+[1.0])
    set_v(mi,"NoseInk",lc("#1A1724")+[1.0])
   mc.set_material(idx,save_mi(mi))

  hull=by["Hull_A_dark_v17e" if slot=="A" else "Hull_B_shadow_v17e"]
  hc=hull.get_components_by_class(unreal.MeshComponent)[0]
  oc=R["classes"]["character_outline"]["outline"]
  cache={}
  for idx,src in enumerate(hc.get_materials()):
   if not src or not isinstance(src,unreal.MaterialInstanceConstant):continue
   hair=src.get_name().endswith("_H")
   key=f"MI_DBSV2_Outline_{slot}_{'H' if hair else 'B'}"
   if key not in cache:
    path=MAT+"/"+key
    mi=EAL.load_asset(path) if EAL.does_asset_exist(path) else EAL.duplicate_asset(src.get_path_name().split(".")[0],path)
    set_s(mi,"WidthCm",oc["WidthCm_hair"] if hair else oc["WidthCm_body"])
    set_s(mi,"ScreenScale",1);set_s(mi,"RefDistCm",oc["RefDistCm"])
    set_v(mi,"LineColor",oc["color_hex"])
    cache[key]=save_mi(mi)
   hc.set_material(idx,cache[key])

 rock=surface("M_DBSV2_Rock",rock_code(False),{"WP":"wp","CP":"cp"})
 ground=surface("M_DBSV2_Ground",ground_code(),{"WP":"wp","CP":"cp"})
 back=surface("M_DBSV2_Backdrop",backdrop_code(),{"WP":"wp"})
 P=R["canyon_palette"]
 sky=surface("M_DBSV2_Sky",f"""
float3 d=normalize(WP-CP);
return lerp({H(P["sky_horizon"]["lit"])},{H(P["sky_top"]["lit"])},pow(saturate(d.z/.28),.85));
""",{"WP":"wp","CP":"cp"})

 for lbl,a in list(by.items()):
  if lbl=="Ground":
   a.get_components_by_class(unreal.MeshComponent)[0].set_material(0,ground)
  elif lbl=="SkyGradient":
   a.get_components_by_class(unreal.MeshComponent)[0].set_material(0,sky)
  elif lbl.startswith(("Wall","FarRing_","Cloud_","GC_","Debris_","BoulderSP_","DBSV2_Env_")):
   if lbl.startswith("DBSV2_Env_"):
    sub.destroy_actor(a)
   else:
    sub.destroy_actor(a)
    report["hidden"]+=1
  elif lbl=="CanyonFractureDriver":
   sub.destroy_actor(a)
  elif lbl=="HeightHaze":
   for c in a.get_components_by_class(unreal.ExponentialHeightFogComponent):
    c.set_visibility(False,True)
   a.set_actor_hidden_in_game(True)

 def place(label,meshpath,center,size,mat,vertical=False):
  mesh=EAL.load_asset(meshpath)
  if not mesh:
   warn("missing mesh "+meshpath);return None
  a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(0,0,0),unreal.Rotator(roll=90 if vertical else 0,pitch=0,yaw=0))
  a.set_actor_label(label)
  c=a.static_mesh_component
  c.set_static_mesh(mesh)
  c.set_cast_shadow(False)
  for i in range(c.get_num_materials()):c.set_material(i,mat)
  bb=mesh.get_bounding_box()
  mn,mx=bb.min,bb.max
  dims=[max(.001,mx.x-mn.x),max(.001,mx.y-mn.y),max(.001,mx.z-mn.z)]
  if vertical:
   a.set_actor_scale3d(unreal.Vector(size[0]/dims[0],size[2]/dims[1],1))
   a.set_actor_location(unreal.Vector(*center),False,False)
  else:
   sc=[size[i]/dims[i] for i in range(3)]
   a.set_actor_scale3d(unreal.Vector(*sc))
   o,e=a.get_actor_bounds(False)
   desired=unreal.Vector(center[0],center[1],center[2]+size[2]*.5)
   loc=a.get_actor_location()
   a.set_actor_location(unreal.Vector(loc.x+desired.x-o.x,loc.y+desired.y-o.y,loc.z+desired.z-o.z),False,False)
  return a

 place("DBSV2_Env_Backdrop","/Engine/BasicShapes/Plane",(0,-3500,2200),(18000,10,8000),back,True)
 floor=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(0,0,0))
 floor.set_actor_label("DBSV2_Env_Ground")
 floor.static_mesh_component.set_static_mesh(EAL.load_asset("/Engine/BasicShapes/Plane"))
 floor.static_mesh_component.set_material(0,ground)
 floor.static_mesh_component.set_cast_shadow(False)
 floor.set_actor_scale3d(unreal.Vector(180,180,1))
 if "Ground" in by:sub.destroy_actor(by["Ground"])
 sky_actor=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(0,0,0))
 sky_actor.set_actor_label("DBSV2_Env_Sky")
 sky_actor.static_mesh_component.set_static_mesh(EAL.load_asset("/Engine/BasicShapes/Sphere"))
 sky_actor.static_mesh_component.set_material(0,sky)
 sky_actor.static_mesh_component.set_cast_shadow(False)
 sky_actor.set_actor_scale3d(unreal.Vector(2000,2000,2000))

 # Three-dimensional perimeter rocks give the tracking camera parallax.
 rocks=[
 (-1250,-1450,430,300,300),(-790,-1900,210,170,130),(900,-1600,360,270,230),
 (1350,-1250,500,340,380),(-1700,-850,330,260,190),(1650,-800,250,190,140),
 (-520,-2350,160,130,90),(430,-2500,210,150,110),(-2500,-1800,700,400,650),(2500,-2000,700,420,650)]
 for i,(x,y,w,d,h) in enumerate(rocks):
  mp="/Game/Sets/CanyonDBZ_v1_dev3/Meshes/SM_Boulder_"+("A" if i%2==0 else "D")
  if not EAL.does_asset_exist(mp):mp="/Engine/BasicShapes/Sphere"
  place(f"DBSV2_Env_Rock_{i}",mp,(x,y,-5),(w,d,h),rock)

 # Neutral colour pipeline: preserve the approved sRGB palette.
 for a in sub.get_all_level_actors():
  if isinstance(a,unreal.PostProcessVolume):
   lbl=a.get_actor_label()
   if lbl in ["PP","PP_Canyon"]:
    a.set_editor_property("enabled",False)
    a.blend_weight=0
 pp=by["PP_DBS_Bloom"]
 pp.unbound=True;pp.priority=10;pp.blend_weight=1
 st=pp.settings
 overrides={
 "auto_exposure_method":unreal.AutoExposureMethod.AEM_MANUAL,
 "auto_exposure_apply_physical_camera_exposure":False,
 "auto_exposure_bias":0.0,
 "tone_curve_amount":0.0,
 "expand_gamut":0.0,
 "blue_correction":0.0,
 "bloom_intensity":.12,
 "bloom_threshold":1.0,
 "vignette_intensity":0.0,
 "motion_blur_amount":0.0,
 "scene_fringe_intensity":0.0,
 "color_saturation":unreal.Vector4(1,1,1,1),
 "color_contrast":unreal.Vector4(1,1,1,1),
 "color_gamma":unreal.Vector4(1,1,1,1),
 "color_gain":unreal.Vector4(1,1,1,1),
 "scene_color_tint":unreal.LinearColor(1,1,1,1)
 }
 for k,v in overrides.items():
  try:
   st.set_editor_property("override_"+k,True)
   st.set_editor_property(k,v)
  except Exception as e:warn("post "+k+": "+str(e))
 pp.settings=st

 fx=build_fx()
 by={a.get_actor_label():a for a in sub.get_all_level_actors()}
 pool={
 "Aura":"AuraA","BeamA":"BeamA","BeamB":"BeamB","CoreA":"Clash","CoreB":"Clash",
 "Clash":"Clash","Ring":"Ring","Star":"Star","DustL":"Dust","DustR":"Dust"}
 counts={"Aura":2,"BeamA":1,"BeamB":1,"CoreA":1,"CoreB":1,"Clash":2,"Ring":3,"Star":3,"DustL":4,"DustR":4}
 plane=EAL.load_asset("/Engine/BasicShapes/Plane")
 for group,num in counts.items():
  for i in range(num):
   lbl=f"FXV2_{group}_{i}"
   a=by.get(lbl)
   if not a:
    a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(0,0,-600))
    a.set_actor_label(lbl)
   c=a.static_mesh_component
   c.set_static_mesh(plane);c.set_mobility(unreal.ComponentMobility.MOVABLE)
   c.set_cast_shadow(False);c.set_material(0,fx[pool[group]])
   c.set_editor_property("render_custom_depth",False)
   a.set_actor_scale3d(unreal.Vector(.001,.001,.001))

 for lbl,a in by.items():
  if lbl.startswith("FX_") and not lbl.startswith("FXV2_"):
   # Remove old FX from the v2 stage only.
   sub.destroy_actor(a)
 extras={
 "FX_GroundCrack_A":"Crack",
 "FX_ImpactRing_0":"Ring","FX_ImpactRing_1":"Ring",
 "FX_ImpactStar_0":"Star","FX_ImpactStar_1":"Star",
 "FX_DustBurst_0":"Dust","FX_DustBurst_1":"Dust","FX_DustBurst_2":"Dust"}
 for i in range(6):extras[f"FX_AuraSpark_{i}"]="SparkA"
 for lbl,key in extras.items():
  a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(0,0,-600));a.set_actor_label(lbl)
  c=a.static_mesh_component;c.set_static_mesh(plane);c.set_mobility(unreal.ComponentMobility.MOVABLE)
  c.set_cast_shadow(False);c.set_material(0,fx[key]);c.set_editor_property("render_custom_depth",False)

 boulder=EAL.load_asset("/Game/Sets/CanyonDBZ_v1_dev3/Meshes/SM_Boulder_D") or plane
 bb=boulder.get_bounding_box()
 report["debris_mesh_size_cm"]=[bb.max.x-bb.min.x,bb.max.y-bb.min.y,bb.max.z-bb.min.z]
 for i in range(6):
  a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(0,0,-600));a.set_actor_label(f"FX_DebrisPebble_{i}")
  c=a.static_mesh_component;c.set_static_mesh(boulder);c.set_mobility(unreal.ComponentMobility.MOVABLE)
  c.set_cast_shadow(False);c.set_material(0,rock)

 for a in sub.get_all_level_actors():
  a.modify()
 # Saving after the first pass must not change the original v1 map.
 current=ed.get_editor_world().get_path_name()
 if not current.startswith(dst):raise RuntimeError("World changed unexpectedly: "+current)
 if not unreal.EditorLoadingAndSavingUtils.save_map(ed.get_editor_world(),dst):raise RuntimeError("save failed")
 report["material_stats"]={}
 for mp in report["materials"]:
  try:
   mm=EAL.load_asset(mp)
   stt=MEL.get_statistics(mm)
   report["material_stats"][mp.split("/")[-1]]=str(stt)
  except Exception as e:report["material_stats"][mp]=str(e)
 report["map"]=dst

try:
 main()
except Exception:
 report["error"]=traceback.format_exc()
 unreal.log_error("[DBSV2] "+report["error"])
report["seconds"]=round(time.time()-t0,3)
json.dump(report,open(os.path.join(HERE,"style_apply_timing_v2.json"),"w"),indent=2)
