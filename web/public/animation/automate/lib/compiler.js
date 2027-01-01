/** Deterministic scene compiler: beats -> resolved chain -> per-frame joints. */
import { DEFAULT_CAST, posturesCompatible, findBridge, matchBeat } from './matcher.js';
import { extractActorPose, frameCount, clipContacts } from './pose.js';
import { cloneJoints, lerpJoints, restJoints, guardJoints, effectorJoint } from './bones.js';

const CROSSFADE = 4;
const FPS = 24;

function slotOf(cast, actorId) {
  const c = (cast || DEFAULT_CAST).find((x) => x.id === actorId);
  return c ? c.slot : 'A';
}
function otherSlot(slot) { return slot === 'A' ? 'B' : 'A'; }

function holdPose(prev, slot, origin, yaw) {
  if (prev && prev[slot]) return cloneJoints(prev[slot]);
  return guardJoints(origin, yaw);
}

function origins() {
  return { A: [-0.55, 0, 0], B: [0.55, 0, 0] };
}
function yaws() {
  return { A: Math.PI / 2, B: -Math.PI / 2 };
}

export function emptyScene(title = 'Untitled scene') {
  return {
    schema: 'scene_script_v1',
    title,
    fps: FPS,
    cast: DEFAULT_CAST.map((c) => ({ ...c })),
    beats: [],
    resolved: [],
  };
}

async function ensureClip(moveId, loadMove, cache) {
  if (cache[moveId]) return cache[moveId];
  const clip = await loadMove(moveId);
  cache[moveId] = clip;
  return clip;
}

export async function resolveChain(beats, indexMoves, loadMove, cast = DEFAULT_CAST) {
  const cache = {};
  const resolved = [];
  let prevMeta = { end_posture: 'standing' };

  for (let i = 0; i < beats.length; i++) {
    const beat = beats[i];
    let moveId = beat.move_id;
    let match = beat.match || null;
    if (!moveId) {
      match = matchBeat(beat, indexMoves);
      moveId = match.move ? match.move.move_id : null;
    }
    if (!moveId) {
      resolved.push({ beat_index: i, error: 'no matching move', beat });
      continue;
    }
    const entry = indexMoves.find((m) => m.move_id === moveId) || { move_id: moveId };
    const compat = posturesCompatible(prevMeta, entry);
    if (!compat.ok) {
      const bridge = findBridge(indexMoves, prevMeta.end_posture || 'standing', entry.start_posture || 'standing');
      if (bridge) {
        const bclip = await ensureClip(bridge.move_id, loadMove, cache);
        resolved.push({
          beat_index: i,
          kind: 'bridge',
          move_id: bridge.move_id,
          display_name: bridge.display_name,
          actor: beat.actor,
          frames: frameCount(bclip),
          contacts: clipContacts(bclip),
          reason: compat.reason,
        });
        prevMeta = bridge;
      }
    }
    const clip = await ensureClip(moveId, loadMove, cache);
    resolved.push({
      beat_index: i,
      kind: 'beat',
      move_id: moveId,
      display_name: clip.display_name || entry.display_name,
      actor: beat.actor,
      target: beat.target,
      action: beat.action,
      raw: beat.raw,
      frames: frameCount(clip),
      contacts: clipContacts(clip),
      alternatives: (match && match.alternatives) || [],
      layer_mode: clip.layer_mode || 'base',
    });
    prevMeta = {
      end_posture: (clip.end_relative_pose && clip.end_relative_pose.posture) || entry.end_posture || 'standing',
      end_relative_pose: clip.end_relative_pose,
      exit_conditions: clip.exit_conditions,
    };
  }
  return { resolved, clips: cache };
}

function applyClipFrames(clip, actorSlot, targetSlot, lastPose, compiledFrames, contactsOut, beatLabel, moveId) {
  const n = frameCount(clip);
  const two = !!(clip.bones_per_frame && clip.bones_per_frame[0] && clip.bones_per_frame[0].actors && clip.bones_per_frame[0].actors.B);
  const start = compiledFrames.length;
  const o = origins();
  const y = yaws();
  const localContacts = clipContacts(clip);

  for (let f = 0; f < n; f++) {
    const pose = {
      A: holdPose(lastPose, 'A', o.A, y.A),
      B: holdPose(lastPose, 'B', o.B, y.B),
    };
    const actorPose = extractActorPose(clip, f, 'A', o[actorSlot], y[actorSlot]);
    pose[actorSlot] = actorPose.joints;
    if (two) {
      const defSlot = targetSlot || otherSlot(actorSlot);
      const defPose = extractActorPose(clip, f, 'B', o[defSlot], y[defSlot]);
      pose[defSlot] = defPose.joints;
    }
    compiledFrames.push({
      A: pose.A,
      B: pose.B,
      beat: beatLabel,
      move_id: moveId,
      placeholder: actorPose.placeholder,
    });
    lastPose = pose;
  }

  for (const c of localContacts) {
    contactsOut.push({
      frame: start + (c.peak || 0),
      start: start + (c.start || 0),
      end: start + (c.end || 0),
      effector: c.effector,
      joint: effectorJoint(c.effector),
      actor: actorSlot,
      target: targetSlot,
      kind: c.kind,
      move_id: moveId,
    });
  }
  return { lastPose, start, end: compiledFrames.length, contactPeak: localContacts[0] ? start + localContacts[0].peak : null };
}

