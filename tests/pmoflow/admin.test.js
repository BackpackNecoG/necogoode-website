/* PMOFlow R10 stream S5: admin route tests (roles, invites, holidays, hash-chained audit).
   Run: node tests/pmoflow/admin.test.js   (or node --test tests/pmoflow/admin.test.js)
   Uses the store's in-memory backend unless EMCEE_STORAGE_CONNECTION is already set. Workspaces are deleted in after(). */
const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('path');
const crypto = require('crypto');

const API = path.join(__dirname, '../../api');
const fn = require(path.join(API, 'pmoflow/index.js'));
const store = require(path.join(API, 'shared/pmoflow-store.js'));
const admin = require(path.join(API, 'shared/pmoflow-routes-admin.js'));
const { DOC_TYPES } = require(path.join(API, 'shared/pmoflow-seed.js'));

const created = [];
const rnd = () => Math.random().toString(36).slice(2, 10);
async function call(method, p, body, query) {
  const ctx = { res: null, log: Object.assign(() => {}, { error() {}, warn() {}, info() {} }) };
  await fn(ctx, { method, url: '/api/pmoflow/' + p, headers: { 'x-forwarded-for': '127.0.0.9' }, params: { path: p }, query: query || {}, body });
  return ctx.res;
}
async function newWs() {
  const hash = 'test-s5-' + rnd();
  const ws = await store.createWorkspace(hash, { id: 'tsts5' + rnd() + rnd() });
  created.push([ws.id, hash]);
  return ws.id;
}
/* R15 (Jordan): role changes are two-person with the extra sign-in check. setRole proposes as `by` and, when the change
   waits for a second Admin, confirms it as another Admin (for a demotion from Admin, the person demoted may confirm). */
const SU0 = () => ({ method: 'simulated-mfa', at: new Date().toISOString() });
async function setRole(ws, pid, role, by) {
  by = by || 'ta';
  const r = await call('PUT', `workspaces/${ws}/admin/roles/${pid}`, { role, actor: by });
  if (r.status !== 200 || !r.body.pendingRole) return r;
  const pend = r.body.pendingRole;
  for (const c of pend.canConfirm || []) {
    const ok = await call('POST', `workspaces/${ws}/admin/roles/pending/${pend.id}/confirm`, { actor: c, stepUp: SU0() });
    if (ok.status === 200) return ok;
  }
  return { status: 500, body: { error: 'nobody could confirm ' + JSON.stringify(pend) } };
}
test.after(async () => { for (const [id, hash] of created) await store.deleteWorkspace(id, hash).catch(() => {}); });

test('workspace doc type is registered and appears in state', async () => {
  assert.ok(DOC_TYPES.includes('workspace'));
  const ws = await newWs();
  const st = await call('GET', `ws/${ws}/state`);
  assert.equal(st.status, 200);
  assert.ok(Array.isArray(st.body.docs.workspace));
});

test('GET admin: default roles, seats, no settings yet', async () => {
  const ws = await newWs();
  const r = await call('GET', `workspaces/${ws}/admin`);
  assert.equal(r.status, 200);
  const roles = Object.fromEntries(r.body.people.map(p => [p.id, p.role]));
  assert.equal(roles.ta, 'admin');      /* Project Manager */
  assert.equal(roles.mc, 'admin');      /* Process Owner */
  assert.equal(roles.lp, 'editor');
  /* R11 §8 (G1 seed): Dave Ortiz only approves, so he is an Approver on a free seat */
  assert.equal(roles.do, 'approver');
  /* R11 (F1 seed): each team has a department-head Approver on a free seat: do, nb, sk, rv, gw */
  for (const id of ['nb', 'sk', 'rv', 'gw']) assert.equal(roles[id], 'approver', id);
  const free = r.body.people.filter(p => p.role === 'approver' || p.role === 'viewer').length;
  assert.equal(free, 5);
  assert.equal(r.body.seats.free, free);
  assert.equal(r.body.seats.paid, r.body.people.length - free);
  assert.deepEqual(r.body.calendar.holidays || [], []);
});

test('roles: only an Admin changes them; last Admin is protected; event recorded', async () => {
  const ws = await newWs();
  const deny = await call('PUT', `workspaces/${ws}/admin/roles/ps`, { role: 'viewer', actor: 'lp' });
  assert.equal(deny.status, 403);
  assert.match(deny.body.error, /Only an Admin/);
  const ok = await setRole(ws, 'ps', 'approver', 'ta');
  assert.equal(ok.status, 200);
  assert.equal(ok.body.people.find(p => p.id === 'ps').role, 'approver');
  assert.equal(ok.body.seats.free, 6);   /* 5 seeded approvers + Priya */
  const bad = await call('PUT', `workspaces/${ws}/admin/roles/ps`, { role: 'owner', actor: 'ta' });
  assert.equal(bad.status, 400);
  /* demote mc, then the last admin (ta) cannot demote themself */
  assert.equal((await setRole(ws, 'mc', 'editor', 'ta')).status, 200);
  const last = await call('PUT', `workspaces/${ws}/admin/roles/ta`, { role: 'editor', actor: 'ta' });
  assert.equal(last.status, 409);
  const evs = (await call('GET', `ws/${ws}/events`, null, { ref: 'person:ps' })).body.events;
  assert.ok(evs.some(e => /Priya Shah's role from Editor to Approver/.test(e.summary)));
  /* settings persist into state as docs.workspace */
  const st = (await call('GET', `ws/${ws}/state`)).body;
  assert.equal(st.docs.workspace.find(d => d.id === 'settings').data.roles.ps, 'approver');
});

test('roleError: viewers and approvers are limited; unknown actors untouched', async () => {
  const ws = await newWs();
  await setRole(ws, 'lp', 'viewer', 'ta');
  await setRole(ws, 'ps', 'approver', 'ta');
  const docs = (await call('GET', `ws/${ws}/state`)).body.docs;
  assert.match(admin.roleError(docs, 'lp', 'workItem'), /Viewer/);
  assert.equal(admin.roleError(docs, 'lp', 'comment'), null);
  assert.match(admin.roleError(docs, 'ps', 'workItem'), /Approver/);
  assert.equal(admin.roleError(docs, 'ps', 'approval'), null);
  assert.equal(admin.roleError(docs, 'ar', 'workItem'), null);
  assert.equal(admin.roleError(docs, 'anonymous', 'workItem'), null);
  assert.match(admin.roleError(docs, 'ta', 'workspace'), /Admin/);
  assert.match(admin.roleError(docs, 'ar', 'calendar'), /Only an Admin/);
  assert.equal(admin.roleError(docs, 'ta', 'calendar'), null);
});

test('generic doc API cannot write the settings doc', async () => {
  const ws = await newWs();
  const r = await call('PUT', `ws/${ws}/doc/workspace/settings`, { data: { roles: { lp: 'admin' } }, actor: 'lp' });
  assert.equal(r.status, 403);
  const d = await call('DELETE', `ws/${ws}/doc/workspace/settings`, { actor: 'ta' });
  assert.equal(d.status, 403);
});

test('invites: validate, store, count seats, remove', async () => {
  const ws = await newWs();
  assert.equal((await call('POST', `workspaces/${ws}/admin/invites`, { email: 'not-an-email', role: 'editor', actor: 'ta' })).status, 400);
  const a = await call('POST', `workspaces/${ws}/admin/invites`, { email: 'Jordan.Lee@northwind.example', role: 'viewer', actor: 'ta' });
  assert.equal(a.status, 200);
  const inv = a.body.settings.invites[0];
  assert.equal(inv.email, 'jordan.lee@northwind.example');
  assert.equal(a.body.seats.viewer, 1);
  assert.equal((await call('POST', `workspaces/${ws}/admin/invites`, { email: 'jordan.lee@northwind.example', role: 'editor', actor: 'ta' })).status, 409);
  assert.equal((await call('POST', `workspaces/${ws}/admin/invites`, { email: 'x@northwind.example', role: 'editor', actor: 'ar' })).status, 403);
  const d = await call('DELETE', `workspaces/${ws}/admin/invites/${inv.id}`, { actor: 'ta' });
  assert.equal(d.status, 200);
  assert.equal(d.body.settings.invites.length, 0);
});

test('holidays: add/remove custom days and work/restore a federal one, in the calendar doc the engine reads', async () => {
  const ws = await newWs();
  const eng = require(path.join(API, 'shared/pmoflow-engine.js'));
  const calOf = async () => ((await call('GET', `ws/${ws}/state`)).body.docs.calendar.find(d => d.id === 'workspace') || {}).data;
  assert.equal((await call('POST', `workspaces/${ws}/admin/holidays`, { date: '2026-02-30', name: 'Bad', actor: 'ta' })).status, 400);
  assert.equal((await call('POST', `workspaces/${ws}/admin/holidays`, { date: '2026-12-24', name: 'Christmas Eve', actor: 'lp' })).status, 403);
  const a = await call('POST', `workspaces/${ws}/admin/holidays`, { date: '2026-12-24', name: 'Christmas Eve', actor: 'ta' });
  assert.equal(a.status, 200);
  assert.deepEqual(a.body.calendar.holidays, [{ date: '2026-12-24', name: 'Christmas Eve' }]);
  assert.equal((await call('POST', `workspaces/${ws}/admin/holidays`, { date: '2026-12-24', actor: 'ta' })).status, 409);
  /* a federal holiday is already a day off */
  const xmas = eng.federalHolidays(2026).find(h => /Christmas/.test(h.name)).date;
  assert.equal((await call('POST', `workspaces/${ws}/admin/holidays`, { date: xmas, actor: 'ta' })).status, 409);
  /* the engine now skips the custom day */
  let docs = (await call('GET', `ws/${ws}/state`)).body.docs;
  assert.equal(eng.isHoliday('2026-12-24', docs), true);
  assert.ok(eng.holidays(docs, { fromYear: 2026, years: 1 }).some(h => h.date === '2026-12-24' && h.source === 'custom'));
  /* work a federal holiday, then restore it */
  const w = await call('DELETE', `workspaces/${ws}/admin/holidays/${xmas}`, { actor: 'ta' });
  assert.equal(w.status, 200);
  assert.ok((await calOf()).holidays.some(h => h.date === xmas && h.off === true));
  docs = (await call('GET', `ws/${ws}/state`)).body.docs;
  assert.equal(eng.isHoliday(xmas, docs), false);
  assert.equal((await call('POST', `workspaces/${ws}/admin/holidays`, { date: xmas, actor: 'ta' })).status, 200);
  assert.ok(!(await calOf()).holidays.some(h => h.date === xmas));
  /* remove the custom day */
  const d = await call('DELETE', `workspaces/${ws}/admin/holidays/2026-12-24`, { actor: 'ta' });
  assert.equal(d.status, 200);
  assert.deepEqual(d.body.calendar.holidays, []);
  assert.equal((await call('DELETE', `workspaces/${ws}/admin/holidays/2026-12-23`, { actor: 'ta' })).status, 404);
  const evs = (await call('GET', `ws/${ws}/events`, null, { ref: 'calendar:workspace' })).body.events;
  assert.ok(evs.some(e => /Christmas Eve/.test(e.summary)));
});

test('audit chain: deterministic, links verify, tampering detected', () => {
  const evs = [
    { at: '2026-01-01T10:00:00.000Z', actor: 'ta', action: 'create', ref: 'project:p1', summary: 'Created project' },
    { at: '2026-01-02T10:00:00.000Z', actor: 'mc', action: 'update', ref: 'process:x', summary: 'Edited step' },
    { at: '2026-01-03T10:00:00.000Z', actor: 'ps', action: 'update', ref: 'approval:a', summary: 'Approved' },
  ];
  const a = admin.chainEvents('wsx', evs), b = admin.chainEvents('wsx', evs);
  assert.deepEqual(a, b);
  assert.equal(a[0].prevHash, admin.genesis('wsx'));
  for (let i = 1; i < a.length; i++) assert.equal(a[i].prevHash, a[i - 1].hash);
  const want1 = crypto.createHash('sha256').update(admin.genesis('wsx') + '\n' + JSON.stringify([1, evs[0].at, 'ta', 'ta', 'create', 'project:p1', 'Created project'])).digest('hex');
  assert.equal(a[0].hash, want1);
  assert.equal(admin.verifyChain('wsx', a).ok, true);
  const edited = a.map(e => Object.assign({}, e)); edited[1].summary = 'Edited step (quietly changed)';
  const v = admin.verifyChain('wsx', edited);
  assert.equal(v.ok, false); assert.equal(v.firstBreak.seq, 2);
  const dropped = [a[0], a[2]];
  assert.equal(admin.verifyChain('wsx', dropped).ok, false);
  assert.equal(admin.verifyChain('other-ws', a).ok, false);
  /* anchors: a recorded head must still match */
  assert.equal(admin.verifyChain('wsx', a, [{ n: 2, hash: a[1].hash, v: 2 }]).ok, true);
  assert.equal(admin.verifyChain('wsx', a, [{ n: 2, hash: 'f'.repeat(64), v: 2 }]).ok, false);
  /* R12: checkpoints recorded before actor names were hashed (no v) are not compared */
  assert.equal(admin.verifyChain('wsx', a, [{ n: 2, hash: 'f'.repeat(64) }]).anchorsChecked, 0);
});

test('audit export over the history store: JSON, CSV, filters, anchor, verify a saved file', async () => {
  const ws = await newWs();
  await call('PUT', `ws/${ws}/doc/risk/rk-s5`, { data: { title: 'Vendor data late', status: 'open' }, actor: 'ta', summary: 'Logged risk' });
  await call('POST', `workspaces/${ws}/admin/holidays`, { date: '2026-12-31', name: 'Year-end shutdown', actor: 'ta' });
  const j = await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'json' });
  assert.equal(j.status, 200);
  assert.equal(j.body.verify.ok, true);
  assert.equal(j.body.entries.length, j.body.total);
  assert.ok(j.body.total >= 2);
  const last = j.body.entries[j.body.entries.length - 1];
  assert.match(last.summary, /Year-end shutdown/);
  assert.equal(last.actorName, 'Tom Alvarez');
  /* stable: a second export yields the same chain */
  const j2 = await call('GET', `workspaces/${ws}/admin/audit`, null, {});
  assert.equal(j2.body.verify.head, j.body.verify.head);
  /* filters */
  const f = await call('GET', `workspaces/${ws}/admin/audit`, null, { person: 'ta', item: 'risk' });
  assert.ok(f.body.filtered);
  assert.ok(f.body.entries.length >= 1 && f.body.entries.every(e => e.actor === 'ta'));
  /* CSV */
  const c = await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'csv' });
  assert.equal(c.status, 200);
  assert.match(c.body, /^seq,at,actor,actorName,action,ref,summary,prevHash,hash\r\n/);
  assert.match(c.body, /# Verify: Chain intact/);
  /* anchor then verify still ok */
  const an = await call('POST', `workspaces/${ws}/admin/audit/anchor`, { actor: 'ta' });
  assert.equal(an.status, 200);
  assert.equal(an.body.anchor.hash, j.body.verify.head);
  const j3 = await call('GET', `workspaces/${ws}/admin/audit`, null, {});
  assert.equal(j3.body.verify.ok, true);
  assert.equal(j3.body.verify.anchorsChecked, 1);
  /* verify a saved file (entries + signed head), then a tampered copy */
  assert.equal(j.body.head.count, j.body.total);
  assert.equal(j.body.head.hash, j.body.verify.head);
  assert.match(j.body.head.signature, /^[a-f0-9]{64}$/);
  assert.equal(f.body.head, null, 'a filtered export carries no signed head');
  assert.match(c.body, /\r\n# Signed head,\d+,[a-f0-9]{64},[a-f0-9]{64},(production|development) key\r\n$/);
  const good = await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries: j.body.entries, head: j.body.head });
  assert.equal(good.body.verify.ok, true, good.body.verify.summary);
  assert.equal(good.body.verify.signed, true);
  const bad = j.body.entries.map(e => Object.assign({}, e)); bad[0].actor = 'lp';
  const vb = await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries: bad, head: j.body.head });
  assert.equal(vb.body.verify.ok, false);
  assert.equal(vb.body.verify.firstBreak.seq, 1);
});

