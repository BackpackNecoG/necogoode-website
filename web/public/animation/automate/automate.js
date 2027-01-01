import { loadIndex, loadMove, filterMoves, uniqueTags } from './lib/library.js';
import { DEFAULT_CAST, resolveBeats, compatibleSwaps, parseScript } from './lib/matcher.js';
import { compileScene, compileSingleMove, emptyScene } from './lib/compiler.js';
import { createPlayer } from './lib/player.js';
import {
  probeApi, listStage, getScript, saveScript, moveScript, stampName, exportJson,
} from './lib/storage.js';

const $ = (id) => document.getElementById(id);
const player = createPlayer($('view'));
const state = {
  index: null,
  scene: emptyScene('Dark vs Shadow draft'),
  compiled: null,
  stage: 'in_progress',
  currentName: null,
  live: null,
  statusTimer: null,
};

function sceneIdFor(scene) {
  const raw = String((scene && scene.title) || 'studio_scene').toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '');
  return raw.slice(0, 48) || 'studio_scene';
}

function liveSceneScript() {
  return {
    scene_id: sceneIdFor(state.scene),
    fps: 30,
    beats: (state.scene.beats || []).map((b) => ({
      actor: b.actor,
      action: b.action,
      target: b.target || null,
      move_id: b.move_id || null,
      raw: b.raw || b.action,
    })),
  };
}

function setStageOnline(online) {
  $('stageView').hidden = !online;
  $('stageOffline').hidden = online;
}

async function fetchLiveStage() {
  const r = await fetch('/api/studio/live-stage', { credentials: 'same-origin', cache: 'no-store' });
  if (!r.ok) throw new Error('live-stage ' + r.status);
  return r.json();
}

async function refreshLiveStage() {
  $('stageStatus').textContent = 'Checking live stage…';
  try {
    const live = await fetchLiveStage();
    if (!live || !live.online || !live.iframe_url) {
      state.live = null;
      setStageOnline(false);
      $('stageStatus').textContent = 'Offline';
      return;
    }
    state.live = live;
    const frame = $('stageView');
    if (frame.getAttribute('src') !== live.iframe_url) frame.setAttribute('src', live.iframe_url);
    setStageOnline(true);
    $('stageStatus').textContent = 'Online';
    pollStageStatus();
  } catch {
    state.live = null;
    setStageOnline(false);
    $('stageStatus').textContent = 'Offline';
  }
}

function waitForAck(requestType, ms) {
  return new Promise((resolve) => {
    const timer = setTimeout(() => {
      window.removeEventListener('message', onMsg);
      resolve(null);
    }, ms);
    function onMsg(ev) {
      const data = ev.data;
      if (!data || data.type !== 'stage_ack' || data.request_type !== requestType) return;
      clearTimeout(timer);
      window.removeEventListener('message', onMsg);
      resolve(data);
    }
    window.addEventListener('message', onMsg);
  });
}

async function sendStageCommand(payload) {
  if (!state.live || !state.live.online) {
    $('stageStatus').textContent = 'Offline';
    return { ok: false, error: 'offline' };
  }
  const frame = $('stageView');
  const ackWait = waitForAck(payload.type, 2500);
  try {
    frame.contentWindow.postMessage(payload, '*');
  } catch { /* cross-origin frame may not be ready */ }
  const ack = await ackWait;
  if (ack && ack.ok !== false) {
    $('stageStatus').textContent = 'Stage ack: ' + payload.type;
    return ack;
  }
  const r = await fetch(state.live.command_url, {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'X-Stage-Token': state.live.token },
    body: JSON.stringify(payload),
  });
  const body = await r.json().catch(() => ({}));
  $('stageStatus').textContent = r.ok ? ('Sent ' + payload.type) : ('Command failed ' + r.status);
  return body;
}

