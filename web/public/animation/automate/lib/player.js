/** Three.js preview: two generic capsule mannequins driven by compiled joints. */
import * as THREE from 'three';
import { OrbitControls } from '../vendor/OrbitControls.js';
import { BONE_ORDER, PARENT } from './bones.js';

const SKINS = {
  A: { body: 0x6a5340, accent: 0xe0b15a },
  B: { body: 0xd8dde6, accent: 0x6f8fb8 },
};

function makeLimb() {
  const geo = new THREE.CapsuleGeometry(0.045, 0.12, 3, 8);
  geo.translate(0, 0.06, 0);
  return geo;
}

export function createPlayer(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'low-power' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setClearColor(0x0c1016, 1);

  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0x0c1016, 8, 18);

  const camera = new THREE.PerspectiveCamera(42, 1, 0.05, 40);
  camera.position.set(2.6, 1.55, 2.8);

  const controls = new OrbitControls(camera, canvas);
  controls.target.set(0, 0.95, 0);
  controls.enableDamping = true;
  controls.maxPolarAngle = Math.PI * 0.49;
  controls.minDistance = 1.4;
  controls.maxDistance = 8;
  controls.touches = { ONE: THREE.TOUCH.ROTATE, TWO: THREE.TOUCH.DOLLY_PAN };

  scene.add(new THREE.HemisphereLight(0xdde6f2, 0x2a241c, 1.05));
  const key = new THREE.DirectionalLight(0xfff1d6, 1.15);
  key.position.set(2.2, 4.2, 2.4);
  scene.add(key);

  const grid = new THREE.GridHelper(8, 16, 0x3a4658, 0x1c2430);
  scene.add(grid);
  const floor = new THREE.Mesh(
    new THREE.CircleGeometry(4.2, 40),
    new THREE.MeshStandardMaterial({ color: 0x141a22, roughness: 0.95, metalness: 0 }),
  );
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = -0.002;
  scene.add(floor);

  const limbGeo = makeLimb();
  const jointGeo = new THREE.SphereGeometry(0.05, 10, 8);
  const headGeo = new THREE.SphereGeometry(0.11, 12, 10);

  function makeActor(slot) {
    const group = new THREE.Group();
    const mat = new THREE.MeshStandardMaterial({ color: SKINS[slot].body, roughness: 0.55, metalness: 0.08 });
    const accent = new THREE.MeshStandardMaterial({ color: SKINS[slot].accent, roughness: 0.45, metalness: 0.12 });
    const limbs = {};
    const joints = {};
    for (const b of BONE_ORDER) {
      const j = new THREE.Mesh(b === 'head' ? headGeo : jointGeo, b === 'head' ? accent : mat);
      group.add(j);
      joints[b] = j;
      if (PARENT[b]) {
        const m = new THREE.Mesh(limbGeo, mat);
        group.add(m);
        limbs[b] = m;
      }
    }
    scene.add(group);
    return { group, limbs, joints, mat };
  }

  const actors = { A: makeActor('A'), B: makeActor('B') };
  const marker = new THREE.Mesh(
    new THREE.SphereGeometry(0.07, 12, 10),
    new THREE.MeshStandardMaterial({ color: 0xff4d4d, emissive: 0x661111, roughness: 0.3 }),
  );
  marker.visible = false;
  scene.add(marker);

  let compiled = null;
  let frame = 0;
  let playing = false;
  let speed = 1;
  let lastT = 0;
  let acc = 0;
  let onFrame = null;

  function placeActor(slot, joints) {
    const actor = actors[slot];
    if (!joints) return;
    for (const b of BONE_ORDER) {
      const p = joints[b];
      if (!p) continue;
      actor.joints[b].position.set(p[0], p[1], p[2]);
      const parent = PARENT[b];
      if (parent && joints[parent] && actor.limbs[b]) {
        const a = joints[parent];
        const dx = p[0] - a[0], dy = p[1] - a[1], dz = p[2] - a[2];
        const len = Math.hypot(dx, dy, dz) || 0.001;
        actor.limbs[b].position.set(a[0], a[1], a[2]);
        actor.limbs[b].scale.set(1, Math.max(0.15, (len - 0.04) / 0.12), 1);
        actor.limbs[b].quaternion.setFromUnitVectors(
          new THREE.Vector3(0, 1, 0),
          new THREE.Vector3(dx / len, dy / len, dz / len),
        );
      }
    }
  }

  function currentContact(f) {
    if (!compiled) return null;
    return (compiled.contacts || []).find((c) => f >= c.start && f <= c.end) || null;
  }

  function applyFrame(f) {
    if (!compiled || !compiled.frames.length) return;
    frame = Math.max(0, Math.min(compiled.frames.length - 1, f | 0));
    const fr = compiled.frames[frame];
    placeActor('A', fr.A);
    placeActor('B', fr.B);
    const hit = currentContact(frame);
    if (hit) {
      const joints = fr[hit.actor] || fr.A;
      const p = joints[hit.joint] || joints.hand_r || joints.pelvis;
      if (p) {
        marker.visible = true;
        marker.position.set(p[0], p[1], p[2]);
        const peak = frame === hit.frame;
        marker.scale.setScalar(peak ? 1.35 : 1);
      }
    } else {
      marker.visible = false;
    }
    if (onFrame) onFrame(frame, fr, hit);
  }

  function resize() {
    const w = canvas.clientWidth || canvas.parentElement.clientWidth || 320;
    const h = canvas.clientHeight || canvas.parentElement.clientHeight || 240;
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(1, h);
    camera.updateProjectionMatrix();
  }

  function tick(t) {
    requestAnimationFrame(tick);
    const dt = lastT ? (t - lastT) / 1000 : 0;
    lastT = t;
    if (playing && compiled) {
      acc += dt * speed;
      const step = 1 / (compiled.fps || 24);
      while (acc >= step) {
        acc -= step;
        if (frame >= compiled.frames.length - 1) {
          playing = false;
          if (onFrame) onFrame(frame, compiled.frames[frame], currentContact(frame));
          break;
        }
        applyFrame(frame + 1);
      }
    }
    controls.update();
    renderer.render(scene, camera);
  }

  resize();
  window.addEventListener('resize', resize);
  requestAnimationFrame(tick);
  applyFrame(0);

  return {
    resize,
    setCompiled(next) {
      compiled = next;
      acc = 0;
      applyFrame(0);
    },
    play() { playing = true; },
    pause() { playing = false; },
    toggle() { playing = !playing; return playing; },
    isPlaying() { return playing; },
    seek(f) { playing = false; applyFrame(f); },
    setSpeed(v) { speed = v; },
    getFrame() { return frame; },
    getCompiled() { return compiled; },
    onFrame(cb) { onFrame = cb; },
  };
}
