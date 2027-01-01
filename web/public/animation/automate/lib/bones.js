/** Canonical 23-bone humanoid used by the studio mannequin.
 *  Names follow the library's UE-style labels. This is a generic rest rig,
 *  not Epic's Mannequin mesh. */

export const BONE_ALIASES = {
  pelvis: 'pelvis', Lowertorso: 'pelvis', LowerTorso: 'pelvis', hips: 'pelvis', Hips: 'pelvis',
  spine_01: 'spine_01', Spine: 'spine_01', spine: 'spine_01',
  spine_02: 'spine_02', UpperTorso: 'spine_02',
  spine_03: 'spine_03', Chest: 'spine_03', chest: 'spine_03',
  neck_01: 'neck_01', NeckMid: 'neck_01', Neck: 'neck_01',
  neck_02: 'neck_02', HeadBase: 'neck_02',
  head: 'head', Head: 'head',
  clavicle_l: 'clavicle_l', LeftClavicle: 'clavicle_l',
  upperarm_l: 'upperarm_l', LeftUpperArm: 'upperarm_l',
  lowerarm_l: 'lowerarm_l', LeftLowerArm: 'lowerarm_l',
  hand_l: 'hand_l', LeftHand: 'hand_l',
  clavicle_r: 'clavicle_r', RightClavicle: 'clavicle_r',
  upperarm_r: 'upperarm_r', RightUpperArm: 'upperarm_r',
  lowerarm_r: 'lowerarm_r', RightLowerArm: 'lowerarm_r',
  hand_r: 'hand_r', RightHand: 'hand_r',
  thigh_l: 'thigh_l', LeftUpperLeg: 'thigh_l',
  calf_l: 'calf_l', LeftLowerLeg: 'calf_l',
  foot_l: 'foot_l', LeftFoot: 'foot_l',
  ball_l: 'ball_l', LeftToeBase: 'ball_l',
  thigh_r: 'thigh_r', RightUpperLeg: 'thigh_r',
  calf_r: 'calf_r', RightLowerLeg: 'calf_r',
  foot_r: 'foot_r', RightFoot: 'foot_r',
  ball_r: 'ball_r', RightToeBase: 'ball_r',
};

export const PARENT = {
  pelvis: null,
  spine_01: 'pelvis', spine_02: 'spine_01', spine_03: 'spine_02',
  neck_01: 'spine_03', neck_02: 'neck_01', head: 'neck_02',
  clavicle_l: 'spine_03', upperarm_l: 'clavicle_l', lowerarm_l: 'upperarm_l', hand_l: 'lowerarm_l',
  clavicle_r: 'spine_03', upperarm_r: 'clavicle_r', lowerarm_r: 'upperarm_r', hand_r: 'lowerarm_r',
  thigh_l: 'pelvis', calf_l: 'thigh_l', foot_l: 'calf_l', ball_l: 'foot_l',
  thigh_r: 'pelvis', calf_r: 'thigh_r', foot_r: 'calf_r', ball_r: 'foot_r',
};

export const BONE_ORDER = Object.keys(PARENT);

/** Rest offsets in parent space, Y-up, metres, adult ~1.75 m. */
export const REST_OFFSET = {
  pelvis: [0, 0.93, 0],
  spine_01: [0, 0.08, 0],
  spine_02: [0, 0.10, 0],
  spine_03: [0, 0.10, 0],
  neck_01: [0, 0.08, 0],
  neck_02: [0, 0.06, 0],
  head: [0, 0.10, 0],
  clavicle_l: [0.06, 0.06, 0],
  upperarm_l: [0.14, 0, 0],
  lowerarm_l: [0.26, 0, 0],
  hand_l: [0.24, 0, 0],
  clavicle_r: [-0.06, 0.06, 0],
  upperarm_r: [-0.14, 0, 0],
  lowerarm_r: [-0.26, 0, 0],
  hand_r: [-0.24, 0, 0],
  thigh_l: [0.09, -0.06, 0],
  calf_l: [0, -0.42, 0],
  foot_l: [0, -0.40, 0],
  ball_l: [0, -0.04, 0.12],
  thigh_r: [-0.09, -0.06, 0],
  calf_r: [0, -0.42, 0],
  foot_r: [0, -0.40, 0],
  ball_r: [0, -0.04, 0.12],
};

