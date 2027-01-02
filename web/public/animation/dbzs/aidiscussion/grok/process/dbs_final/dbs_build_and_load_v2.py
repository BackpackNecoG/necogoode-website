import runpy, json, os
D=r"C:\AI\Tools\anim-studio\grok_engine\dbs\final"
if os.environ.get("DBS_REBUILD_STYLE","0")=="1":
 runpy.run_path(os.path.join(D,"dbs_apply_style_v2.py"),run_name="__main__")
 r=json.load(open(os.path.join(D,"style_apply_timing_v2.json")))
 if "error" in r:raise RuntimeError(r["error"])
runpy.run_path(os.path.join(D,"dbs_load_and_render.py"),run_name="__main__")
