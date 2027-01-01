/* Studio blob persistence. Connection string stays in SWA app settings
   STUDIO_STORAGE_CONNECTION; container STUDIO_CONTAINER (default studio).
   Never returned to the client. Local/dev falls back to an in-memory map. */
const crypto = require('crypto');

const STAGES = ['input', 'in_progress', 'approved', 'renders'];
const memory = new Map();

function parseConn() {
  const cs = process.env.STUDIO_STORAGE_CONNECTION || '';
  const m = Object.fromEntries(cs.split(';').filter(Boolean).map((p) => {
    const i = p.indexOf('=');
    return [p.slice(0, i), p.slice(i + 1)];
  }));
  if (!m.AccountName || !m.AccountKey) return null;
  const suffix = m.EndpointSuffix || 'core.windows.net';
  const proto = m.DefaultEndpointsProtocol || 'https';
  return {
    name: m.AccountName,
    key: m.AccountKey,
    host: `${proto}://${m.AccountName}.blob.${suffix}`,
    container: process.env.STUDIO_CONTAINER || 'studio',
  };
}

function blobSign(acct, method, headers, resource) {
  const canonHeaders = Object.keys(headers)
    .filter((k) => k.toLowerCase().startsWith('x-ms-'))
    .sort()
    .map((k) => `${k.toLowerCase()}:${String(headers[k]).trim()}`)
    .join('\n');
  const contentLength = headers['Content-Length'] && headers['Content-Length'] !== '0' ? headers['Content-Length'] : '';
  const stringToSign = [
    method,
    headers['Content-Encoding'] || '',
    headers['Content-Language'] || '',
    contentLength,
    headers['Content-MD5'] || '',
    headers['Content-Type'] || '',
    '',
    headers['If-Modified-Since'] || '',
    headers['If-Match'] || '',
    headers['If-None-Match'] || '',
    headers['If-Unmodified-Since'] || '',
    headers['Range'] || '',
    canonHeaders,
    resource,
  ].join('\n');
  const sig = crypto.createHmac('sha256', Buffer.from(acct.key, 'base64')).update(stringToSign, 'utf8').digest('base64');
  return `SharedKey ${acct.name}:${sig}`;
}

function msHeaders(extra) {
  return Object.assign({
    'x-ms-date': new Date().toUTCString(),
    'x-ms-version': '2020-10-02',
  }, extra || {});
}

function canonicalResource(acct, pathAndQuery) {
  const [path, query] = pathAndQuery.split('?');
  let resource = `/${acct.name}${path}`;
  if (query) {
    const params = [...new URLSearchParams(query).entries()]
      .map(([k, v]) => [k.toLowerCase(), v])
      .sort((a, b) => a[0].localeCompare(b[0]));
    for (const [k, v] of params) resource += `\n${k}:${v}`;
  }
  return resource;
}

async function blobFetch(acct, method, pathAndQuery, body, extraHeaders) {
  const headers = msHeaders(extraHeaders);
  if (body != null) {
    const buf = Buffer.isBuffer(body) ? body : Buffer.from(String(body), 'utf8');
    headers['Content-Length'] = String(buf.length);
    if (!headers['Content-Type']) headers['Content-Type'] = 'application/json; charset=utf-8';
    headers['x-ms-blob-type'] = headers['x-ms-blob-type'] || 'BlockBlob';
    headers.Authorization = blobSign(acct, method, headers, canonicalResource(acct, pathAndQuery));
    return fetch(acct.host + pathAndQuery, { method, headers, body: buf });
  }
  headers.Authorization = blobSign(acct, method, headers, canonicalResource(acct, pathAndQuery));
  return fetch(acct.host + pathAndQuery, { method, headers });
}

function safeName(name) {
  const n = String(name || '').replace(/\\/g, '/').split('/').pop();
  if (!/^[A-Za-z0-9._-]{1,120}$/.test(n)) throw new Error('bad blob name');
  return n;
}
function safeStage(stage) {
  if (!STAGES.includes(stage)) throw new Error('bad stage');
  return stage;
}

function stampName(title) {
  const slug = String(title || 'scene').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'scene';
  const ts = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+Z$/, 'Z');
  return `${ts}_${slug}.json`;
}

function memKey(stage, name) { return stage + '/' + name; }

async function listStage(stage) {
  stage = safeStage(stage);
  const acct = parseConn();
  if (!acct) {
    return [...memory.entries()]
      .filter(([k]) => k.startsWith(stage + '/'))
      .map(([, v]) => summarize(v))
      .sort((a, b) => String(b.updated_at || '').localeCompare(String(a.updated_at || '')));
  }
  const prefix = stage + '/';
  const q = `/${acct.container}?restype=container&comp=list&prefix=${encodeURIComponent(prefix)}`;
  const r = await blobFetch(acct, 'GET', q);
  if (r.status === 404) return [];
  if (!r.ok) throw new Error('list failed ' + r.status);
  const xml = await r.text();
  const names = [...xml.matchAll(/<Name>([^<]+)<\/Name>/g)].map((m) => m[1]).filter((n) => n.startsWith(prefix) && !n.endsWith('/'));
  const items = [];
  for (const full of names) {
    const name = full.slice(prefix.length);
    try {
      const doc = await getBlob(stage, name);
      items.push(summarize(doc, name, stage));
    } catch {
      items.push({ name, stage, title: name, status: 'unknown' });
    }
  }
  items.sort((a, b) => String(b.updated_at || b.name).localeCompare(String(a.updated_at || a.name)));
  return items;
}