export const LIMB_BONES = {
  trunk: ['pelvis', 'spine_01', 'spine_02', 'spine_03'],
  head: ['neck_01', 'neck_02', 'head'],
  left_arm: ['clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l'],
  right_arm: ['clavicle_r', 'upperarm_r', 'lowerarm_r', 'hand_r'],
  left_leg: ['thigh_l', 'calf_l', 'foot_l', 'ball_l'],
  right_leg: ['thigh_r', 'calf_r', 'foot_r', 'ball_r'],
  pelvis_delta: ['pelvis'],
  whole_body: BONE_ORDER,
  upper_body: ['spine_01', 'spine_02', 'spine_03', 'neck_01', 'neck_02', 'head',
    'clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l',
    'clavicle_r', 'upperarm_r', 'lowerarm_r', 'hand_r'],
};

export function canonicalBone(name) {
  return BONE_ALIASES[name] || BONE_ALIASES[String(name)] || null;
}

export function effectorJoint(effector) {
  const e = String(effector || '').toLowerCase();
  if (e.includes('l_fist') || e.includes('left') && e.includes('fist') || e.includes('hand_l') || e.includes('lefthand')) return 'hand_l';
  if (e.includes('r_fist') || e.includes('fist') || e.includes('hand')) return e.includes('l_') ? 'hand_l' : 'hand_r';
  if (e.includes('l_knee') || e.includes('knee') && e.includes('l')) return 'calf_l';
  if (e.includes('knee')) return 'calf_r';
  if (e.includes('l_foot') || e.includes('left') && e.includes('foot')) return 'foot_l';
  if (e.includes('foot') || e.includes('kick')) return e.includes('l_') ? 'foot_l' : 'foot_r';
  if (e.includes('head')) return 'head';
  return 'hand_r';
}

export function guardJoints(origin = [0, 0, 0], yaw = 0) {
  const j = restJoints(origin, yaw);
  const face = yaw >= 0 ? 1 : -1;
  j.upperarm_l = [j.clavicle_l[0] + 0.04 * face, j.clavicle_l[1] - 0.10, j.clavicle_l[2] + 0.08];
  j.lowerarm_l = [j.upperarm_l[0] + 0.02 * face, j.upperarm_l[1] - 0.08, j.upperarm_l[2] + 0.16];
  j.hand_l = [j.lowerarm_l[0], j.lowerarm_l[1] + 0.02, j.lowerarm_l[2] + 0.12];
  j.upperarm_r = [j.clavicle_r[0] - 0.04 * face, j.clavicle_r[1] - 0.10, j.clavicle_r[2] + 0.08];
  j.lowerarm_r = [j.upperarm_r[0] - 0.02 * face, j.upperarm_r[1] - 0.08, j.upperarm_r[2] + 0.16];
  j.hand_r = [j.lowerarm_r[0], j.lowerarm_r[1] + 0.02, j.lowerarm_r[2] + 0.12];
  return j;
}

export function restJoints(origin = [0, 0, 0], yaw = 0) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw);
  const joints = {};
  const worldRot = { _root: yaw };
  function rotY(v) {
    return [v[0] * cy + v[2] * sy, v[1], -v[0] * sy + v[2] * cy];
  }
  for (const b of BONE_ORDER) {
    const off = REST_OFFSET[b];
    const parent = PARENT[b];
    if (!parent) {
      const r = rotY(off);
      joints[b] = [origin[0] + r[0], origin[1] + r[1], origin[2] + r[2]];
    } else {
      const r = rotY(off);
      const p = joints[parent];
      joints[b] = [p[0] + r[0], p[1] + r[1], p[2] + r[2]];
    }
  }
  return joints;
}

export function cloneJoints(j) {
  const o = {};
  for (const k of Object.keys(j || {})) o[k] = j[k].slice();
  return o;
}

export function lerpJoints(a, b, t) {
  const o = {};
  const keys = new Set([...Object.keys(a || {}), ...Object.keys(b || {})]);
  for (const k of keys) {
    const pa = (a && a[k]) || (b && b[k]);
    const pb = (b && b[k]) || (a && a[k]);
    o[k] = [
      pa[0] + (pb[0] - pa[0]) * t,
      pa[1] + (pb[1] - pa[1]) * t,
      pa[2] + (pb[2] - pa[2]) * t,
    ];
  }
  return o;
}

export function translateJoints(j, dx, dy, dz) {
  const o = {};
  for (const k of Object.keys(j || {})) o[k] = [j[k][0] + dx, j[k][1] + dy, j[k][2] + dz];
  return o;
}