/* R11 §1: the three break tests from the PMO expert's review (expert-pmo.md, "The audit chain recomputes") */
test('audit break tests: deleted tail, re-hashed forgery, edited entry, missing head, filtered file', async () => {
  const ws = await newWs();
  for (let i = 0; i < 3; i++) await call('PUT', `ws/${ws}/doc/risk/rk-b${i}`, { data: { title: 'Risk ' + i, status: 'open' }, actor: 'ta', summary: 'Logged risk ' + i });
  const j = (await call('GET', `workspaces/${ws}/admin/audit`, null, {})).body;
  const verify = async (entries, head, extra) => (await call('POST', `workspaces/${ws}/admin/audit/verify`, Object.assign({ entries, head }, extra || {}))).body.verify;
  assert.equal((await verify(j.entries, j.head)).ok, true);
  /* 1. delete the last entry and keep the head: count mismatch */
  const cut = j.entries.slice(0, -1);
  let v = await verify(cut, j.head);
  assert.equal(v.ok, false); assert.match(v.summary, /removed from the end/);
  /* 1b. delete the last entry and edit the head to match: signature fails */
  v = await verify(cut, Object.assign({}, j.head, { count: cut.length, hash: cut[cut.length - 1].hash }));
  assert.equal(v.ok, false); assert.match(v.summary, /signature does not match/);
  /* 2. re-hashed forgery: change an entry, recompute every fingerprint and the head hash (all public), keep the signature */
  const forged = j.entries.map(e => ({ at: e.at, actor: e.actor, action: e.action, ref: e.ref, summary: e.summary }));
  forged[1].summary = 'Nothing to see here';
  const rechained = admin.chainEvents(ws, forged);
  v = await verify(rechained, Object.assign({}, j.head, { hash: rechained[rechained.length - 1].hash }));
  assert.equal(v.ok, false); assert.match(v.summary, /signature does not match/);
  /* 2b. ...and with a signature made with a guessed key */
  const guess = crypto.createHmac('sha256', 'guess').update(`pmoflow-audit-head|v1|${ws}|${rechained.length}|${rechained[rechained.length - 1].hash}`).digest('hex');
  v = await verify(rechained, { count: rechained.length, hash: rechained[rechained.length - 1].hash, signature: guess });
  assert.equal(v.ok, false);
  /* 3. an edited entry */
  const edited = j.entries.map(e => Object.assign({}, e)); edited[2].summary += ' (changed)';
  v = await verify(edited, j.head);
  assert.equal(v.ok, false); assert.equal(v.firstBreak.seq, 3); assert.match(v.summary, /changed after it was recorded/);
  /* no head (an R10-style file) can't be confirmed complete; a filtered file can't be checked */
  v = await verify(j.entries, null);
  assert.equal(v.ok, false); assert.match(v.summary, /no signed head/);
  v = await verify(j.entries, j.head, { filtered: true });
  assert.equal(v.ok, false); assert.match(v.summary, /filtered/);
  /* the head is bound to its workspace: another workspace can't vouch for it */
  const ws2 = await newWs();
  const other = (await call('POST', `workspaces/${ws2}/admin/audit/verify`, { entries: j.entries, head: j.head })).body.verify;
  assert.equal(other.ok, false);
  /* a server checkpoint beyond a saved file's end doesn't fail an older, honest file */
  await call('POST', `workspaces/${ws}/admin/audit/anchor`, { actor: 'ta' });
  await call('PUT', `ws/${ws}/doc/risk/rk-b9`, { data: { title: 'Later', status: 'open' }, actor: 'ta', summary: 'Later risk' });
  await call('POST', `workspaces/${ws}/admin/audit/anchor`, { actor: 'ta' });
  assert.equal((await verify(j.entries, j.head)).ok, true);
  /* the live view: history shorter than a recorded checkpoint is reported as broken */
  const live = (await call('GET', `workspaces/${ws}/admin/audit`, null, {})).body;
  assert.equal(live.verify.ok, true); assert.equal(live.verify.anchorsChecked, 2);
  assert.ok(!JSON.stringify(live).includes(process.env.PMOFLOW_AUDIT_KEY || '\u0000never'), 'the key is never returned');
  const short = admin.verifyChain(ws, live.entries.slice(0, -1), live.anchors, {});
  assert.equal(short.ok, false); assert.match(short.summary, /only \d+ remain/);
});

test('audit key: app setting wins, else derived from the storage connection, never exposed', () => {
  const saved = { k: process.env.PMOFLOW_AUDIT_KEY, c: process.env.EMCEE_STORAGE_CONNECTION };
  try {
    process.env.PMOFLOW_AUDIT_KEY = 'unit-test-audit-key-0123456789';
    assert.equal(admin.auditKeySource(), 'app-setting');
    const a = admin.signHead('wsk', 3, 'a'.repeat(64));
    process.env.PMOFLOW_AUDIT_KEY = 'another-unit-test-key-abcdefghij';
    assert.notEqual(admin.signHead('wsk', 3, 'a'.repeat(64)), a, 'the signature depends on the key');
    delete process.env.PMOFLOW_AUDIT_KEY;
    process.env.EMCEE_STORAGE_CONNECTION = 'AccountName=unit;AccountKey=dW5pdA==';
    assert.equal(admin.auditKeySource(), 'derived');
    const d = admin.signHead('wsk', 3, 'a'.repeat(64));
    assert.equal(admin.signHead('wsk', 3, 'a'.repeat(64)), d, 'stable for the same connection');
    assert.notEqual(admin.signHead('wsk2', 3, 'a'.repeat(64)), d, 'keyed per workspace');
    assert.notEqual(admin.signHead('wsk', 4, 'a'.repeat(64)), d, 'covers the count');
    /* in Azure, no fallback: without the app setting, signing is refused */
    process.env.WEBSITE_SITE_NAME = 'unit-test-site';
    assert.equal(admin.auditKeySource(), 'missing');
    assert.throws(() => admin.signHead('wsk', 3, 'a'.repeat(64)), e => e.status === 503 && !/AccountKey|dW5pdA/.test(e.message));
    process.env.PMOFLOW_AUDIT_KEY = 'unit-test-audit-key-0123456789';
    assert.equal(admin.auditKeySource(), 'app-setting');
    delete process.env.WEBSITE_SITE_NAME;
  } finally {
    delete process.env.WEBSITE_SITE_NAME;
    if (saved.k === undefined) delete process.env.PMOFLOW_AUDIT_KEY; else process.env.PMOFLOW_AUDIT_KEY = saved.k;
    if (saved.c === undefined) delete process.env.EMCEE_STORAGE_CONNECTION; else process.env.EMCEE_STORAGE_CONNECTION = saved.c;
  }
});

