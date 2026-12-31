# EXCERPT: everyday/drama.py walk_run signature + docstring

def walk_run(X, t0, params, marks):
    """D2 locomotion (engine rule, any rig; roundtable v48 locomotion.walk_v1 -> locomotion.run_v1): walk for walk_s, a
    natural transition (transition_s) into a run, run to the end. ONE planner: step length, duty factor (stance share),
    foot lift, step width and pelvis height blend walk -> run with r(t); every number scales with the MEASURED leg
    (stride ~ leg, speed ~ sqrt(leg)); the run pelvis bob is derived from gravity (apex z'' = -g). Flight frames are
    declared (support 'flight') and judged by FLIGHT-01 (ballistic) and GAIT-01 (walk: double support, no flight;
    run: flight every step, no double support)."""
    W, Rn = E.CFG["walk"], dict(E.CFG["run"]); FPS = E.FPS; sc = X.b.s; g = 9.81
    if params.get("run_style"):                           # D4: a NAMED library block (never overwritten) sets the run
    ...
