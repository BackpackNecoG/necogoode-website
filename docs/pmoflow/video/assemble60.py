"""Assemble PMOFlow promo v2: card clips + act recordings (sped 1.2x), same encoder settings, concat."""
import subprocess, os
from concurrent.futures import ThreadPoolExecutor
V = '/home/claude/video2'; C = V + '/cards'; RAW = V + '/raw'; OUT = V + '/clips60'
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30']
BG = '0x0f1028'
def card(png, dur, fin=0.35, fout=0.3):
    return ['-loop', '1', '-framerate', '30', '-i', f'{C}/{png}.png'], f"[0:v]format=yuv420p,trim=duration={dur},fade=t=in:st=0:d={fin}:color={BG},fade=t=out:st={dur-fout}:d={fout}:color={BG}[out]", dur
def cut(png, dur):  # hard cut in (kinetic text), quick out
    return ['-loop', '1', '-framerate', '30', '-i', f'{C}/{png}.png'], f"[0:v]format=yuv420p,trim=duration={dur}[out]", dur
def act(name, speed=1.2, head=0.25, tail=0.0):
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{RAW}/{name}.mp4']).decode())
    D = (d - head - tail) / speed
    return ['-i', f'{RAW}/{name}.mp4'], (f"[0:v]trim=start={head}:end={d-tail},setpts=(PTS-STARTPTS)/{speed},fps=30,format=yuv420p,"
                                        f"fade=t=in:st=0:d=0.35:color={BG},fade=t=out:st={D-0.35:.3f}:d=0.35:color={BG}[out]"), D
PLAN = [
  ('01-hook1', cut('hook-1', 1.8)), ('02-hook2', cut('hook-2', 1.6)), ('03-hook3', cut('hook-3', 2.1)), ('04-hook4', card('hook-4', 3.2)),
  ('s-ch4', card('ch4', 2.0)), ('s-persona', act('persona', speed=1.4)),
  ('s-ch6', card('ch6', 2.0)), ('s-watch', act('watch', speed=1.4)),
  ('s-ch7', card('ch7', 2.0)), ('s-ai', act('ai', speed=1.4)),
  ('s-cta', card('cta', 6.0, fout=0.6)),
]
def render(item):
    name, (inp, fc, D) = item
    tmp, dst = f'{OUT}/{name}.tmp.mp4', f'{OUT}/{name}.mp4'
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + inp + ['-filter_complex', fc, '-map', '[out]', '-t', f'{D:.3f}'] + ENC + [tmp], capture_output=True, text=True)
    if r.returncode: return f'{name} FAILED {r.stderr[-400:]}'
    os.replace(tmp, dst); return f'{name} {D:.1f}s'
with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(render, PLAN))
print('\n'.join(res))
with open(f'{OUT}/list.txt', 'w') as f:
    for n, _ in PLAN: f.write(f"file '{OUT}/{n}.mp4'\n")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{V}/pmoflow-promo-v2-60s.mp4'], check=True)
print('total', subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{V}/pmoflow-promo-v2-60s.mp4']).decode().strip())