/* R11 §2: sandbox limits and the returning-visitor cookie (through the route module, so Set-Cookie is visible) */
async function createVia(ip, cookie, host) {
  let res = null;
  const req = { headers: Object.assign({ 'x-forwarded-for': ip, host: host || 'www.necogoode.com' }, cookie ? { cookie } : {}), query: {} };
  const send = (status, body, headers) => { res = { status, body, headers: headers || {} }; };
  const fail = (status, error) => { res = { status, body: { error } }; };
  const handled = await admin.handle({ method: 'POST', seg: ['workspaces'], body: {}, req, store, send, fail,
    clientIpHash: r => require(path.join(API, 'pmoflow/index.js'))._internal.clientIpHash(r), dayInput: () => ({}), clientToday: (d, t) => t });
  assert.equal(handled, true);
  return res;
}
const hashOf = ip => fn._internal.clientIpHash({ headers: { 'x-forwarded-for': ip } });
const testIp = () => `198.51.100.${200 + Math.floor(Math.random() * 50)}-${rnd()}`;

test('sandbox: new visitor gets a 30-day HttpOnly SameSite=Lax cookie; a returning visitor keeps their sandbox', async () => {
  const ip = testIp();
  const r = await createVia(ip);
  assert.equal(r.status, 201);
  created.push([r.body.id, hashOf(ip)]);
  const ck = r.headers['Set-Cookie'];
  assert.match(ck, new RegExp(`^pmoflow_ws=${r.body.id}; `));
  for (const part of ['Max-Age=2592000', 'Path=/api/pmoflow', 'HttpOnly', 'SameSite=Lax', 'Secure']) assert.ok(ck.includes(part), part);
  /* returning with the cookie: same sandbox, not counted, cookie never outlives the sandbox */
  const back = await createVia(ip, `other=1; pmoflow_ws=${r.body.id}`);
  assert.equal(back.status, 200);
  assert.deepEqual(back.body, { id: r.body.id, returning: true });
  const age = Number(/Max-Age=(\d+)/.exec(back.headers['Set-Cookie'])[1]);
  assert.ok(age <= 2592000 && age > 2592000 - 120);
  /* a cookie for an unknown or malformed sandbox starts a new one */
  const fresh = await createVia(ip, 'pmoflow_ws=zzzzzzzzzzzzzzzzzzzz');
  assert.equal(fresh.status, 201); assert.notEqual(fresh.body.id, r.body.id);
  created.push([fresh.body.id, hashOf(ip)]);
  const junk = await createVia(ip, 'pmoflow_ws=../../x');
  assert.equal(junk.status, 201);
  created.push([junk.body.id, hashOf(ip)]);
  /* local plain-http dev server: no Secure flag, so the cookie works on http://localhost */
  const local = await createVia(ip, null, 'localhost:8904');
  assert.ok(!/Secure/.test(local.headers['Set-Cookie']));
  created.push([local.body.id, hashOf(ip)]);
  /* GET is not allowed */
  let res = null;
  await admin.handle({ method: 'GET', seg: ['workspaces'], body: {}, req: { headers: {} }, store, send: () => {}, fail: (s) => { res = s; } });
  assert.equal(res, 405);
});

test('sandbox: burst limit of 10 per network in 10 minutes, with one plain message', async () => {
  const ip = testIp();
  for (let i = 0; i < store.BURST_MAX; i++) {
    const r = await createVia(ip);
    assert.equal(r.status, 201, 'create ' + (i + 1));
    created.push([r.body.id, hashOf(ip)]);
  }
  const r = await createVia(ip);
  assert.equal(r.status, 429);
  /* R12 #12: one message, one true time (the burst just happened, so the wait is the full 10 minutes) */
  assert.deepEqual(r.body, { error: 'This network has started a lot of demos recently. You can start another in 10 minutes, or book a guided demo.' });
  assert.equal((r.body.error.match(/\d+ minutes?|tomorrow|a minute/g) || []).length, 1, 'exactly one time in the message');
  assert.equal(store.LIMIT_MSG.burst(1), 'This network has started a lot of demos recently. You can start another in 1 minute, or book a guided demo.');
  assert.equal(store.BURST_MAX, 10); assert.equal(store.BURST_WINDOW_MS, 600000);
  /* a returning visitor is not blocked by the limit */
  const back = await createVia(ip, 'pmoflow_ws=' + created[created.length - 1][0]);
  assert.equal(back.status, 200);
  /* another network is unaffected */
  const other = testIp();
  const o = await createVia(other);
  assert.equal(o.status, 201); created.push([o.body.id, hashOf(other)]);
});

test('sandbox: daily cap of 50 per network, with one plain message', { skip: store._backend() !== 'memory' && 'creates 50 sandboxes: in-memory backend only' }, async () => {
  assert.equal(store.CREATES_PER_DAY, 50);
  const ip = testIp(), hash = hashOf(ip);
  /* step the clock 11 minutes after every 10 sandboxes, inside one UTC day, so only the daily cap can refuse */
  const realNow = Date.now;
  const base = Date.parse(new Date().toISOString().slice(0, 10) + 'T00:05:00Z');
  let n = 0;
  Date.now = () => base + Math.floor(n / 10) * 11 * 60000;
  try {
    for (; n < 50; n++) {
      const r = await createVia(ip);
      assert.equal(r.status, 201, 'create ' + (n + 1));
      created.push([r.body.id, hash]);
    }
    const r = await createVia(ip);
    assert.equal(r.status, 429);
    assert.deepEqual(r.body, { error: 'This network has started a lot of demos today. You can start another tomorrow, or book a guided demo.' });
  } finally { Date.now = realNow; }
});

/* ---------- R12 H4 (CONSOLIDATED-R11 #2): every audit attack from expert-pmo.md, on JSON and CSV, plus the new ones ---------- */
async function auditWs() {
  const ws = await newWs();
  for (let i = 0; i < 4; i++) await call('PUT', `ws/${ws}/doc/risk/rk-r12${i}`, { data: { title: 'Risk ' + i, status: 'open' }, actor: i % 2 ? 'mc' : 'ta', summary: 'Logged risk ' + i });
  /* an external identity, the way sync records it */
  await store.appendEvent(ws, { actor: 'Jira: jane@contoso.example', action: 'sync', ref: 'workItem:W11', summary: 'From Jira VOM-11: work item status Not started → Done' });
  /* summaries that need CSV escaping and formula protection must round-trip exactly */
  await store.appendEvent(ws, { actor: 'ta', action: 'update', ref: 'risk:rk-x', summary: '=HYPERLINK("x"), "quoted", line\nbreak' });
  await store.appendEvent(ws, { actor: 'ta', action: 'update', ref: 'risk:rk-y', summary: "'=already quoted" });
  const j = (await call('GET', `workspaces/${ws}/admin/audit`, null, {})).body;
  const csv = (await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'csv' })).body;
  return { ws, j, csv };
}
const vJson = async (ws, entries, head) => (await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries, head })).body.verify;
const vCsv = async (ws, csv) => (await call('POST', `workspaces/${ws}/admin/audit/verify`, { csv })).body.verify;
/* CSV built from (possibly tampered) entries and head, in the exact export format */
const csvOf = (entries, head, key) => admin.toCSV(entries, { summary: 'x', head: '', at: '' }, head, key || 'development key');

test('R12 audit: actor id and actor name are inside the hash', async () => {
  const { ws, j } = await auditWs();
  assert.equal((await vJson(ws, j.entries, j.head)).ok, true);
  const tom = j.entries.findIndex(e => e.actor === 'ta');
  assert.equal(j.entries[tom].actorName, 'Tom Alvarez');
  /* the expert's attack: edit actorName only */
  const named = j.entries.map(e => Object.assign({}, e)); named[tom].actorName = 'Rosa Diaz';
  let v = await vJson(ws, named, j.head);
  assert.equal(v.ok, false, 'an edited actorName fails'); assert.equal(v.firstBreak.seq, tom + 1); assert.match(v.summary, /changed after it was recorded/);
  /* edit the actor id only */
  const id = j.entries.map(e => Object.assign({}, e)); id[tom].actor = 'rd';
  assert.equal((await vJson(ws, id, j.head)).ok, false, 'an edited actor id fails');
  /* the external identity is the recorded actor and name */
  const ext = j.entries.find(e => e.action === 'sync');
  assert.equal(ext.actor, 'Jira: jane@contoso.example'); assert.equal(ext.actorName, 'Jira: jane@contoso.example');
  const ext2 = j.entries.map(e => Object.assign({}, e)); ext2[ext.seq - 1].actorName = 'Tom Alvarez';
  assert.equal((await vJson(ws, ext2, j.head)).ok, false, 'relabelling a Jira change as Tom fails');
  /* re-hash after the name edit, keep the head: the signature fails */
  const re = admin.chainEvents(ws, named.map(e => ({ at: e.at, actor: e.actor, actorName: e.actorName, action: e.action, ref: e.ref, summary: e.summary })));
  v = await vJson(ws, re, Object.assign({}, j.head, { hash: re[re.length - 1].hash }));
  assert.equal(v.ok, false); assert.match(v.summary, /signature does not match/);
  /* the algorithm string says what is hashed */
  assert.match(j.algorithm, /actor, actorName, action/);
});

