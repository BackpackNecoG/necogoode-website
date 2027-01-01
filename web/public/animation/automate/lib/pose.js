/** Turn a move_clip frame into Y-up metre joint positions for the mannequin. */
import {
  BONE_ORDER, PARENT, REST_OFFSET, canonicalBone, restJoints, cloneJoints,
} from './bones.js';

const H_ADULT = 1.75;

function qMul(a, b) {
  return [
    a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1],
    a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0],
    a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3],
    a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2],
  ];
}
function qNorm(q) {
  const n = Math.hypot(q[0], q[1], q[2], q[3]) || 1;
  return [q[0] / n, q[1] / n, q[2] / n, q[3] / n];
}
function qRot(q, v) {
  const p = [v[0], v[1], v[2], 0];
  const qi = [-q[0], -q[1], -q[2], q[3]];
  const r = qMul(qMul(q, p), qi);
  return [r[0], r[1], r[2]];
}
function qFromAxisAngle(ax, ay, az, rad) {
  const h = rad / 2, s = Math.sin(h);
  return qNorm([ax * s, ay * s, az * s, Math.cos(h)]);
}

const Q_ZUP_TO_YUP = qFromAxisAngle(1, 0, 0, -Math.PI / 2);

export function zUpToYUpPos(p) {
  return [p[0], p[2], -p[1]];
}
export function zUpToYUpQuat(q) {
  /* Capture/rtmpose clips store positions in Z-up, but the bone quaternions already
     read correctly in the studio Y-up rest rig when left unconverted. Rotating the
     quats with the position basis splayed the stance and made limbs look stretched. */
  return q;
}

function asQuat(raw) {
  if (!raw || raw.length < 4) return [0, 0, 0, 1];
  return qNorm([+raw[0] || 0, +raw[1] || 0, +raw[2] || 0, raw[3] == null ? 1 : +raw[3]]);
}

function boneMap(actor) {
  const out = {};
  const bones = (actor && actor.bones) || {};
  for (const [name, st] of Object.entries(bones)) {
    const c = canonicalBone(name);
    if (!c) continue;
    out[c] = st || {};
  }
  return out;
}

function countPos(map) {
  let n = 0;
  for (const st of Object.values(map)) if (st && Array.isArray(st.pos_m) && st.pos_m.length === 3) n++;
  return n;
}
function countQuat(map) {
  let n = 0;
  for (const st of Object.values(map)) if (st && Array.isArray(st.quat_xyzw) && st.quat_xyzw.length === 4) n++;
  return n;
}

export function detectSpace(clip, actorFrame) {
  const spec = clip.parametric_spec || {};
  const tags = clip.tags || [];
  const map = boneMap(actorFrame);
  const pelvis = map.pelvis;
  const root = (actorFrame && actorFrame.root_pos_m) || (pelvis && pelvis.pos_m) || null;
  const posN = countPos(map);

  if (posN >= 6) {
    const sample = (map.pelvis && map.pelvis.pos_m) || (map.spine_01 && map.spine_01.pos_m) || root;
    if (sample && Math.abs(sample[1]) > 0.4 && Math.abs(sample[2]) < 0.45) {
      return { up: 'y', scale: sample[1] > 0.8 ? 1 : H_ADULT, rootIsDelta: false, mode: 'world_pos' };
    }
    if (sample && Math.abs(sample[2]) > 0.3 && Math.abs(sample[1]) < 0.3) {
      return { up: 'z', scale: H_ADULT, rootIsDelta: false, mode: 'world_pos' };
    }
  }

  if (root && root.length === 3) {
    const [x, y, z] = root.map(Number);
    if (Math.abs(z) > 0.28 && Math.abs(y) < 0.22) {
      return { up: 'z', scale: Math.abs(z) < 1.3 ? H_ADULT : 1, rootIsDelta: false, mode: countQuat(map) ? 'fk' : 'root' };
    }
    if (Math.abs(y) > 0.7 && Math.abs(z) < 0.5) {
      return { up: 'y', scale: 1, rootIsDelta: false, mode: countQuat(map) ? 'fk' : 'root' };
    }
    if (Math.abs(y) < 0.25 && Math.abs(z) < 0.8 && (tags.includes('mocap_l4') || spec.root_pos_units === 'height_H_normalized')) {
      return { up: 'y', scale: H_ADULT, rootIsDelta: true, mode: countQuat(map) ? 'fk' : 'root' };
    }
  }

  if (tags.includes('mocap_l4') || spec.skeleton_mapping === 'l4_23bones_to_ue5_mannequin') {
    return { up: 'y', scale: H_ADULT, rootIsDelta: true, mode: countQuat(map) ? 'fk' : 'root' };
  }
  if (spec.skeleton_mapping && String(spec.skeleton_mapping).includes('ue5')) {
    return { up: 'z', scale: H_ADULT, rootIsDelta: false, mode: countQuat(map) ? 'fk' : 'root' };
  }
  if (countQuat(map) >= 8) {
    return { up: 'y', scale: H_ADULT, rootIsDelta: true, mode: 'fk' };
  }
  return { up: 'y', scale: 1, rootIsDelta: false, mode: 'placeholder' };
}