function crossfadeTail(frames, fade = CROSSFADE) {
  if (frames.length < fade * 2) return;
  const a0 = frames.length - fade;
  /* already appended; blend is applied by rewriting the first `fade` frames of the new clip
     against the pose just before it. Caller handles that. */
}

function blendJoin(frames, joinAt, fade = CROSSFADE) {
  if (joinAt <= 0 || joinAt >= frames.length) return;
  const prev = frames[joinAt - 1];
  const n = Math.min(fade, frames.length - joinAt);
  for (let i = 0; i < n; i++) {
    const t = (i + 1) / (n + 1);
    const cur = frames[joinAt + i];
    frames[joinAt + i] = {
      ...cur,
      A: lerpJoints(prev.A, cur.A, t),
      B: lerpJoints(prev.B, cur.B, t),
    };
  }
}

/** If a reaction beat follows an attack, shift the reaction so its start meets the contact peak. */
function alignPaired(resolved) {
  for (let i = 0; i < resolved.length - 1; i++) {
    const a = resolved[i], b = resolved[i + 1];
    if (!a || !b || a.kind !== 'beat' || b.kind !== 'beat') continue;
    const attack = /jab|punch|kick|knee|cross|hook|strike|hit/.test(String(a.action || a.raw || ''));
    const react = /slip|dodge|block|sway|stagger|react/.test(String(b.action || b.raw || ''));
    if (attack && react && a.contacts && a.contacts[0]) {
      b.align_to_contact = a.contacts[0].peak;
    }
  }
}

export async function compileScene(scene, { indexMoves, loadMove }) {
  const cast = scene.cast || DEFAULT_CAST;
  const beats = scene.beats || [];
  const { resolved, clips } = await resolveChain(beats, indexMoves, loadMove, cast);
  alignPaired(resolved);

  const frames = [];
  const contacts = [];
  const labels = [];
  let lastPose = {
    A: guardJoints(origins().A, yaws().A),
    B: guardJoints(origins().B, yaws().B),
  };

  /* Opening guard hold so the first beat has somewhere to come from. */
  for (let i = 0; i < 6; i++) {
    frames.push({ A: cloneJoints(lastPose.A), B: cloneJoints(lastPose.B), beat: 'ready', move_id: null });
  }

  for (const step of resolved) {
    if (!step.move_id || !clips[step.move_id]) continue;
    const clip = clips[step.move_id];
    const actorSlot = slotOf(cast, step.actor);
    const targetSlot = step.target ? slotOf(cast, step.target) : otherSlot(actorSlot);
    const joinAt = frames.length;
    const label = step.kind === 'bridge' ? ('bridge · ' + (step.display_name || step.move_id)) : (step.raw || step.display_name);
    const info = applyClipFrames(clip, actorSlot, targetSlot, lastPose, frames, contacts, label, step.move_id);
    lastPose = info.lastPose;
    blendJoin(frames, joinAt, CROSSFADE);
    step.start_frame = joinAt;
    step.end_frame = frames.length;
    step.contact_frames = contacts.filter((c) => c.move_id === step.move_id && c.frame >= joinAt).map((c) => c.frame);
    labels.push({ label, start: joinAt, end: frames.length, move_id: step.move_id, kind: step.kind });
  }

  /* Hold the last pose briefly. */
  for (let i = 0; i < 8; i++) {
    frames.push({ A: cloneJoints(lastPose.A), B: cloneJoints(lastPose.B), beat: 'hold', move_id: null });
  }

  return {
    schema: 'scene_compile_v1',
    fps: scene.fps || FPS,
    frameCount: frames.length,
    frames,
    contacts,
    labels,
    resolved,
    cast,
  };
}

export async function compileSingleMove(clip, cast = DEFAULT_CAST) {
  const frames = [];
  const contacts = [];
  const lastPose = {
    A: guardJoints(origins().A, yaws().A),
    B: guardJoints(origins().B, yaws().B),
  };
  applyClipFrames(clip, 'A', 'B', lastPose, frames, contacts, clip.display_name || clip.move_id, clip.move_id);
  return {
    schema: 'scene_compile_v1',
    fps: clip.fps || FPS,
    frameCount: frames.length,
    frames,
    contacts,
    labels: [{ label: clip.display_name || clip.move_id, start: 0, end: frames.length, move_id: clip.move_id, kind: 'move' }],
    resolved: [{
      kind: 'beat',
      move_id: clip.move_id,
      display_name: clip.display_name,
      frames: frames.length,
      start_frame: 0,
      end_frame: frames.length,
      contact_frames: contacts.map((c) => c.frame),
      contacts: clipContacts(clip),
    }],
    cast,
  };
}

export { CROSSFADE, FPS };
