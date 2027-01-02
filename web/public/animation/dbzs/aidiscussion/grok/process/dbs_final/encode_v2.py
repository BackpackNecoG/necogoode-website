import os,glob,json,time,subprocess,shutil,re
D=r"C:\AI\Tools\anim-studio\grok_engine\dbs\final"
FF=r"C:\AI\Tools\media\ffmpeg\ffmpeg.exe"
src=r"C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\Saved\MovieRenders\dbs_canyon_reversal_v2"
files=sorted(glob.glob(os.path.join(src,"*.png")))
nums=[int(re.search(r"\.(\d+)\.png$",f).group(1)) for f in files]
assert nums==list(range(1,400)),(len(nums),nums[:5],nums[-5:])
t=time.time()
out=os.path.join(D,"dbs_canyon_reversal_v2.mp4")
cmd=[FF,"-y","-framerate","30","-start_number","1","-i",os.path.join(src,"dbs_canyon_reversal_v2.%04d.png"),"-frames:v",str(len(files)),"-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",out]
p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
open(os.path.join(D,"encode_v2.log"),"w").write(p.stdout)
if p.returncode:raise RuntimeError(p.stdout[-2000:])
elapsed=time.time()-t
tim=json.load(open(os.path.join(D,"timing_v2.json")))
tim["encode"]={"seconds":round(elapsed,3),"exit_code":0}
json.dump(tim,open(os.path.join(D,"timing_v2.json"),"w"),indent=2)
print("encoded",len(files),"frames",round(elapsed,3),"seconds",os.path.getsize(out))
# Small low-resolution overview sheets for inspection.
for k,(start,count) in enumerate([(1,400)]):
 pass
sheet=os.path.join(D,"overview_v2_%02d.jpg")
flt="select='not(mod(n\\,10))',scale=384:216,drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='%{pts\\:hms}':x=5:y=5:fontsize=18:fontcolor=white:box=1:boxcolor=black,tile=4x5"
p=subprocess.run([FF,"-y","-i",out,"-vf",flt,"-frames:v","2","-fps_mode","vfr",sheet],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
print("sheets",p.returncode,p.stdout[-500:] if p.returncode else "")
