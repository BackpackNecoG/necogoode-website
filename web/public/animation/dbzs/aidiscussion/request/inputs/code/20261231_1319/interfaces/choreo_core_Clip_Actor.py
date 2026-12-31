# EXCERPT: choreographer/choreo_core.py, classes Clip and Actor only (the API the fight adapter calls)

class Clip:
    def __init__(self, cid, body=None):
        try: p = find_l4(cid, body)
        except FileNotFoundError:
            br = _borrow_l4(cid, body) if body else None
            if br is None: raise
            p = br[1]; CLIP_PROV.append(dict(clip=cid, path=p, status='borrowed_from:%s (no file for %s)' % (br[0], body)))
            print('!!! CLIP BORROWED %s for %s from %s (PROV-03)' % (cid, body, br[0]), flush=True)
        _check_prov(cid, p); d = json.load(open(p)); self.per_body = bool(body_dir(body)) and os.path.normcase(os.path.dirname(p)) == os.path.normcase(body_dir(body) or '')
        self.id, self.path, self.n = cid, p, int(d['frames'])
        self.bones = d['bones']
        self.rot = {b: np.array(d['rotations'][b], float) for b in d['bones']}
        self.rootbone = d['root']['bone']
        if 'location_local' in d['root']:
            self.loc = np.array(d['root']['location_local'], float)
            self.loc[:, 0] = 0.0; self.loc[:, 2] = 0.0     # keep only the pelvis height (local Y): the choreographer owns travel
        else:   # standard clips: world pelvis position only -> vertical offset in LowerTorso local Y
            wp = np.array(d['root']['world_position'], float)
            self.loc = np.column_stack([np.zeros(len(wp)), wp[:, 2] - PIVOT_H, np.zeros(len(wp))])
        # PER-BODY PELVIS UNITS (2026-12-28): a file in a per-body folder stores the pelvis offset in THAT BODY's metres (Adalena's sweep drops
        # 0.053 m = her own world drop); Actor.eval multiplies every clip's offset by the actor's hip_ratio (base -> body). Per-body clips were
        # scaled TWICE (kids' / Antonella's crouches at 15-50 %). Normalise once here to base metres, so eval restores the body's own motion.
        self.body_units = None
        pdir = os.path.normcase(os.path.dirname(p))
        if pdir.startswith(os.path.normcase(L4_BODY_ROOT)) or is_rule_dir(pdir):          # rule-built moves: per-body metres too
            fb = os.path.basename(os.path.dirname(p)); hr_ = body_hip_ratio(fb)
            if hr_ and hr_ > 0.05:
                self.loc = self.loc / hr_; self.body_units = fb
        # fix quaternion sign flips over time
        for b in self.rot:
            r = self.rot[b]
            for i in range(1, len(r)):
                if np.dot(r[i], r[i - 1]) < 0: r[i] = -r[i]
    def sample(self, f):
        f = min(max(f, 0.0), self.n - 1.0); i = int(math.floor(f)); j = min(i + 1, self.n - 1); t = f - i
        rot = {b: qslerp(self.rot[b][i], self.rot[b][j], t) for b in self.bones}
        loc = {self.rootbone: (1 - t) * self.loc[i] + t * self.loc[j]}
        return {'rot': rot, 'loc': loc}