async function pollStageStatus() {
  if (!state.live || !state.live.online) return;
  try {
    const url = state.live.status_url + '?token=' + encodeURIComponent(state.live.token);
    const r = await fetch(url, { headers: { 'X-Stage-Token': state.live.token }, cache: 'no-store' });
    if (!r.ok) return;
    const s = await r.json();
    $('stageMeta').textContent = `scene ${s.scene_id || '—'} · frames ${s.n_frames ?? '—'} · last load ${s.last_load_s ?? '—'}s`;
  } catch { /* tunnel may be restarting */ }
}

function startStatusPoll() {
  if (state.statusTimer) return;
  state.statusTimer = setInterval(() => {
    if (document.hidden) return;
    pollStageStatus();
  }, 3000);
}

function setTab(name) {
  document.querySelectorAll('.tab').forEach((b) => b.classList.toggle('on', b.dataset.tab === name));
  document.querySelectorAll('.panel').forEach((p) => p.classList.toggle('on', p.id === 'panel-' + name));
  if (name === 'scripts') refreshScripts();
  if (name === 'storage') refreshHealth();
  player.resize();
}

function showCompiled(compiled) {
  state.compiled = compiled;
  player.setCompiled(compiled);
  $('scrub').max = String(Math.max(0, compiled.frameCount - 1));
  $('scrub').value = '0';
  player.play();
  $('btnPlay').textContent = 'Pause';
}

player.onFrame((f, fr, hit) => {
  $('scrub').value = String(f);
  const total = state.compiled ? state.compiled.frameCount : 0;
  $('frameReadout').textContent = `f ${f} / ${Math.max(0, total - 1)}`;
  $('beatLabel').textContent = (fr && fr.beat) || 'Ready';
  $('contactFlag').hidden = !hit;
  $('btnPlay').textContent = player.isPlaying() ? 'Pause' : 'Play';
});

$('btnPlay').onclick = () => {
  const on = player.toggle();
  $('btnPlay').textContent = on ? 'Pause' : 'Play';
};
$('scrub').oninput = () => {
  player.seek(Number($('scrub').value));
  $('btnPlay').textContent = 'Play';
};
$('speed').onchange = () => player.setSpeed(Number($('speed').value));
document.querySelectorAll('.tab').forEach((b) => { b.onclick = () => setTab(b.dataset.tab); });

function renderChain() {
  const ol = $('chainList');
  ol.innerHTML = '';
  const resolved = (state.compiled && state.compiled.resolved) || [];
  if (!resolved.length) {
    ol.innerHTML = '<li class="meta">No chain yet. Resolve a script or tap a library move.</li>';
    return;
  }
  resolved.forEach((step, idx) => {
    const li = document.createElement('li');
    const contacts = (step.contact_frames || []).join(', ') || '—';
    li.innerHTML = `<button type="button"><strong>${step.kind === 'bridge' ? 'Bridge · ' : ''}${step.display_name || step.move_id}</strong>
      <div class="meta">${step.move_id || ''} · frames ${step.start_frame ?? '—'}–${step.end_frame ?? '—'} · contact ${contacts}</div></button>`;
    li.querySelector('button').onclick = () => swapMove(idx);
    ol.appendChild(li);
  });
}

async function swapMove(idx) {
  const step = state.compiled.resolved[idx];
  if (!step || !step.move_id) return;
  const beat = state.scene.beats[step.beat_index] || { action: step.action || step.display_name };
  const swaps = compatibleSwaps(step.move_id, state.index.moves, beat);
  if (!swaps.length) return;
  const pick = swaps[0];
  const label = swaps.slice(0, 6).map((m, i) => `${i + 1}. ${m.display_name}`).join('\n');
  const ans = window.prompt('Swap to which compatible move?\n' + label, '1');
  const n = Number(ans);
  const chosen = swaps[(n || 1) - 1] || pick;
  if (state.scene.beats[step.beat_index]) state.scene.beats[step.beat_index].move_id = chosen.move_id;
  await resolveCurrent(false);
}

