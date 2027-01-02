import subprocess, time, json, os, sys, shutil, glob
G=r"C:\AI\Tools\anim-studio\grok_engine"
D=os.path.join(G,"dbs","final")
timing_path=os.path.join(D,"timing_v2.json")
timing=json.load(open(timing_path)) if os.path.exists(timing_path) else {}
def j(*x):return os.path.join(D,*x)
def run(name,cmd):
 t=time.time()
 p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors="replace")
 dt=time.time()-t
 open(j(name+"_v2.log"),"w",encoding="utf-8").write(p.stdout)
 timing[name]={"seconds":round(dt,3),"exit_code":p.returncode}
 json.dump(timing,open(timing_path,"w"),indent=2)
 print("=== "+name+" %.3fs exit %s"%(dt,p.returncode))
 print(p.stdout[-5000:])
 if p.returncode:sys.exit(p.returncode)
lib=r"C:\AI\Tools\anim-studio\pixelstream\repo_sync\web\public\animation\dbzs\aidiscussion\grok\process\move_library_v1"
if sys.argv[1]=="prepare":
 run("compile",[sys.executable,os.path.join(G,"scene_compile.py"),"--script",j("scene_script.json"),"--out-compiled",j("scene_v2_compiled.json"),"--out-chain",j("resolved_chain_v2.json"),"--lib",lib,"--skel-info",os.path.join(G,"skeleton_info.json"),"--fight-feel-gate"])
 run("retarget",[sys.executable,os.path.join(G,"retarget_to_styled.py"),"--in-compiled",j("scene_v2_compiled.json"),"--quinn-skel",os.path.join(G,"skeleton_info.json"),"--styled-skel",os.path.join(G,"styled_skeleton_info.json"),"--out-compiled",j("scene_v2_styled.json")])
 run("dbs_prep",[sys.executable,j("dbs_prepare_scene.py"),"--input",j("scene_v2_styled.json"),"--output",j("scene_v2_dbs.json"),"--rules",j("dbs_style_rules.json"),"--scene-id","dbs_canyon_reversal_v2","--power-up-frames","0","--script",j("scene_script.json")])
