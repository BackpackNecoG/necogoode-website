
#!/usr/bin/env python3
"""Deterministic 2D energy-blast composite, projected from compiled UE bone positions."""
import argparse, json, math, subprocess
import cv2
import numpy as np

ap=argparse.ArgumentParser()
ap.add_argument("--in-mp4",required=True)
ap.add_argument("--compiled",required=True)
ap.add_argument("--script",required=True)
ap.add_argument("--out-mp4",required=True)
args=ap.parse_args()
d=json.load(open(args.compiled))
script=json.load(open(args.script))
cap=cv2.VideoCapture(args.in_mp4)
W=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps=int(d["fps"])

def project(p):
 cam=np.array([0.,480.,112.])
 forward=np.array([0.,0.,92.])-cam
 forward/=np.linalg.norm(forward)
 right=np.array([1.,0.,0.])
 # Image upward direction: +Z component positive.
 up=np.array([0.,forward[2],-forward[1]])
 if up[2]<0:up=-up
 v=np.asarray(p,float)-cam
 depth=float(np.dot(v,forward))
 focal=W*35./36.
 return np.array([W/2+focal*np.dot(v,right)/depth,H/2-focal*np.dot(v,up)/depth])

effects=[]
for b in script["beats"]:
 if b.get("effect")=="palm_energy":
  for c in d["contact_frames"]:
   if c["beat_id"]==b["beat_id"]:
    effects.append(c)

def ipt(p):return tuple(int(round(float(x))) for x in p)

proc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-",
 "-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",args.out_mp4],stdin=subprocess.PIPE)
fi=0
while True:
 ok,frame=cap.read()
 if not ok:break
 for c in effects:
  t=fi-c["global_frame"]
  if -6<=t<=10:
   a=d["actors"][c["attacker_slot"]]["world_bones_cm"][fi]
   b=d["actors"][c["defender_slot"]]["world_bones_cm"][fi]
   hand=np.array(a[c["alignment"]["effector_bone"]],float)
   target=np.array(b[c["alignment"]["target_bone"]],float)
   hp=project(hand); tp=project(target)
   glow=np.zeros_like(frame)
   if t<0:
    strength=(t+7)/7
    radius=int(8+20*strength)
    cv2.circle(glow,ipt(hp),radius,(255,170,40),-1,cv2.LINE_AA)
    cv2.circle(glow,ipt(hp),max(3,radius//2),(255,245,210),-1,cv2.LINE_AA)
   else:
    strength=1.0 if t<=4 else max(0.,1-(t-4)/7)
    # The burst travels to the defender at contact and expands while Shadow is driven back.
    direction=1.0 if tp[0]>=hp[0] else -1.0
    reach=max(35.0,abs(tp[0]-hp[0])+15.0)
    end=hp+np.array([direction*(reach+max(0,t-1)*10.0),0.0])
    width=int(30*strength)+4
    cv2.line(glow,ipt(hp),ipt(end),(255,145,25),width,cv2.LINE_AA)
    cv2.line(glow,ipt(hp),ipt(end),(255,220,120),max(3,width//2),cv2.LINE_AA)
    cv2.line(glow,ipt(hp),ipt(end),(255,255,235),max(2,width//5),cv2.LINE_AA)
    cv2.circle(glow,ipt(hp),int(20*strength)+3,(255,220,150),-1,cv2.LINE_AA)
    cv2.circle(glow,ipt(end),int((22+5*t)),(255,180,60),max(2,int(7*strength)),cv2.LINE_AA)
    for k in range(8):
     ang=2*math.pi*k/8+.2*t
     r0=20+3*t;r1=r0+18+3*t
     p0=end+r0*np.array([math.cos(ang),math.sin(ang)])
     p1=end+r1*np.array([math.cos(ang),math.sin(ang)])
     cv2.line(glow,ipt(p0),ipt(p1),(255,225,150),3,cv2.LINE_AA)
    glow=(glow.astype(np.float32)*strength).astype(np.uint8)
   blur=cv2.GaussianBlur(glow,(0,0),14)
   out=frame.astype(np.float32)*.99
   # Blend a portion toward the effect color and add glow.
   mask=np.clip(glow.max(axis=2,keepdims=True).astype(np.float32)/255.,0,1)*.75
   out=frame.astype(np.float32)*(1-mask)+glow.astype(np.float32)*mask+blur.astype(np.float32)*.65
   frame=np.clip(out,0,255).astype(np.uint8)
 proc.stdin.write(frame.tobytes())
 fi+=1
cap.release();proc.stdin.close()
if proc.wait()!=0:raise SystemExit("ffmpeg failed")
print(f"Wrote {args.out_mp4} ({fi} frames)")