async function resolveCurrent(fromText) {
  const text = $('scriptText').value.trim();
  if (fromText) {
    const beats = await resolveBeats(text, { cast: DEFAULT_CAST, moves: state.index.moves });
    state.scene.beats = beats;
    state.scene.title = text.slice(0, 48) || 'Untitled scene';
    state.scene.input_text = text;
  }
  try {
    const compiled = await compileScene(state.scene, {
      indexMoves: state.index.moves,
      loadMove,
    });
    state.scene.resolved = compiled.resolved;
    showCompiled(compiled);
    renderChain();
  } catch (e) {
    $('chainList').innerHTML = '<li class="meta">Skeleton preview unavailable: ' + e.message + '</li>';
  }
  await sendStageCommand({ type: 'load_scene', scene_script: liveSceneScript() });
}

$('btnResolve').onclick = () => resolveCurrent(true).catch((e) => alert(e.message));
$('btnStageRetry').onclick = () => refreshLiveStage();
$('btnStagePlay').onclick = () => sendStageCommand({ type: 'play' });
$('btnStagePause').onclick = () => sendStageCommand({ type: 'pause' });
$('btnStageRestart').onclick = () => sendStageCommand({ type: 'restart' });
document.querySelectorAll('[data-camera]').forEach((b) => {
  b.onclick = () => sendStageCommand({ type: 'camera', mode: b.dataset.camera });
});
$('skeletonFallback').addEventListener('toggle', () => player.resize());
$('btnClear').onclick = () => {
  $('scriptText').value = '';
  state.scene = emptyScene();
  renderChain();
};

$('btnSpeak').onclick = () => {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) {
    $('speechHint').textContent = 'Speech recognition is not available in this browser. Type the beats instead.';
    return;
  }
  const rec = new SR();
  rec.lang = 'en-US';
  rec.interimResults = false;
  rec.onresult = (ev) => {
    const said = ev.results[0][0].transcript;
    $('scriptText').value = said;
    resolveCurrent(true).catch((e) => alert(e.message));
  };
  rec.onerror = (ev) => { $('speechHint').textContent = 'Speech error: ' + ev.error; };
  rec.start();
  $('speechHint').textContent = 'Listening…';
};

function sceneDoc(stage, status) {
  return {
    schema: 'studio_script_v1',
    title: state.scene.title,
    status: status || (stage === 'approved' ? 'queued' : 'draft'),
    video_url: null,
    input_text: $('scriptText').value,
    scene_script: {
      schema: 'scene_script_v1',
      title: state.scene.title,
      fps: 24,
      cast: state.scene.cast,
      beats: state.scene.beats,
      resolved: (state.compiled && state.compiled.resolved) || [],
    },
    name: state.currentName || stampName(state.scene.title),
  };
}

$('btnSaveInput').onclick = async () => {
  const saved = await saveScript('input', sceneDoc('input', 'raw'));
  state.currentName = saved.item.name;
  alert('Saved input/' + saved.item.name);
};
$('btnSaveDraft').onclick = async () => {
  if (!state.compiled) await resolveCurrent(true);
  const saved = await saveScript('in_progress', sceneDoc('in_progress', 'draft'));
  state.currentName = saved.item.name;
  alert('Saved in_progress/' + saved.item.name);
};
$('btnApprove').onclick = async () => {
  if (!state.compiled) await resolveCurrent(true);
  const draft = await saveScript('in_progress', sceneDoc('in_progress', 'draft'));
  const moved = await moveScript('in_progress', draft.item.name, 'approved', {
    status: 'queued',
    video_url: null,
    approved_at: new Date().toISOString(),
  });
  state.currentName = moved.item.name;
  alert('Queued for Unreal: approved/' + moved.item.name);
};

