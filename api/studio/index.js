/* /api/studio/* — owner-only fight-script store.
   SWA locks this route to role studio_owner. The function also checks
   x-ms-client-principal so a mis-route cannot dump blobs. Connection strings
   never leave the server. */
const store = require('../shared/studio-blob');

const ROLE = 'studio_owner';

function parsePrincipal(req) {
  const raw = (req.headers && (req.headers['x-ms-client-principal'] || req.headers['X-MS-CLIENT-PRINCIPAL'])) || '';
  if (!raw) return null;
  try {
    return JSON.parse(Buffer.from(raw, 'base64').toString('utf8'));
  } catch {
    return null;
  }
}

function isOwner(req) {
  if (process.env.STUDIO_DEV_OPEN === '1') return true;
  const p = parsePrincipal(req);
  if (!p) return false;
  const roles = p.userRoles || [];
  return roles.includes(ROLE);
}

function json(context, status, body) {
  context.res = {
    status,
    headers: { 'content-type': 'application/json', 'cache-control': 'no-store' },
    body,
  };
}

function pathParts(req) {
  const raw = String((req.params && req.params.path) || '').replace(/^\/+|\/+$/g, '');
  return raw ? raw.split('/') : [];
}

module.exports = async function (context, req) {
  try {
    if (!isOwner(req)) return json(context, 401, { error: 'studio_owner role required' });

    const parts = pathParts(req);
    const method = String(req.method || 'GET').toUpperCase();
    const q = req.query || {};

    if (parts[0] === 'live-stage' && method === 'GET') {
      const cfg = await store.getLiveStageConfig();
      if (!cfg || cfg.online !== true || !cfg.tunnel_url || !cfg.token) {
        return json(context, 200, { online: false });
      }
      const tunnel = String(cfg.tunnel_url).replace(/\/+$/, '');
      const iframePath = String(cfg.iframe_path || '/uiless.html');
      const path = iframePath.startsWith('/') ? iframePath : '/' + iframePath;
      const token = String(cfg.token);
      return json(context, 200, {
        online: true,
        iframe_url: tunnel + path + '?token=' + encodeURIComponent(token) + '&AutoPlayVideo=true&AutoConnect=true',
        command_url: tunnel + '/api/stage/command',
        status_url: tunnel + '/api/stage/status',
        token,
        updated_at: cfg.updated_at || null,
      });
    }

    if (parts[0] === 'health' || parts.length === 0) {
      return json(context, 200, {
        ok: true,
        storage: store.configured() ? 'blob' : 'memory',
        account: 'stnecogoodestudio',
        container: process.env.STUDIO_CONTAINER || 'studio',
        prefixes: ['input/', 'in_progress/', 'approved/', 'renders/'],
        role: ROLE,
      });
    }

    if (parts[0] === 'scripts' && method === 'GET' && parts.length === 1) {
      const stage = q.stage || 'in_progress';
      const items = await store.listStage(stage);
      return json(context, 200, { stage, items });
    }

    if (parts[0] === 'scripts' && method === 'GET' && parts.length === 3) {
      const doc = await store.getBlob(parts[1], parts[2]);
      if (!doc) return json(context, 404, { error: 'not found' });
      return json(context, 200, doc);
    }

    if (parts[0] === 'scripts' && (method === 'PUT' || method === 'POST') && parts.length === 2) {
      const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
      const saved = await store.putBlob(parts[1], body);
      return json(context, 200, { ok: true, item: saved });
    }

    if (parts[0] === 'scripts' && method === 'DELETE' && parts.length === 3) {
      await store.deleteBlob(parts[1], parts[2]);
      return json(context, 200, { ok: true });
    }

    if (parts[0] === 'move' && method === 'POST') {
      const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
      const saved = await store.moveBlob(body.from, body.name, body.to, body.patch || {});
      return json(context, 200, { ok: true, item: saved });
    }

    if (parts[0] === 'renders' && method === 'GET' && parts.length === 1) {
      const items = await store.listStage('renders');
      return json(context, 200, { stage: 'renders', items });
    }

    if (parts[0] === 'renders' && parts[2] === 'sas' && method === 'GET') {
      const url = store.sasUrl('renders', parts[1], 15);
      if (!url) return json(context, 503, { error: 'storage not configured' });
      return json(context, 200, { url, expires_in_minutes: 15 });
    }

    /* Future hook: POST /api/studio/choreograph using AZURE_OPENAI_* */
    if (parts[0] === 'choreograph') {
      return json(context, 501, { error: 'choreograph is not in v1', hook: true });
    }

    return json(context, 404, { error: 'unknown studio route' });
  } catch (e) {
    const msg = e && e.message ? String(e.message) : 'server';
    context.log('[studio] ' + msg.replace(/token=[^&\s]+/gi, 'token=redacted'));
    return json(context, 500, { error: 'server' });
  }
};