test('R12 audit: a CSV export is verifiable in the app (head and count in a footer row)', async () => {
  const { ws, j, csv } = await auditWs();
  const lines = csv.trimEnd().split('\r\n');
  const foot = lines[lines.length - 1].split(',');
  assert.equal(foot[0], '# Signed head');
  assert.equal(Number(foot[1]), j.total, 'footer carries the count');
  assert.equal(foot[2], j.head.hash, 'footer carries the head');
  assert.equal(foot[3], j.head.signature);
  /* round trip: parsing gives back exactly the exported entries */
  const parsed = admin.fromCSV(csv, { seeded: j.entries.filter(e => e.seeded).map(e => e.seq) });
  assert.deepEqual(parsed.entries, j.entries.map(e => Object.assign({}, e, { seq: e.seq })));
  assert.match(csv, /"'=HYPERLINK\(""x""\), ""quoted"", line\nbreak"/, 'formula protection in the file');
  assert.match(csv, /,''=already quoted,/);
  let v = await vCsv(ws, csv);
  assert.equal(v.ok, true, v.summary); assert.equal(v.signed, true); assert.equal(v.format, 'csv');
  assert.equal((await vCsv(ws, '﻿' + csv)).ok, true, 'the byte-order mark the app adds is fine');
  /* every attack from the expert's report, on the CSV */
  const E = () => parsed.entries.map(e => Object.assign({}, e));
  /* 1. edit an entry */
  let t = E(); t[2].summary += ' (changed)';
  v = await vCsv(ws, csvOf(t, j.head)); assert.equal(v.ok, false); assert.equal(v.firstBreak.seq, 3);
  /* 1b. edit by hand in the text */
  v = await vCsv(ws, csv.replace('Logged risk 1', 'Logged risk 9')); assert.equal(v.ok, false);
  /* 2. edit actorName */
  t = E(); t[0].actorName = 'Someone else';
  v = await vCsv(ws, csvOf(t, j.head)); assert.equal(v.ok, false); assert.equal(v.firstBreak.seq, 1);
  /* 3. re-hash everything after an edit, keep the signature */
  t = E(); t[1].summary = 'Nothing to see here';
  let re = admin.chainEvents(ws, t);
  v = await vCsv(ws, csvOf(re, Object.assign({}, j.head, { hash: re[re.length - 1].hash })));
  assert.equal(v.ok, false); assert.match(v.summary, /signature does not match/);
  /* 4. delete the tail, keep the head */
  v = await vCsv(ws, csvOf(E().slice(0, -1), j.head)); assert.equal(v.ok, false); assert.match(v.summary, /removed from the end/);
  /* 4b. delete the tail and fix the head's count and hash */
  t = E().slice(0, -1);
  v = await vCsv(ws, csvOf(t, Object.assign({}, j.head, { count: t.length, hash: t[t.length - 1].hash }))); assert.equal(v.ok, false); assert.match(v.summary, /signature does not match/);
  /* 5. delete a middle entry and re-hash */
  t = E(); t.splice(2, 1); re = admin.chainEvents(ws, t);
  v = await vCsv(ws, csvOf(re, { count: re.length, hash: re[re.length - 1].hash, signature: j.head.signature })); assert.equal(v.ok, false);
  /* 5b. delete a middle entry without re-hashing */
  t = E(); t.splice(2, 1);
  v = await vCsv(ws, csvOf(t, j.head)); assert.equal(v.ok, false);
  /* 6. remove the head row */
  v = await vCsv(ws, csv.replace(/# Signed head,[^\r\n]*\r\n$/, '')); assert.equal(v.ok, false); assert.match(v.summary, /no signed head/);
  /* 7. a cut row, a foreign file, a filtered export, another workspace */
  v = await vCsv(ws, csv.replace(/\r\n2,[^\r\n]*/, '\r\n2,cut')); assert.equal(v.ok, false); assert.match(v.summary, /cells instead of/);
  v = await vCsv(ws, 'name,amount\r\nx,1\r\n'); assert.equal(v.ok, false); assert.match(v.summary, /isn’t a PMOFlow history export/);
  const filtered = (await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'csv', person: 'ta' })).body;
  assert.match(filtered, /\r\n# Filtered export,\d+,,,/);
  v = await vCsv(ws, filtered); assert.equal(v.ok, false); assert.match(v.summary, /filtered/);
  const ws2 = await newWs();
  assert.equal((await vCsv(ws2, csv)).ok, false, 'another workspace cannot vouch for it');
  /* JSON: the same attacks still fail (R11 suite) and the honest file passes */
  assert.equal((await vJson(ws, j.entries, j.head)).ok, true);
});

test('R12 audit: the key source reads "production key" only when PMOFLOW_AUDIT_KEY is set', async () => {
  const saved = process.env.PMOFLOW_AUDIT_KEY;
  try {
    delete process.env.PMOFLOW_AUDIT_KEY;
    const ws = await newWs();
    await call('PUT', `ws/${ws}/doc/risk/rk-k`, { data: { title: 'K', status: 'open' }, actor: 'ta', summary: 'Logged risk K' });
    let j = (await call('GET', `workspaces/${ws}/admin/audit`, null, {})).body;
    assert.equal(j.keySource, 'development key');
    let csv = (await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'csv' })).body;
    assert.match(csv, /,development key\r\n$/);
    assert.equal((await vCsv(ws, csv)).keySource, 'development key');
    process.env.PMOFLOW_AUDIT_KEY = 'unit-test-production-audit-key-0123';
    assert.equal(admin.keyLabel(), 'production key');
    j = (await call('GET', `workspaces/${ws}/admin/audit`, null, {})).body;
    assert.equal(j.keySource, 'production key');
    csv = (await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'csv' })).body;
    assert.match(csv, /,production key\r\n$/);
    const v = await vCsv(ws, csv);
    assert.equal(v.ok, true); assert.equal(v.keySource, 'production key'); assert.equal(v.fileKeySource, 'production key');
    assert.ok(!csv.includes('unit-test-production-audit-key') && !JSON.stringify(j).includes('unit-test-production-audit-key'), 'the key itself never appears');
    /* a file signed with the development key does not verify under the production key */
    process.env.PMOFLOW_AUDIT_KEY = 'a-different-production-key-456789';
    assert.equal((await vCsv(ws, csv)).ok, false);
  } finally {
    if (saved === undefined) delete process.env.PMOFLOW_AUDIT_KEY; else process.env.PMOFLOW_AUDIT_KEY = saved;
  }
});

test('R12 sandbox: the burst message names the real wait, and Retry-After agrees', async () => {
  const ip = testIp();
  const realNow = Date.now;
  const t0 = realNow();
  let off = 0;
  Date.now = () => t0 + off;
  try {
    for (let i = 0; i < store.BURST_MAX; i++) { const r = await createVia(ip); assert.equal(r.status, 201); created.push([r.body.id, hashOf(ip)]); }
    off = 4 * 60000 + 5000;            /* 4 minutes later: the oldest leaves the window in 5 min 55 s */
    const r = await createVia(ip);
    assert.equal(r.status, 429);
    assert.match(r.body.error, /You can start another in 6 minutes, or book a guided demo\.$/);
    assert.equal(Number((r.headers || {})['Retry-After']), 355);
    off = 10 * 60000 + 1000;           /* after the window: allowed again */
    const ok2 = await createVia(ip);
    assert.equal(ok2.status, 201); created.push([ok2.body.id, hashOf(ip)]);
  } finally { Date.now = realNow; }
});

/* R13 K4 (Jordan, R12 mismatch 8): "CSV verify mentions the development key; JSON verify doesn't". Both formats state the
   key source the same way, from what the server checked the signature with, not from a label the file carries. */
test('R13 audit: JSON and CSV verify messages show the key source the same way', async () => {
  const { ws, j, csv } = await auditWs();
  const vj = await vJson(ws, j.entries, j.head);
  const vc = await vCsv(ws, csv);
  assert.equal(vj.ok, true, vj.summary); assert.equal(vc.ok, true, vc.summary);
  assert.match(vj.keyNote, /^Signed with the (development|production) key\.$/, 'JSON verify states the key source');
  assert.equal(vc.keyNote, vj.keyNote, 'CSV verify states it the same way');
  assert.equal(vj.keyNote, `Signed with the ${admin.keyLabel()}.`);
  /* a CSV whose footer claims another key source does not change what the check says */
  const relabelled = csv.replace(/,(development|production) key\r\n$/, ',production key\r\n');
  assert.equal((await vCsv(ws, relabelled)).keyNote, vj.keyNote);
  /* a broken file makes no claim about its key */
  const bad = j.entries.map(e => Object.assign({}, e)); bad[0].summary += ' (changed)';
  assert.equal((await vJson(ws, bad, j.head)).keyNote, '');
  assert.equal((await vCsv(ws, 'name,amount\r\nx,1\r\n')).keyNote || '', '');
});

/* R13 K4 #1 (Karen, BPM expert): departments are workspace data. Admin keeps them through every settings write, shows them in
   GET admin, and invites name a department. Writes go through K1's POST /ws/:ws/departments. */
test('R13 departments: admin writes keep settings.departments; GET admin lists them', async () => {
  const ws = await newWs();
  const add = await call('POST', `ws/${ws}/departments`, { op: { kind: 'add', name: 'Credit', approvers: ['ar'] }, actor: 'ta' });
  assert.equal(add.status, 200, JSON.stringify(add.body));
  const names = r => r.body.departments.map(d => d.name);
  let g = await call('GET', `workspaces/${ws}/admin`);
  assert.ok(Array.isArray(g.body.departments), 'GET admin carries the department list');
  assert.ok(names(g).includes('Credit') && names(g).includes('Treasury'));
  const credit = g.body.departments.find(d => d.name === 'Credit');
  /* R14 rule 1 (Karen): a new department's first approver is immediate, stamped with server time (future work only) */
  assert.ok(!g.body.pendingDepartments.length, 'nothing waits');
  const setNow = (await call('GET', `ws/${ws}/state`)).body.docs.workspace.find(d => d.id === 'settings').data;
  assert.ok(isFinite(Date.parse(setNow.departments.find(d => d.name === 'Credit').approverSince.ar)), 'approverSince recorded');
  assert.deepEqual(credit.approvers, ['ar']); assert.deepEqual(credit.approverNames, ['Ana Ruiz']);
  /* a role change, an invite, an export checkpoint: none of them wipe the departments */
  assert.equal((await setRole(ws, 'ps', 'approver', 'ta')).status, 200);
  assert.equal((await call('POST', `workspaces/${ws}/admin/invites`, { email: 'kim@northwind.example', role: 'viewer', actor: 'ta' })).status, 200);
  await call('POST', `workspaces/${ws}/admin/audit/anchor`, { actor: 'ta' });
  const st = (await call('GET', `ws/${ws}/state`)).body.docs;
  const set = st.workspace.find(d => d.id === 'settings').data;
  assert.ok(set.departments.some(d => d.name === 'Credit'), 'departments survive admin writes');
  assert.equal(set.roles.ps, 'approver');
  g = await call('GET', `workspaces/${ws}/admin`);
  assert.ok(names(g).includes('Credit'));
  /* each person row says which department they are in */
  assert.equal(g.body.people.find(p => p.id === 'lp').department, 'Treasury');
});

