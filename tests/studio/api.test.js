const assert = require('assert');
const studio = require('../../api/studio/index');
const store = require('../../api/shared/studio-blob');

function principal(roles) {
  return Buffer.from(JSON.stringify({
    identityProvider: 'github',
    userId: '1',
    userDetails: 'BackpackNecoG',
    userRoles: roles,
  })).toString('base64');
}

async function call(method, path, body, roles) {
  const context = { log() {} };
  const req = {
    method,
    params: { path },
    query: {},
    headers: roles ? { 'x-ms-client-principal': principal(roles) } : {},
    body,
  };
  if (path.startsWith('scripts?')) {
    req.params.path = 'scripts';
    req.query = { stage: path.split('=')[1] };
  }
  await studio(context, req);
  return context.res;
}

(async () => {
  delete process.env.STUDIO_DEV_OPEN;
  delete process.env.STUDIO_STORAGE_CONNECTION;

  let res = await call('GET', 'live-stage', null, null);
  assert.equal(res.status, 401);

  res = await call('GET', 'health', null, null);
  assert.equal(res.status, 401);

  res = await call('GET', 'health', null, ['anonymous', 'authenticated']);
  assert.equal(res.status, 401);

  res = await call('GET', 'health', null, ['anonymous', 'authenticated', 'studio_owner']);
  assert.equal(res.status, 200);
  assert.equal(res.body.account, 'stnecogoodestudio');
  assert.equal(res.body.container, 'studio');

  res = await call('PUT', 'scripts/input', {
    title: 'phone draft',
    status: 'raw',
    input_text: 'Dark jabs',
  }, ['studio_owner']);
  assert.equal(res.status, 200);
  const name = res.body.item.name;
  assert.match(name, /_phone-draft\.json$/);

  const context = { log() {} };
  await studio(context, {
    method: 'GET',
    params: { path: 'scripts' },
    query: { stage: 'input' },
    headers: { 'x-ms-client-principal': principal(['studio_owner']) },
  });
  assert.equal(context.res.status, 200);
  assert.ok(context.res.body.items.some((x) => x.name === name));

  res = await call('POST', 'move', { from: 'input', name, to: 'approved', patch: { status: 'queued' } }, ['studio_owner']);
  assert.equal(res.status, 200);
  assert.equal(res.body.item.status, 'queued');
  assert.equal(res.body.item.stage, 'approved');

  store.setLiveStageConfigForTest(null);
  res = await call('GET', 'live-stage', null, ['studio_owner']);
  assert.equal(res.status, 200);
  assert.equal(res.body.online, false);
  assert.equal(res.body.token, undefined);

  store.setLiveStageConfigForTest({
    tunnel_url: 'https://example.trycloudflare.com',
    token: 'SECRET',
    iframe_path: '/uiless.html',
    updated_at: '2027-01-01T00:00:00Z',
    online: true,
  });
  res = await call('GET', 'live-stage', null, ['studio_owner']);
  assert.equal(res.status, 200);
  assert.equal(res.body.online, true);
  assert.equal(res.body.iframe_url, 'https://example.trycloudflare.com/uiless.html?token=SECRET&AutoPlayVideo=true&AutoConnect=true');
  assert.equal(res.body.command_url, 'https://example.trycloudflare.com/api/stage/command');
  assert.equal(res.body.status_url, 'https://example.trycloudflare.com/api/stage/status');
  assert.equal(res.body.token, 'SECRET');

  store.setLiveStageConfigForTest({ online: false, tunnel_url: 'https://example.trycloudflare.com', token: 'SECRET' });
  res = await call('GET', 'live-stage', null, ['studio_owner']);
  assert.equal(res.body.online, false);
  assert.equal(res.body.token, undefined);
  store.setLiveStageConfigForTest(null);

  console.log('studio api tests passed');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