function summarize(doc, name, stage) {
  return {
    name: doc.name || name,
    stage: doc.stage || stage,
    title: doc.title || doc.name || name,
    status: doc.status || '',
    updated_at: doc.updated_at || doc.saved_at || '',
    video_url: doc.video_url || null,
  };
}

async function getBlob(stage, name) {
  stage = safeStage(stage);
  name = safeName(name);
  const acct = parseConn();
  if (!acct) {
    const doc = memory.get(memKey(stage, name));
    if (!doc) return null;
    return doc;
  }
  const r = await blobFetch(acct, 'GET', `/${acct.container}/${stage}/${name}`);
  if (r.status === 404) return null;
  if (!r.ok) throw new Error('get failed ' + r.status);
  const text = await r.text();
  try { return JSON.parse(text); } catch { return { name, stage, raw: text }; }
}

async function putBlob(stage, doc) {
  stage = safeStage(stage);
  const name = safeName(doc.name || stampName(doc.title));
  const saved = {
    ...doc,
    name,
    stage,
    updated_at: new Date().toISOString(),
    storage: {
      account: 'stnecogoodestudio',
      container: (parseConn() && parseConn().container) || process.env.STUDIO_CONTAINER || 'studio',
      prefix: stage + '/',
    },
  };
  const acct = parseConn();
  if (!acct) {
    memory.set(memKey(stage, name), saved);
    return saved;
  }
  const body = JSON.stringify(saved);
  const r = await blobFetch(acct, 'PUT', `/${acct.container}/${stage}/${name}`, body, {
    'Content-Type': 'application/json; charset=utf-8',
    'x-ms-blob-type': 'BlockBlob',
  });
  if (!r.ok) throw new Error('put failed ' + r.status);
  return saved;
}

async function deleteBlob(stage, name) {
  stage = safeStage(stage);
  name = safeName(name);
  const acct = parseConn();
  if (!acct) {
    memory.delete(memKey(stage, name));
    return true;
  }
  const r = await blobFetch(acct, 'DELETE', `/${acct.container}/${stage}/${name}`);
  return r.status === 202 || r.status === 404;
}

async function moveBlob(from, name, to, patch) {
  const doc = await getBlob(from, name);
  if (!doc) throw new Error('missing');
  const next = { ...doc, ...(patch || {}), stage: to };
  if (to === 'approved' && !next.status) next.status = 'queued';
  const saved = await putBlob(to, next);
  if (from !== to) await deleteBlob(from, name);
  return saved;
}

function sasUrl(stage, name, minutes) {
  const acct = parseConn();
  if (!acct) return null;
  stage = safeStage(stage);
  name = safeName(name);
  const start = new Date(Date.now() - 60 * 1000);
  const expiry = new Date(Date.now() + (minutes || 15) * 60 * 1000);
  const sv = '2020-10-02';
  const sp = 'r';
  const sr = 'b';
  const st = start.toISOString().replace(/\.\d+Z$/, 'Z');
  const se = expiry.toISOString().replace(/\.\d+Z$/, 'Z');
  const canonical = `/blob/${acct.name}/${acct.container}/${stage}/${name}`;
  const stringToSign = [sp, st, se, canonical, '', '', 'https', sv, sr, '', '', '', '', '', '', ''].join('\n');
  const sig = crypto.createHmac('sha256', Buffer.from(acct.key, 'base64')).update(stringToSign, 'utf8').digest('base64');
  const qs = new URLSearchParams({ sv, sr, sp, st, se, spr: 'https', sig });
  return `${acct.host}/${acct.container}/${stage}/${name}?${qs.toString()}`;
}

function configured() { return !!parseConn(); }

const LIVE_STAGE_BLOB = 'config/live_stage.json';

async function getLiveStageConfig() {
  const acct = parseConn();
  if (!acct) {
    return memory.get(LIVE_STAGE_BLOB) || null;
  }
  const r = await blobFetch(acct, 'GET', `/${acct.container}/${LIVE_STAGE_BLOB}`);
  if (r.status === 404) return null;
  if (!r.ok) throw new Error('live stage config read failed ' + r.status);
  const text = await r.text();
  try { return JSON.parse(text); } catch { return null; }
}

function setLiveStageConfigForTest(doc) {
  if (doc) memory.set(LIVE_STAGE_BLOB, doc);
  else memory.delete(LIVE_STAGE_BLOB);
}

module.exports = {
  STAGES, listStage, getBlob, putBlob, deleteBlob, moveBlob, sasUrl, stampName, configured, safeName, safeStage,
  getLiveStageConfig, setLiveStageConfigForTest,
};
