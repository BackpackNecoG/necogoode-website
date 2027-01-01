/** Lazy move-library loader. Index first, clip JSON (or .json.gz) on demand. */

export const LIBRARY_ROOT = '/animation/dbzs/aidiscussion/grok/process/move_library_v1';

const clipCache = new Map();
let indexCache = null;
let indexPromise = null;

async function fetchJson(url) {
  const r = await fetch(url, { cache: 'force-cache' });
  if (!r.ok) throw new Error('fetch ' + url + ' ' + r.status);
  return r.json();
}

async function fetchMaybeGzip(url) {
  const tryUrls = [];
  if (url.endsWith('.json')) {
    tryUrls.push(url, url + '.gz');
  } else if (url.endsWith('.json.gz')) {
    tryUrls.push(url, url.replace(/\.gz$/, ''));
  } else {
    tryUrls.push(url);
  }
  let lastErr = null;
  for (const u of tryUrls) {
    try {
      const r = await fetch(u, { cache: 'force-cache' });
      if (!r.ok) { lastErr = new Error(u + ' ' + r.status); continue; }
      if (u.endsWith('.gz')) {
        const buf = await r.arrayBuffer();
        const bytes = new Uint8Array(buf);
        const gzipped = bytes.length >= 2 && bytes[0] === 0x1f && bytes[1] === 0x8b;
        if (!gzipped) return JSON.parse(new TextDecoder().decode(bytes));
        if (typeof DecompressionStream !== 'function') throw new Error('gzip not supported for ' + u);
        const stream = new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'));
        return JSON.parse(await new Response(stream).text());
      }
      const text = await r.text();
      if (text.trim().startsWith('<')) throw new Error('not json ' + u);
      return JSON.parse(text);
    } catch (e) {
      lastErr = e;
    }
  }
  throw lastErr || new Error('missing ' + url);
}

export async function loadIndex() {
  if (indexCache) return indexCache;
  if (indexPromise) return indexPromise;
  indexPromise = fetchJson(LIBRARY_ROOT + '/index.json').then((idx) => {
    const moves = (idx.moves || []).map(normalizeIndexEntry);
    indexCache = { ...idx, moves, byId: Object.fromEntries(moves.map((m) => [m.move_id, m])) };
    return indexCache;
  });
  return indexPromise;
}

export function normalizeIndexEntry(m) {
  const tags = Array.isArray(m.tags) ? m.tags.slice() : [];
  return {
    move_id: m.move_id,
    file: m.file,
    display_name: m.display_name || m.move_id,
    quality_class: m.quality_class || 'B',
    source_format: m.source_format || '',
    layer_mode: m.layer_mode || 'base',
    fps: m.fps || 24,
    frame_count: m.frame_count || 0,
    target_region: m.target_region || '',
    start_posture: m.start_posture || (m.start_relative_pose && m.start_relative_pose.posture) || '',
    end_posture: m.end_posture || (m.end_relative_pose && m.end_relative_pose.posture) || '',
    lookup_phrase: typeof m.lookup_phrase === 'string' ? m.lookup_phrase : '',
    tags,
    scene_role: m.scene_role || m.role || '',
    intent: typeof m.intent === 'string' ? m.intent : (m.intent && (m.intent.action || '')) || '',
    quality: m.quality || '',
    actors: m.actors || (tags.includes('two_actor') || tags.includes('two_person') ? 2 : 1),
  };
}

export async function loadMove(entryOrId) {
  const index = await loadIndex();
  const entry = typeof entryOrId === 'string' ? index.byId[entryOrId] : entryOrId;
  if (!entry) throw new Error('unknown move ' + entryOrId);
  if (clipCache.has(entry.move_id)) return clipCache.get(entry.move_id);
  const rel = entry.file || ('moves/' + entry.move_id + '.json');
  const url = LIBRARY_ROOT + '/' + rel.replace(/^\.\//, '');
  const clip = await fetchMaybeGzip(url);
  clipCache.set(entry.move_id, clip);
  /* Keep v1.1 index fields on the clip for the matcher. */
  if (!clip.scene_role && entry.scene_role) clip.scene_role = entry.scene_role;
  if (!clip.intent && entry.intent) clip.intent = entry.intent;
  return clip;
}

export function peekMove(id) {
  return clipCache.get(id) || null;
}

export function cacheSize() {
  return clipCache.size;
}

export function filterMoves(moves, q) {
  const text = (q.text || '').trim().toLowerCase();
  const tag = (q.tag || '').trim().toLowerCase();
  const role = (q.role || '').trim().toLowerCase();
  const intent = (q.intent || '').trim().toLowerCase();
  const actors = q.actors || '';
  const quality = q.quality || '';
  return moves.filter((m) => {
    if (quality && m.quality_class !== quality) return false;
    if (actors === '1' && Number(m.actors) > 1) return false;
    if (actors === '2' && Number(m.actors) < 2) return false;
    if (tag && !(m.tags || []).some((t) => String(t).toLowerCase().includes(tag))) return false;
    if (role && String(m.scene_role || '').toLowerCase() !== role) return false;
    if (intent && !String(m.intent || '').toLowerCase().includes(intent)) return false;
    if (!text) return true;
    const hay = [m.move_id, m.display_name, m.lookup_phrase, m.scene_role, m.intent, (m.tags || []).join(' ')].join(' ').toLowerCase();
    return text.split(/\s+/).every((tok) => hay.includes(tok));
  });
}

export function uniqueTags(moves, limit = 40) {
  const c = new Map();
  for (const m of moves) for (const t of m.tags || []) c.set(t, (c.get(t) || 0) + 1);
  return [...c.entries()].sort((a, b) => b[1] - a[1]).slice(0, limit).map((x) => x[0]);
}
