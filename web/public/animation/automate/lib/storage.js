/** Client storage: SWA API when signed in, otherwise local drafts + JSON export. */

const LOCAL_KEY = 'neco.studio.scripts.v1';
const STAGES = ['input', 'in_progress', 'approved', 'renders'];

function readLocal() {
  try { return JSON.parse(localStorage.getItem(LOCAL_KEY) || '{}'); } catch { return {}; }
}
function writeLocal(data) {
  localStorage.setItem(LOCAL_KEY, JSON.stringify(data));
}

async function api(path, opts) {
  const r = await fetch('/api/studio/' + path.replace(/^\//, ''), {
    credentials: 'same-origin',
    headers: { 'content-type': 'application/json', ...(opts && opts.headers) },
    ...opts,
  });
  if (r.status === 401 || r.status === 403) {
    const err = new Error('auth');
    err.status = r.status;
    throw err;
  }
  const text = await r.text();
  let body = null;
  try { body = text ? JSON.parse(text) : null; } catch { body = { raw: text }; }
  if (!r.ok) {
    const err = new Error((body && body.error) || ('HTTP ' + r.status));
    err.status = r.status;
    err.body = body;
    throw err;
  }
  return body;
}

export async function probeApi() {
  try {
    return await api('health');
  } catch (e) {
    return { ok: false, error: e.message, status: e.status || 0 };
  }
}

export async function listStage(stage) {
  try {
    const remote = await api('scripts?stage=' + encodeURIComponent(stage));
    return { source: 'blob', items: remote.items || [] };
  } catch {
    const local = readLocal();
    return { source: 'local', items: local[stage] || [] };
  }
}

export async function getScript(stage, name) {
  try {
    return await api('scripts/' + encodeURIComponent(stage) + '/' + encodeURIComponent(name));
  } catch {
    const local = readLocal();
    return (local[stage] || []).find((x) => x.name === name) || null;
  }
}

export async function saveScript(stage, doc) {
  try {
    return await api('scripts/' + encodeURIComponent(stage), { method: 'PUT', body: JSON.stringify(doc) });
  } catch {
    const local = readLocal();
    const items = local[stage] || [];
    const name = doc.name || stampName(doc.title || 'scene');
    const saved = { ...doc, name, stage, updated_at: new Date().toISOString() };
    const i = items.findIndex((x) => x.name === name);
    if (i >= 0) items[i] = saved; else items.unshift(saved);
    local[stage] = items;
    writeLocal(local);
    return { ok: true, source: 'local', item: saved };
  }
}

export async function moveScript(fromStage, name, toStage, patch) {
  try {
    return await api('move', { method: 'POST', body: JSON.stringify({ from: fromStage, name, to: toStage, patch: patch || {} }) });
  } catch {
    const doc = await getScript(fromStage, name);
    if (!doc) throw new Error('missing script');
    const next = { ...doc, ...(patch || {}), stage: toStage };
    await saveScript(toStage, next);
    const local = readLocal();
    local[fromStage] = (local[fromStage] || []).filter((x) => x.name !== name);
    writeLocal(local);
    return { ok: true, source: 'local', item: next };
  }
}

export async function deleteScript(stage, name) {
  try {
    return await api('scripts/' + encodeURIComponent(stage) + '/' + encodeURIComponent(name), { method: 'DELETE' });
  } catch {
    const local = readLocal();
    local[stage] = (local[stage] || []).filter((x) => x.name !== name);
    writeLocal(local);
    return { ok: true, source: 'local' };
  }
}

export function stampName(title) {
  const slug = String(title || 'scene').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'scene';
  const ts = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+Z$/, 'Z');
  return ts + '_' + slug + '.json';
}

export function exportJson(doc, filename) {
  const blob = new Blob([JSON.stringify(doc, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = filename || stampName(doc.title);
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

export { STAGES };