test('R13 departments: an invite names a department (optional), checked against the list', async () => {
  const ws = await newWs();
  await call('POST', `ws/${ws}/departments`, { op: { kind: 'add', name: 'Credit' }, actor: 'ta' });
  const g = await call('GET', `workspaces/${ws}/admin`);
  const credit = g.body.departments.find(d => d.name === 'Credit');
  let r = await call('POST', `workspaces/${ws}/admin/invites`, { email: 'sam.wu@northwind.example', role: 'approver', departmentId: credit.id, actor: 'ta' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  const inv = r.body.settings.invites.find(i => i.email === 'sam.wu@northwind.example');
  assert.equal(inv.departmentId, credit.id); assert.equal(inv.department, 'Credit');
  r = await call('POST', `workspaces/${ws}/admin/invites`, { email: 'x@northwind.example', role: 'viewer', departmentId: 'dept-nope', actor: 'ta' });
  assert.equal(r.status, 400); assert.match(r.body.error, /department/i);
  r = await call('POST', `workspaces/${ws}/admin/invites`, { email: 'y@northwind.example', role: 'viewer', actor: 'ta' });
  assert.equal(r.status, 200, 'no department is fine');
  assert.equal(r.body.settings.invites.find(i => i.email === 'y@northwind.example').departmentId, null);
  const evs = (await call('GET', `ws/${ws}/events`)).body.events;
  assert.ok(evs.some(e => /Invited sam\.wu@northwind\.example as Approver in Credit/.test(e.summary)));
  /* renaming the department shows the new name on the invite */
  await call('POST', `ws/${ws}/departments`, { op: { kind: 'rename', id: credit.id, name: 'Credit and Collections' }, actor: 'ta' });
  const g2 = await call('GET', `workspaces/${ws}/admin`);
  assert.equal(g2.body.settings.invites.find(i => i.email === 'sam.wu@northwind.example').department, 'Credit and Collections');
});

/* ---------- R14 L4 #2: the sponsor changes only through an Admin (never the PM, never self-appointed) ---------- */
const PRJ14 = 'vendor-modernization';
test('R14 sponsor: only an Admin who is not the project manager sets the sponsor; the PM can never be or pick the sponsor', async () => {
  const ws = await newWs();
  const st = (await call('GET', `ws/${ws}/state`)).body.docs;
  const prj = st.project.find(d => d.id === PRJ14).data;
  assert.equal(prj.owner, 'ta');
  /* R17 P5: the seed stores Maya as the sponsor; she hands it back (the current sponsor may), so the rules below start
     from a project with no sponsor */
  assert.equal(prj.sponsor, 'mc');
  let r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: null, actor: 'mc' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  /* the PM is an Admin by default, but still can't pick the sponsor */
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: 'mc', actor: 'ta' });
  assert.equal(r.status, 403); assert.match(r.body.error, /project manager/i);
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: 'ta', actor: 'ta' });
  assert.equal(r.status, 403);
  /* an Editor can't */
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: 'mc', actor: 'lp' });
  assert.equal(r.status, 403); assert.match(r.body.error, /Admin/);
  /* an Admin can't make the PM the sponsor, nor appoint themselves */
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: 'ta', actor: 'mc' });
  assert.equal(r.status, 400); assert.match(r.body.error, /project manager/i);
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: 'mc', actor: 'mc' });
  assert.equal(r.status, 403); assert.match(r.body.error, /another Admin/i);
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: 'nobody-here', actor: 'mc' });
  assert.equal(r.status, 400);
  /* an Admin (not the PM) sets it; the history sentence is server-written */
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: 'do', actor: 'mc', summary: 'Fixed typo' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  const after = (await call('GET', `ws/${ws}/state`)).body.docs.project.find(d => d.id === PRJ14).data;
  assert.equal(after.sponsor, 'do');
  assert.equal(after.target, prj.target, 'nothing else changed');
  const ev = (await call('GET', `ws/${ws}/events`, null, { limit: '20' })).body.events.find(e => e.action === 'sponsor');
  assert.ok(ev, 'a sponsor event');
  assert.match(ev.summary, /sponsor of .*: .* → Dave Ortiz/);
  assert.ok(!/Fixed typo/.test(ev.summary), 'the client cannot write the sentence');
  /* GET admin lists each project's PM, explicit sponsor and the effective sponsor */
  const v = (await call('GET', `workspaces/${ws}/admin`)).body;
  const row = v.projects.find(p => p.id === PRJ14);
  assert.equal(row.owner, 'ta'); assert.equal(row.sponsor, 'do'); assert.equal(row.effective, 'do'); assert.equal(row.sponsorName, 'Dave Ortiz');
  /* the current sponsor may hand it over; the helper the doc API uses says the same */
  assert.equal(admin.sponsorError((await call('GET', `ws/${ws}/state`)).body.docs, 'do', after, 'nb'), null);
  assert.match(admin.sponsorError((await call('GET', `ws/${ws}/state`)).body.docs, 'ta', after, 'ta'), /project manager/i);
  assert.match(admin.sponsorError((await call('GET', `ws/${ws}/state`)).body.docs, 'lp', after, 'nb'), /Admin/);
  /* clearing goes back to the default approver */
  r = await call('PUT', `workspaces/${ws}/admin/sponsor/${PRJ14}`, { sponsor: null, actor: 'mc' });
  assert.equal(r.status, 200);
  const v2 = (await call('GET', `workspaces/${ws}/admin`)).body.projects.find(p => p.id === PRJ14);
  assert.equal(v2.sponsor, null);
  assert.notEqual(v2.effective, 'ta', 'the default never falls back to the PM');
});

/* ---------- R14 L4 #2: the audit export verifies over server-written summaries; pre-R14 events still verify ---------- */
test('R14 audit: server-written summaries (with a quoted client note) and old client-written events verify in JSON and CSV', async () => {
  const ws = await newWs();
  /* pre-R14 events: the client wrote the whole sentence (kept as stored) */
  await store.appendEvent(ws, { actor: 'ta', action: 'update', ref: 'workItem:W7', summary: 'Fixed typo', at: '2026-11-10T15:00:00.000Z' });
  await store.appendEvent(ws, { actor: 'dk', action: 'update', ref: 'workItem:W8', summary: 'Viewed', at: '2026-11-10T15:01:00.000Z' });
  const st = (await call('GET', `ws/${ws}/state`)).body.docs;
  const w = st.workItem.find(d => d.id === 'W12').data;
  /* R14: the server writes the sentence from the diff; the client's text survives only as a quoted note, with quotes,
     commas and a line break that must round-trip through CSV */
  const put = await call('PUT', `ws/${ws}/doc/workItem/W12`, { actor: w.owner, summary: 'Comment added, "nothing" to see\nhere', data: Object.assign({}, w, { title: w.title + ' (v2)' }) });
  assert.equal(put.status, 200, JSON.stringify(put.body));
  const j = (await call('GET', `workspaces/${ws}/admin/audit`, null, {})).body;
  assert.equal(j.verify.ok, true, j.verify.summary);
  const mine = j.entries.filter(e => e.ref === 'workItem:W12' && !e.seeded).pop();   /* R17 P5: the seed also logs W12's creation */
  assert.match(mine.summary, /^Updated .*title .* → /, 'server-written sentence first');
  assert.match(mine.summary, /\(note: “Comment added, "nothing" to see\nhere”\)$/);
  assert.equal(mine.written, 'server', 'the export says who wrote the sentence');
  assert.equal(mine.note, 'Comment added, "nothing" to see\nhere');
  const old = j.entries.find(e => e.ref === 'workItem:W7');
  assert.equal(old.summary, 'Fixed typo', 'old events are exported as stored');
  assert.equal(old.written, 'client', 'old events say the client wrote them');
  /* the saved JSON verifies (written/note are labels, not part of the hash; changing them changes nothing) */
  let v = (await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries: j.entries, head: j.head })).body.verify;
  assert.equal(v.ok, true, v.summary);
  /* moving text between the server sentence and the note breaks the chain */
  const forged = j.entries.map(e => Object.assign({}, e));
  const fi = forged.findIndex(e => e.ref === 'workItem:W12' && !e.seeded);
  forged[fi].summary = 'Comment added';
  v = (await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries: forged, head: j.head })).body.verify;
  assert.equal(v.ok, false); assert.equal(v.firstBreak.seq, fi + 1);
  /* CSV round trip */
  const csv = (await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'csv' })).body;
  assert.match(csv, /^seq,at,actor,actorName,action,ref,summary,prevHash,hash\r\n/, 'the CSV columns stay the same, so old files still verify');
  v = (await call('POST', `workspaces/${ws}/admin/audit/verify`, { csv })).body.verify;
  assert.equal(v.ok, true, v.summary); assert.equal(v.signed, true);
  /* the chain helper used by export and verify agrees with the stored rows */
  assert.equal(admin.summaryParts('Updated task “X”: title “a” → “b” (note: “hi”)').note, 'hi');
  assert.equal(admin.summaryParts('Fixed typo').written, 'client');
  assert.equal(admin.summaryParts('Created risk “Vendor data late”').written, 'server');
});

/* ---------- R14 (Jordan re-test 1): department membership and approvers are a two-person, step-up change ---------- */
const SU = () => ({ method: 'simulated-mfa', at: new Date().toISOString() });
test('R14 departments: moving a person is proposed by one Admin and confirmed by another with the step-up check', async () => {
  const ws = await newWs();
  const pers = async id => (await call('GET', `ws/${ws}/state`)).body.docs.person.find(d => d.id === id).data;
  /* Maya proposes moving Ana into Compliance: nothing changes yet */
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'ar', id: 'dept-compliance' }, actor: 'mc', summary: 'Viewed' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.ok(r.body.pending && r.body.pending.status === 'pending', 'a pending change comes back');
  assert.equal((await pers('ar')).bu, 'Accounts Payable', 'Ana is not moved yet');
  assert.ok(!(await call('GET', `workspaces/${ws}/admin`)).body.departments.find(d => d.id === 'dept-compliance').people.some(p => p.id === 'ar'));
  const pid = r.body.pending.id;
  let g = (await call('GET', `workspaces/${ws}/admin`)).body;
  const pv = g.pendingDepartments.find(x => x.id === pid);
  assert.match(pv.text, /Move Ana Ruiz from Accounts Payable to Compliance/);
  assert.equal(pv.by, 'mc'); assert.deepEqual(pv.affected, ['ar']);
  /* the proposer can't confirm; an Editor can't; the person being moved can't (even as an Admin); no step-up, no change */
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'mc', stepUp: SU() });
  assert.equal(r.status, 403); assert.match(r.body.error, /second Admin/);
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'lp', stepUp: SU() });
  assert.equal(r.status, 403); assert.match(r.body.error, /Admin/);
  assert.equal((await setRole(ws, 'ar', 'admin', 'ta')).status, 200);
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'ar', stepUp: SU() });
  assert.equal(r.status, 403); assert.match(r.body.error, /being moved|their own/);
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'ta' });
  assert.equal(r.status, 403); assert.match(r.body.error, /extra sign-in check/);
  assert.equal((await pers('ar')).bu, 'Accounts Payable', 'still not moved');
  /* Tom confirms with the check: Ana moves, with the server's time on the membership */
  const t0 = Date.now();
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'ta', stepUp: SU(), summary: 'Fixed typo' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  const ar = await pers('ar');
  assert.equal(ar.bu, 'Compliance');
  assert.ok(Date.parse(ar.buSince) >= t0 - 1000 && Date.parse(ar.buSince) <= Date.now() + 1000, 'buSince is server time');
  g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.ok(!g.pendingDepartments.some(x => x.id === pid), 'no longer pending');
  /* the history sentences are server-written */
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '30' })).body.events;
  assert.ok(evs.some(e => e.actor === 'mc' && /^Proposed moving Ana Ruiz from Accounts Payable to Compliance \(waits for a second Admin\)$/.test(e.summary)), 'proposal recorded');
  assert.ok(evs.some(e => e.actor === 'ta' && /^Moved Ana Ruiz from Accounts Payable to Compliance \(proposed by Maya Chen, confirmed by Tom Alvarez with the extra sign-in check\)$/.test(e.summary)), 'confirmation recorded');
  assert.ok(!evs.some(e => /Viewed|Fixed typo/.test(e.summary)), 'client text is never the sentence');
  /* a confirmed change can't be confirmed twice */
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'ta', stepUp: SU() });
  assert.equal(r.status, 404);
});