function toYUpPos(p, space) {
  const s = space.scale || 1;
  const v = [p[0] * s, p[1] * s, p[2] * s];
  return space.up === 'z' ? zUpToYUpPos(v) : v;
}
function toYUpQuat(q, space) {
  return space.up === 'z' ? zUpToYUpQuat(q) : q;
}

function sameQuat(a, b) {
  if (!a || !b) return false;
  const d = Math.abs(a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]);
  return d > 0.995;
}

function quatMode(clip, map) {
  const mapping = String((clip.parametric_spec && clip.parametric_spec.skeleton_mapping) || '');
  const tags = clip.tags || [];
  if (mapping.includes('rtmpose') || tags.includes('roundtrip_capture')) return 'world';
  if (map.pelvis && map.spine_01 && sameQuat(map.pelvis.quat_xyzw, map.spine_01.quat_xyzw)) return 'world';
  return 'local';
}

function fkJoints(map, space, rootYUp, clip) {
  const joints = {};
  const worldQ = {};
  const mode = quatMode(clip || {}, map);
  for (const b of BONE_ORDER) {
    const parent = PARENT[b];
    const rawQ = map[b] && map[b].quat_xyzw ? toYUpQuat(asQuat(map[b].quat_xyzw), space) : [0, 0, 0, 1];
    if (!parent) {
      worldQ[b] = rawQ;
      if (space.rootIsDelta) {
        joints[b] = [rootYUp[0], REST_OFFSET.pelvis[1] + rootYUp[1], rootYUp[2]];
      } else if (Math.abs(rootYUp[1]) > 0.2) {
        joints[b] = rootYUp.slice();
      } else {
        joints[b] = [rootYUp[0], REST_OFFSET.pelvis[1], rootYUp[2]];
      }
    } else {
      worldQ[b] = mode === 'world' ? rawQ : qNorm(qMul(worldQ[parent], rawQ));
      const offset = qRot(worldQ[parent], REST_OFFSET[b]);
      const p = joints[parent];
      joints[b] = [p[0] + offset[0], p[1] + offset[1], p[2] + offset[2]];
    }
  }
  return joints;
}

function worldPosJoints(map, space) {
  const joints = {};
  for (const [b, st] of Object.entries(map)) {
    if (st && Array.isArray(st.pos_m) && st.pos_m.length === 3) joints[b] = toYUpPos(st.pos_m, space);
  }
  if (!joints.pelvis && joints.spine_01) joints.pelvis = joints.spine_01.slice();
  /* Fill missing bones from rest pose anchored at pelvis so the mannequin stays complete. */
  if (joints.pelvis) {
    const rest = restJoints([joints.pelvis[0], 0, joints.pelvis[2]]);
    const dy = joints.pelvis[1] - rest.pelvis[1];
    for (const b of BONE_ORDER) {
      if (!joints[b]) joints[b] = [rest[b][0], rest[b][1] + dy, rest[b][2]];
    }
  }
  return joints;
}