async function refreshLibrary() {
  const q = {
    text: $('libSearch').value,
    tag: $('libTag').value,
    role: $('libRole').value,
    actors: $('libActors').value,
    quality: $('libQuality').value,
  };
  const rows = filterMoves(state.index.moves, q);
  $('libCount').textContent = `${rows.length} of ${state.index.moves.length} moves`;
  const ul = $('moveList');
  ul.innerHTML = '';
  rows.slice(0, 80).forEach((m) => {
    const li = document.createElement('li');
    li.innerHTML = `<button type="button"><strong>${m.display_name}</strong>
      <div class="meta">${m.move_id} · ${m.quality_class} · ${m.frame_count}f · ${(m.tags || []).slice(0, 4).join(', ')}</div></button>`;
    li.querySelector('button').onclick = async () => {
      const clip = await loadMove(m);
      const compiled = await compileSingleMove(clip, DEFAULT_CAST);
      state.scene.beats = [{ actor: 'Dark', action: m.lookup_phrase, move_id: m.move_id, raw: m.display_name }];
      showCompiled(compiled);
      renderChain();
      setTab('draft');
      sendStageCommand({ type: 'load_scene', scene_script: liveSceneScript() });
    };
    ul.appendChild(li);
  });
}

['libSearch', 'libTag', 'libRole', 'libActors', 'libQuality'].forEach((id) => {
  $(id).addEventListener('input', () => refreshLibrary());
});

async function refreshScripts() {
  const { source, items } = await listStage(state.stage);
  const ul = $('scriptList');
  ul.innerHTML = `<li class="meta">Source: ${source}</li>`;
  items.forEach((it) => {
    const li = document.createElement('li');
    li.innerHTML = `<button type="button"><strong>${it.title || it.name}</strong>
      <div class="meta">${it.name} · ${it.status || ''} ${it.video_url ? ' · ' + it.video_url : ''}</div></button>`;
    li.querySelector('button').onclick = async () => {
      const doc = await getScript(state.stage, it.name);
      if (!doc) return;
      state.currentName = doc.name;
      $('scriptText').value = doc.input_text || '';
      if (doc.scene_script) {
        state.scene = { ...emptyScene(doc.title), ...doc.scene_script, title: doc.title };
        await resolveCurrent(false);
      }
      setTab('draft');
    };
    ul.appendChild(li);
  });
}

document.querySelectorAll('#stageTabs .chip').forEach((b) => {
  b.onclick = () => {
    document.querySelectorAll('#stageTabs .chip').forEach((c) => c.classList.toggle('on', c === b));
    state.stage = b.dataset.stage;
    refreshScripts();
  };
});

$('btnExport').onclick = () => exportJson(sceneDoc(state.stage), stampName(state.scene.title));
$('importFile').onchange = async (ev) => {
  const file = ev.target.files && ev.target.files[0];
  if (!file) return;
  const doc = JSON.parse(await file.text());
  $('scriptText').value = doc.input_text || '';
  if (doc.scene_script) state.scene = { ...emptyScene(doc.title), ...doc.scene_script };
  await resolveCurrent(!$('scriptText').value);
};

async function refreshHealth() {
  const h = await probeApi();
  $('storageHealth').textContent = h.ok
    ? `API ready · ${h.storage} · ${h.account}/${h.container}`
    : 'API unavailable here (local preview uses this browser until the Azure Function is reachable).';
}

async function boot() {
  renderChain();
  state.index = await loadIndex();
  const tagSel = $('libTag');
  uniqueTags(state.index.moves).forEach((t) => {
    const o = document.createElement('option');
    o.value = t; o.textContent = t;
    tagSel.appendChild(o);
  });
  await refreshLibrary();
  await refreshHealth();
  await refreshLiveStage();
  startStatusPoll();
  /* Idle two-mannequin stance so the preview is never empty. */
  try {
    const idle = await compileScene({
      ...emptyScene(),
      beats: parseScript('Dark guards', DEFAULT_CAST).map((b) => ({ ...b, action: 'guard fighting stance' })),
    }, { indexMoves: state.index.moves, loadMove });
    showCompiled(idle);
    player.pause();
    $('btnPlay').textContent = 'Play';
  } catch { /* live stage is the primary preview */ }
}

boot().catch((e) => {
  $('libCount').textContent = 'Library failed: ' + e.message;
});