test('R14 departments: approver changes wait for a second Admin; since is stamped per approver; cancel changes nothing', async () => {
  const ws = await newWs();
  const dept = async id => (await call('GET', `ws/${ws}/state`)).body.docs.workspace.find(d => d.id === 'settings');
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'approvers', id: 'dept-compliance', approvers: ['do', 'ar'] }, actor: 'mc' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  const pid = r.body.pending.id;
  assert.deepEqual(r.body.pending.affected, ['ar'], 'Ana is the one being given rights');
  let g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.deepEqual(g.departments.find(d => d.id === 'dept-compliance').approvers, ['do'], 'unchanged until confirmed');
  assert.match(g.pendingDepartments.find(x => x.id === pid).text, /Compliance approvers: add Ana Ruiz/);
  /* a second proposal for the same department while one waits is refused */
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'approvers', id: 'dept-compliance', approvers: ['ps'] }, actor: 'ta' });
  assert.equal(r.status, 409);
  const t0 = Date.now();
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'ta', stepUp: SU() });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  const set = (await dept()).data;
  const cd = set.departments.find(d => d.id === 'dept-compliance');
  assert.deepEqual(cd.approvers.slice().sort(), ['ar', 'do']);
  assert.ok(Date.parse(cd.approverSince.ar) >= t0 - 1000, 'the new approver carries server time');
  assert.ok(!cd.approverSince.do, 'an approver from before keeps no since (older than any part in flight)');
  /* a rename keeps each approver's since */
  assert.equal((await call('POST', `ws/${ws}/departments`, { op: { kind: 'rename', id: 'dept-compliance', name: 'Compliance and Risk' }, actor: 'mc' })).status, 200);
  const cd2 = (await dept()).data.departments.find(d => d.id === 'dept-compliance');
  assert.equal(cd2.name, 'Compliance and Risk'); assert.equal(cd2.approverSince.ar, cd.approverSince.ar, 'since survives a rename');
  /* cancel: the proposer withdraws; nothing changes */
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'lp', id: 'dept-it' }, actor: 'mc' });
  const p2 = r.body.pending.id;
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${p2}/cancel`, { actor: 'lp' });
  assert.equal(r.status, 403, 'an Editor cannot cancel');
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${p2}/cancel`, { actor: 'mc' });
  assert.equal(r.status, 200);
  const lp = (await call('GET', `ws/${ws}/state`)).body.docs.person.find(d => d.id === 'lp').data;
  assert.equal(lp.bu, 'Treasury'); assert.ok(!lp.buSince);
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '30' })).body.events;
  assert.ok(evs.some(e => /^Withdrew the proposal to move Leo Park from Treasury to IT$/.test(e.summary)));
});

test('R14 departments: no one-click bypass (generic person save, a lone Admin)', async () => {
  const ws = await newWs();
  const st = (await call('GET', `ws/${ws}/state`)).body.docs;
  const ar = st.person.find(d => d.id === 'ar').data;
  let r = await call('PUT', `ws/${ws}/doc/person/ar`, { actor: 'mc', data: Object.assign({}, ar, { bu: 'Compliance' }) });
  assert.equal(r.status, 409); assert.match(r.body.error, /Departments/);
  r = await call('PUT', `ws/${ws}/doc/person/ar`, { actor: 'mc', data: Object.assign({}, ar, { buSince: '2001-01-01T00:00:00.000Z' }) });
  assert.equal(r.status, 409, 'nobody backdates a membership');
  /* with Tom no longer an Admin, Maya is the only one: her proposal says it needs a second Admin */
  assert.equal((await setRole(ws, 'ta', 'editor', 'mc')).status, 200);
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'ar', id: 'dept-compliance' }, actor: 'mc' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.ok(!r.body.pending, 'a lone Admin is never stuck waiting');
  const ar2 = (await call('GET', `ws/${ws}/state`)).body.docs.person.find(d => d.id === 'ar').data;
  assert.equal(ar2.bu, 'Compliance'); assert.ok(isFinite(Date.parse(ar2.buSince)), 'stamped: applies to new work only');
  /* changing an existing department's approvers applies at once too, stamped */
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'approvers', id: 'dept-compliance', approvers: ['do', 'ar'] }, actor: 'mc' });
  assert.equal(r.status, 200); assert.ok(!r.body.pending);
  const cd = (await call('GET', `ws/${ws}/state`)).body.docs.workspace.find(d => d.id === 'settings').data.departments.find(d => d.id === 'dept-compliance');
  assert.deepEqual(cd.approvers.slice().sort(), ['ar', 'do']); assert.ok(isFinite(Date.parse(cd.approverSince.ar)));
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '20' })).body.events.map(e => e.summary);
  assert.ok(evs.includes('Moved Ana Ruiz from Accounts Payable to Compliance (no second Admin in this workspace; applies to new work only)'), evs.join(' | '));
  assert.ok(evs.includes('Changed Compliance approvers (add Ana Ruiz) (no second Admin in this workspace; applies to new work only)'), evs.join(' | '));
});

test('R14 departments rule 1: naming the first approver of a department with none is one Admin and immediate, even with two Admins', async () => {
  const ws = await newWs();
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'approvers', id: 'dept-pmo', approvers: ['mc'] }, actor: 'ta' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.ok(!r.body.pending, 'applied at once');
  const pmo = (await call('GET', `ws/${ws}/state`)).body.docs.workspace.find(d => d.id === 'settings').data.departments.find(d => d.id === 'dept-pmo');
  assert.deepEqual(pmo.approvers, ['mc']); assert.ok(isFinite(Date.parse(pmo.approverSince.mc)));
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '10' })).body.events.map(e => e.summary);
  assert.ok(evs.includes('Named the first approver for PMO: Maya Chen (applies to new work only)'), evs.join(' | '));
  /* now that PMO has an approver, changing them goes through a second Admin */
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'approvers', id: 'dept-pmo', approvers: ['mc', 'ps'] }, actor: 'ta' });
  assert.ok(r.body.pending, 'changing existing approvers waits for a second Admin');
});

/* ---------- R14 (Jordan B): refused writes are in History as action 'refused'; export and verify accept them ---------- */
test('R14 audit: refused writes are exported, labelled and verified (JSON and CSV)', async () => {
  const ws = await newWs();
  /* a real refused write (a Viewer-free path: Dave is an Approver and may not edit a task) */
  const st = (await call('GET', `ws/${ws}/state`)).body.docs;
  const w = st.workItem.find(d => d.id === 'W12').data;
  const bad = await call('PUT', `ws/${ws}/doc/workItem/W12`, { actor: 'do', summary: 'Fixed typo', data: Object.assign({}, w, { title: 'Hacked' }) });
  assert.ok(bad.status >= 400, 'refused');
  /* and one written the way index.js writes them, with commas, quotes and a dash */
  await store.appendEvent(ws, { actor: 'ta', action: 'refused', ref: 'workItem:W7', summary: 'Refused: change to work item “Check, bank”, (due Nov 20 → Jan 5) — Use “Change the plan” to move it' });
  const j = (await call('GET', `workspaces/${ws}/admin/audit`, null, {})).body;
  assert.equal(j.verify.ok, true, j.verify.summary);
  const ref = j.entries.filter(e => e.action === 'refused');
  assert.ok(ref.length >= 1, 'refused entries are in the export');
  for (const e of ref) {
    assert.match(e.summary, /^Refused: /);
    assert.equal(e.written, 'server'); assert.equal(e.refused, true, 'labelled as refused');
    assert.ok(!/Fixed typo/.test(e.summary), 'the client text never becomes a refused sentence');
  }
  let v = (await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries: j.entries, head: j.head })).body.verify;
  assert.equal(v.ok, true, v.summary);
  /* hiding a refusal (dropping it, or relabelling it as an update) breaks the chain */
  const ri = j.entries.findIndex(e => e.action === 'refused');
  const relabel = j.entries.map(e => Object.assign({}, e)); relabel[ri].action = 'update';
  v = (await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries: relabel, head: j.head })).body.verify;
  assert.equal(v.ok, false); assert.equal(v.firstBreak.seq, ri + 1);
  const dropped = j.entries.filter((e, i) => i !== ri);
  v = (await call('POST', `workspaces/${ws}/admin/audit/verify`, { entries: dropped, head: j.head })).body.verify;
  assert.equal(v.ok, false);
  const csv = (await call('GET', `workspaces/${ws}/admin/audit`, null, { format: 'csv' })).body;
  assert.match(csv, /,refused,workItem:W7,"Refused: change to work item “Check, bank”, \(due Nov 20 → Jan 5\) — Use “Change the plan” to move it",/);
  v = (await call('POST', `workspaces/${ws}/admin/audit/verify`, { csv })).body.verify;
  assert.equal(v.ok, true, v.summary);
  const parsed = admin.fromCSV(csv);
  assert.ok(parsed.entries.filter(e => e.action === 'refused').every(e => e.refused === true && e.written === 'server'));
  /* the person filter keeps refusals (who tried) */
  const f = (await call('GET', `workspaces/${ws}/admin/audit`, null, { person: 'ta', item: 'refused' })).body;
  assert.ok(f.entries.some(e => e.action === 'refused'));
});

