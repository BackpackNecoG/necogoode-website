import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import assert from 'node:assert/strict';
import { gunzipSync } from 'node:zlib';

const root = path.resolve('web/public/animation/automate/lib');
const libRoot = path.resolve('web/public/animation/dbzs/aidiscussion/grok/process/move_library_v1');

const { parseScript, matchBeat, resolveBeats } = await import(pathToFileURL(path.join(root, 'matcher.js')));
const { compileScene, compileSingleMove } = await import(pathToFileURL(path.join(root, 'compiler.js')));
const { extractActorPose, frameCount } = await import(pathToFileURL(path.join(root, 'pose.js')));
const { normalizeIndexEntry } = await import(pathToFileURL(path.join(root, 'library.js')));

const index = JSON.parse(fs.readFileSync(path.join(libRoot, 'index.json'), 'utf8'));
const moves = index.moves.map(normalizeIndexEntry);

function loadMove(id) {
  const entry = moves.find((m) => m.move_id === id);
  const file = path.join(libRoot, entry.file);
  if (file.endsWith('.gz')) {
    return JSON.parse(gunzipSync(fs.readFileSync(file)).toString('utf8'));
  }
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

const beats = parseScript('Dark jabs, Shadow slips, Shadow knees Dark in the face');
assert.equal(beats.length, 3);
assert.equal(beats[0].actor, 'Dark');
assert.equal(beats[1].actor, 'Shadow');
assert.equal(beats[2].target, 'Dark');

const jab = matchBeat(beats[0], moves);
assert.ok(jab.move, 'jab should match');
assert.match((jab.move.tags || []).join(' ') + ' ' + jab.move.move_id, /jab/i);
assert.doesNotMatch(jab.move.move_id, /slip|dodge/);

const slip = matchBeat(beats[1], moves);
assert.ok(slip.move, 'slip should match');
const knee = matchBeat(beats[2], moves);
assert.ok(knee.move, 'knee should match');
assert.match(knee.move.move_id + ' ' + (knee.move.tags || []).join(' '), /knee/);
assert.doesNotMatch(knee.move.move_id, /struggle/);

const resolved = await resolveBeats('Dark jabs, Shadow slips, Shadow knees Dark in the face', { moves });
assert.equal(resolved.length, 3);
assert.ok(resolved.every((b) => b.move_id));

const scene = {
  schema: 'scene_script_v1',
  title: 'test',
  fps: 24,
  cast: [
    { id: 'Dark', slot: 'A', body: 'adult_humanoid', skin: 'dark' },
    { id: 'Shadow', slot: 'B', body: 'adult_humanoid', skin: 'shadow' },
  ],
  beats: resolved,
};
const compiled = await compileScene(scene, { indexMoves: moves, loadMove });
assert.ok(compiled.frameCount > 20, 'scene should have frames');
assert.ok(compiled.resolved.length >= 3, 'resolved chain');
assert.ok(compiled.frames[0].A.pelvis, 'mannequin joints');

const jabClip = loadMove(jab.move.move_id);
const single = await compileSingleMove(jabClip);
assert.ok(single.frameCount >= frameCount(jabClip));
const pose = extractActorPose(jabClip, 0, 'A', [-0.55, 0, 0], Math.PI / 2);
assert.ok(pose.joints.pelvis || pose.joints.hand_l);

const guard = loadMove('move.mocap.pexels_6296447_left_fighter_0000_guard');
const gpose = extractActorPose(guard, 0, 'A', [0, 0, 0], 0);
assert.ok(gpose.joints.head[1] > gpose.joints.foot_l[1], 'head above feet');

console.log('studio engine tests passed', {
  jab: jab.move.move_id,
  slip: slip.move.move_id,
  frames: compiled.frameCount,
  contacts: compiled.contacts.length,
});