export function placeholderJoints(clip, frameIndex, origin, yaw) {
  const joints = restJoints(origin, yaw);
  const n = Math.max(1, (clip.frame_count || 24) - 1);
  const t = Math.min(1, frameIndex / n);
  const tags = (clip.tags || []).join(' ').toLowerCase() + ' ' + String(clip.lookup_phrase || '').toLowerCase() + ' ' + clip.move_id;
  const wave = Math.sin(Math.min(1, t * 1.4) * Math.PI);
  const strike = /jab|punch|cross|hook|uppercut|strike/.test(tags);
  const kick = /kick|knee|sweep/.test(tags);
  const dodge = /dodge|slip|sway|weave/.test(tags);
  const down = /knock|fall|supine|down/.test(tags);
  const getup = /getup|get_up|kip/.test(tags);

  if (strike) {
    joints.hand_l = [joints.hand_l[0] + 0.15, joints.hand_l[1] + 0.15, joints.hand_l[2] + 0.45 * wave];
    joints.lowerarm_l = [joints.lowerarm_l[0] + 0.05, joints.lowerarm_l[1] + 0.08, joints.lowerarm_l[2] + 0.28 * wave];
  } else if (kick) {
    joints.foot_r = [joints.foot_r[0], joints.foot_r[1] + 0.55 * wave, joints.foot_r[2] + 0.55 * wave];
    joints.calf_r = [joints.calf_r[0], joints.calf_r[1] + 0.28 * wave, joints.calf_r[2] + 0.28 * wave];
  } else if (dodge) {
    const side = /slip_r|right/.test(tags) ? 0.18 : -0.18;
    for (const b of ['head', 'neck_01', 'neck_02', 'spine_03']) {
      joints[b] = [joints[b][0] + side * wave, joints[b][1], joints[b][2]];
    }
  }
  if (down) {
    const drop = 0.7 * Math.min(1, t * 1.2);
    for (const b of BONE_ORDER) joints[b] = [joints[b][0], Math.max(0.08, joints[b][1] - drop), joints[b][2] + drop * 0.4];
  }
  if (getup) {
    const rise = Math.min(1, t * 1.2);
    for (const b of BONE_ORDER) joints[b] = [joints[b][0], 0.12 + (joints[b][1] - 0.12) * rise, joints[b][2]];
  }
  return joints;
}

export function extractActorPose(clip, frameIndex, slot, fallbackOrigin, fallbackYaw) {
  const frames = clip.bones_per_frame || [];
  if (!frames.length) {
    return { joints: placeholderJoints(clip, frameIndex, fallbackOrigin, fallbackYaw), placeholder: true, space: { mode: 'placeholder' } };
  }
  const i = Math.max(0, Math.min(frames.length - 1, frameIndex));
  const fr = frames[i];
  const actors = fr.actors || {};
  const actor = actors[slot] || actors.A || actors[Object.keys(actors)[0]];
  if (!actor) {
    return { joints: placeholderJoints(clip, i, fallbackOrigin, fallbackYaw), placeholder: true, space: { mode: 'placeholder' } };
  }
  const map = boneMap(actor);
  const space = detectSpace(clip, actor);
  const posN = countPos(map);
  const quatN = countQuat(map);

  if (posN >= 6) {
    return { joints: worldPosJoints(map, space), placeholder: false, space };
  }
  if (quatN >= 8) {
    let root = actor.root_pos_m || (map.pelvis && map.pelvis.pos_m) || [0, 0, 0];
    let rootY = toYUpPos(root, space);
    if (space.rootIsDelta) {
      rootY = [rootY[0] + fallbackOrigin[0], rootY[1], rootY[2] + fallbackOrigin[2]];
    }
    return { joints: fkJoints(map, space, rootY, clip), placeholder: false, space };
  }
  /* Root-only clips (e.g. rising knee roundtrip): keep travel, synthesise a readable body. */
  let origin = fallbackOrigin.slice();
  if (actor.root_pos_m) {
    const r = toYUpPos(actor.root_pos_m, space.up === 'z' || Math.abs(actor.root_pos_m[2]) < 0.05 ? { ...space, up: Math.abs(actor.root_pos_m[0]) > 0.2 && Math.abs(actor.root_pos_m[2]) < 0.05 ? 'y' : space.up } : space);
    origin = [r[0], 0, r[2]];
  }
  return { joints: placeholderJoints(clip, i, origin, fallbackYaw), placeholder: true, space };
}

export function frameCount(clip) {
  if (clip.bones_per_frame && clip.bones_per_frame.length) return clip.bones_per_frame.length;
  return clip.frame_count || 0;
}

export function clipContacts(clip) {
  const out = [];
  for (const w of clip.contact_windows || []) {
    out.push({
      start: w.start_frame || 0,
      peak: w.peak_frame != null ? w.peak_frame : (w.frame || 0),
      end: w.end_frame != null ? w.end_frame : (w.peak_frame || 0),
      effector: w.effector,
      target: w.target_region,
      kind: w.kind || 'hit',
      attacker_slot: w.attacker_slot || 'A',
      defender_slot: w.defender_slot || 'B',
    });
  }
  for (const ev of clip.interaction_events || []) {
    const f = ev.frame != null ? ev.frame : (ev.peak_frame || 0);
    out.push({
      start: ev.start_frame != null ? ev.start_frame : f,
      peak: f,
      end: ev.end_frame != null ? ev.end_frame : f,
      effector: ev.effector || ev.limb,
      target: ev.target_region || ev.target,
      kind: ev.kind || ev.type || 'hit',
      attacker_slot: ev.attacker_slot || ev.actor_slot || 'A',
      defender_slot: ev.defender_slot || 'B',
    });
  }
  return out;
}

export { cloneJoints };