class Actor:
    def __init__(self, aid, name, tint, aura, other=None, rig=None, profile=None):
        self.id, self.name, self.tint, self.aura = aid, name, tint, aura
        self.rig = rig or RIG; self.profile = profile
        self.pivot_h = float(self.rig.B['LowerTorso']['head'][2])          # pelvis height of THIS body
        self.hip_ratio = self.pivot_h / PIVOT_H                             # clip pelvis offsets are in base-humanoid metres
        self.segs = []          # pose segments: dict(t0, t1, kind, clip, c0, c1, blend, warp, adds)
        self.root = []          # keys: dict(t, p (np3), mode, apex, gz)
        self.ori = []           # keys: dict(t, yaw, pitch, roll, mode, face)
        self.other = other
        self.floor_lift = {}    # t -> lift used (logged)
        self.snaps = []         # (t0, t1): rest the lowest body point ON the floor (lying, skids, kip-ups)

    # ---- pose
    def track(self, t0, keys, blend=4):
        """play a per-frame body track [(story_t, {'rot': {bone: q}, 'loc': {}}), ...] (grapple contracts, spliced bridges); inertialized join."""
        keys = sorted(keys, key=lambda k: k[0])
        self.segs.append(dict(t0=float(keys[0][0]), t1=float(keys[-1][0]), cid=None, c0=0, c1=0, blend=blend, warp='linear', adds=[], static=None, track=keys))
        self.segs.sort(key=lambda s: s['t0']); self._inert = {}
        return self

    def pose(self, t0, t1, cid=None, c0=None, c1=None, blend=3, warp='linear', adds=None, static=None):
        """play clip frames c0..c1 over story t0..t1 (retimed); or a static pose (dict) if static is given."""
        if static is None:
            c = clip(cid); c0 = 0 if c0 is None else c0; c1 = c.n - 1 if c1 is None else c1
        self.segs.append(dict(t0=float(t0), t1=float(t1), cid=cid, c0=c0, c1=c1, blend=blend, warp=warp, adds=adds or [], static=static))
        self.segs.sort(key=lambda s: s['t0'])
        self._inert = {}
        return self

    def _seg_pose(self, s, t):
        if s.get('track'):
            K = s['track']; ts = [k[0] for k in K]
            if t <= ts[0]: return K[0][1]
            if t >= ts[-1]: return K[-1][1]
            j = max(1, min(len(ts) - 1, int(np.searchsorted(ts, t)))); u = (t - ts[j - 1]) / max(ts[j] - ts[j - 1], 1e-6)
            return blend_pose(K[j - 1][1], K[j][1], u)
        if s['static'] is not None: base = s['static']
        else:
            u = 0.0 if s['t1'] <= s['t0'] else (t - s['t0']) / (s['t1'] - s['t0'])
            u = EASES[s['warp']](min(max(u, 0), 1))
            base = clip(s['cid'], (self.profile or {}).get('name') if isinstance(self.profile, dict) else self.profile).sample(s['c0'] + u * (s['c1'] - s['c0']))   # per-body clip when present
        return base

    def _disp(self, i, t):
        """pose DISPLAYED by segment i at t: its own clip pose (+adds) plus the decaying inertial offset of its join."""
        S = self.segs; s = S[i]
        p = self._apply_adds(self._seg_pose(s, t), [s], t)
        T = FLUID['inert_frames']
        if i == 0 or s['blend'] <= 0 or t >= s['t0'] + T: return p
        off = self._inert_off(i)
        if off is None: return p
        u = t - s['t0']
        rot = dict(p['rot'])
        for b, (x0, v0) in off['rot'].items():
            r = inert_decay(x0, v0, T, u)
            if np.any(r): rot[b] = qmul(qexp(r), rot.get(b, np.array([1., 0, 0, 0])))
        loc = dict(p['loc'])
        for b, (x0, v0) in off['loc'].items():
            loc[b] = np.asarray(loc.get(b, np.zeros(3)), float) + inert_decay(x0, v0, T, u)
        return {'rot': rot, 'loc': loc}

    def _inert_off(self, i):
        if not hasattr(self, '_inert'): self._inert = {}
        if i in self._inert: return self._inert[i]
        S = self.segs; s = S[i]; ts = s['t0']; prev = i - 1
        def prev_disp(t):    # what was on screen just before the cut (the previous segment, held after its end)
            return self._disp(prev, min(t, S[prev]['t1']) if S[prev]['t1'] >= S[prev]['t0'] else t)
        a0, a1 = prev_disp(ts - 1.0), prev_disp(ts)
        n0 = self._apply_adds(self._seg_pose(s, ts), [s], ts); n1 = self._apply_adds(self._seg_pose(s, ts + 1.0), [s], ts + 1.0)
        off = dict(rot={}, loc={})
        for b in set(a1['rot']) | set(n0['rot']):
            qa1 = a1['rot'].get(b, np.array([1., 0, 0, 0])); qa0 = a0['rot'].get(b, qa1)
            qn0 = n0['rot'].get(b, np.array([1., 0, 0, 0])); qn1 = n1['rot'].get(b, qn0)
            x0 = qlog(qmul(qa1, qconj(qn0)))
            va = qlog(qmul(qa1, qconj(qa0))); vn = qlog(qmul(qn1, qconj(qn0)))
            if np.linalg.norm(x0) > 1e-5 or np.linalg.norm(va - vn) > 1e-5: off['rot'][b] = (x0, va - vn)
        for b in set(a1['loc']) | set(n0['loc']):
            la1 = np.asarray(a1['loc'].get(b, np.zeros(3)), float); la0 = np.asarray(a0['loc'].get(b, la1), float)
            ln0 = np.asarray(n0['loc'].get(b, np.zeros(3)), float); ln1 = np.asarray(n1['loc'].get(b, ln0), float)
            off['loc'][b] = (la1 - ln0, (la1 - la0) - (ln1 - ln0))
        self._inert[i] = off
        return off

    def eval_pose(self, t):
        if FLUID['inertial'] and self.segs:
            idx = [k for k, s in enumerate(self.segs) if s['t0'] <= t]
            if not idx: s = self.segs[0]; return self._apply_adds(self._seg_pose(s, s['t0']), [s], t)
            return self._disp(idx[-1], t)
        act = [s for s in self.segs if s['t0'] <= t]
        if not act: s = self.segs[0]; return self._apply_adds(self._seg_pose(s, s['t0']), [s], t)
        s = act[-1]
        p = self._seg_pose(s, t)
        if len(act) > 1 and s['blend'] > 0 and t < s['t0'] + s['blend']:
            prev = act[-2]
            pp = self._seg_pose(prev, min(t, prev['t1']))
            pp = self._apply_adds(pp, [prev], t)
            w = smooth01((t - s['t0']) / s['blend'])
            return blend_pose(pp, self._apply_adds(p, [s], t), w)
        return self._apply_adds(p, [s], t)

    def _apply_adds(self, p, segs, t):
        adds = [a for s in segs for a in s['adds']]
        if not adds: return p
        p = {'rot': dict(p['rot']), 'loc': dict(p['loc'])}
        for a in adds:   # a = (bone, body_axis, deg, env) env: None or (t0, t1, ramp)
            bone, axis, deg = a[0], a[1], a[2]
            w = 1.0
            if len(a) > 3 and a[3]:
                e0, e1, ramp = a[3]
                w = min(smooth01((t - e0) / max(ramp, 1e-3)), smooth01((e1 - t) / max(ramp, 1e-3))) if e0 <= t <= e1 else 0.0
            if w <= 0: continue
            add_body_rot(p, bone, axis, deg * w)
        return p

    # ---- root path
    def at(self, t, p, mode='ease', apex=0.0):
        """root key: ground point under the pelvis (z = height above floor). mode = how we travel INTO this key."""
        self.root = [k for k in self.root if abs(k['t'] - t) > 1e-6]
        self.root.append(dict(t=float(t), p=np.array(p, float), mode=mode, apex=apex))
        self.root.sort(key=lambda k: k['t'])
        return self

    def root_at(self, t):
        K = self.root
        if t <= K[0]['t']: return K[0]['p'].copy()
        if t >= K[-1]['t']: return K[-1]['p'].copy()
        for a, b in zip(K, K[1:]):
            if a['t'] <= t <= b['t']:
                u = (t - a['t']) / max(b['t'] - a['t'], 1e-9)
                m = b['mode']
                if m in ('ballistic', 'knock'):
                    uh = u if m == 'ballistic' else EASES['out'](u)
                    p = a['p'] + (b['p'] - a['p']) * uh
                    p = p.copy(); p[2] = a['p'][2] + (b['p'][2] - a['p'][2]) * u + 4 * b['apex'] * u * (1 - u)
                    return p
                if m == 'slam':
                    p = a['p'] + (b['p'] - a['p']) * EASES['linear'](u); p = p.copy()
                    p[2] = a['p'][2] + (b['p'][2] - a['p'][2]) * EASES['in'](u); return p
                if m == 'hang':   # float with a slight bob
                    p = a['p'] + (b['p'] - a['p']) * smooth01(u); p = p.copy(); p[2] += 0.08 * math.sin(u * math.pi); return p
                return a['p'] + (b['p'] - a['p']) * EASES[m](u)
        return K[-1]['p'].copy()

    def pos_now(self, t): return self.root_at(t)

    # ---- orientation
    def turn(self, t, yaw=None, pitch=0.0, roll=0.0, mode='ease', face=False, face_off=0.0):
        self.ori = [k for k in self.ori if abs(k['t'] - t) > 1e-6]
        self.ori.append(dict(t=float(t), yaw=yaw, pitch=pitch, roll=roll, mode=mode, face=face, face_off=face_off))
        self.ori.sort(key=lambda k: k['t'])
        return self

    def _yaw_of(self, k, t):
        if k['face'] and self.other is not None:
            d = self.other.root_at(t) - self.root_at(t)
            return math.degrees(math.atan2(d[1], d[0])) + 90.0 + k['face_off']    # facing dir (sinψ,-cosψ)
        return k['yaw']

    def ori_at(self, t):
        K = self.ori
        if t <= K[0]['t']: k = K[0]; return self._yaw_of(k, t), k['pitch'], k['roll']
        if t >= K[-1]['t']: k = K[-1]; return self._yaw_of(k, t), k['pitch'], k['roll']
        for a, b in zip(K, K[1:]):
            if a['t'] <= t <= b['t']:
                u = EASES[b['mode']]((t - a['t']) / max(b['t'] - a['t'], 1e-9))
                ya, yb = self._yaw_of(a, t), self._yaw_of(b, t)
                yb = ya + ((yb - ya + 180) % 360 - 180) if not b.get('spin') else yb
                return ya + (yb - ya) * u, a['pitch'] + (b['pitch'] - a['pitch']) * u, a['roll'] + (b['roll'] - a['roll']) * u

    # ---- full evaluation
    def face_clear_pose(self, pose, t):   # GUARD_FLOOR_M: fist height kept above the pose gate's chest joint
        """keep this body's hands off its own face (big-head characters: adult guard poses put the fists over the face).
        Hands inside the face cone (in front of the face, closer than ~1.2 head radii to the face axis) are moved by turning
        the upper arm down and out in small steps, in the body frame, with this body's own rig. Strike/block windows exempt."""
        face_on = getattr(self, 'face_clear', False) and not any(a <= t <= b for a, b in getattr(self, 'face_exempt', []))
        torso_on = getattr(self, 'torso_clear', os.environ.get('LIB_TORSO_CLEAR', '0') == '1')   # own-torso clearance: OFF by default (rotation-only fix trades
        # self-penetration for elbow-up; delegated to pose-solver's in-solve self-collision IK). LIB_TORSO_CLEAR=1 to try.
        if not face_on and not torso_on: return pose, 0
        rig = self.rig
        # MEMO (speed 2026-12-27): the result is a pure function of the input pose -> key on the rounded rotations / locations it reads
        mk = tuple((b, tuple(np.round(np.asarray(q, float), 5))) for b, q in sorted(pose['rot'].items())) + tuple((b, tuple(np.round(np.asarray(v, float), 5))) for b, v in sorted(pose['loc'].items()))
        mc = self.__dict__.setdefault('_fc_memo', {})
        if mk in mc and os.environ.get('LIB_FC_MEMO', '1') == '1':
            rots, mv_ = mc[mk]; P = {'rot': dict(pose['rot']), 'loc': dict(pose['loc'])}; P['rot'].update(rots); return P, mv_
        P = {'rot': dict(pose['rot']), 'loc': dict(pose['loc'])}; moved = 0
        hb = rig.B['HeadBase']; head_r = 0.5 * float(np.linalg.norm(np.array(hb['tail']) - np.array(hb['head'])))
        Rf = head_r * 1.25
        for step in range(14):
            W = rig.fk(P)
            head = rig.point(W, 'HeadBase', 0.45); nose = rig.point(W, 'NoseTip', 0.0); n = nose - head; n /= (np.linalg.norm(n) + 1e-9)
            bad = []
            if torso_on:                                                # elbow / forearm / hand inside the own torso -> upper arm out to the side
                a0 = rig.point(W, 'LowerTorso', 0.0); a1 = rig.point(W, 'Head', 0.0); ax = a1 - a0; L2 = float(ax @ ax) + 1e-9
                sw = float(np.linalg.norm(rig.point(W, 'LeftUpperArm', 0.0) - rig.point(W, 'RightUpperArm', 0.0)))
                r_t = TORSO_CLEAR['frac_shoulder'] * sw + TORSO_CLEAR['margin_m']
                for side, el_b, hd_b, ua in (('L', 'LeftLowerArm', 'LeftHand', 'LeftUpperArm'), ('R', 'RightLowerArm', 'RightHand', 'RightUpperArm')):
                    e_, h_ = rig.point(W, el_b, 0.0), rig.point(W, hd_b, 0.0)
                    dmin = min(float(np.linalg.norm(q - (a0 + ax * min(1.0, max(0.0, float((q - a0) @ ax) / L2))))) for q in (e_, h_, (e_ + h_) / 2))
                    if dmin < r_t:
                        sh_z = rig.point(W, ua, 0.0)[2]
                        bad.append((side, ua, -(r_t - dmin) - (10.0 if e_[2] > sh_z - TORSO_CLEAR['elbow_below_m'] else 0.0)))   # < -10: elbow at shoulder height -> also down
            if face_on:
              for side, hand, ua in (('L', 'l_fist', 'LeftUpperArm'), ('R', 'r_fist', 'RightUpperArm')):
                b_, al = POINTS[hand]; v = rig.point(W, b_, al) - head
                horiz = float(np.hypot(v[0], v[1]))
                above_chin = v[2] + 0.75 * head_r                      # >0: fist is above chin level
                f = float(v @ n); lat = float(np.linalg.norm(v - f * n))
                in_cone = f > -0.08 and lat < Rf * 1.25                 # in front of the face
                high = above_chin > 0 and horiz < 2.6 * head_r          # beside the face, above the chin
                if in_cone or high: bad.append((side, ua, max(Rf * 1.25 - lat if in_cone else 0, min(above_chin, head_r))))
            if not bad: break
            for side, ua, depth in bad:
                if depth < 0:                                            # torso: out to the side; and DOWN when the elbow is near shoulder height (pose gate: no elbow up)
                    if depth < -9.0: add_body_rot(P, ua, (1, 0, 0), TORSO_CLEAR['step_deg'] * 1.5, rig=rig)
                    else: add_body_rot(P, ua, (0, 1, 0), (-TORSO_CLEAR['step_deg'] if side == 'L' else TORSO_CLEAR['step_deg']), rig=rig)
                    moved += 1; continue
                k = min(1.0, 0.5 + depth / head_r)
                # GUARD FLOOR (pose gate HANDS_DOWN, 2026-12-27): never lower a fist below the chest joint the gate measures
                # (JOINTS17 'chest'); at the floor the arm goes OUT to the side (clears the face cone) instead of down
                ch_b, ch_al = next((b, al) for nm_, b, al in JOINTS17 if nm_ == 'spine')       # the gate's j[7]
                wr_b, wr_al = next((b, al) for nm_, b, al in JOINTS17 if nm_ == ('l_wrist' if side == 'L' else 'r_wrist'))   # j[13] / j[16]
                room = rig.point(W, wr_b, wr_al)[2] - rig.point(W, ch_b, ch_al)[2] - GUARD_FLOOR_M
                if room > 0.02:
                    keep_ = P['rot'].get(ua)
                    add_body_rot(P, ua, (1, 0, 0), 12.0 * k, rig=rig)                       # swing the arm down (hands to chest height)
                    add_body_rot(P, ua, (0, 1, 0), (-5.0 if side == 'L' else 5.0) * k, rig=rig)   # and a little out to the side
                    W2 = rig.fk(P); el_b = 'LeftLowerArm' if side == 'L' else 'RightLowerArm'
                    if rig.point(W2, el_b, 0.0)[2] > rig.point(W2, ua, 0.0)[2] - 0.02:   # the step LIFTED the elbow (pose gate ELBOW_UP): undo it
                        if keep_ is None: P['rot'].pop(ua, None)
                        else: P['rot'][ua] = keep_
                        continue
                else:                                                                       # at the floor: out to the side only while the
                    el_b = 'LeftLowerArm' if side == 'L' else 'RightLowerArm'               # elbow stays under the shoulder (pose gate ELBOW_UP);
                    if rig.point(W, el_b, 0.0)[2] < rig.point(W, ua, 0.0)[2] - 0.06:        # otherwise the guard stays (gate laws outrank face-clear)
                        add_body_rot(P, ua, (0, 1, 0), (-5.0 if side == 'L' else 5.0) * k, rig=rig)
                    else: continue
                moved += 1
        if len(mc) > 20000: mc.clear()
        mc[mk] = ({b: P['rot'][b] for b in ('LeftUpperArm', 'RightUpperArm') if b in P['rot']}, moved)
        return P, moved

    def eval(self, t, rig=None, floor=True):
        rig = self.rig
        pose = self.eval_pose(t)
        if getattr(self, 'face_clear', False) or getattr(self, 'torso_clear', os.environ.get('LIB_TORSO_CLEAR', '0') == '1'):
            pose, _ = self.face_clear_pose(pose, t)
        if self.hip_ratio != 1.0 and 'LowerTorso' in pose['loc']:
            pose = {'rot': pose['rot'], 'loc': dict(pose['loc'], LowerTorso=np.asarray(pose['loc']['LowerTorso']) * self.hip_ratio)}
        ov = getattr(self, 'overrides', None)
        off = None
        if ov:
            i0, i1 = int(math.floor(t)), int(math.ceil(t))
            if i0 in ov and i1 in ov:
                u = t - i0; o0, o1 = ov[i0], ov[i1]
                w = (1 - u) * o0.get('w', 1.0) + u * o1.get('w', 1.0)
                if w > 0:
                    rot = dict(pose['rot'])
                    for b in o0['rot']:
                        qs = qslerp(o0['rot'][b], o1['rot'].get(b, o0['rot'][b]), u)
                        rot[b] = qslerp(rot.get(b, np.array([1., 0, 0, 0])), qs, w)
                    pose = {'rot': rot, 'loc': pose['loc']}
                    off = w * ((1 - u) * o0['off'] + u * o1['off'])
        G = self.root_at(t)
        yaw, pitch, roll = self.ori_at(t)
        if getattr(self, 'fluid_layers', False):
            pose, G = self.fluid_layer(pose, G, yaw, t)
        q = euler_q(yaw, pitch, roll); Rm = qmat(q)
        piv = np.array([0, 0, self.pivot_h])
        T = G + piv - Rm @ piv
        if off is not None: T = T + off
        rot = dict(pose['rot']); rot['Root'] = q
        loc = dict(pose['loc']); loc['Root'] = T
        P = {'rot': rot, 'loc': loc}
        W = rig.fk(P)
        lift = 0.0
        if any(a <= t <= b for a, b in self.snaps):
            zmin = min(rig.point(W, b, a)[2] for b, a in FLOOR_POINTS)
            loc['Root'] = loc['Root'] + np.array([0, 0, -zmin + 0.01]); W = rig.fk(P); lift = -zmin
            return P, W, lift
        if floor:
            zmin = min(rig.point(W, b, a)[2] for b, a in FLOOR_POINTS)
            if zmin < 0.0:
                lift = -zmin
                loc['Root'] = T + np.array([0, 0, lift])
                W = rig.fk(P)
        return P, W, lift