/* ---------- R15 M4 #1 (Jordan R14 re-test 2): role changes are two-person with the extra sign-in check ---------- */
test('R15 roles: promoting to Admin is proposed by one Admin and confirmed by another with the step-up check', async () => {
  const ws = await newWs();
  const roleNow = async id => (await call('GET', `workspaces/${ws}/admin`)).body.people.find(p => p.id === id).role;
  /* Tom proposes Ana as Admin; the client's own text never becomes the sentence */
  let r = await call('PUT', `workspaces/${ws}/admin/roles/ar`, { role: 'admin', actor: 'ta', summary: 'Fixed typo' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.equal(r.body.applied, false, 'not applied: it waits');
  const pend = r.body.pendingRole;
  assert.ok(pend && pend.id, 'a pending role change comes back');
  assert.equal(pend.text, 'Make Ana Ruiz an Admin (now Editor)');
  assert.equal(pend.by, 'ta'); assert.deepEqual(pend.affected, ['ar']); assert.deepEqual(pend.canConfirm, ['mc']);
  assert.equal(await roleNow('ar'), 'editor', 'nothing changes until it is confirmed');
  let g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.equal(g.pendingRoles.length, 1); assert.equal(g.pendingRoles[0].byName, 'Tom Alvarez');
  /* a second proposal for the same person while one waits is refused */
  r = await call('PUT', `workspaces/${ws}/admin/roles/ar`, { role: 'viewer', actor: 'mc' });
  assert.equal(r.status, 409); assert.match(r.body.error, /already waiting/);
  /* the proposer can't confirm; Ana (not an Admin, and the person promoted) can't; an Editor can't; no step-up, no change */
  const confirm = (actor, su) => call('POST', `workspaces/${ws}/admin/roles/pending/${pend.id}/confirm`, Object.assign({ actor }, su ? { stepUp: SU0() } : {}));
  r = await confirm('ta', true); assert.equal(r.status, 403); assert.match(r.body.error, /second Admin/);
  r = await confirm('ar', true); assert.equal(r.status, 403);
  r = await confirm('lp', true); assert.equal(r.status, 403); assert.match(r.body.error, /Only an Admin/);
  r = await confirm('mc', false); assert.equal(r.status, 403); assert.match(r.body.error, /extra sign-in check/);
  assert.equal(await roleNow('ar'), 'editor', 'still not changed');
  /* Maya confirms with the check: Ana is an Admin, with the server's time on the role */
  const t0 = Date.now();
  r = await confirm('mc', true);
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.equal(r.body.applied, true);
  assert.equal(await roleNow('ar'), 'admin');
  const set = (await call('GET', `ws/${ws}/state`)).body.docs.workspace.find(d => d.id === 'settings').data;
  assert.ok(Math.abs(Date.parse(set.roleSince.ar) - t0) < 60000, 'roleSince is the server time of the confirmation');
  assert.ok(!(set.pendingRoles || []).length, 'nothing waits any more');
  const evs = (await call('GET', `ws/${ws}/events`, null, { ref: 'person:ar' })).body.events.map(e => e.summary);
  assert.ok(evs.includes("Proposed changing Ana Ruiz's role from Editor to Admin (waits for a second Admin)"), evs.join(' | '));
  assert.ok(evs.includes("Changed Ana Ruiz's role from Editor to Admin (proposed by Tom Alvarez, confirmed by Maya Chen with the extra sign-in check)"), evs.join(' | '));
  assert.ok(!evs.some(s => /Fixed typo/.test(s)), 'History is server-written');
  /* the confirm of a change that is gone is a plain 404 */
  assert.equal((await confirm('mc', true)).status, 404);
});

test('R15 roles: no one-Admin shortcut around the second Admin; withdraw and turn down', async () => {
  const ws = await newWs();
  /* Tom tries to demote Maya, the only other Admin: it waits for Maya (the person demoted may agree) */
  let r = await call('PUT', `workspaces/${ws}/admin/roles/mc`, { role: 'editor', actor: 'ta' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.equal(r.body.applied, false, 'demoting the other Admin never applies at once');
  assert.deepEqual(r.body.pendingRole.canConfirm, ['mc']);
  assert.equal(r.body.pendingRole.text, 'Make Maya Chen an Editor (now Admin)');
  /* Maya turns it down */
  r = await call('POST', `workspaces/${ws}/admin/roles/pending/${r.body.pendingRole.id}/cancel`, { actor: 'mc' });
  assert.equal(r.status, 200);
  let evs = (await call('GET', `ws/${ws}/events`, null, { ref: 'person:mc' })).body.events.map(e => e.summary);
  assert.ok(evs.includes("Turned down Tom Alvarez’s proposal to change Maya Chen's role from Admin to Editor"), evs.join(' | '));
  /* a non-Admin can't propose or withdraw */
  r = await call('PUT', `workspaces/${ws}/admin/roles/lp`, { role: 'admin', actor: 'lp' });
  assert.equal(r.status, 403);
  /* Tom proposes Leo as Viewer, then withdraws it */
  r = await call('PUT', `workspaces/${ws}/admin/roles/lp`, { role: 'viewer', actor: 'ta' });
  const pid = r.body.pendingRole.id;
  assert.equal((await call('POST', `workspaces/${ws}/admin/roles/pending/${pid}/cancel`, { actor: 'lp' })).status, 403);
  assert.equal((await call('POST', `workspaces/${ws}/admin/roles/pending/${pid}/cancel`, { actor: 'ta' })).status, 200);
  evs = (await call('GET', `ws/${ws}/events`, null, { ref: 'person:lp' })).body.events.map(e => e.summary);
  assert.ok(evs.includes("Withdrew the proposal to change Leo Park's role from Editor to Viewer"), evs.join(' | '));
  assert.equal((await call('GET', `workspaces/${ws}/admin`)).body.people.find(p => p.id === 'lp').role, 'editor');
  /* the same role again is no change and no proposal */
  r = await call('PUT', `workspaces/${ws}/admin/roles/lp`, { role: 'editor', actor: 'ta' });
  assert.equal(r.status, 200); assert.ok(!r.body.pendingRole);
});

test('R15 roles: in a one-Admin workspace a role change applies at once and History says so', async () => {
  const ws = await newWs();
  assert.equal((await setRole(ws, 'mc', 'editor', 'ta')).status, 200);
  const r = await call('PUT', `workspaces/${ws}/admin/roles/ar`, { role: 'admin', actor: 'ta' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.equal(r.body.applied, true); assert.ok(!r.body.pendingRole, 'a lone Admin is never stuck waiting');
  assert.equal(r.body.people.find(p => p.id === 'ar').role, 'admin');
  const evs = (await call('GET', `ws/${ws}/events`, null, { ref: 'person:ar' })).body.events.map(e => e.summary);
  assert.ok(evs.includes("Changed Ana Ruiz's role from Editor to Admin (no second Admin in this workspace)"), evs.join(' | '));
  /* now there are two Admins again, so the next change waits */
  const r2 = await call('PUT', `workspaces/${ws}/admin/roles/lp`, { role: 'admin', actor: 'ta' });
  assert.equal(r2.body.applied, false); assert.deepEqual(r2.body.pendingRole.canConfirm, ['ar']);
  /* the last-Admin rule still holds at confirmation time */
  const ws2 = await newWs();
  const p = (await call('PUT', `workspaces/${ws2}/admin/roles/ta`, { role: 'editor', actor: 'mc' })).body.pendingRole;
  const q = (await call('PUT', `workspaces/${ws2}/admin/roles/mc`, { role: 'editor', actor: 'ta' })).body.pendingRole;
  assert.equal((await call('POST', `workspaces/${ws2}/admin/roles/pending/${p.id}/confirm`, { actor: 'ta', stepUp: SU0() })).status, 200);
  const last = await call('POST', `workspaces/${ws2}/admin/roles/pending/${q.id}/confirm`, { actor: 'mc', stepUp: SU0() });
  assert.equal(last.status, 409); assert.match(last.body.error, /at least one Admin/);
});

/* ---------- R15 M4 #2 (PMO R14 disagreement 1): system-written entries are never "Older entry" ---------- */
test('R15 audit labels: entries the system writes today are labelled server-written', async () => {
  const ws = await newWs();
  /* a plan change (within tolerance, applied at once) and a Jira connection whose settings change, then disconnect */
  const pc = await call('POST', `workspaces/${ws}/changes`, { actor: 'lp', change: { projectId: 'vendor-modernization', reason: 'Leo is out next week', category: 'resource',
    edits: [{ op: 'set', type: 'workItem', id: 'W11', field: 'owner', to: 'ar' }] } });
  assert.equal(pc.status, 200, JSON.stringify(pc.body));
  const owner = (await call('GET', `ws/${ws}/state`)).body.docs.project.find(d => d.id === 'vendor-modernization').data.owner;
  const cn = await call('POST', `workspaces/${ws}/connections`, { projectId: 'vendor-modernization', tool: 'jira', site: 'northwind.atlassian.net', projectKey: 'VOM', actor: owner });
  assert.equal(cn.status, 201, JSON.stringify(cn.body));
  const cid = cn.body.connection.id;
  const up = await call('PUT', `workspaces/${ws}/connections/${cid}`, Object.assign({}, cn.body.connection, { actor: owner, notify: { teams: { on: true, channel: 'Vendor team' } } }));
  assert.ok(up.status < 300, JSON.stringify(up.body));
  assert.ok((await call('DELETE', `workspaces/${ws}/connections/${cid}`, { actor: owner })).status < 300);
  const j = (await call('GET', `workspaces/${ws}/admin/audit`)).body;
  assert.equal(j.verify.ok, true, j.verify.summary);
  const client = j.entries.filter(e => e.written === 'client');
  assert.deepEqual(client.map(e => e.action + ': ' + e.summary), [], 'no entry written by the system is labelled "worded by the person"');
  assert.ok(j.entries.some(e => /\(plan change “/.test(e.summary) && e.action === 'update'), 'the plan-change task edit is in the export');
  assert.ok(j.entries.some(e => /^Disconnected project /.test(e.summary)), 'the disconnect is in the export');
  /* the same rule for each sentence shape the server writes under a create/update/delete action */
  for (const [sm, act] of [['Moved the due date of “Check bank” from Nov 20 to Nov 24 (plan change “Bank portal late”)', 'update'],
    ['Knock-on from the plan change “Bank portal late” on Vendor Onboarding: W8 Nov 25 → Dec 1', 'update'],
    ['Signed the launch override as project manager: “Board approved”', 'create'],
    ['Changed the Jira sync settings for "Vendor Onboarding Modernization"', 'update'],
    ['Disconnected project "Vendor Onboarding Modernization" from Jira. Tasks stay in PMOFlow.', 'delete']])
    assert.equal(admin.summaryParts(sm, act).written, 'server', sm);
  /* R17 P5: seeded demo history is written in the server's own sentences, so it needs no exception: every seeded entry
     is server-written on its own, and the old client wording reads as the person's even when seeded */
  assert.ok(j.entries.some(e => e.seeded), 'the export carries seeded history');
  assert.deepEqual(j.entries.filter(e => e.seeded && e.written !== 'server').map(e => e.summary), []);
  assert.equal(admin.summaryParts('Updated work item "Open W-9 uploads in the vendor portal": status In progress → Done', 'update').written, 'server');
  assert.equal(admin.summaryParts('Work item "Open W-9" marked done', 'update', { seeded: true }).written, 'client');
  assert.equal(admin.summaryParts('Fixed typo', 'update').written, 'client');
});

/* ---------- R16 N4 #1 (Jordan R15 re-test 2): a move out of a department revokes approver status ---------- */
const engR16 = require(path.join(API, 'shared/pmoflow-engine.js'));
test('R16 departments: moving an approver out (second-Admin confirm) removes them as that department\'s approver, and says so', async () => {
  const ws = await newWs();
  let g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.deepEqual(g.departments.find(d => d.id === 'dept-it').approvers, ['sk'], 'seed: Sam approves for IT');
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'sk', id: 'dept-procurement' }, actor: 'ta' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.ok(r.body.pending, 'waits for a second Admin');
  assert.match(r.body.pending.text, /^Move Sam Keller from IT to Procurement; Sam Keller stops approving for IT$/, r.body.pending.text);
  g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.deepEqual(g.departments.find(d => d.id === 'dept-it').approvers, ['sk'], 'nothing changes until confirmed');
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${r.body.pending.id}/confirm`, { actor: 'mc', stepUp: SU() });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  g = (await call('GET', `workspaces/${ws}/admin`)).body;
  const it = g.departments.find(d => d.id === 'dept-it');
  assert.deepEqual(it.approvers, [], 'Sam no longer approves for IT');
  assert.ok(!it.approverNames.includes('Sam Keller'), 'Departments never shows "IT approves: Sam Keller"');
  const set = (await call('GET', `ws/${ws}/state`)).body.docs.workspace.find(d => d.id === 'settings').data;
  const sIT = set.departments.find(d => d.id === 'dept-it');
  assert.ok(!(sIT.approverSince || {}).sk, 'his approver since date goes too');
  assert.equal(engR16.departmentApprovers((await call('GET', `ws/${ws}/state`)).body.docs, 'IT').ids.includes('sk'), false, 'the engine approver list agrees');
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '10' })).body.events.map(e => e.summary);
  assert.ok(evs.some(s => /^Moved Sam Keller from IT to Procurement; Sam Keller stops approving for IT \(proposed by Tom Alvarez, confirmed by Maya Chen with the extra sign-in check\)$/.test(s)), evs.join(' | '));
});
test('R16 departments: a named approver from another department keeps approving; taking someone out of their department revokes too', async () => {
  const ws = await newWs();
  /* Ana (Accounts Payable) is named a Compliance approver; moving her from AP to Treasury leaves her Compliance right alone */
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'approvers', id: 'dept-compliance', approvers: ['do', 'ar'] }, actor: 'mc' });
  await call('POST', `workspaces/${ws}/admin/departments/pending/${r.body.pending.id}/confirm`, { actor: 'ta', stepUp: SU() });
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'ar', id: 'dept-treasury' }, actor: 'mc' });
  assert.equal(r.body.pending.text, 'Move Ana Ruiz from Accounts Payable to Treasury', 'no approver right is lost, so the sentence says none');
  await call('POST', `workspaces/${ws}/admin/departments/pending/${r.body.pending.id}/confirm`, { actor: 'ta', stepUp: SU() });
  let g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.deepEqual(g.departments.find(d => d.id === 'dept-compliance').approvers.slice().sort(), ['ar', 'do']);
  /* Nina approves for Accounts Payable; taking her out of any department revokes it (lone-Admin path applies at once) */
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'nb', id: null }, actor: 'mc' });
  assert.match(r.body.pending.text, /^Take Nina Brooks out of Accounts Payable; Nina Brooks stops approving for Accounts Payable$/);
  assert.equal((await call('POST', `workspaces/${ws}/admin/departments/pending/${r.body.pending.id}/confirm`, { actor: 'ta', stepUp: SU() })).status, 200);
  g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.deepEqual(g.departments.find(d => d.id === 'dept-accounts-payable').approvers, []);
});
test('R16 departments: in a one-Admin workspace the move out applies at once and still revokes the approver right', async () => {
  const ws = await newWs();
  assert.equal((await setRole(ws, 'ta', 'editor', 'mc')).status, 200);
  const r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'sk', id: 'dept-procurement' }, actor: 'mc' });
  assert.equal(r.status, 200, JSON.stringify(r.body)); assert.ok(!r.body.pending);
  const g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.deepEqual(g.departments.find(d => d.id === 'dept-it').approvers, []);
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '10' })).body.events.map(e => e.summary);
  assert.ok(evs.includes('Moved Sam Keller from IT to Procurement; Sam Keller stops approving for IT (no second Admin in this workspace; applies to new work only)'), evs.join(' | '));
});

/* ---------- R16 N4 #2 (PMO R15 disagreement 2): "Approves now" is the change routing (E.deadlineApprover) ---------- */
test('R16 sponsors: "Approves now" equals E.deadlineApprover for a change the project manager asks for', async () => {
  const ws = await newWs();
  const check = async () => {
    const g = (await call('GET', `workspaces/${ws}/admin`)).body;
    const docs = (await call('GET', `ws/${ws}/state`)).body.docs;
    for (const p of g.projects) {
      const d = engR16.deadlineApprover(docs, p.id, p.owner);
      assert.equal(p.approvesNow, d.person, p.name);
      assert.equal(p.approvesNowRole, d.role, p.name);
      assert.equal(p.approvesNowName, d.person ? docs.person.find(x => x.id === d.person).data.name : null, p.name);
    }
    return g;
  };
  let g = await check();
  /* R17 P5: every seeded project stores its sponsor, who approves; with the sponsor cleared, an Admin approves */
  assert.ok(g.projects.every(p => p.sponsor && p.approvesNow === p.sponsor), JSON.stringify(g.projects.map(p => [p.id, p.sponsor, p.approvesNow])));
  const pid = g.projects.find(p => p.owner === 'ta').id;
  assert.equal((await call('PUT', `workspaces/${ws}/admin/sponsor/${pid}`, { actor: 'mc', sponsor: null })).status, 200);
  g = await check();
  assert.ok(g.projects.some(p => !p.sponsor && p.approvesNow), 'with no sponsor set, an Admin approves (never "Nobody yet")');
  assert.equal((await call('PUT', `workspaces/${ws}/admin/sponsor/${pid}`, { actor: 'mc', sponsor: 'do' })).status, 200);
  g = await check();
  assert.equal(g.projects.find(p => p.id === pid).approvesNow, 'do');
});

/* ---------- R16 (PMO R15 audit: "a stamp of 2020-01-01 was accepted"): admin confirms refuse a stale or future step-up ---------- */
test('R16 step-up: confirming a department or role change refuses a step-up older than 10 minutes or in the future', async () => {
  const ws = await newWs();
  const ago = ms => ({ method: 'simulated-mfa', at: new Date(Date.now() - ms).toISOString() });
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'lp', id: 'dept-it' }, actor: 'mc' });
  const pid = r.body.pending.id;
  for (const [su, why] of [[{ method: 'simulated-mfa', at: '2020-01-01T00:00:00.000Z' }, '2020'], [ago(11 * 60000), '11 minutes old'], [ago(-60 * 60000), 'an hour in the future'], [{ method: 'simulated-mfa' }, 'no time']]) {
    r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'ta', stepUp: su });
    assert.equal(r.status, 403, why + ': ' + JSON.stringify(r.body));
    assert.match(r.body.error, /extra sign-in check/, why);
  }
  const lp = (await call('GET', `ws/${ws}/state`)).body.docs.person.find(d => d.id === 'lp').data;
  assert.equal(lp.bu, 'Treasury', 'nothing moved');
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pid}/confirm`, { actor: 'ta', stepUp: ago(9 * 60000) });
  assert.equal(r.status, 200, 'a 9-minute-old check is fresh: ' + JSON.stringify(r.body));
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '20' })).body.events;
  assert.ok(evs.some(e => e.action === 'refused' && /extra sign-in check/.test(e.summary)), 'the refused confirm is in History');
  /* roles */
  r = await call('PUT', `workspaces/${ws}/admin/roles/ps`, { role: 'approver', actor: 'ta' });
  const rp = r.body.pendingRole.id;
  r = await call('POST', `workspaces/${ws}/admin/roles/pending/${rp}/confirm`, { actor: 'mc', stepUp: { method: 'simulated-mfa', at: '2020-01-01T00:00:00.000Z' } });
  assert.equal(r.status, 403, JSON.stringify(r.body));
  r = await call('POST', `workspaces/${ws}/admin/roles/pending/${rp}/confirm`, { actor: 'mc', stepUp: ago(5000) });
  assert.equal(r.status, 200, JSON.stringify(r.body));
});

/* ---------- R17 P4 #2 (Jordan R16 re-test 2, render P1 #5): a pending move that reopens sign-offs says so ---------- */
/* An IT approval by Sam on a project not yet launched; the test writes it itself so it never depends on seeded approvals. */
async function samSignedIT(ws) {
  const st = (await call('GET', `ws/${ws}/state`)).body.docs;
  const today = new Date().toISOString().slice(0, 10);
  const proj = st.project.map(d => d.data).find(p => p.status !== 'live' && !(p.released || []).length &&
    ((engR16.readiness(st, p.id, today).checks || []).find(c => c.id === 'bu-signoff') || { sections: [] }).sections.includes('IT') &&
    !(((engR16.readiness(st, p.id, today).checks || []).find(c => c.id === 'bu-signoff') || {}).sectionStatus || []).some(s => s.bu === 'IT' && (s.barred || []).some(b => b.person === 'sk')));
  assert.ok(proj, 'a project not yet launched has an IT part');
  const at = new Date(Date.now() - 3600000).toISOString();
  await store.putDoc(ws, 'approval', 'r17-sk-it', { id: 'r17-sk-it', projectId: proj.id, bu: 'IT', approver: 'sk', decision: 'approved', at, stepUp: true, snapshotAt: at });
  const after = (await call('GET', `ws/${ws}/state`)).body.docs;
  const sig = engR16.readiness(after, proj.id, today).checks.find(c => c.id === 'bu-signoff');
  assert.equal((sig.sectionStatus.find(s => s.bu === 'IT') || {}).approver, 'sk', 'Sam\'s IT sign-off counts before the move');
  return proj;
}
test('R17 departments: a pending move out lists the sign-offs it reopens; confirming reopens them and History says so', async () => {
  const ws = await newWs();
  const proj = await samSignedIT(ws);
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'sk', id: 'dept-procurement' }, actor: 'ta' });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  const pend = r.body.pending;
  assert.ok(Array.isArray(pend.reopens), 'the pending entry lists what it reopens');
  const hit = pend.reopens.find(x => x.projectId === proj.id && x.bu === 'IT');
  assert.ok(hit, JSON.stringify(pend.reopens));
  assert.equal(hit.person, 'sk');
  assert.equal(hit.project, proj.name);
  /* the seed may hold other sign-offs of Sam's, so the sentence is checked for this one, not for being the only one */
  assert.match(pend.reopensText, /^Confirming this reopens Sam Keller’s (IT sign-off on |sign-offs: )/, pend.reopensText);
  assert.ok(pend.reopensText.includes(`IT sign-off on ${proj.name}`) || pend.reopensText.includes(`IT on ${proj.name}`), pend.reopensText);
  assert.match(pend.reopensText, /not launched yet\. (It|Each) must be approved again before launch\.$/);
  /* GET admin carries the same, for the card */
  const g = (await call('GET', `workspaces/${ws}/admin`)).body;
  assert.equal(g.pendingDepartments.find(p => p.id === pend.id).reopensText, pend.reopensText);
  /* nothing reopens until confirmed */
  const today = new Date().toISOString().slice(0, 10);
  let docs = (await call('GET', `ws/${ws}/state`)).body.docs;
  assert.equal(engR16.readiness(docs, proj.id, today).checks.find(c => c.id === 'bu-signoff').sectionStatus.find(s => s.bu === 'IT').approver, 'sk');
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${pend.id}/confirm`, { actor: 'mc', stepUp: SU() });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  assert.ok((r.body.reopened || []).some(x => x.projectId === proj.id && x.bu === 'IT'), 'the confirm answer names what reopened');
  docs = (await call('GET', `ws/${ws}/state`)).body.docs;
  const sig = engR16.readiness(docs, proj.id, today).checks.find(c => c.id === 'bu-signoff');
  assert.equal(sig.sectionStatus.find(s => s.bu === 'IT').approved, false, 'the IT sign-off reopened');
  const evs = (await call('GET', `ws/${ws}/events`, null, { limit: '10' })).body.events.map(e => e.summary);
  assert.ok(evs.some(s => s === `Reopened Sam Keller’s IT sign-off on ${proj.name}: Sam Keller moved out of IT before it launched`), evs.join(' | '));
});
test('R17 departments: a move with no sign-off to reopen says nothing extra; a lone Admin\'s move answers what reopened', async () => {
  const ws = await newWs();
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'lp', id: 'dept-it' }, actor: 'mc' });
  assert.deepEqual(r.body.pending.reopens, []);
  assert.equal(r.body.pending.reopensText, null);
  await call('POST', `workspaces/${ws}/admin/departments/pending/${r.body.pending.id}/cancel`, { actor: 'mc' });
  const proj = await samSignedIT(ws);
  assert.equal((await setRole(ws, 'ta', 'editor', 'mc')).status, 200);
  r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'assign', personId: 'sk', id: null }, actor: 'mc' });
  assert.equal(r.status, 200, JSON.stringify(r.body)); assert.ok(!r.body.pending);
  assert.ok((r.body.reopened || []).some(x => x.projectId === proj.id && x.bu === 'IT'), JSON.stringify(r.body.reopened));
  assert.match(r.body.reopenedText || '', /^Reopened Sam Keller’s (IT sign-off on |sign-offs: IT on )/);
});
test('R17 departments: removing a named approver keeps the removal date, so their sign-off on a part not launched reopens', async () => {
  const ws = await newWs();
  const proj = await samSignedIT(ws);
  let r = await call('POST', `ws/${ws}/departments`, { op: { kind: 'approvers', id: 'dept-it', approvers: ['dk'] }, actor: 'ta' });
  assert.ok((r.body.pending.reopens || []).some(x => x.projectId === proj.id && x.bu === 'IT'), 'the pending approver change says it reopens Sam\'s sign-off');
  r = await call('POST', `workspaces/${ws}/admin/departments/pending/${r.body.pending.id}/confirm`, { actor: 'mc', stepUp: SU() });
  assert.equal(r.status, 200, JSON.stringify(r.body));
  const docs = (await call('GET', `ws/${ws}/state`)).body.docs;
  const it = docs.workspace.find(d => d.id === 'settings').data.departments.find(d => d.id === 'dept-it');
  assert.ok(it.approverRemoved && it.approverRemoved.sk, 'the stored department keeps when Sam stopped approving');
  const today = new Date().toISOString().slice(0, 10);
  assert.equal(engR16.readiness(docs, proj.id, today).checks.find(c => c.id === 'bu-signoff').sectionStatus.find(s => s.bu === 'IT').approved, false);
});
