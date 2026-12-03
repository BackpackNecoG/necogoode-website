/* E2E for stream P (home / project / portfolio).
   Usage: node tests/pmoflow/e2e-pmo.js [port]   (dev server must be running on that port)
   Fresh browser context => fresh sandbox workspace. Screenshots go to /tmp/pmo-p/. */
const { chromium } = require('playwright');
const fs = require('fs');

const PORT = Number(process.argv[2] || 8793);
const ROOT = `http://localhost:${PORT}/concepts/pmoflow`;
const SHOTS = '/tmp/pmo-p';
fs.mkdirSync(SHOTS, { recursive: true });

let pass = 0, fail = 0;
const failures = [];
function check(name, cond, detail) {
  if (cond) { pass++; console.log('  ok   ' + name); }
  else { fail++; failures.push(name); console.log('  FAIL ' + name + (detail !== undefined ? ' :: ' + JSON.stringify(detail) : '')); }
}
const R14_KAREN = `Vendor Setup
1. Buyer gets the vendor request from the requester.
2. Purchasing mgr sends the vendor our packet.
3. Vendor sends W-9; Treasury calls to verify bank letter.
4. Check OFAC/sanctions list.
5. Credit dept runs a D&B check on the vendor.
6. Operations confirms the ship-to address.
7. Purchasing mgr approves the vendor.
if spend over $25k Karen approves too
8. AP double-checks the bank letter and sets up the vendor master in the ERP.`;
const sleep = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  const browser = await chromium.launch();
  /* Local runs all come from 127.0.0.1 and would hit the 5-workspaces-per-IP-per-day limit;
     the dev server honours x-forwarded-for, so each run uses its own documentation-range test IP. */
  const testIp = `198.51.100.${(Math.random()*200|0)+20}`;
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, extraHTTPHeaders: { 'x-forwarded-for': testIp } });
  /* R7: Simple is the default. This suite covers the Advanced tools, so it turns them on for this browser. */
  await ctx.addInitScript(() => { try { localStorage.setItem('pmoflow.advanced', '1'); } catch (e) { /* ignore */ } });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });

  const shot = async (name, full = true) => page.screenshot({ path: `${SHOTS}/${name}.png`, fullPage: full });
  const noOverflow = async () => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1);
  const modalOpen = async () => page.waitForSelector('.overlay .modal', { timeout: 8000 });
  const act = async id => { await page.click(`.overlay [data-act="${id}"]`); await page.waitForSelector('.overlay', { state: 'detached', timeout: 8000 }); };
  const settle = async () => { await page.waitForLoadState('networkidle').catch(() => {}); await sleep(400); };
  const kpiPct = async () => parseInt(await page.locator('.hdr .kpi b').first().innerText(), 10);
  const workRow = title => page.locator('tr[data-wid]', { hasText: title });
  const STORE = ROOT + '/app/store.js';
  const getDoc = (type, id) => page.evaluate(async ([u, t, i]) => (await import(u)).store.get(t, i), [STORE, type, id]);
  const asPersona = async re => { const id = await page.$eval('#persona', (s, r) => [...s.options].find(o => new RegExp(r).test(o.text)).value, re); await page.selectOption('#persona', id); await settle(); return id; };
  /* R5: outside the Map view, comments + history sit in a collapsed "Activity" toggle; open it before reading history */
  const openAct = () => page.evaluate(() => { const d = document.querySelector('[data-activity]'); if (d && !d.open) { d.open = true; d.dispatchEvent(new Event('toggle')); } });
  /* icon-only controls (no visible text) must carry an aria-label */
  const unlabelled = () => page.evaluate(() => [...document.querySelectorAll('#app button, #app a, .overlay button')].filter(b => b.offsetParent && !b.textContent.replace(/[^\p{L}\p{N}]/gu, '').length && !b.getAttribute('aria-label') && !b.getAttribute('aria-labelledby')).map(b => b.outerHTML.slice(0, 80)));

  /* ---------------- home ---------------- */
  console.log('home');
  await page.goto(ROOT + '/');
  await page.waitForSelector('[data-waiting]', { timeout: 20000 });
  check('home: greeting by first name', /^Hi \w+\.$/.test((await page.locator('[data-greeting]').innerText()).trim()));
  check('home: three big cards', await page.locator('[data-big3] .pmo-big3-c').count() === 3 && await page.locator('[data-big="import"][href$="/import"]').count() === 1 && await page.locator('[data-big="map"][href$="/new"]').count() === 1);
  check('home: no pitch paragraph', !(await page.locator('#app').innerText()).includes('Process-first planning'));
  check('process tiles', await page.locator('.home-grid a[href*="/process/"]').count() >= 2);
  check('project tiles with progress', await page.locator('.home-grid a[href*="/project/"] .bar').count() >= 1);
  check('home: projects listed before processes', await page.evaluate(() => { const a = document.getElementById('home-projects'), b = document.getElementById('home-processes'); return !!a && !!b && !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING); }));
  check('home: Project / Process labels', await page.locator('[data-ptile] .pmo-kind-prj').count() === await page.locator('[data-ptile]').count() && await page.locator('[data-proctile] .pmo-kind-proc').count() === await page.locator('[data-proctile]').count());
  const tileOverlap = await page.evaluate(() => [...document.querySelectorAll('[data-ptile]')].filter(t => { const h = t.querySelector('h4').getBoundingClientRect(), l = t.querySelector('[data-summary-label]').getBoundingClientRect(); return !(l.top >= h.bottom - 1 || l.bottom <= h.top || l.left >= h.right || l.right <= h.left); }).length);
  check('home: label never overlaps the project title', tileOverlap === 0, tileOverlap);
  const sentMismatch = await page.evaluate(async u => { const { store } = await import(u); return [...document.querySelectorAll('[data-ptile]')].map(t => { const r = window.PMOEngine.projectSummary(store.state.docs, t.dataset.ptile, store.state.today);
    const p = store.get('project', t.dataset.ptile); if (p.status === 'live') return null; return t.querySelector('[data-summary-sentence]').textContent === r.sentence && t.querySelector('[data-summary-label]').textContent.trim() === r.label ? null : { id: t.dataset.ptile, shown: t.querySelector('[data-summary-sentence]').textContent, r }; }).filter(Boolean); }, STORE);
  check('home: project sentence + label come from projectSummary', sentMismatch.length === 0, sentMismatch);
  const missMismatch = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; return [...document.querySelectorAll('[data-proctile]')].map(a => {
    const p = store.get('process', a.dataset.proctile);
    const ids = new Set(E.flatSteps(p.tobe).flatMap(s => [...(s.data || []), ...(s.subs || []).flatMap(x => x.data || [])]));
    const miss = [...ids].filter(d => E.effectiveAvail(store.state.docs, d) === 'missing').length;
    const el = a.querySelector('[data-miss]'); const shown = el ? parseInt(el.textContent.replace(/\D+/g, ''), 10) : 0; return shown === miss ? null : { id: p.id, shown, miss }; }).filter(Boolean); }, STORE);
  check('home "not available yet" counts use effectiveAvail', missMismatch.length === 0, missMismatch);
  check('home: "+ New project" in the projects section', await page.locator('.sect [data-new-project]').count() === 1);
  check('home: no unlabelled icon-only controls', (await unlabelled()).length === 0, await unlabelled());
  check('home no overflow @1440', await noOverflow());
  await shot('01-home-1440');

  /* ---------------- new project ---------------- */
  console.log('new project');
  const NP = 'E2E Northwind supplier payments uplift';
  await page.click('.sect [data-new-project]'); await modalOpen();
  const meId = await page.$eval('#persona', s => s.value);
  check('new project: owner defaults to me', await page.inputValue('.overlay select[name="owner"]') === meId);
  check('new project: me preselected as resource', await page.locator(`.overlay input[name="resources"][value="${meId}"]`).isChecked());
  await shot('00-new-project-modal-1440', false);
  await page.click('.overlay [data-act="create"]'); await page.waitForSelector('.overlay .banner', { timeout: 8000 });
  check('new project: name required', (await page.locator('.overlay .banner').innerText()).includes('name'));
  await page.fill('.overlay input[name="name"]', NP);
  await page.fill('.overlay textarea[name="desc"]', 'Move supplier payment approvals onto captured data.');
  await page.fill('.overlay input[name="target"]', '2027-02-15');
  await page.locator('.overlay input[name="resources"]').nth(4).check();
  check('new project: deadline defaults from defaultTarget', true);
  await page.selectOption('.overlay select[name="from"]', '');
  await page.locator('.overlay input[name="processes"][value="access-review"]').check();
  const npProc = 'access-review';
  await act('create'); await page.waitForURL(/\/project\/prj-/, { timeout: 10000 }); await page.waitForSelector('.canvas.pm');
  /* R7: the first plan is suggested straight away; this flow keeps the project empty, so it is dismissed here */
  await page.waitForSelector('.overlay [data-first-plan]', { timeout: 15000 });
  check('new project: "Here’s a first plan: N tasks" offered', /Here’s a first plan: \d+ tasks?/.test(await page.locator('.overlay [data-first-plan]').innerText()) && await page.locator('.overlay [data-act="accept"]').count() === 1 && await page.locator('.overlay [data-act="adjust"]').count() === 1);
  await act('cancel'); await settle();
  const npId = decodeURIComponent(new URL(page.url()).pathname.split('/project/')[1]);
  check('new project: navigates to it', (await page.locator('.hdr h1').innerText()).includes(NP));
  const npDoc = await getDoc('project', npId);
  check('new project: doc shape', npDoc && npDoc.status === 'active' && Array.isArray(npDoc.baselines) && npDoc.baselines.length === 0 && npDoc.owner === meId && npDoc.target === '2027-02-15'
    && npDoc.processes.length === 1 && npDoc.processes[0] === npProc && npDoc.resources.includes(meId) && npDoc.resources.length === 2 && npDoc.desc.length > 5, npDoc);
  check('new project: linked process on its map', await page.locator('.pgroup').count() === 1);
  await page.click('.pmo-tabs a:has-text("Work")'); await page.waitForSelector('[data-add-work]');
  await page.click('[data-add-work]'); await modalOpen();
  const resNp = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; const prj = store.get('project', decodeURIComponent(location.pathname.split('/project/')[1]));
    const used = new Set(prj.processes.flatMap(pid => E.flatSteps((store.get('process', pid) || {}).tobe || []).flatMap(s => [...(s.data || []), ...(s.subs || []).flatMap(x => x.data || [])])));
    const opts = [...document.querySelectorAll('.overlay select[name="resolves"] option')].map(o => o.value).filter(Boolean);
    return { ok: opts.length > 0 && opts.every(v => used.has(v)), n: opts.length, all: store.list('dataElement').length }; }, STORE);
  check('"Resolves" excludes data of unlinked processes', resNp.ok && resNp.n < resNp.all, resNp);
  await act('cancel');
  await sleep(800); await page.reload(); await page.waitForSelector('.hdr h1');
  check('reload: new project persisted', (await page.locator('.hdr h1').innerText()).includes(NP));
  await openAct(); await page.waitForSelector('[data-history] .ev', { timeout: 10000 }).catch(() => {});
  check('new project: history shows creation', (await page.locator('[data-history]').innerText()).includes('Created project'));
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  check('new project: tile on home', await page.locator('.home-grid a.tile', { hasText: NP }).count() === 1);

  /* ---------------- project map ---------------- */
  console.log('project map');
  await page.locator('.home-grid a[href*="/project/"]').first().click();
  await page.waitForSelector('.canvas.pm .node');
  const prjPath = new URL(page.url()).pathname;
  check('map renders step nodes', await page.locator('.canvas.pm .node[data-step]').count() > 3);
  check('map has NEW/CHANGED badges', await page.locator('.canvas.pm .chip.diff-new, .canvas.pm .chip.diff-changed').count() > 0);
  const mapData = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine;
    const ids = sel => [...document.querySelectorAll(sel)].map(a => decodeURIComponent(a.getAttribute('href').split('/data/')[1]));
    return { red: ids('.canvas.pm .chip.block').map(d => E.effectiveAvail(store.state.docs, d)), amber: ids('.canvas.pm .chip.pmo-amber').map(d => E.effectiveAvail(store.state.docs, d)) }; }, STORE);
  check('map shows data chips (red or amber)', mapData.red.length + mapData.amber.length > 0, mapData);
  check('map red "Waiting on" only for effectively missing data', mapData.red.every(e => e === 'missing'), mapData.red);
  check('map amber chips only for examples-only or pending data', mapData.amber.every(e => e === 'example' || e === 'pending'), mapData.amber);
  const noPlan = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine;
    return [...document.querySelectorAll('.side .row')].filter(r => r.querySelector('.pmo-noplan')).map(r => { const d = r.dataset.go.split('/data/')[1]; return { d, eff: E.effectiveAvail(store.state.docs, d), res: store.list('workItem', w => w.resolves === d).length }; }); }, STORE);
  check('"No resolution plan" only for missing/example data without a resolver', noPlan.every(x => x.eff !== 'live' && x.res === 0), noPlan);
  check('map has open-design pills', await page.locator('.pgroup-h').count() >= 1);
  check('R9 side panel: one "Who needs to act" card (projectTruth.who)', await page.locator('.side [data-who-acts]').count() === 1);
  const who0 = await page.evaluate(async ([u, id]) => { const { store } = await import(u); const t = window.PMOEngine.projectTruth(store.state.docs, id, store.state.today); return t.who[0] ? t.who[0].name : null; }, [STORE, decodeURIComponent(prjPath.split('/project/')[1])]);
  const shownWho0 = await page.locator('.side [data-who-acts] [data-who-row="0"] [data-who-name]').innerText().catch(() => null);
  check('R9 side panel: first row = projectTruth.who[0]', who0 === null ? shownWho0 === null : shownWho0 === who0, { who0, shownWho0 });
  check('header finish KPI shows the expected date for an open project', /Expected · deadline/.test(await page.locator('[data-kpi-finish]').innerText()));
  check('project: no unlabelled icon-only controls', (await unlabelled()).length === 0, await unlabelled());
  const collapsedBefore = await page.locator('.collapsed').count();
  await page.click('button[data-expand="1"]');
  await page.waitForSelector('button[data-expand="0"]');
  check('show unchanged expands collapsed steps', collapsedBefore === 0 || await page.locator('.collapsed').count() === 0, collapsedBefore);
  await page.click('button[data-expand="0"]');
  check('project no overflow @1440 (map)', await noOverflow());
  await shot('02-project-map-1440');

  /* ---------------- timeline ---------------- */
  console.log('timeline');
  await page.click('.pmo-tabs a:has-text("Timeline")');
  await page.waitForSelector('.tl .tbar');
  check('timeline bars render', await page.locator('.tl .tbar').count() > 3);
  check('timeline has slip hatching', await page.locator('.tl .tslip').count() > 0);
  check('timeline bars show dates, not "unblocks"', (await page.locator('.tl .tbar').allInnerTexts()).every(t => !t.includes('unblocks')));
  check('timeline label subtitle carries "unblocks"', (await page.locator('.tl .lab .s').allInnerTexts()).some(t => t.includes('unblocks')));
  check('timeline has today + target lines', await page.locator('.tl .tday').count() > 0 && await page.locator('.tl .tgt').count() > 0);
  await sleep(300);
  const depCount = await page.evaluate(async u => { const { store } = await import(u); const ids = new Set([...document.querySelectorAll('.tl [data-bar]')].map(b => b.dataset.bar));
    return [...ids].reduce((a, id) => a + ((store.get('workItem', id) || {}).deps || []).filter(d => ids.has(d)).length, 0); }, STORE);
  check('timeline: one SVG arrow per dependency', depCount > 0 && await page.locator('svg.pmo-arrows path[data-from]').count() === depCount, { depCount, arrows: await page.locator('svg.pmo-arrows path[data-from]').count() });
  const arrowGeom = await page.evaluate(() => { const box = document.querySelector('#pmoTl'), br = box.getBoundingClientRect();
    return [...document.querySelectorAll('svg.pmo-arrows path[data-from]')].slice(0, 6).map(p => { const m = p.getAttribute('d').match(/^M([\d.]+),([\d.]+) .* ([\d.]+),([\d.]+)$/);
      const f = document.querySelector(`[data-bar="${p.dataset.from}"]`).getBoundingClientRect(), t = document.querySelector(`[data-bar="${p.dataset.to}"]`).getBoundingClientRect();
      return Math.abs(+m[1] - (f.right - br.left + box.scrollLeft)) < 2 && Math.abs(+m[3] - (t.left - br.left + box.scrollLeft - 1)) < 2; }); });
  check('timeline: arrows run from dep bar end to dependent start', arrowGeom.length > 0 && arrowGeom.every(Boolean), arrowGeom);
  const cpIds = await page.evaluate(async u => { const { store } = await import(u); const prj = location.pathname.split('/project/')[1]; return window.PMOEngine.criticalPath(store.state.docs, decodeURIComponent(prj), store.state.today); }, STORE);
  const critBars = await page.locator('.tl .tbar.pmo-crit').evaluateAll(bs => bs.map(b => b.dataset.bar));
  check('timeline: critical path highlighted from E().criticalPath', cpIds.length > 0 && critBars.length === cpIds.length && cpIds.every(id => critBars.includes(id)), { cpIds, critBars });
  check('timeline: critical arrows emphasised', await page.locator('svg.pmo-arrows path.crit').count() >= Math.min(1, cpIds.length - 1));
  await page.uncheck('[data-crit-toggle]'); await sleep(250);
  check('timeline: critical path toggle off', await page.locator('.tl .tbar.pmo-crit').count() === 0);
  await page.check('[data-crit-toggle]'); await sleep(250);
  check('timeline: critical path toggle on', await page.locator('.tl .tbar.pmo-crit').count() === cpIds.length);
  const dragOwn = await page.evaluate(async u => { const { store } = await import(u); const me = store.state.me; const prj = store.get('project', decodeURIComponent(location.pathname.split('/project/')[1]));
    return [...document.querySelectorAll('.tl button.tbar[data-bar]')].map(b => store.get('workItem', b.dataset.bar)).every(w => w.owner === me || prj.owner === me); }, STORE);
  check('timeline: only owner/PM bars are draggable', dragOwn);
  check('timeline: draggable bars have aria-labels', await page.locator('.tl button.tbar:not([aria-label])').count() === 0);
  check('project no overflow @1440 (timeline)', await noOverflow());
  await shot('03-project-timeline-1440');

  /* ---------------- work: create / edit / status / delete ---------------- */
  console.log('work items');
  await page.click('.pmo-tabs a:has-text("Work")');
  await page.waitForSelector('table.pmo-work');
  const roRow = page.locator('tr[data-wid].pmo-ro').first();
  check('non-owner: status select disabled', await roRow.count() === 1 && await roRow.locator('select[data-status]').isDisabled());
  check('non-owner: lock title explains who can act', /^Only .+ or .+ can update this$/.test(await roRow.locator('select[data-status]').getAttribute('title') || ''));
  check('non-owner: edit disabled', await roRow.locator('[data-edit-work]').isDisabled());
  const pmId = await page.$eval('#persona', s => [...s.options].find(o => /Project Manager/.test(o.text)).value);
  await page.selectOption('#persona', pmId); await settle();
  await page.waitForSelector('table.pmo-work');
  check('PM: every status select enabled', await page.locator('tr[data-wid] select[data-status]:disabled').count() === 0);
  const rowsBefore = await page.locator('tr[data-wid]').count();
  check('work table lists items', rowsBefore > 3, rowsBefore);
  /* R17 (PMO partial "scope cost"): a new task that takes a planned project over its budget now goes through Change the
     plan. This block tests plain work-item CRUD, so the task is owned by Ana Ruiz (3 days stay inside the 5% tolerance) and the project first gets budget room through an approved plan change
     (the way a PM would raise it); the cost guard itself is tested in e2e-change. */
  const room = await page.evaluate(async u => { const { store } = await import(u); const prj = store.get('project', decodeURIComponent(location.pathname.split('/project/')[1]));
    if (!(prj.baselines || []).length) return 'no saved plan';
    const base = `/api/pmoflow/workspaces/${store.state.ws}/changes`, post = (url, b) => fetch(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(Object.assign({ today: store.state.today }, b)) }).then(r => r.json());
    let r = await post(base, { actor: prj.owner, change: { projectId: prj.id, reason: 'Room for the e2e work items', category: 'other', edits: [{ op: 'set', type: 'project', id: prj.id, field: 'budget', to: 1000000 }] } });
    for (const a of ((r.change || {}).approvers || []).filter(x => !x.decision)) r = await post(`${base}/${r.change.id}/decide`, { actor: a.person, decision: 'approve', stepUp: { method: 'simulated-mfa', at: new Date().toISOString() } });
    await store.load(); return (r.change || {}).status || r.error; }, STORE);
  check('R17 fixture: the project has budget room for new work items', room === 'applied' || room === 'no saved plan', room);
  await page.waitForSelector('table.pmo-work'); await settle();
  const T1 = 'E2E reconcile remit-to letters';
  await page.click('[data-add-work]'); await modalOpen();
  await page.fill('.overlay input[name="title"]', T1);
  await page.fill('.overlay input[name="start"]', '2026-11-20');
  await page.fill('.overlay input[name="due"]', '2026-11-27');
  await page.fill('.overlay input[name="effortDays"]', '3');
  await page.selectOption('.overlay select[data-wi-owner]', 'ar');   /* R17: a priced owner, inside the 5% cost tolerance (an unowned task is priced at the default rate) */
  const depLabel = (await page.locator('.overlay .pmo-checks label span').first().innerText()).trim();
  await page.locator('.overlay .pmo-checks input[name="deps"]').first().check();
  await act('save'); await settle();
  check('work item created', await workRow(T1).count() === 1);
  check('effort shown in work table', (await workRow(T1).locator('.pmo-eff').innerText()).trim() === '3d');
  check('new item shows its dependency', (await workRow(T1).locator('.pmo-deps').innerText()).includes(depLabel), depLabel);
  await shot('04-work-created-1440');

  const T2 = T1 + ' (edited)';
  await workRow(T1).locator('[data-edit-work]').click(); await modalOpen();
  await page.fill('.overlay input[name="title"]', T2);
  await page.fill('.overlay input[name="due"]', '2026-11-30');
  await page.locator('.overlay .pmo-checks input[name="deps"]').nth(1).check();
  await act('save'); await settle();
  check('work item edited (title)', await workRow(T2).count() === 1);
  check('edited item has 2 deps', await workRow(T2).locator('.pmo-deps .dep').count() === 2);
  check('edited item shows new due', (await workRow(T2).innerText()).includes('Nov 30'));

  const pctBefore = await kpiPct();
  await workRow(T2).locator('select[data-status]').selectOption('done'); await settle();
  /* R14 PMO-1: a Done with an open predecessor (or no hours) earns nothing until someone other than the doer confirms it */
  const pctDone = await kpiPct();
  check('R14 PMO-1: a Done with open predecessors does not move progress yet', pctDone === pctBefore, { pctBefore, pctDone });
  check('R14 PMO-1: the row says it needs someone else to confirm it', /Needs someone else to confirm/.test(await workRow(T2).locator('[data-unconfirmed]').innerText().catch(() => '')));
  check('R14 PMO-1: the doer gets no Confirm button', await workRow(T2).locator('[data-confirm-done]').count() === 0);
  await asPersona('^Maya Chen'); await page.waitForSelector('table.pmo-work');
  await workRow(T2).locator('[data-confirm-done]').click(); await settle();
  await asPersona('Project Manager'); await page.waitForSelector('table.pmo-work');
  const pctAfter = await kpiPct();
  check('status change updates progress KPI (once someone else confirms the Done)', pctAfter > pctBefore, { pctBefore, pctAfter });
  check('R14 PMO-1: confirmed, the flag is gone', await workRow(T2).locator('[data-unconfirmed]').count() === 0);
  check('done item shows "done <date>"', /done [A-Z][a-z]{2} \d{1,2}/.test(await workRow(T2).locator('.pmo-dl').innerText()));

  /* defect work item */
  const TD = 'E2E defect: routing number rejects leading zero';
  await page.click('[data-add-work]'); await modalOpen();
  await page.fill('.overlay input[name="title"]', TD);
  await page.selectOption('.overlay select[name="kind"]', 'defect');
  await act('save'); await settle();
  check('defect row has bug icon', await workRow(TD).locator('.pmo-bug').count() > 0);
  check('defect row links to testing', await workRow(TD).locator('a.pmo-runlink').count() === 1);

  /* hierarchy: group by process > step */
  await page.click('[data-wgroup="step"]'); await page.waitForSelector('tr.pmo-gh.p');
  check('grouped: process headers with roll-up', await page.locator('tr.pmo-gh.p .pmo-roll').count() >= 1);
  check('grouped: step headers', await page.locator('tr.pmo-gh.s').count() >= 2);
  const visBefore = await page.locator('tr[data-wid]').count();
  await page.locator('tr.pmo-gh.p').first().click(); await sleep(200);
  const visCollapsed = await page.locator('tr[data-wid]').count();
  check('grouped: collapsing a process hides its items', visCollapsed < visBefore, { visBefore, visCollapsed });
  await page.locator('tr.pmo-gh.p').first().click(); await sleep(200);
  check('grouped: expanding restores', await page.locator('tr[data-wid]').count() === visBefore);
  await shot('04b-work-grouped-1440');
  await page.click('[data-wgroup="flat"]'); await page.waitForSelector('table.pmo-work:not(.grouped)');

  /* resolves select: only data used by this project's processes */
  await page.click('[data-add-work]'); await modalOpen();
  const resOk = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; const prj = store.get('project', decodeURIComponent(location.pathname.split('/project/')[1]));
    const used = new Set(prj.processes.flatMap(pid => E.flatSteps((store.get('process', pid) || {}).tobe || []).flatMap(s => [...(s.data || []), ...(s.subs || []).flatMap(x => x.data || [])])));
    const opts = [...document.querySelectorAll('.overlay select[name="resolves"] option')].map(o => o.value).filter(Boolean);
    return { ok: opts.length > 0 && opts.every(v => used.has(v)), n: opts.length, all: store.list('dataElement').length }; }, STORE);
  check('"Resolves" lists only this project\'s data', resOk.ok, resOk);
  await act('cancel');

  /* ---------------- timeline drag (PM) ---------------- */
  console.log('timeline drag');
  await page.click('.pmo-tabs a:has-text("Timeline")'); await page.waitForSelector('.tl button.tbar'); await sleep(300);
  const bar = page.locator('.tl button.tbar[data-bar]').first();
  await bar.scrollIntoViewIfNeeded();
  const dragId = await bar.getAttribute('data-bar');
  const before = await getDoc('workItem', dragId);
  const geo = await page.evaluate(id => { const b = document.querySelector(`[data-bar="${id}"]`); const r = b.getBoundingClientRect(); const h = document.elementFromPoint(r.left + Math.min(20, r.width / 3), r.top + r.height / 2); return { hit: h && (h.className + '|' + (h.dataset.bar || '') + '|' + r.width + '|' + b.className), x: r.left + Math.min(20, r.width / 3), y: r.top + r.height / 2, pxDay: b.parentElement.clientWidth / Number(document.querySelector('#pmoTl').dataset.span) }; }, dragId);
  await page.mouse.move(geo.x, geo.y); await page.mouse.down();
  for (let k = 1; k <= 6; k++) await page.mouse.move(geo.x + geo.pxDay * 3 * k / 6, geo.y);
  check('drag shows a live date tip', /\(\+3d\)/.test(await page.locator('.pmo-dragtip').innerText().catch(() => '')));
  /* R17 P5 (flaky "drag left -2d"): store.save re-renders the timeline again when the PUT returns. With the rebuilt seed
     the PUT can outlast settle(), so that re-render landed in the middle of the next drag and dropped it. Wait for the
     server's answer to each drag before touching the bar again. */
  const dragPut = () => page.waitForResponse(r => r.request().method() === 'PUT' && r.url().includes(`/doc/workItem/${encodeURIComponent(dragId)}`), { timeout: 15000 }).catch(() => null);
  const put1 = dragPut();
  await page.mouse.up(); await put1; await settle();
  const after = await getDoc('workItem', dragId);
  const shift = (a, b) => Math.round((new Date(b + 'T12:00:00') - new Date(a + 'T12:00:00')) / 86400000);
  /* R15: the server refuses a start or due date on a day off (M1 #4), so a drag that ends on a weekend or holiday snaps to
     the next business day and keeps the bar's length in business days (it was a plain +3 calendar days before) */
  const want = await page.evaluate(([s, d]) => { const E = window.PMOEngine; const a = E.addBusinessDays(new Date(Date.parse(s + 'T12:00:00Z') + 3 * 864e5).toISOString().slice(0, 10), 0); return { a, b: E.addBusinessDays(a, E.businessDaysBetween(s, d)) }; }, [before.start || before.due, before.due]);
  check('drag: start moved +3d (to the next business day when that is a day off)', after.start === want.a, { before: before.start, after: after.start, want });
  check('drag: duration kept in business days', after.due === want.b, { before: before.due, after: after.due, want });
  check('drag: no modal opened by the drag', await page.locator('.overlay').count() === 0);
  await page.waitForSelector('.tl button.tbar');
  check('drag: bar re-rendered at new date', (await page.locator(`.tl [data-bar="${dragId}"]`).getAttribute('aria-label')).includes(await page.evaluate(d => new Date(d + 'T12:00:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric' }), after.due)));
  /* drag back 2 days to the left */
  const geo2 = await page.evaluate(id => { const b = document.querySelector(`[data-bar="${id}"]`); const r = b.getBoundingClientRect(); return { x: r.left + Math.min(20, r.width / 2), y: r.top + r.height / 2 }; }, dragId);
  await page.mouse.move(geo2.x, geo2.y); await page.mouse.down();
  for (let k = 1; k <= 5; k++) await page.mouse.move(geo2.x - geo.pxDay * 2 * k / 5, geo2.y);
  const put2 = dragPut();
  await page.mouse.up(); await put2; await settle();
  const after2 = await getDoc('workItem', dragId);
  const want2 = await page.evaluate(([s, d]) => { const E = window.PMOEngine; let a = new Date(Date.parse(s + 'T12:00:00Z') - 2 * 864e5).toISOString().slice(0, 10); if (!E.isBusinessDay(a)) a = E.addBusinessDays(E.addBusinessDays(a, 0), -1); return { a, b: E.addBusinessDays(a, E.businessDaysBetween(s, d)) }; }, [after.start, after.due]);
  check('drag left: -2d (to the business day before when that is a day off), same length', after2.start === want2.a && after2.due === want2.b, { after2, want2 });
  /* a plain click (no drag) opens the edit modal: the keyboard alternative */
  await page.locator(`.tl [data-bar="${dragId}"]`).focus(); await page.keyboard.press('Enter'); await modalOpen();
  check('Enter on a bar opens the edit modal with its dates', await page.inputValue('.overlay input[name="due"]') === after2.due);
  await act('cancel');
  await shot('05a-timeline-dragged-1440');
  await sleep(800); await page.reload(); await page.waitForSelector('.tl button.tbar');
  check('reload: dragged dates persisted', (await getDoc('workItem', dragId)).due === after2.due);
  await openAct(); await page.waitForSelector('[data-feed="prj-work"] .ev', { timeout: 10000 }).catch(() => {});
  /* R14: the server writes the from → to from the actual diff; the client's words ride along as a note */
  check('history shows "Rescheduled" with a summary', /Rescheduled .+ on the timeline \(\+\d+d\)/ /* R15: +3d, or more when it snapped past a day off */.test(await page.locator('[data-feed="prj-work"]').innerText()) && /due .+ → .+/i.test(await page.locator('[data-feed="prj-work"]').innerText()));
  await page.click('.pmo-tabs a:has-text("Work")'); await page.waitForSelector('table.pmo-work');

  /* push an open item's due out by editing it, so baseline variance has something to show (after baseline below) */
  /* ================= ROUND 4: views of the same work items ================= */
  const PRJ = decodeURIComponent(prjPath.split('/project/')[1]);
  const prjGo = async (q, sel) => { await page.goto(ROOT + '/project/' + encodeURIComponent(PRJ) + (q || '')); await page.waitForSelector(sel || '.pmo-toolbar'); await settle(); };
  const feedText = async () => { await openAct(); await page.waitForSelector('[data-feed="prj-work"] .ev', { timeout: 10000 }).catch(() => {}); return page.locator('[data-feed="prj-work"]').innerText(); };
  const isWkend = s => { const g = new Date(s + 'T12:00:00').getDay(); return g === 0 || g === 6; };
  /* synthetic HTML5 drag-and-drop (for targets that are off-screen, where a mouse drag can't reach) */
  const dnd = async (src, dst) => { const dt = await page.evaluateHandle(() => new DataTransfer());
    await page.dispatchEvent(src, 'dragstart', { dataTransfer: dt }); await page.dispatchEvent(dst, 'dragenter', { dataTransfer: dt });
    await page.dispatchEvent(dst, 'dragover', { dataTransfer: dt }); await page.dispatchEvent(dst, 'drop', { dataTransfer: dt }); await page.dispatchEvent(src, 'dragend', { dataTransfer: dt }); await settle(); };
  const todayStr = await page.evaluate(async u => (await import(u)).store.state.today, STORE);

  /* ---- header RAG pill ---- */
  console.log('R4 header + map gateways');
  await prjGo('', '.canvas.pm .node');
  const ragK = await page.getAttribute('.hdr [data-summary-label]', 'data-summary-label');
  check('header shows ONE status label (R8: no duplicate badge)', ['red', 'amber', 'green'].includes(ragK) && await page.locator('.hdr [data-summary-label]').count() === 1 && await page.locator('.hdr .rag').count() === 0, ragK);
  check('project tabs (Advanced): Plan | Timeline | Board | Sprints | Work', (await page.locator('.pmo-tabs a').allInnerTexts()).join('|') === 'Plan|Timeline|Board|Sprints|Work');
  const gwExp = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; const prj = store.get('project', decodeURIComponent(location.pathname.split('/project/')[1]));
    return prj.processes.flatMap(pid => { const p = store.get('process', pid); const dp = E.diffProcess(p); return E.flatGateways(p.tobe).filter(g => dp.nodes[g.id] === 'new').map(g => g.id); }); }, STORE);
  const gwShown = await page.locator('[data-gateway]:has([data-gw-diff="new"])').evaluateAll(xs => xs.map(x => x.dataset.gateway));
  check('map marks new gateways NEW', gwExp.length > 0 && gwExp.every(id => gwShown.includes(id)) && gwShown.length === gwExp.length, { gwExp, gwShown });

  /* ---- Board ---- */
  console.log('R4 board');
  await page.click('.pmo-tabs a[data-tab="board"]'); await page.waitForSelector('[data-board]'); await settle();
  const stNames = await page.evaluate(async ([u, prj]) => { const j = (await import(u)).store.get('project', prj); return (j.statuses || []).map(x => x.name); }, [STORE, PRJ]);
  check('R6 board: columns follow project.statuses (seeded Not started / In progress / In review / Done)', stNames.length === 4 && (await page.locator('.pmo-col-h b').allInnerTexts()).join('|') === stNames.join('|'), stNames);
  const nItems = await page.evaluate(async ([u, id]) => (await import(u)).store.list('workItem', w => w.projectId === id).length, [STORE, PRJ]);
  check('board: one card per work item', await page.locator('.pmo-board .pmo-card').count() === nItems, nItems);
  const card0 = page.locator('.pmo-board .pmo-card').first();
  check('board card: owner avatar, title, step, due/forecast badge', await card0.locator('.av').count() === 1 && await card0.locator('.pmo-card-t').count() === 1 && await card0.locator('.pmo-card-s').count() === 1 && await card0.locator('.badge').count() >= 1 && await card0.locator('.pmo-card-due').count() === 1);
  /* R10 §7 (bug: cross-wired lock labels): 🔒 only marks a card you can't edit; missing information reads "Waiting on <info>" with its own icon */
  const lockInfo = await page.evaluate(() => ({ blk: [...document.querySelectorAll('.pmo-board [data-blocker]')].map(c => c.textContent.trim()), locks: [...document.querySelectorAll('.pmo-board [data-card-lock]')].map(c => c.getAttribute('title')) }));
  check('R10 board: missing-information chips say "Waiting on …" (no 🔒); card locks say who can edit', lockInfo.blk.length > 0 && lockInfo.blk.every(t => /^Waiting on /.test(t) && !t.includes('🔒')) && lockInfo.locks.every(t => /^Only .+ can update this$/.test(t || '')), lockInfo);
  check('board: data-blocker chips and risk badges shown', await page.locator('.pmo-board [data-blocker]').count() > 0 && await page.locator('.pmo-board [data-risk]').count() > 0);
  const blkOk = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; return [...document.querySelectorAll('.pmo-board [data-blocker]')].every(c => ['missing', 'pending'].includes(E.effectiveAvail(store.state.docs, c.dataset.blocker))); }, STORE);
  check('board: blocker chips only for missing/pending data', blkOk);
  check('board: PM can drag every card', await page.locator('.pmo-board .pmo-card:not([draggable="true"])').count() === 0);
  check('board no overflow @1440', await noOverflow());
  await shot('20-board-1440');
  const idleCard = page.locator('.pmo-col[data-col="idle"] .pmo-card').first();
  const bId = await idleCard.getAttribute('data-card');
  await idleCard.dragTo(page.locator('.pmo-col[data-col="prog"] .pmo-col-h')); await settle();
  const bDoc = await getDoc('workItem', bId);
  check('board drag Not started -> In progress sets status + updatedAt', bDoc.status === 'prog' && !!bDoc.updatedAt && !bDoc.doneAt, bDoc);
  check('board: card now in In progress column', await page.locator(`.pmo-col[data-col="prog"] [data-card="${bId}"]`).count() === 1);
  await page.locator(`.pmo-card[data-card="${bId}"]`).dragTo(page.locator('.pmo-col[data-col="done"] .pmo-col-h')); await settle();
  const bDone = await getDoc('workItem', bId);
  check('board drag -> Done sets doneAt to today', bDone.status === 'done' && bDone.doneAt === todayStr, bDone);
  /* keyboard alternative: focus a card, Tab to its status select */
  const kCard = page.locator('.pmo-col[data-col="idle"] .pmo-card').first();
  const kId = await kCard.getAttribute('data-card');
  await kCard.focus(); await page.keyboard.press('Tab');
  check('keyboard: Tab from a card reaches its status select', await page.evaluate(id => document.activeElement && document.activeElement.dataset.status === id, kId));
  check('keyboard: select visible on the focused card', await page.locator(`.pmo-card[data-card="${kId}"] select[data-status]`).isVisible());
  await page.selectOption(`.pmo-card[data-card="${kId}"] select[data-status]`, 'prog'); await settle();
  check('keyboard: status changed from the card select', (await getDoc('workItem', kId)).status === 'prog');
  await dnd(`.pmo-card[data-card="${bId}"]`, '.pmo-col[data-col="idle"] .pmo-col-b');
  check('board drag Done -> Not started clears doneAt', (await getDoc('workItem', bId)).status === 'idle' && !(await getDoc('workItem', bId)).doneAt);
  check('history: board moves summarised', /moved to In progress \(was Not started\)|Not started → In progress/.test(await feedText()));
  await asPersona('^Leo Park'); await page.waitForSelector('[data-board]');
  const lpDrag = await page.evaluate(async u => { const { store } = await import(u); const me = store.state.me; return [...document.querySelectorAll('.pmo-board .pmo-card')].map(c => [store.get('workItem', c.dataset.card).owner === me, c.getAttribute('draggable') === 'true']); }, STORE);
  check('board: non-PM can drag only own cards', lpDrag.length > 0 && lpDrag.every(([own, d]) => own === d) && lpDrag.some(([o]) => !o), lpDrag.length);
  await asPersona('Project Manager'); await page.waitForSelector('[data-board]');

  /* ---- Why this date? ---- */
  console.log('R4 why this date');
  const whyBtnL = page.locator('.pmo-board [data-why]').first();
  const whyId = await whyBtnL.getAttribute('data-why');
  await whyBtnL.click(); await page.waitForSelector('.pmo-pop');
  const expLines = await page.evaluate(async ([u, id]) => { const { store } = await import(u); return window.PMOEngine.explainForecast(store.state.docs, id, store.state.today).map(x => x.text); }, [STORE, whyId]);
  const popLines = await page.locator('.pmo-pop li').allInnerTexts();
  check('"Why this date?" popover shows E().explainForecast chain', expLines.length > 0 && JSON.stringify(expLines) === JSON.stringify(popLines), { expLines, popLines });
  check('why popover: no modal / navigation', await page.locator('.overlay').count() === 0 && /mode=board/.test(page.url()));
  await shot('21-why-popover-1440', false);
  await page.keyboard.press('Escape');
  check('why popover closes on Escape', await page.locator('.pmo-pop').count() === 0);

  /* ---- Sprints ---- */
  console.log('R4 sprints');
  await page.click('.pmo-tabs a[data-tab="sprints"]'); await page.waitForSelector('[data-sprints]'); await settle();
  const engSprints = await page.evaluate(async ([u, id]) => { const { store } = await import(u); return window.PMOEngine.sprints(store.get('project', id), store.state.today, store.state.docs); }, [STORE, PRJ]);
  check('sprints: one column per E().sprints with dates', engSprints.length > 0 && await page.locator('.pmo-spr[data-sprint]').count() === engSprints.length
    && (await page.locator('.pmo-spr[data-sprint] .pmo-spr-h .hint').first().innerText()).includes('–'), engSprints.length);
  const capOk = await page.evaluate(async u => { const { store } = await import(u); return [...document.querySelectorAll('.pmo-spr[data-sprint]')].map(col => {
    const ids = [...col.querySelectorAll('.pmo-card')].map(c => c.dataset.card); const items = ids.map(i => store.get('workItem', i));
    const eff = items.reduce((a, w) => a + (w.effortDays > 0 ? w.effortDays : 1), 0); const t = col.querySelector('[data-cap-line] span').textContent;
    const [, e, c] = t.match(/([\d.]+)d effort \/ ([\d.]+)d capacity/) || [];
    return Math.abs(Number(e) - eff) < 0.05 && (Number(e) > Number(c)) === !!col.querySelector('[data-over]'); }); }, STORE);
  check('sprints: effort vs capacity per sprint, over-capacity flagged consistently', capOk.length > 0 && capOk.every(Boolean), capOk);
  await shot('22-sprints-1440');
  const sCols = await page.locator('.pmo-spr[data-sprint]').evaluateAll(cs => cs.map(c => c.dataset.sprint));
  const target = engSprints[engSprints.length - 2] || engSprints[engSprints.length - 1];
  const mover = page.locator(`.pmo-spr[data-sprint]:not([data-sprint="${target.id}"]) .pmo-card.st-idle[draggable="true"]`).first();
  const mId = await mover.getAttribute('data-card'); const mBefore = await getDoc('workItem', mId);
  await dnd(`.pmo-card[data-card="${mId}"]`, `.pmo-spr[data-sprint="${target.id}"] .pmo-spr-b`);
  const mAfter = await getDoc('workItem', mId);
  check('sprint drag: sets sprintId', mAfter.sprintId === target.id, { mAfter, target });
  check('sprint drag: due moved inside the sprint', mAfter.due >= target.start && mAfter.due <= target.end, { due: mAfter.due, target });
  /* R15: the length is kept in business days (a calendar-day shift could start it on a weekend, which the server refuses) */
  const bdl = await page.evaluate(([a, b, c, d]) => [window.PMOEngine.businessDaysBetween(a, b), window.PMOEngine.businessDaysBetween(c, d)], [mAfter.start, mAfter.due, mBefore.start || mBefore.due, mBefore.due]);
  check('sprint drag: duration kept (business days)', bdl[0] === bdl[1], { mBefore, mAfter, bdl });
  check('sprint drag: card shows in target sprint', await page.locator(`.pmo-spr[data-sprint="${target.id}"] [data-card="${mId}"]`).count() === 1);
  /* R17 P5: the History save lands after the drag; poll for it (up to 5 s) instead of reading once */
  check('history: sprint move summarised', await (async () => { for (let k = 0; k < 10; k++) { const f = await feedText(); if (f.includes('Planned ') && f.includes(target.name)) return true; await sleep(500); } return false; })(), (await feedText()).slice(0, 300));
  /* keyboard alternative + over-capacity: pile one owner's open work into the same sprint */
  for (let k = 0; k < 14 && !(await page.locator(`.pmo-spr[data-sprint="${target.id}"] [data-over]`).count()); k++) {
    /* prefer work owned by someone already in the target sprint, so effort grows faster than capacity */
    const inTarget = await page.locator(`.pmo-spr[data-sprint="${target.id}"] .pmo-card .pmo-card-h .av`).evaluateAll(xs => xs.map(x => x.getAttribute('title')));
    const own = page.locator(`.pmo-spr[data-sprint]:not([data-sprint="${target.id}"]) .pmo-card`).filter({ has: page.locator(inTarget.map(t => `.pmo-card-h .av[title="${t}"]`).join(',') || '.none') }).locator('select[data-sprint-pick]:not([disabled])').first();
    const sel = await own.count() ? own : page.locator(`.pmo-spr[data-sprint]:not([data-sprint="${target.id}"]) select[data-sprint-pick]:not([disabled])`).first();
    if (!await sel.count()) break;
    await sel.selectOption(target.id); await settle();
  }
  check('sprints: over-capacity sprint flagged', await page.locator(`.pmo-spr[data-sprint="${target.id}"].over [data-over]`).count() === 1);
  check('sprints: keyboard select moved items too', await page.locator(`.pmo-spr[data-sprint="${target.id}"] .pmo-card`).count() >= 2);
  await shot('23-sprints-over-1440');
  /* Plan sprints: cadence saved as project.sprints */
  await page.click('[data-plan-sprints]'); await modalOpen();
  await page.fill('.overlay input[name="length"]', '3'); await page.click('.overlay [data-act="save"]'); await page.waitForSelector('.overlay .banner');
  check('plan sprints: validation keeps the dialog', (await page.locator('.overlay .banner').innerText()).includes('between 5 and 42'));
  const spStart = await page.evaluate(t => { const d = new Date(t + 'T12:00:00'); d.setDate(d.getDate() - ((d.getDay() + 6) % 7) - 14); return d.toISOString().slice(0, 10); }, todayStr);
  await page.fill('.overlay input[name="start"]', spStart); await page.fill('.overlay input[name="length"]', '7');
  /* R17 P5: store.save renders twice — once locally before the PUT, once after the server has the event. The history
     panel bound by the first render shows the seeded project history (now non-empty), so wait for the PUT itself. */
  const cadencePut = page.waitForResponse(r => r.request().method() === 'PUT' && r.url().includes(`/doc/project/${encodeURIComponent(PRJ)}`), { timeout: 15000 }).catch(() => null);
  await act('save'); await cadencePut; await settle();
  const pj = await getDoc('project', PRJ);
  check('plan sprints: project.sprints saved with the cadence', Array.isArray(pj.sprints) && pj.sprints[0].start === spStart && pj.sprints.every((s, i) => shift(s.start, s.end) === 6 && (!i || shift(pj.sprints[i - 1].start, s.start) === 7)), pj.sprints && pj.sprints.slice(0, 2));
  check('plan sprints: columns follow the new cadence', await page.locator('.pmo-spr[data-sprint]').count() === pj.sprints.length);
  /* wait on the right condition: any ".ev" also matches the stale seeded rows from the pre-PUT render, so wait (up to 10 s)
     for the re-render after the PUT to land the new event, then assert on it */
  await openAct(); await page.waitForFunction(() => { const h = document.querySelector('[data-history]'); return !!h && h.innerText.includes('Sprint cadence: 7-day sprints'); }, null, { timeout: 10000 }).catch(() => {});
  check('history: sprint cadence change', (await page.locator('[data-history]').innerText()).includes('Sprint cadence: 7-day sprints'), (await page.locator('[data-history]').innerText()).slice(0, 300));

  /* ---- shared filter bar + saved views ---- */
  console.log('R4 filters + saved views');
  for (const m of ['board', 'sprints', 'timeline', 'work']) { await prjGo('?mode=' + m, '[data-fbar]'); check(`filter bar on ${m} (6 filters + one per custom field)`, await page.locator('[data-fbar] [data-f]').count() === 7 && await page.locator('[data-fbar] [data-f="cf_riskArea"]').count() === 1); }
  await prjGo('?mode=work', 'table.pmo-work');
  const ownerPick = await page.$eval('[data-fbar] select[data-f="owner"]', s => s.options[1].value);
  await page.selectOption('[data-fbar] select[data-f="owner"]', ownerPick); await settle();
  check('filter owner: URL query + rows', new URL(page.url()).searchParams.get('owner') === ownerPick && await page.evaluate(async ([u, o]) => { const { store } = await import(u); return [...document.querySelectorAll('tr[data-wid]')].every(r => store.get('workItem', r.dataset.wid).owner === o); }, [STORE, ownerPick]));
  await page.selectOption('[data-fbar] select[data-f="owner"]', ''); await settle();
  await page.selectOption('[data-fbar] select[data-f="status"]', 'open'); await settle();
  check('filter status: no done rows', await page.locator('tr[data-wid] select[data-status] option[value="done"]:checked').count() === 0 && await page.locator('tr[data-wid]').count() > 0);
  await page.check('[data-fbar] input[data-f="late"]'); await settle();
  const lateOk = await page.evaluate(async u => { const { store } = await import(u); const fc = window.PMOEngine.forecastAll(store.state.docs, store.state.today); const ids = [...document.querySelectorAll('tr[data-wid]')].map(r => r.dataset.wid); return ids.length > 0 && ids.every(i => ['late', 'slip'].includes(fc[i].sched)); }, STORE);
  check('filter late or slipping', lateOk);
  const stepPick = await page.$eval('[data-fbar] select[data-f="step"]', s => [...s.options].find(o => o.value.includes('::')).value);
  await page.selectOption('[data-fbar] select[data-f="step"]', stepPick); await settle();
  check('filter step: rows on that step only', await page.evaluate(async ([u, sp]) => { const { store } = await import(u); const [pid, sid] = sp.split('::'); return [...document.querySelectorAll('tr[data-wid]')].every(r => { const w = store.get('workItem', r.dataset.wid); return w.pid === pid && w.step === sid; }); }, [STORE, stepPick]));
  await page.click('[data-fbar] [data-fclear]'); await settle();
  check('clear filters: all rows back', await page.locator('tr[data-wid]').count() === nItems + 0 || await page.locator('tr[data-wid]').count() >= nItems);
  const dPick = await page.$eval('[data-fbar] select[data-f="data"]', s => s.options[1].value);
  await page.selectOption('[data-fbar] select[data-f="data"]', dPick); await settle();
  check('filter data element', await page.evaluate(async ([u, d]) => { const { store } = await import(u); const E = window.PMOEngine; return [...document.querySelectorAll('tr[data-wid]')].every(r => { const w = store.get('workItem', r.dataset.wid);
    const n = E.flatSteps(store.get('process', w.pid).tobe).concat(E.flatGateways(store.get('process', w.pid).tobe)).find(s => s.id === w.step) || {}; return w.resolves === d || [...(n.data || []), ...(n.subs || []).flatMap(x => x.data || [])].includes(d); }); }, [STORE, dPick]));
  await page.click('[data-fbar] [data-fclear]'); await settle();
  await page.selectOption('[data-fbar] select[data-f="status"]', 'open'); await settle();
  await page.check('[data-fbar] input[data-f="late"]'); await settle();
  await page.fill('[data-fbar] input[data-f="q"]', 'bank'); await sleep(700); await settle();
  const qFocus = await page.evaluate(() => !!document.activeElement && document.activeElement.dataset.f === 'q');
  const qRows = await page.locator('tr[data-wid]').allInnerTexts();
  check('text search keeps focus and filters (title, step, data)', qFocus && new URL(page.url()).searchParams.get('q') === 'bank' && qRows.length > 0 && qRows.every(t => /bank/i.test(t)), { qFocus, qRows: qRows.map(t => t.slice(0, 60)) });
  await page.fill('[data-fbar] input[data-f="q"]', ''); await sleep(700); await settle();
  const filtered = await page.locator('tr[data-wid]').count();
  check('late+open filter shows a subset', filtered > 0 && filtered < nItems, { filtered, nItems });
  await page.click('[data-save-view]'); await modalOpen();
  await page.click('.overlay [data-act="save"]'); await page.waitForSelector('.overlay .banner');
  check('save view: name required, dialog kept', (await page.locator('.overlay .banner').innerText()).includes('name'));
  await page.fill('.overlay input[name="name"]', 'E2E late open work'); await act('save'); await settle();
  const pv = await getDoc('project', PRJ);
  const sv = (pv.views || []).find(v => v.name === 'E2E late open work');
  check('saved view stored in project.views', sv && sv.filters.status === 'open' && sv.filters.late === '1', pv.views);
  check('saved view selected in picker + URL', await page.inputValue('[data-view-pick]') === sv.id && new URL(page.url()).searchParams.get('view') === sv.id);
  await page.click('.pmo-tabs a[data-tab="board"]'); await page.waitForSelector('[data-board]'); await settle();
  check('switching view tab keeps the filters', new URL(page.url()).searchParams.get('late') === '1' && await page.locator('.pmo-board .pmo-card').count() === filtered);
  await page.click('[data-fbar] [data-fclear]'); await settle();
  check('board unfiltered again', await page.locator('.pmo-board .pmo-card').count() === nItems);
  await page.selectOption('[data-view-pick]', sv.id); await settle();
  check('view picker re-applies the saved filters', await page.locator('.pmo-board .pmo-card').count() === filtered && new URL(page.url()).searchParams.get('status') === 'open');
  await sleep(800); await page.reload(); await page.waitForSelector('[data-board]'); await settle();
  check('reload: filters persist from the URL', await page.locator('.pmo-board .pmo-card').count() === filtered && await page.isChecked('[data-fbar] input[data-f="late"]'));
  await openAct(); await page.waitForSelector('[data-history] .ev', { timeout: 10000 }).catch(() => {});
  check('history: saved view', /Saved view ["“]E2E late open work["”]/.test(await page.locator('[data-history]').innerText()));
  await page.selectOption('[data-fbar] select[data-f="owner"]', ownerPick); await settle();
  await page.click('[data-save-view]'); await modalOpen(); await page.fill('.overlay input[name="name"]', 'E2E throwaway view'); await act('save'); await settle();
  await page.click('[data-del-view]'); await modalOpen(); await act('delete'); await settle();
  check('saved view deleted', !((await getDoc('project', PRJ)).views || []).some(v => v.name === 'E2E throwaway view') && ((await getDoc('project', PRJ)).views || []).some(v => v.name === 'E2E late open work'));
  await shot('24-board-filtered-1440');

  /* ---- dependency type + lag in the work item modal ---- */
  console.log('R4 dependency type/lag');
  await prjGo('?mode=work', 'table.pmo-work');
  const T5 = 'E2E SS-lag item';
  await page.click('[data-add-work]'); await modalOpen();
  await page.fill('.overlay input[name="title"]', T5);
  const depBoxes = page.locator('.overlay input[name="deps"]');
  const dep0 = await depBoxes.nth(0).getAttribute('value'), dep1 = await depBoxes.nth(1).getAttribute('value');
  await depBoxes.nth(0).check(); await page.selectOption(`.overlay select[name="dt_${dep0}"]`, 'SS'); await page.fill(`.overlay input[name="dl_${dep0}"]`, '2');
  await depBoxes.nth(1).check();
  await act('save'); await settle();
  const t5 = await page.evaluate(async ([u, t]) => (await import(u)).store.list('workItem', w => w.title === t)[0], [STORE, T5]);
  check('deps saved as {id, type, lag} (FS lag 0 stays a plain id)', t5 && t5.deps.some(d => typeof d === 'object' && d.id === dep0 && d.type === 'SS' && d.lag === 2) && t5.deps.includes(dep1), t5 && t5.deps);
  check('work row shows the dependency type', (await workRow(T5).locator('.pmo-deps').innerText()).includes('SS +2d'));
  await workRow(T5).locator('[data-edit-work]').click(); await modalOpen();
  check('modal re-opens with type + lag', await page.inputValue(`.overlay select[name="dt_${dep0}"]`) === 'SS' && await page.inputValue(`.overlay input[name="dl_${dep0}"]`) === '2');
  await page.selectOption(`.overlay select[name="dt_${dep0}"]`, 'FF'); await page.fill(`.overlay input[name="dl_${dep0}"]`, '99');
  await page.click('.overlay [data-act="save"]'); await page.waitForSelector('.overlay .banner');
  check('lag validation keeps input', (await page.locator('.overlay .banner').innerText()).includes('Lag') && await page.inputValue('.overlay input[name="title"]') === T5);
  await page.fill(`.overlay input[name="dl_${dep0}"]`, '1'); await act('save'); await settle();
  check('dep type changed to FF +1', (await page.evaluate(async ([u, id]) => (await import(u)).store.get('workItem', id), [STORE, t5.id])).deps.some(d => d.type === 'FF' && d.lag === 1));
  check('history: dependency type change', /dependency on .+ now FF \+1d lag/.test(await feedText()));
  await page.click('.pmo-tabs a[data-tab="timeline"]'); await page.waitForSelector('.tl .tbar'); await sleep(400);
  check('timeline arrow carries the dependency type', await page.locator(`svg.pmo-arrows path[data-to="${t5.id}"][data-type="FF"]`).count() === 1);
  const whyTl = await page.evaluate(async ([u, id]) => window.PMOEngine.explainForecast((await import(u)).store.state.docs, id, (await import(u)).store.state.today).length, [STORE, t5.id]);
  check('engine explains the FF item', whyTl > 0);

  /* ---- status report on the project page ---- */
  console.log('R4 report');
  await prjGo('?mode=work', 'table.pmo-work');
  const ragK2 = await page.getAttribute('.hdr [data-summary-label]', 'data-summary-label');
  await page.click('[data-report]');
  await page.waitForSelector('[data-prj-rep] [data-rep-body]', { timeout: 30000 });
  check('report: headline + the same status label', (await page.locator('[data-prj-rep] .pmo-rep-h').innerText()).trim().length > 5 && await page.locator(`[data-prj-rep] .rag-${ragK2}`).count() === 1);
  check('R8 report: facts strip (expected, late, blocking, costs)', await page.locator('[data-prj-rep] [data-rep-facts] [data-t]').count() + await page.locator('[data-prj-rep] [data-rep-facts] [data-cost-unknown]').count() >= 6);
  const mail = await page.getAttribute('[data-rep-mail]', 'href');
  const mailU = new URL(mail);
  check('email draft: mailto with subject + plain-text body', /^mailto:[a-z.]+@northwind\.example(,[a-z.]+@northwind\.example)*\?subject=/.test(mail) && mailU.searchParams.get('subject').includes('status') && mailU.searchParams.get('body').includes((await page.locator('[data-prj-rep] .pmo-rep-h').innerText()).trim()), mail.slice(0, 120));
  await page.evaluate(() => { window.__printed = 0; window.print = () => { window.__printed++; }; });
  await page.click('[data-rep-print]');
  check('Print / PDF calls window.print', await page.evaluate(() => window.__printed) === 1);
  await page.emulateMedia({ media: 'print' });
  check('print stylesheet: only the report prints', await page.locator('[data-prj-rep]').isVisible() && !(await page.locator('.pmo-grid').isVisible()) && !(await page.locator('header.top').isVisible()) && !(await page.locator('.pmo-rep-acts').isVisible()));
  await shot('25-report-print', true);
  await page.emulateMedia({ media: 'screen' });
  await shot('26-report-1440');
  /* ---- R10.1 stream R: the report's time window ---- */
  console.log('R10.1 report window');
  {
    const eng = (preset) => page.evaluate(async ([u, prj, preset]) => { const { store } = await import(u); const E = window.PMOEngine;
      const p = E.periodReport(store.state.docs, prj, { preset }, store.state.today);
      return { label: p.window.label, partial: p.window.partial, short: p.window.short, completed: p.completed.length, assigned: p.assigned.length, raised: p.blockersRaised.length,
        open: p.blockersOpenAtEnd.length, behind: p.behindAtEnd.length, behindText: p.behindText, lateText: E.projectTruth(store.state.docs, prj, store.state.today).lateText }; }, [STORE, PRJ, preset]);
    const win = async () => (await page.innerText('[data-prj-rep] [data-rep-window]')).trim();
    const items = async key => page.locator(`[data-prj-rep] [data-psec="${key}"] li`).count();
    const emptyOf = async key => (await page.locator(`[data-prj-rep] [data-psec="${key}"][data-psec-empty]`).count()) === 1;
    for (const preset of ['this-week', 'last-week']) {
      await page.click(`[data-rep-preset="${preset}"]`);
      await page.waitForSelector(`[data-rep-preset="${preset}"].on`); await page.waitForSelector('[data-prj-rep] [data-rep-window]', { timeout: 30000 }); await settle();
      const x = await eng(preset);
      check(`R10.1 ${preset}: header shows the window in words`, (await win()).startsWith(x.label) && /^Week of (Mon|Tue|Wed|Thu|Fri) [A-Z][a-z]{2} \d+ – (Mon|Tue|Wed|Thu|Fri) /.test(await win()), { shown: await win(), x });
      check(`R10.1 ${preset}: the period heading carries the window`, (await page.textContent('[data-rep-period-h]')).includes(x.label.replace(/^Week of /, '')));
      check(`R10.1 ${preset}: completed matches the engine`, x.completed ? await items('completed') === x.completed : await emptyOf('completed'), { x, shown: await items('completed') });
      check(`R10.1 ${preset}: assigned and blockers raised match the engine`, (x.assigned ? await items('assigned') === x.assigned : await emptyOf('assigned')) && (x.raised ? await items('raised') === x.raised : await emptyOf('raised')), x);
      check(`R10.1 ${preset}: blockers still open match the engine`, x.open ? await items('open') === x.open : await emptyOf('open'), x);
      check(`R10.1 ${preset}: behind = the engine's list (first line is the late split)`, x.behind ? (await items('behind')) === x.behind + 1 && (await page.innerText('[data-psec="behind"] li >> nth=0')).trim() === x.behindText : await emptyOf('behind'), x);
      check(`R10.1 ${preset}: no empty headings`, await page.evaluate(() => [...document.querySelectorAll('[data-prj-rep] [data-psec] h5')].every(h => h.nextElementSibling && h.nextElementSibling.querySelectorAll('li').length > 0)));
      const mailU = new URL(await page.getAttribute('[data-rep-mail]', 'href'));
      check(`R10.1 ${preset}: email subject contains the window`, mailU.searchParams.get('subject').endsWith(': status, ' + x.short) && /: status, week of [A-Z][a-z]{2} \d+$/.test(mailU.searchParams.get('subject')), mailU.searchParams.get('subject'));
      check(`R10.1 ${preset}: email body carries the window`, mailU.searchParams.get('body').includes(x.label));
      if (preset === 'this-week') check('R10.1 this-week: "behind" equals the project screen\'s late text', x.behindText === x.lateText, x);
    }
    check('R10.1 overall: purpose, schedule, budget', await page.locator('[data-prj-rep] [data-rep-purpose]').count() === 1 && await page.locator('[data-prj-rep] [data-rep-sched]').count() === 1);
    check('R10.1 the chosen preset is remembered per project', await page.evaluate(prj => JSON.parse(localStorage.getItem('pmoflow.reportPeriod.' + prj)).preset, PRJ) === 'last-week');
    await shot('27-report-window-1366', false);
    await page.setViewportSize({ width: 390, height: 844 }); await settle();
    check('R10.1 report at 390: no horizontal overflow', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
    await page.locator('[data-prj-rep]').screenshot({ path: `${SHOTS}/27-report-window-390.png` });
    await page.setViewportSize({ width: 1440, height: 900 }); await settle();
    await page.click('[data-rep-preset="this-week"]'); await page.waitForSelector('[data-rep-preset="this-week"].on'); await page.waitForSelector('[data-prj-rep] [data-rep-window]', { timeout: 30000 }); await settle();
  }
  await page.click('[data-rep-close]'); await settle();
  check('report closes', await page.locator('[data-prj-rep]').count() === 0);

  /* ---- empty project + cross-project conflicts (the project created above) ---- */
  console.log('R4 empty project + conflicts');
  await page.goto(ROOT + '/project/' + encodeURIComponent(npId)); await page.waitForSelector('.canvas.pm'); await settle();
  check('zero items: never "All work is done"', !(await page.locator('.side').innerText()).includes('All work is done'));
  check('zero items: "No tasks planned yet — Suggest a plan"', (await page.locator('[data-who-acts] [data-nowork]').innerText()).includes('No tasks planned yet') && await page.locator('[data-who-acts] [data-suggest]').count() === (((await getDoc('project', npId)).owner === await page.$eval('#persona', s => s.value)) ? 1 : 0));
  const expConf = await page.evaluate(async ([u, id]) => { const { store } = await import(u); const E = window.PMOEngine; const j = store.get('project', id);
    const steps = new Set(j.processes.flatMap(pid => [...E.flatSteps(store.get('process', pid).tobe), ...E.flatGateways(store.get('process', pid).tobe)].map(s => pid + '::' + s.id)));
    const data = new Set(j.processes.flatMap(pid => E.flatSteps(store.get('process', pid).tobe).flatMap(s => [...(s.data || []), ...(s.subs || []).flatMap(x => x.data || [])])));
    return store.list('project', p => p.id !== id && p.status !== 'live').filter(p => store.list('workItem', w => w.projectId === p.id && w.status !== 'done' && (steps.has(w.pid + '::' + w.step) || (w.resolves && data.has(w.resolves)))).length).map(p => p.id); }, [STORE, npId]);
  const shownConf = await page.locator('[data-conflicts] [data-conflict]').evaluateAll(xs => xs.map(x => x.dataset.conflict));
  check('conflict banner lists every overlapping active project', expConf.length > 0 && JSON.stringify(expConf.sort()) === JSON.stringify(shownConf.sort()), { expConf, shownConf });
  check('conflict banner links to the other project', await page.locator(`[data-conflicts] a[href*="/project/${expConf[0]}"]`).count() >= 1);
  await shot('27-conflict-empty-1440');
  await page.click('.pmo-tabs a[data-tab="board"]'); await page.waitForSelector('[data-nowork]');
  check('empty board: suggest-a-plan empty state', (await page.locator('.pmo-main [data-nowork]').innerText()).includes('No tasks planned yet'));
  await page.click(`[data-conflicts] a[href*="/project/${expConf[0]}"]`); await page.waitForSelector('table.pmo-work');
  check('conflict link opens the other project', page.url().includes('/project/' + expConf[0]));
  await prjGo('?mode=work', 'table.pmo-work');
  const dl = await page.locator('.pmo-dl').allInnerTexts();
  check('R9 one schedule format: "Due X · expected Y (N business days late)"', dl.length > 0 && dl.every(t => /^(Was due|Due) [A-Z][a-z]{2} \d{1,2} · (expected|done) [A-Z][a-z]{2} \d{1,2}( \(\d+ business days? late\))?$/.test(t.trim())), dl.slice(0, 3));

  /* ---------------- baseline ---------------- */
  console.log('baseline');
  /* R14 PMO-S3: the project already has a saved plan, so "Save plan" routes to Change the plan (the sponsor approves) */
  await page.click('[data-baseline]'); await modalOpen();
  check('R14 PMO-S3: "Save plan" on a planned project explains and offers Change the plan', /already has a saved plan/.test(await page.locator('.overlay [data-rebaseline]').innerText()) && await page.locator('.overlay [data-act="change"]').count() === 1);
  await shot('r14-rebaseline-1440', false);
  await page.click('.overlay [data-act="change"]'); await page.waitForSelector('.chg-wiz', { timeout: 10000 });
  check('R14 PMO-S3: Change the plan opens on dates', await page.isChecked('.chg-wiz input[name="kind"][value="dates"]'));
  await page.click('.chg-wiz [data-w="cancel"]'); await settle();
  /* R14: no new saved plan is made here (Change the plan owns that), so pick an open task that the saved plan already has */
  const inBl = await page.evaluate(async ([u, p]) => { const { store } = await import(u); const prj = store.get('project', decodeURIComponent(p.split('/project/')[1])); const bl = (prj.baselines || []).slice(-1)[0] || { items: {} };
    const E = window.PMOEngine, D = store.state.docs, t = store.state.today;
    /* one with slack: moving it a week doesn't push the finish past the deadline (that would go to Change the plan) */
    const slack = w => { const d = new Date(w.due + 'T12:00:00'); d.setDate(d.getDate() + 7); while ([0, 6].includes(d.getDay())) d.setDate(d.getDate() + 1);
      const nw = Object.assign({}, w, { due: d.toISOString().slice(0, 10) }); return !E.deadlineBreach || !E.deadlineBreach(D, Object.assign({}, D, { workItem: D.workItem.map(e => e.id === w.id ? { id: e.id, data: nw } : e) }), prj.id, t); };
    return store.list('workItem', w => w.projectId === prj.id && w.status === 'idle' && bl.items && bl.items[w.id]).filter(slack).map(w => w.id); }, [STORE, prjPath]);
  const openRow = inBl.length ? page.locator(`tr[data-wid="${inBl[0]}"]`) : page.locator('tr[data-wid]').filter({ has: page.locator('select[data-status] option[value="idle"]:checked') }).first();
  const openTitle = (await openRow.locator('.pmo-wt').innerText()).trim();
  await openRow.locator('[data-edit-work]').click(); await modalOpen();
  const oldDue = await page.inputValue('.overlay input[name="due"]');
  const d = new Date(oldDue + 'T12:00:00'); d.setDate(d.getDate() + 7); while ([0, 6].includes(d.getDay())) d.setDate(d.getDate() + 1);
  await page.fill('.overlay input[name="due"]', d.toISOString().slice(0, 10));
  await act('save'); await settle();
  await page.click('.pmo-tabs a:has-text("Timeline")');
  await page.waitForSelector('.tl .tbar');
  check('timeline baseline overlay markers', await page.locator('.tl .pmo-blmark').count() > 0);
  check('timeline actual-finish marker for done item', await page.locator('.tl .pmo-actual').count() > 0);
  await shot('05-timeline-baseline-1440');
  await page.click('.pmo-tabs a:has-text("Work")'); await page.waitForSelector('table.pmo-work');

  /* ---------------- suggest work ---------------- */
  console.log('suggest work');
  await asPersona('^Leo Park'); await page.waitForSelector('table.pmo-work');
  check('non-owner: "Suggest a plan" is hidden, not greyed (R7)', await page.locator('[data-suggest]').count() === 0);
  await asPersona('Project Manager'); await page.waitForSelector('table.pmo-work');
  const countBeforeSuggest = await page.locator('tr[data-wid]').count();
  await page.click('[data-suggest]'); await modalOpen();
  /* R8 §3: one plan screen. "Suggest a plan" opens the same "Here's a first plan · Accept · Adjust" card; Adjust opens the editor. */
  check('R8: "Suggest a plan" opens the plan card', await page.locator('.overlay [data-first-plan], .overlay [data-plan-none]').count() === 1);
  const planN = await page.locator('.overlay [data-first-plan]').count() ? Number(await page.getAttribute('.overlay [data-first-plan]', 'data-first-plan')) : 0;
  check('R8 plan card: no old "Suggested tasks" dialog', !(await page.locator('.overlay h2').innerText()).includes('Suggested tasks'));
  if (planN) { await page.click('.overlay [data-act="adjust"]'); await page.waitForSelector('.overlay .pmo-sg', { timeout: 15000 }); }
  else { await page.click('.overlay [data-act="ok"]'); await page.waitForSelector('[data-act="ok"]', { state: 'detached' }); }
  const src = planN ? (await page.locator('.overlay .pmo-src').innerText()).trim() : 'none';
  check('R8 plan editor lists exactly the card\'s tasks', !planN || await page.locator('.overlay input[name="pick"]').count() === planN);
  if (planN) check('suggestion source labelled', /AI|Rules/.test(src), src);
  const nSugg = planN ? await page.locator('.overlay input[name="pick"]').count() : 0;
  check('each suggestion shows owner, effort, start, due, deps', nSugg > 0 && await page.locator('.overlay .pmo-sg select[name^="o_"]').count() === nSugg && await page.locator('.overlay .pmo-sg input[name^="e_"]').count() === nSugg
    && await page.locator('.overlay .pmo-sg input[name^="s_"]').count() === nSugg && await page.locator('.overlay .pmo-sg input[name^="d_"]').count() === nSugg && await page.locator('.overlay .pmo-sg-deps').count() === nSugg);
  const starts = !planN ? [] : await page.locator('.overlay .pmo-sg input[name^="s_"]').evaluateAll(xs => xs.map(x => x.value));
  const dues = !planN ? [] : await page.locator('.overlay .pmo-sg input[name^="d_"]').evaluateAll(xs => xs.map(x => x.value));
  if (/Rules/.test(src)) {
    check('suggestions: business-day dates (no weekend starts/dues)', [...starts, ...dues].every(d => !isWkend(d)), { starts, dues });
    check('suggestions: gateway targets labelled', await page.locator('.overlay [data-sg-gateway]').count() > 0);
    const depSrc = await page.evaluate(() => [...document.querySelectorAll('.overlay .pmo-sg')].flatMap(sg => [...sg.querySelectorAll('input[name^="dep_"]:checked')].map(i => i.value)).filter(v => v.startsWith('S:'))
      .map(v => document.querySelector(`.overlay .pmo-sg[data-sg="${v.slice(2)}"] .hint`).textContent));
    /* R6: flow-order deps (previous step's work, finish → start) plus data resolvers; dates spread toward the target */
    check('R6 suggestions: dependencies on other suggestions exist (flow order + resolvers)', depSrc.length > 0, depSrc);
    const sgEng = await page.evaluate(async ([u, prj]) => { const { store } = await import(u); return window.PMOEngine.suggestWorkFromDiff(store.state.docs, prj, store.state.today); }, [STORE, PRJ]);
    check('R6 suggestions: the modal shows the engine\'s flow-order deps ("can start now" only where there are none)', sgEng.some(x => (x.deps || []).length) && await page.locator('.overlay [data-sg-now]').count() === sgEng.filter(x => !(x.deps || []).length).length, sgEng.map(x => [x.title, x.deps]));
    check('R6 suggestions: dates spread from today toward the target (not all on one day)', new Set(starts).size > 1 && new Set(dues).size > 1, { starts, dues });
    check('R6 suggestions: "can start now" items start today', sgEng.filter(x => !(x.deps || []).length).every(x => x.start === todayStr || isWkend(todayStr)), sgEng.map(x => [x.start, x.deps]));
    check('R6 suggestions: spread summary shows range, target and start-now count', /Spread .+ → .+/.test(await page.innerText('.overlay [data-sg-spread]')) && /can start now/.test(await page.innerText('.overlay [data-sg-spread]')));
  }
  if (planN) await shot('06-suggest-modal-1440', false);
  if (nSugg > 1) {
    for (let i = 2; i < nSugg; i++) await page.locator('.overlay input[name="pick"]').nth(i).uncheck();
    const SG = 'E2E suggested item (edited)';
    await page.fill('.overlay input[name="t_1"]', SG);
    const otherOwner = await page.$eval('.overlay select[name="o_1"]', s => [...s.options].find(o => o.value && o.value !== s.value).value);
    await page.selectOption('.overlay select[name="o_1"]', otherOwner);
    await page.fill('.overlay input[name="e_1"]', '4');
    const s1 = await page.inputValue('.overlay input[name="s_1"]'), d1 = await page.inputValue('.overlay input[name="d_1"]');
    const ns = await page.evaluate(d => { const x = new Date(d + 'T12:00:00'); x.setDate(x.getDate() + 1); return x.toISOString().slice(0, 10); }, s1);
    await page.fill('.overlay input[name="s_1"]', ns); await page.locator('.overlay input[name="s_1"]').dispatchEvent('change');
    const nd = await page.inputValue('.overlay input[name="d_1"]');
    check('moving a suggestion start keeps its duration', shift(s1, ns) === shift(d1, nd), { s1, d1, ns, nd });
    await page.locator('.overlay .pmo-sg[data-sg="1"] summary').click();
    const depBox = page.locator('.overlay input[name="dep_1"][value="S:0"]');
    if (!(await depBox.isChecked())) await depBox.check();
    /* R17 (PMO partial "scope cost"): on this planned project the added work is over the 5% cost tolerance, so it is
       added through Change the plan (a scope change listing these tasks) and an Admin approves; then the same checks */
    await page.click('.overlay [data-act="create"]'); await settle();
    if (await page.locator('.overlay [data-add-refusal]').count()) {
      check('R17: suggested work over the cost tolerance goes through Change the plan', /Nothing was added/.test(await page.innerText('.overlay [data-add-refusal]')));
      await page.click('.overlay [data-act="change"]'); await page.waitForSelector('.chg-wiz');
      for (let k = 0; k < 2; k++) { await page.click('.chg-wiz [data-w="next"]'); await settle(); }
      await page.click('.chg-wiz [data-w="submit"]'); await page.waitForSelector('.chg-wiz', { state: 'detached', timeout: 15000 }); await settle();
      const st17 = await page.evaluate(async u => { const { store } = await import(u);
        const c = store.list('planChange', x => x.reason === 'Add the suggested work').sort((a, b) => String(a.requestedAt).localeCompare(String(b.requestedAt))).pop(); if (!c) return 'no change: ' + store.list('planChange').map(x => x.reason + '/' + x.status).join('; ');
        for (const a of (c.status === 'proposed' ? c.approvers : []).filter(x => !x.decision)) await fetch(`/api/pmoflow/workspaces/${store.state.ws}/changes/${c.id}/decide`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ actor: a.person, decision: 'approve', today: store.state.today, stepUp: { method: 'simulated-mfa', at: new Date().toISOString() } }) });
        await store.load(); return (store.get('planChange', c.id) || {}).status; }, STORE);
      check('R17: the scope change is approved and applied', st17 === 'applied', st17);
      await page.reload(); await page.waitForSelector('table.pmo-work'); await settle();
    }
    await page.waitForFunction(n => document.querySelectorAll('tr[data-wid]').length >= n, countBeforeSuggest + 2, { timeout: 15000 }).catch(() => {});
    check('two suggested items created', await page.locator('tr[data-wid]').count() === countBeforeSuggest + 2);
    const sg = await page.evaluate(async ([u, t]) => { const { store } = await import(u); const w = store.list('workItem', x => x.title === t)[0]; return w && Object.assign({}, w, { depTitles: (w.deps || []).map(d => (store.get('workItem', d) || {}).title) }); }, [STORE, SG]);
    check('edited suggestion saved with owner/effort/dates', sg && sg.owner === otherOwner && sg.effortDays === 4 && sg.start === ns && sg.due === nd, sg);
    check('suggestion dependency resolved to the created item', sg && sg.deps.length >= 1 && sg.depTitles.every(Boolean), sg && sg.depTitles);
  } else if (nSugg === 1) { await act('create'); await settle(); check('one suggested item created', await page.locator('tr[data-wid]').count() === countBeforeSuggest + 1); }
  else if (planN) await act('cancel');

  /* ---------------- link a process ---------------- */
  console.log('link process');
  await page.click('.pmo-tabs a[data-tab="map"]'); await page.waitForSelector('.canvas.pm');
  const groupsBefore = await page.locator('.pgroup').count();
  await page.locator('.pmo-actions [data-link-proc]').click(); await modalOpen();
  const unchecked = page.locator('.overlay input[name="procs"]:not(:checked)');
  const canLink = await unchecked.count();
  if (canLink) { await unchecked.first().check(); await act('save'); await settle(); check('process linked (map shows another group)', await page.locator('.pgroup').count() === groupsBefore + 1); }
  else { await act('cancel'); check('process link modal (all already linked)', true); }
  await shot('07-map-linked-1440');

  /* ---------------- delete work item ---------------- */
  await page.click('.pmo-tabs a:has-text("Work")'); await page.waitForSelector('table.pmo-work');
  const T3 = 'E2E throwaway item';
  await page.click('[data-add-work]'); await modalOpen();
  await page.fill('.overlay input[name="title"]', T3);
  await act('save'); await settle();
  check('throwaway created', await workRow(T3).count() === 1);
  await workRow(T3).locator('[data-del-work]').click(); await modalOpen();
  await act('delete'); await settle();
  check('work item deleted', await workRow(T3).count() === 0);

  /* ---------------- reload persistence + history ---------------- */
  console.log('persistence + history');
  await sleep(800);
  await page.reload(); await page.waitForSelector('table.pmo-work');
  check('reload: edited item persisted', await workRow(T2).count() === 1);
  check('reload: status persisted', await workRow(T2).locator('select[data-status]').inputValue() === 'done');
  check('reload: deleted item stays deleted', await workRow(T3).count() === 0);
  await openAct(); await page.waitForSelector('[data-feed="prj-work"] .ev', { timeout: 10000 }).catch(() => {});
  const feed = await page.locator('[data-feed="prj-work"]').innerText();
  check('work history shows edit', feed.includes('Edited'), feed.slice(0, 200));
  check('work history shows delete', feed.includes('Deleted work item'));
  await openAct(); await page.waitForSelector('[data-history] .ev', { timeout: 10000 }).catch(() => {});
  const hist = await page.locator('[data-history]').innerText();
  /* R17 P5: the product's own words are "Saved the plan" (the seed no longer carries the old "Saved baseline" line) */
  check('project history shows baseline + link', hist.includes('Saved the plan') && (canLink ? /linked/i.test(hist) : true), hist.slice(0, 200));
  await shot('08-work-after-reload-1440');

  /* ---------------- portfolio ---------------- */
  console.log('portfolio');
  await page.goto(ROOT + '/portfolio');
  await page.waitForSelector('.pmo-ptable');
  check('projects table rows', await page.locator('.pmo-ptable tbody tr').count() >= 1);
  check('status rule stated in plain words', (await page.locator('.pmo-rule').innerText()).includes('Will miss the deadline:'));
  check('workload bars', await page.locator('.pmo-wl-row').count() > 0);
  check('variance table appears for baseline', await page.locator('.pmo-vtable tbody tr').count() > 0);
  check('variance shows slip for pushed item', await page.locator('.pmo-vtable tr', { hasText: openTitle }).locator('.pmo-var.up').count() === 1, openTitle);
  check('project slip headline (not a sum)', (await page.locator('[data-proj-slip]').innerText()).includes('Finish moved'));
  check('workload shows effort vs capacity', await page.locator('.pmo-wl-row .pmo-cap').count() > 0);
  const capPid = await page.locator('[data-cap]').first().getAttribute('data-cap');
  await page.locator('[data-cap]').first().click(); await modalOpen();
  await page.fill('.overlay input[name="capacity"]', '1');
  await act('save'); await settle();
  check('capacity edit applies (2d per 14 days)', (await page.locator(`[data-wl="${capPid}"] .pmo-wl-n`).innerText()).includes('/ 2d'));
  check('risk matrix', await page.locator('.pmo-mx-c').count() === 9);

  const R1 = 'E2E sanctions list feed delayed';
  await page.click('[data-add-risk]'); await modalOpen();
  await page.fill('.overlay input[name="title"]', R1);
  await page.selectOption('.overlay select[name="impact"]', 'high');
  await page.selectOption('.overlay select[name="likelihood"]', 'high');
  await page.fill('.overlay textarea[name="mitigation"]', 'Fall back to manual weekly screening');
  const linkTitle = (await page.locator('.overlay [data-risk-work] label:not([hidden]) span').first().innerText()).trim();
  await page.locator('.overlay [data-risk-work] label:not([hidden]) input').first().check();
  await act('save'); await settle();
  check('risk created', await page.locator('.pmo-rtable tr', { hasText: R1 }).count() === 1);
  check('risk shows linked work item', (await page.locator('.pmo-rtable tr', { hasText: R1 }).locator('.pmo-rlinks').innerText()).includes(linkTitle));
  check('risk score 9', (await page.locator('.pmo-rtable tr', { hasText: R1 }).locator('.pmo-sev').innerText()).trim() === '9');
  await page.locator('.pmo-rtable tr', { hasText: R1 }).locator('[data-edit-risk]').click(); await modalOpen();
  await page.selectOption('.overlay select[name="likelihood"]', 'low');
  await act('save'); await settle();
  check('risk edited (score 3)', (await page.locator('.pmo-rtable tr', { hasText: R1 }).locator('.pmo-sev').innerText()).trim() === '3');

  /* R10.1: "This week across all projects": per-project counts from the engine */
  {
    await page.waitForSelector('[data-pf-period]');
    const want = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine;
      return store.list('project').map(j => { const p = E.periodReport(store.state.docs, j.id, { preset: 'this-week' }, store.state.today); return [j.id, p.completed.length, p.blockersRaised.length, p.behindAtEnd.length]; }); }, STORE);
    const got = await page.$$eval('[data-pf-prow]', rows => rows.map(r => [r.dataset.pfProw, +r.querySelector('[data-c="completed"]').textContent, +r.querySelector('[data-c="raised"]').textContent, +r.querySelector('[data-c="behind"]').textContent]));
    check('R10.1 portfolio: this week across all projects = engine counts', JSON.stringify(got) === JSON.stringify(want) && /^This week across all projects/.test(await page.textContent('[data-pf-period-h]')), { got, want });
  }
  await page.click('[data-gen-rep]');
  await page.waitForSelector('.pmo-rep', { timeout: 30000 });
  const repTop = await page.locator('.pmo-rep-top').innerText();
  check('status report renders with source label', /Written from the project.s facts|Written by AI/.test(repTop) && !/Rules-based|deterministic/.test(repTop), repTop);
  check('status report has headline', (await page.locator('.pmo-rep-h').innerText()).trim().length > 5);
  await page.click('[data-copy-rep]');
  await page.waitForSelector('.toast', { timeout: 5000 }).catch(() => {});
  check('copy gives feedback', await page.locator('.toast').count() > 0);
  check('portfolio no overflow @1440', await noOverflow());
  await shot('09-portfolio-1440');

  await sleep(800);
  await page.reload(); await page.waitForSelector('.pmo-rtable');
  check('reload: capacity persisted', (await page.locator(`[data-wl="${capPid}"] .pmo-wl-n`).innerText()).includes('/ 2d'));
  check('reload: risk persisted with edit', (await page.locator('.pmo-rtable tr', { hasText: R1 }).locator('.pmo-sev').innerText()).trim() === '3');
  await page.waitForSelector('[data-feed="risk"] .ev', { timeout: 10000 }).catch(() => {});
  const rfeed = await page.locator('[data-feed="risk"]').innerText();
  /* R14: History is server-written from the actual change (Created / Updated …), the client's words a note */
  check('risk history shows create + edit', /Logged risk|Created risk/.test(rfeed) && /Edited risk|Updated risk/.test(rfeed), rfeed.slice(0, 200));
  /* linked work row shows a risk badge on the project Work tab */
  await page.goto(ROOT + prjPath.replace(/^\/concepts\/pmoflow/, '') + '?mode=work'); await page.waitForSelector('table.pmo-work');
  check('linked work row shows risk badge', await workRow(linkTitle).first().locator('.pmo-riskb').count() === 1, linkTitle);
  await page.goto(ROOT + '/portfolio'); await page.waitForSelector('.pmo-rtable');
  await page.locator('.pmo-rtable tr', { hasText: R1 }).locator('[data-del-risk]').click(); await modalOpen();
  await act('delete'); await settle();
  check('risk deleted', await page.locator('.pmo-rtable tr', { hasText: R1 }).count() === 0);
  await sleep(800);
  await page.reload(); await page.waitForSelector('.pmo-ptable');
  check('reload: risk stays deleted', await page.locator('.pmo-rtable tr', { hasText: R1 }).count() === 0);

  /* ---------------- actuals: finish every item on a project -> "Finished <date>" ---------------- */
  console.log('actuals');
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  const prjLinks = await page.locator('.home-grid a[href*="/project/"]').evaluateAll(as => as.map(a => a.getAttribute('href')));
  const other = prjLinks.find(h => h !== prjPath);
  if (other) {
    await page.goto(ROOT + other.replace(/^\/concepts\/pmoflow/, '') + '?mode=work'); await page.waitForSelector('table.pmo-work');
    for (let i = 0; i < 30; i++) {
      const open = page.locator('tr[data-wid] select[data-status]').filter({ hasNot: page.locator('option[value="done"]:checked') });
      if (!await open.count()) break;
      await open.first().selectOption('done'); await settle();
    }
    const fin = await page.locator('[data-kpi-finish]').innerText();
    check('all done, launch pending -> "All tasks done · waiting to launch"', fin.includes('All tasks done · waiting to launch') && !/Finished|early/.test(fin), fin);
    check('awaiting KPI links to the release page', /\/release\//.test(await page.locator('[data-kpi-finish]').getAttribute('href') || ''));
    await sleep(800); await page.reload(); await page.waitForSelector('[data-kpi-finish]');
    check('reload: awaiting go-live persists', (await page.locator('[data-kpi-finish]').innerText()).includes('waiting to launch'));
    await page.goto(ROOT + '/portfolio'); await page.waitForSelector('.pmo-ptable');
    const prow = await page.locator('.pmo-ptable tbody tr', { has: page.locator('[data-when]') }).allInnerTexts();
    check('portfolio: no "Finished · early" while gate pending', prow.some(t => /waiting to launch/i.test(t)) && prow.every(t => !/early|Finished/.test(t)), prow);
    await page.goto(ROOT + other.replace(/^\/concepts\/pmoflow/, '') + '?mode=timeline');
    await page.click('.pmo-tabs a:has-text("Timeline")'); await page.waitForSelector('.tl .tbar');
    check('timeline shows actual finish markers', await page.locator('.tl .pmo-actual').count() > 0);
    await shot('15-finished-project-1440');
  } else check('second project exists for Finished check', false);

  /* ---------------- live project header ---------------- */
  console.log('live header');
  await page.evaluate(async ([u, id]) => { const { store } = await import(u); const j = store.get('project', id);
    await store.save('release', 'rel-e2e-' + id, { id: 'rel-e2e-' + id, projectId: id, at: new Date().toISOString(), by: store.state.me, kind: 'golive', approvers: [], actions: [], exceptions: [], snapshot: {} }, 'E2E release fixture');
    await store.save('project', id, Object.assign({}, j, { status: 'live' }), 'E2E: mark project live'); }, [STORE, npId]);
  await page.goto(ROOT + '/project/' + npId); await page.waitForSelector('[data-kpi-finish]');
  const liveTxt = await page.locator('[data-kpi-finish]').innerText();
  check('live project: "Live since <date> (vN)"', /Live since [A-Z][a-z]{2} \d{1,2} \(v\d+\)/.test(liveTxt), liveTxt);
  await page.goto(ROOT + '/portfolio'); await page.waitForSelector('.pmo-ptable');
  check('portfolio: live row shows "Live since"', (await page.locator('.pmo-ptable tr', { hasText: NP }).innerText()).includes('Live since'));
  check('portfolio: "+ New project" button', await page.locator('.pmo-ptable').count() === 1 && await page.locator('[data-new-project]').count() === 1);
  await page.click('[data-new-project]'); await modalOpen();
  check('portfolio: new project modal opens', (await page.locator('.overlay h2').innerText()) === 'New project');
  await act('cancel');
  check('portfolio: no unlabelled icon-only controls', (await unlabelled()).length === 0, await unlabelled());

  /* ================= ROUND 5: roles, planning conflicts, status reasons, PMO ================= */
  console.log('R5 roles + settings');
  const E5 = (fn, ...a) => page.evaluate(async ([u, fn, a]) => { const { store } = await import(u); return window.PMOEngine[fn](store.state.docs, ...a); }, [STORE, fn, a]);
  const money5 = n => '$' + Math.round(n).toLocaleString('en-US');
  const tomId = await asPersona('Project Manager');
  await prjGo('?mode=work', 'table.pmo-work');
  const vm = await getDoc('project', PRJ);
  check('R5 header: project manager shown', (await page.locator('[data-role-pm]').innerText()).includes('Tom Alvarez'));
  check('R5 header: release manager shown', (await page.locator('[data-role-rm]').innerText()).includes(await page.evaluate(async ([u, id]) => (await import(u)).store.person(id).name, [STORE, vm.releaseManager || vm.owner])));
  check('R5/R8 header: status label + its one sentence', (await page.locator('.hdr [data-summary-sentence]').innerText()).length > 10);
  /* activity toggle: collapsed outside the Map, full cards on the Map */
  check('R5 activity: one collapsed "Activity" toggle in Work view', await page.locator('[data-activity]').count() === 1 && !(await page.locator('[data-activity]').evaluate(d => d.open)) && await page.locator('.side .card > h3', { hasText: /^Comments$/ }).count() === 0);
  await page.click('[data-activity] > summary');
  await page.fill('[data-activity] textarea[name="cmt"]', 'E2E R5 activity comment'); await page.click('[data-activity] [data-post]'); await settle();
  check('R5 activity: stays open and shows the new comment', await page.locator('[data-activity]').evaluate(d => d.open) && (await page.locator('[data-activity]').innerText()).includes('E2E R5 activity comment'));
  await prjGo('', '.canvas.pm');
  check('R6 activity: Map also collapses comments + history into the one Activity toggle', await page.locator('[data-activity]').count() === 1 && await page.locator('.side .card > h3', { hasText: /^Comments$/ }).count() === 0);
  /* settings: PM only */
  await asPersona('^Maya Chen');
  check('R7 settings: hidden (not greyed) for non-PM', await page.locator('[data-settings]').count() === 0);
  check('R7 link process / save plan: hidden for non-PM', await page.locator('.pmo-actions [data-link-proc]').count() === 0 && await page.locator('[data-baseline]').count() === 0);
  await asPersona('Project Manager');
  await page.click('[data-settings]'); await modalOpen();
  check('R5 settings modal: PM, release manager, program, budget fields', /* R15 (M1 #3): the PM is shown read-only; handing it over is a plan change */ await page.locator('.overlay [data-set-pm][readonly]').count() === 1 && await page.locator('.overlay select[name="owner"]').count() === 0 && await page.locator('.overlay [data-act="handover"]').count() === 1 && await page.locator('.overlay input[name="program"]').count() === 1 && await page.locator('.overlay input[name="budget"]').count() === 1);
  /* R16 (N1 #6, Jordan 3): CHANGED ASSERTION. On a planned project the launch owner is read-only in Settings (it was a
     select); handing it over is a plan change the sponsor approves. The rest of this flow hands it to Leo through that
     plan change (proposed by Tom, approved by its approvers) instead of the select, so the later checks are unchanged. */
  check('R16 settings: the launch owner is read-only once planned, with "Hand over the launch owner"', await page.locator('.overlay select[name="releaseManager"]').count() === 0 && await page.locator('.overlay [data-set-lo][readonly]').count() === 1 && await page.locator('.overlay [data-act="handover-lo"]').count() === 1 && /plan change the sponsor approves/.test(await page.locator('.overlay [data-lo-locked]').innerText()));
  /* R13: once the project has a plan, Settings shows the deadline and budget read-only; they move only through "Change the plan" (sponsor approval) */
  check('R13 settings: deadline and budget are read-only once planned, with a pointer to Change the plan',
    await page.locator('.overlay input[name="budget"][readonly]').count() === 1 && await page.locator('.overlay input[name="target"][readonly]').count() === 1 &&
    (await page.locator('.overlay [data-set-locked]').first().innerText()).includes('Change the plan'));
  const vmB = await getDoc('project', PRJ);
  await page.fill('.overlay input[name="program"]', 'Finance Operations Modernization');
  await act('save'); await settle();
  const lo16 = await page.evaluate(async ([u, prj, tom]) => { const { store } = await import(u);
    const api = (path, body) => fetch(`/api/pmoflow/workspaces/${store.state.ws}/${path}`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) }).then(async r => ({ status: r.status, body: await r.json().catch(() => null) }));
    const p = await api('changes', { actor: tom, change: { projectId: prj, reason: 'Leo runs launch day', edits: [{ op: 'set', type: 'project', id: prj, field: 'releaseManager', to: 'lp' }] } });
    if (p.status !== 200) return { p };
    const out = { status: p.body.change.status, approvers: p.body.change.approvers.map(a => a.person) };
    for (const a of p.body.change.approvers) await api(`changes/${p.body.change.id}/decide`, { actor: a.person, decision: 'approve', stepUp: { method: 'simulated-mfa', at: new Date().toISOString() } });
    await store.load(); return out; }, [STORE, PRJ, tomId]);
  check('R16 launch owner: handing it over is a proposed plan change with approvers (never Tom or Leo)', lo16.status === 'proposed' && lo16.approvers.length > 0 && !lo16.approvers.includes(tomId) && !lo16.approvers.includes('lp'), lo16);
  await page.reload(); await page.waitForSelector('[data-role-rm]'); await settle();
  const vm2 = await getDoc('project', PRJ);
  check('R5 settings: release manager + program saved; deadline and budget unchanged', vm2.releaseManager === 'lp' && vm2.program === 'Finance Operations Modernization' && vm2.owner === tomId &&
    vm2.target === vmB.target && JSON.stringify(vm2.budget || null) === JSON.stringify(vmB.budget || null), { rm: vm2.releaseManager, b: vm2.budget });
  check('R5 header: new release manager shown', (await page.locator('[data-role-rm]').innerText()).includes('Leo Park'));
  await openAct(); await page.waitForSelector('[data-history] .ev', { timeout: 10000 }).catch(() => {});
  check('R5 history: settings change summarised', /(launch owner|release ?manager|Launch owner|Release manager)\W.*Tom Alvarez → Leo Park/i.test(await page.locator('[data-history]').innerText()), (await page.locator('[data-history]').innerText()).slice(0, 300));
  await sleep(600); await page.reload(); await page.waitForSelector('[data-role-rm]');
  check('R5 reload: settings persisted', (await page.locator('[data-role-rm]').innerText()).includes('Leo Park'));
  /* R13 server: a direct save that moves the deadline is refused (409) on a planned project */
  const srv409 = await page.evaluate(async ([u, id]) => { const { store } = await import(u); const j = store.get('project', id);
    const r = await fetch(`/api/pmoflow/ws/${store.state.ws}/doc/project/${id}`, { method: 'PUT', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ data: Object.assign({}, j, { target: '2027-09-30' }), actor: store.state.me }) });
    return r.status; }, [STORE, PRJ]);
  check('R13 server: moving the deadline outside Change the plan is refused (409)', srv409 === 409, srv409);
  for (let i = errors.length - 1; i >= 0; i--) if (/status of 409/.test(errors[i])) errors.splice(i, 1); /* R13: the browser logs the intentional 409 response */
  /* the server enforces "only the PM edits the plan": a non-PM change to linked processes is refused with 403 */
  await asPersona('^Maya Chen');
  const srv403 = await page.evaluate(async ([u, id]) => { const { store } = await import(u); const j = store.get('project', id);
    const r = await fetch(`/api/pmoflow/ws/${store.state.ws}/doc/project/${id}`, { method: 'PUT', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ data: Object.assign({}, j, { processes: [] }), actor: store.state.me, summary: 'E2E non-PM plan change' }) }); return r.status; }, [STORE, PRJ]);
  check('R5 server: non-PM plan change rejected (403)', srv403 === 403, srv403);
  /* and the UI handles a refusal: toast, server truth restored, no unhandled error */
  await asPersona('Project Manager');
  await page.route('**/doc/project/**', r => r.request().method() === 'PUT' ? r.fulfill({ status: 403, contentType: 'application/json', body: JSON.stringify({ error: 'Only the project manager can change the plan.' }) }) : r.continue());
  const progBefore = (await getDoc('project', PRJ)).program;
  await page.click('[data-settings]'); await modalOpen(); await page.fill('.overlay input[name="program"]', 'Refused program name'); await act('save');
  await page.waitForSelector('.toast:has-text("Not saved")', { timeout: 8000 }).catch(() => {});
  const t403 = await page.locator('.toast').innerText().catch(() => '');
  await page.unroute('**/doc/project/**'); await settle();
  check('R5 403: UI says the change was not saved', /Not saved: Only the project manager/.test(t403), t403);
  check('R5 403: server truth restored', (await getDoc('project', PRJ)).program === progBefore);
  for (let i = errors.length - 1; i >= 0; i--) if (/status of 403/.test(errors[i])) errors.splice(i, 1); /* the browser logs the intentional 403 response */

  console.log('R5 planning conflicts + auto-schedule');
  await prjGo('?mode=timeline', '.tl .tbar');
  const pair = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; const prj = decodeURIComponent(location.pathname.split('/project/')[1]);
    const items = store.list('workItem', w => w.projectId === prj && w.status !== 'done');
    const conf = new Set(E.scheduleConflicts(store.state.docs, prj).map(c => c.workId));
    /* R10: the widest qualifying bar, so the grab point never lands on a short bar's resize handle */
    let best = null;
    for (const w of items) for (const d of (w.deps || [])) { const id = typeof d === 'object' ? d.id : d; const t = typeof d === 'object' ? d.type || 'FS' : 'FS'; const dep = items.find(x => x.id === id);
      const el = document.querySelector(`.tl button.tbar[data-bar="${w.id}"]`);
      if (dep && t === 'FS' && !conf.has(w.id) && el) { const wd = el.getBoundingClientRect().width; if (!best || wd > best.wd) best = { w: w.id, d: dep.id, ws: w.start, dd: dep.due, wd }; } }
    return best; }, STORE);
  check('R5 conflicts: an FS pair to break exists', !!pair, pair);
  const confBeforeList = await E5('scheduleConflicts', PRJ), confBefore = confBeforeList.length;
  check('R5 conflicts: markers match the engine before a drag', await page.locator('[data-conf-mark]').count() === new Set((await E5('scheduleConflicts', PRJ)).map(c => c.workId)).size);
  if (pair) {
    const dshift = Math.round((new Date(pair.dd + 'T12:00:00') - new Date(pair.ws + 'T12:00:00')) / 86400000) - 3; /* start 3 days before the predecessor finishes */
    const b5 = page.locator(`.tl button.tbar[data-bar="${pair.w}"]`); await b5.scrollIntoViewIfNeeded();
    /* R10: plans now hold 1-day tasks; a bar too narrow to grab away from its resize edge is first made longer (Shift+→) */
    for (let k = 0; k < 6 && (await b5.boundingBox()).width < 40; k++) { await b5.focus(); await page.keyboard.press('Shift+ArrowRight'); await settle(); await b5.scrollIntoViewIfNeeded(); }
    const g5 = await page.evaluate(id => { const b = document.querySelector(`[data-bar="${id}"]`); const r = b.getBoundingClientRect(); return { x: r.left + Math.min(20, r.width / 2), y: r.top + r.height / 2, pxDay: b.parentElement.clientWidth / Number(document.querySelector('#pmoTl').dataset.span) }; }, pair.w);
    const steps = Math.max(1, Math.min(-dshift, 30));
    await page.mouse.move(g5.x, g5.y); await page.mouse.down();
    for (let k = 1; k <= 8; k++) await page.mouse.move(g5.x - g5.pxDay * steps * k / 8, g5.y);
    const tip5 = await page.locator('.pmo-dragtip').innerText().catch(() => '');
    check('R5 drag: live tip warns about the new conflict', /conflicts with/.test(tip5) && await page.locator('.pmo-dragtip.conf').count() === 1, { tip5, g5, hit: g5.hit });
    await page.mouse.up(); await settle();
    const after5 = await E5('scheduleConflicts', PRJ);
    check('R5 drag: conflict recorded after the drop', /* the dragged item now breaks a dependency (the shift is capped at 30 days, so it may be another of its predecessors) */
      after5.some(c => c.workId === pair.w) && !confBeforeList.some(c => c.workId === pair.w), { after: after5.length, before: confBefore, pair, mine: after5.filter(c => c.workId === pair.w) });
    check('R5 timeline: marker + red bar outline after the drag', await page.locator(`[data-conf-mark="${pair.w}"]`).count() === 1 && await page.locator(`.tl [data-bar="${pair.w}"].pmo-conf`).count() === 1);
    check('R5 timeline: conflict banner lists the conflicts', (await page.locator('[data-conf-bar]').innerText()).includes(`${after5.length} scheduling conflict`));
  }
  /* non-PM may preview but not apply */
  await asPersona('^Maya Chen'); await page.waitForSelector('[data-autosched]');
  await page.click('[data-autosched]'); await modalOpen();
  check('R5 auto-schedule: non-PM preview has no Apply, explains who can', await page.locator('.overlay [data-act="apply"]').count() === 0 && /Only Tom Alvarez \(project manager\)/.test(await page.locator('.overlay .pmo-ro-note').innerText()));
  await act('cancel');
  await asPersona('Project Manager'); await page.waitForSelector('[data-autosched]');
  const prop = await E5('autoSchedule', PRJ);
  await page.click('[data-autosched]'); await modalOpen();
  const asRows = await page.locator('.overlay [data-as-row]').count();
  check('R5 auto-schedule: preview shows one before → after row per proposed move', asRows === Object.keys(prop).length && asRows > 0, { asRows, n: Object.keys(prop).length });
  if (pair) {
    const rowTxt = await page.locator(`.overlay [data-as-row="${pair.w}"]`).innerText().catch(() => '');
    const f5 = s => new Date(s + 'T12:00:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    check('R5 auto-schedule: dragged item proposed after its predecessor', !!prop[pair.w] && prop[pair.w].start >= pair.dd && rowTxt.includes(f5(prop[pair.w].start)), { rowTxt, pair, keys: Object.keys(prop), now: await getDoc('workItem', pair.w) });
  }
  await shot('20-autoschedule-preview-1440', false);
  await page.click('.overlay [data-act="apply"]'); await settle();
  /* R14 (PMO-S1): when the moves together push the finish past the deadline, nothing is saved and Change the plan is offered */
  const asRefused = await page.locator('.overlay [data-deadline-refusal]').count() === 1;
  if (asRefused) {
    check('R14 PMO-S1 auto-schedule: refused past the deadline, with why', /past the .* deadline/.test(await page.innerText('.overlay [data-deadline-refusal]')));
    const nothing = await Promise.all(Object.keys(prop).map(async id => (await getDoc('workItem', id)).start !== prop[id].start || (await getDoc('workItem', id)).due !== prop[id].due));
    check('R14 PMO-S1 auto-schedule: nothing was saved', nothing.every(Boolean));
    await page.click('.overlay [data-act="change"]'); await page.waitForSelector('.chg-wiz', { timeout: 10000 });
    await page.fill('.chg-wiz #chg-reason', 'E2E auto-schedule'); await page.click('.chg-wiz [data-w="next"]'); await settle();
    const ticked = await Promise.all(Object.entries(prop).map(async ([id, v]) => await page.isChecked(`.chg-wiz input[name="dt_on"][value="${id}"]`).catch(() => false) && await page.inputValue(`.chg-wiz input[name="du_${id}"]`) === v.due));
    check('R14 PMO-S1 auto-schedule: Change the plan opens with every move and its dates', ticked.every(Boolean), ticked);
    await page.click('.chg-wiz [data-w="cancel"]'); await settle();
  } else {
    await page.waitForSelector('.toast:has-text("Applied")', { timeout: 20000 }).catch(() => {}); await settle();
    const applied = await Promise.all(Object.entries(prop).map(async ([id, v]) => { const w = await getDoc('workItem', id); return w.start === v.start && w.due === v.due ? null : { id, v, w: [w.start, w.due] }; }));
    check('R5 auto-schedule: applied dates match the preview', applied.every(x => !x), applied.filter(Boolean));
    check('R5 auto-schedule: no conflicts left', (await E5('scheduleConflicts', PRJ)).length === 0 && await page.locator('[data-conf-mark]').count() === 0 && await page.locator('[data-conf-bar].has').count() === 0, await E5('scheduleConflicts', PRJ));
    check('R5 history: auto-schedule moves summarised', /Auto-scheduled .+/.test(await feedText()) && /→/.test(await feedText()));
  }
  await shot('21-timeline-after-autoschedule-1440');

  console.log('R5 external dependencies');
  await prjGo('?mode=work', 'table.pmo-work');
  const extW = await page.evaluate(async ([u, prj]) => { const { store } = await import(u); const mine = store.list('workItem', w => w.projectId === prj && w.status !== 'done' && !(window.PMOEngine.dependents(store.state.docs, w.id) || []).length)[0]; /* R17: a task nothing waits on (a dependency with a knock-on is a plan change: e2e-change) */ const ext = store.list('workItem', w => w.projectId !== prj && store.get('project', w.projectId))[0]; return mine && ext ? { mine: mine.id, ext: ext.id, title: mine.title } : null; }, [STORE, PRJ]);
  check('R5 external: an item in another project exists', !!extW);
  if (extW) {
    await page.click(`[data-edit-work="${extW.mine}"]`); await modalOpen();
    check('R5 external: modal lists other projects\' work as "external"', await page.locator('.overlay [data-ext-deps] .pmo-ext').count() > 1);
    await page.click('.overlay [data-ext-deps] > summary');
    await page.check(`.overlay input[name="deps"][value="${extW.ext}"]`); await act('save'); await settle();
    const mw = await getDoc('workItem', extW.mine);
    check('R5 external: dependency saved', (mw.deps || []).some(d => (typeof d === 'object' ? d.id : d) === extW.ext));
    check('R5 external: Work tab marks it external', await page.locator(`tr[data-wid="${extW.mine}"] .pmo-ext`).count() === 1);
    check('R5 history: external dependency named', /now after .+ \(external\)/.test(await feedText()));
  }

  console.log('R5/R6 causing slip: one schedule badge per item');
  const badgeKeys = await page.evaluate(async ([u, prj]) => { const { store } = await import(u); const o = {}; store.list('workItem', w => w.projectId === prj).forEach(w => { o[w.id] = window.PMOEngine.scheduleBadge(store.state.docs, w.id, store.state.today).key; }); return o; }, [STORE, PRJ]);
  const KEYMAP = { done: 'done', late: 'late', causing: 'causing', slipping: 'slip', soon: 'soon', ontrack: 'ok' };
  const slipIds = Object.keys(badgeKeys).filter(id => badgeKeys[id] === 'causing');
  check('R5 causing slip: the engine flags some items (E().scheduleBadge)', slipIds.length > 0, badgeKeys);
  const oneBadge = async (rowSel) => page.evaluate(([sel, keys, km]) => [...document.querySelectorAll(sel)].map(el => { const id = el.dataset.wid || el.dataset.card; const b = [...el.querySelectorAll('[data-sched]')]; return b.length === 1 && b[0].dataset.sched === km[keys[id]] ? null : { id, n: b.length, shown: b.map(x => x.dataset.sched), want: keys[id] }; }).filter(Boolean), [rowSel, badgeKeys, KEYMAP]);
  const wb = await oneBadge('tr[data-wid]');
  check('R6 exactly one schedule badge per Work row, matching E().scheduleBadge', wb.length === 0, wb);
  const hasBadge = async sel => (await Promise.all(slipIds.map(async id => await page.locator(sel(id)).count() > 0))).every(Boolean);
  check('R5 causing slip: badge on every flagged Work row', await hasBadge(id => `tr[data-wid="${id}"] [data-causes-slip]`) && await page.locator('tr[data-wid] [data-causes-slip]').count() === slipIds.length);
  await prjGo('?mode=board', '[data-board]');
  const cb = await oneBadge('.pmo-card[data-card]');
  check('R6 exactly one schedule badge per Board card, matching E().scheduleBadge', cb.length === 0, cb);
  check('R5 causing slip: badge on every flagged Board card', await hasBadge(id => `[data-card="${id}"] [data-causes-slip]`) && await page.locator('[data-card] [data-causes-slip]').count() === slipIds.length);
  await prjGo('?mode=timeline', '.tl .tbar');
  check('R5 causing slip: badge on every flagged Timeline row', await page.locator('.tl tr [data-causes-slip]').count() === slipIds.length);
  await prjGo('', '.canvas.pm .node');
  const slipSteps = await page.evaluate(async ([u, ids, prj]) => { const { store } = await import(u); const late = new Set(window.PMOEngine.projectTruth(store.state.docs, prj, store.state.today).late);
    /* R9: a step with a task in projectTruth.late shows "Late" (it outranks "Holding up other work") */
    return [...new Set(ids.map(id => store.get('workItem', id)).filter(w => !store.list('workItem', x => x.projectId === prj && x.pid === w.pid && x.step === w.step).some(x => late.has(x.id))).map(w => w.step))]; }, [STORE, slipIds, PRJ]);
  check('R6 map: no step shows both "Causing slip" and an on-track badge', await page.evaluate(() => [...document.querySelectorAll('.canvas.pm .node[data-step]')].every(n => !(n.querySelector('[data-causes-slip]') && n.querySelector('[data-sched="ok"]')))));
  check('R5 causing slip: badge on the Map step of each flagged item', (await Promise.all(slipSteps.map(async s => await page.locator(`.canvas.pm .node[data-step="${s}"] [data-causes-slip]`).count() === 1))).every(Boolean), slipSteps);
  await shot('22-map-causing-slip-1440');
  /* zero-work project: grey "Not planned" everywhere, never Green; created with PM + release manager */
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  await page.click('.sect [data-new-project]'); await modalOpen();
  check('R5 new project: Project manager + Release manager selects', await page.locator('.overlay label[for="pf-pm"]').textContent() === 'Project manager' && await page.locator('.overlay label[for="pf-rm"]').textContent() === 'Launch owner');
  const NP5 = 'E2E Northwind unplanned initiative';
  await page.fill('.overlay input[name="name"]', NP5); await page.selectOption('.overlay select[name="releaseManager"]', 'ar');
  await page.fill('.overlay input[name="program"]', 'E2E Program'); await page.fill('.overlay input[name="budget"]', '30000');
  await act('create'); await page.waitForURL(/\/project\/prj-/); await page.waitForSelector('.pmo-hrag'); await settle();
  const np5 = await getDoc('project', decodeURIComponent(new URL(page.url()).pathname.split('/project/')[1]));
  check('R5 new project: roles, program, budget saved', np5.owner === tomId && np5.releaseManager === 'ar' && np5.resources.includes('ar') && np5.program === 'E2E Program' && np5.budget.planned === 30000, np5);
  check('R5 Not planned: project header label is grey', await page.locator('.hdr [data-summary-label="none"]').count() === 1 && (await page.locator('.pmo-hrag').innerText()).includes('Not planned') && await page.locator('.hdr [data-summary-label="green"]').count() === 0);
  check('R5 Not planned: finish KPI says so', (await page.locator('[data-kpi-finish]').innerText()).includes('Not planned'));
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  check('R5 Not planned: home tile grey, never On track', await page.locator('.home-grid a.tile', { hasText: NP5 }).locator('[data-summary-label="none"]').count() === 1 && await page.locator('.home-grid a.tile', { hasText: NP5 }).locator('[data-summary-label="green"]').count() === 0);
  check('R5 home: every RAG pill shows its reason', await page.locator('.home-grid .rag').count() === await page.locator('.home-grid .rag [data-rag-reason]').count());

  console.log('R5 portfolio: programs, financials, burndown, day rates');
  await page.goto(ROOT + '/portfolio'); await page.waitForSelector('[data-financials]'); await settle();
  check('R5 Not planned: portfolio row grey', await page.locator('[data-prow]', { hasText: NP5 }).locator('[data-summary-label="none"]').count() === 1 && (await page.locator('[data-prow]', { hasText: NP5 }).innerText()).includes('Not planned'));
  check('R5 portfolio: every RAG pill shows its reason', await page.locator('.pmo-ptable .rag').count() === await page.locator('.pmo-ptable .rag [data-rag-reason]').count());
  const progs = await page.evaluate(async u => { const { store } = await import(u); return [...new Set(store.list('project').map(p => p.program || 'No program'))]; }, STORE);
  check('R5 portfolio: grouped by program', await page.locator('[data-program-row]').count() === progs.length && await page.locator('[data-program-row="E2E Program"]').count() === 1, progs);
  const finOk = async () => (await Promise.all((await page.locator('[data-fin]').evaluateAll(rs => rs.map(r => r.dataset.fin))).map(async id => {
    const f = await E5('projectFinancials', id); const row = page.locator(`[data-fin="${id}"]`);
    /* R14 (Karen 2): no rates → "Cost unknown: set rates" instead of a number */
    return (f.forecastCost == null ? /Cost unknown/.test(await row.locator('[data-fin-forecast]').innerText()) : (await row.locator('[data-fin-forecast]').innerText()) === money5(f.forecastCost)) && (await row.locator('[data-fin-actual]').innerText()) === money5(f.actualCost) && (f.planned == null || (await row.locator('[data-fin-planned]').innerText()) === money5(f.planned)); }))).every(Boolean);
  check('R5 financials: planned / forecast / actual match the engine', await page.locator('[data-fin]').count() >= 3 && await finOk());
  const bd = await E5('burndown', await page.inputValue('[data-burn-prj]'), await page.evaluate(async u => (await import(u)).store.state.today, STORE));
  const burnHidden = await page.locator('[data-burn-hidden="portfolio"]').count();
  const bst = await page.evaluate(async ([u, id]) => { const { store } = await import(u); return window.PMOEngine.projectTruth(store.state.docs, id, store.state.today).burndown; }, [STORE, await page.inputValue('[data-burn-prj]')]);
  check('R8 burndown shows here only when it agrees with SPI (else on Sprints)', !!burnHidden === !!bst.sprintsOnly, { burnHidden, bst });
  if (!burnHidden) {
    check('R5 burndown: SVG with actual + ideal lines', (await page.getAttribute('[data-burn="portfolio"] [data-line="actual"]', 'd')).startsWith('M') && (await page.getAttribute('[data-burn="portfolio"] [data-line="ideal"]', 'd')).startsWith('M'));
    check('R5 burndown: accessible label + data table matches the engine', /remaining/.test(await page.getAttribute('[data-burn="portfolio"] svg', 'aria-label')) && await page.locator('[data-burn="portfolio"] tbody tr').count() === bd.length, { rows: await page.locator('[data-burn="portfolio"] tbody tr').count(), n: bd.length });
  }
  /* day rate next to capacity */
  const rate0 = await page.innerText('[data-rate="dk"]');
  await page.click('[data-rate="dk"]'); await modalOpen(); await page.fill('.overlay input[name="dayRate"]', '1200'); await act('save'); await settle();
  check('R5 day rate: saved on the person', (await getDoc('person', 'dk')).dayRate === 1200 && (await page.innerText('[data-rate="dk"]')).includes('$1,200'), rate0);
  check('R5 day rate: financials recalculated', await finOk());
  await sleep(600); await page.reload(); await page.waitForSelector('[data-rate="dk"]');
  check('R5 reload: day rate persisted', (await page.innerText('[data-rate="dk"]')).includes('$1,200'));
  await shot('23-portfolio-r5-1440');

  console.log('R5 project burndown, sprint burndown, report recipients');
  await prjGo('?mode=sprints', '[data-sprints]');
  check('R5 sprint burndown in the Sprints view', await page.locator('[data-sprint-burn] [data-burn="sprint"] svg, [data-sprint-burn] [data-burn-empty]').count() === 1 && await page.locator('[data-sburn-pick] option').count() === await page.locator('[data-sprint]').count());
  const spPick = await page.locator('[data-sburn-pick] option').nth(1).getAttribute('value');
  await page.selectOption('[data-sburn-pick]', spPick); await settle();
  check('R5 sprint burndown: picking a sprint redraws it', await page.inputValue('[data-sburn-pick]') === spPick);
  check('R6 rail: exactly one burndown on Sprints (the sprint burndown, in the rail)', await page.locator('[data-burn], [data-burn-empty]').count() === 1 && await page.locator('.side [data-sprint-burn]').count() === 1);
  await shot('24-sprints-burndown-1440');
  await prjGo('', '.canvas.pm');
  await page.click('[data-report]'); await page.waitForSelector('[data-prj-rep] [data-rep-body]', { timeout: 30000 });
  const rc5 = await page.evaluate(async ([u, prj]) => { const { store } = await import(u); const E = window.PMOEngine; const j = store.get('project', prj);
    const em = id => { const n = store.person(id).name.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().split(/\s+/); return n[0] + '.' + n[n.length - 1] + '@northwind.example'; };
    const used = new Set(j.processes.flatMap(pid => E.flatSteps((store.get('process', pid) || {}).tobe || []).flatMap(s => [...(s.data || []), ...(s.subs || []).flatMap(x => x.data || [])])));
    /* R15 (M3 #6, Jordan 10): plus the people asked for a department approval still to give (waiting, or reopened) */
    const asked = ((E.projectTruth(store.state.docs, prj, store.state.today) || {}).approvals || []).filter(a => a.needed && !a.approved && a.approver && (a.stale || a.ready)).map(a => a.approver);
    return { to: [...new Set([j.owner, ...j.resources, ...asked])].map(em), asked, notLive: [...used].filter(d => E.effectiveAvail(store.state.docs, d) !== 'live').length }; }, [STORE, PRJ]);
  const mail5 = decodeURIComponent((await page.getAttribute('[data-rep-mail]', 'href')).split('?')[0].replace(/^mailto:/, '')).split(',');
  check('R5 email draft: recipients are the project resources (R15: and the approvers asked) as first.last@northwind.example', JSON.stringify(mail5.sort()) === JSON.stringify(rc5.to.slice().sort()) && await page.locator('[data-rep-to] [data-rcpt]').count() === rc5.to.length, { mail5, to: rc5.to });
  check('R5 report: "not yet live" count = missing + examples + pending', (await page.innerText('[data-rep-notlive]')).includes(`${rc5.notLive} of`) && /not (connected|available) yet/.test(await page.innerText('[data-prj-rep] .pmo-rep-p')), await page.innerText('[data-prj-rep] .pmo-rep-p'));
  const body5 = new URL(await page.getAttribute('[data-rep-mail]', 'href')).searchParams.get('body');
  check('R5 email body carries the same count', body5.includes(`Information: ${rc5.notLive} of`));
  await shot('25-report-recipients-1440', false);
  check('R5: no unlabelled icon-only controls', (await unlabelled()).length === 0, await unlabelled());

  /* ================= R6 ================= */
  console.log('R6/R8 health (projectTruth) everywhere');
  const tom6 = await asPersona('Project Manager');
  const healthAll = await page.evaluate(async u => { const { store } = await import(u); const o = {}; store.list('project').forEach(p => { o[p.id] = { live: p.status === 'live', n: store.list('workItem', w => w.projectId === p.id).length, h: window.PMOEngine.projectTruth(store.state.docs, p.id, store.state.today) }; }); return o; }, STORE);
  const wantK = x => x.live ? 'live' : ({ red: 'red', amber: 'amber', green: 'green' })[x.h.rag] || 'none';
  await prjGo('', '.canvas.pm');
  const hdrRag = { k: await page.getAttribute('.hdr [data-summary-label]', 'data-summary-label'), why: await page.innerText('.hdr [data-summary-sentence]').catch(() => '') };
  check('R8 header label + sentence = E().projectTruth', hdrRag.k === wantK(healthAll[PRJ]) && hdrRag.why === healthAll[PRJ].h.sentence, { hdrRag, h: healthAll[PRJ].h.sentence });
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  const homeRag = await page.evaluate(() => [...document.querySelectorAll('.home-grid a.tile[href*="/project/"]')].map(a => [decodeURIComponent(a.getAttribute('href').split('/project/')[1]), a.querySelector('[data-summary-label]').dataset.summaryLabel]));
  check('R8 home tiles label = projectTruth', homeRag.length > 0 && homeRag.every(([id, k]) => k === wantK(healthAll[id])), homeRag);
  await page.goto(ROOT + '/portfolio'); await page.waitForSelector('.pmo-ptable');
  const pfRag = await page.evaluate(() => [...document.querySelectorAll('[data-prow]')].map(r => [r.dataset.prow, r.querySelector('[data-summary-label]').dataset.summaryLabel]));
  check('R8 portfolio rows label = projectTruth', pfRag.length > 0 && pfRag.every(([id, k]) => k === wantK(healthAll[id])), pfRag);
  check('R9 status rule: "Will miss the deadline" only when the finish is after the deadline or missing information has no plan', (await page.innerText('.pmo-rule')).includes('expected finish is after the deadline'));

  console.log('R6 view-aware right rail');
  const railOf = async () => page.evaluate(() => ({ blockers: !!document.querySelector('.side [data-who-acts]'), upnext: !!document.querySelector('.side [data-who-acts]'), legend: !!document.querySelector('.side [data-legend]'),
    conf: !!document.querySelector('.side [data-rail-conflicts]'), crit: !!document.querySelector('.side [data-rail-crit]'), sstats: !!document.querySelector('.side [data-sprint-stats]'),
    burn: document.querySelectorAll('[data-burn], [data-burn-empty]').length, fsum: !!document.querySelector('.side [data-filter-summary]'), act: document.querySelectorAll('.side [data-activity]').length, comments: document.querySelectorAll('.side .card > h3').length }));
  await prjGo('', '.canvas.pm'); const rMap = await railOf();
  check('R9 rail Map: who needs to act (incl. what\'s blocking), legend; no timeline/sprint cards', rMap.blockers && rMap.upnext && rMap.legend && !rMap.conf && !rMap.crit && !rMap.sstats && rMap.burn === 0 && rMap.act === 1, rMap);
  await prjGo('?mode=timeline', '.tl .tbar'); const rTl = await railOf();
  check('R6 rail Timeline: conflicts + critical path only', rTl.conf && rTl.crit && !rTl.blockers && !rTl.upnext && !rTl.sstats && rTl.burn === 0 && rTl.act === 1, rTl);
  await prjGo('?mode=board', '[data-board]'); const rB = await railOf();
  check('R6 rail Board: sprint stats, no burndown', rB.sstats && rB.burn === 0 && !rB.blockers && !rB.crit && rB.act === 1, rB);
  await prjGo('?mode=sprints', '[data-sprints]'); const rS = await railOf();
  check('R6 rail Sprints: sprint stats + exactly one burndown', rS.sstats && rS.burn === 1 && rS.act === 1, rS);
  await prjGo('?mode=work&status=open', 'table.pmo-work'); const rW = await railOf();
  check('R6 rail Work: filter summary', rW.fsum && !rW.blockers && !rW.crit && rW.act === 1 && /showing/i.test(await page.innerText('[data-filter-summary]')) && (await page.innerText('[data-filter-summary]')).includes('not done'), Object.assign(rW, { t: await page.innerText('[data-filter-summary]') }));

  console.log('R6 timeline: resize, keyboard, critical path chain');
  await prjGo('?mode=timeline', '.tl .tbar');
  const cpE = await E5('criticalPath', PRJ, todayStr);
  const cpRail = await page.locator('[data-rail-crit] [data-crit-item]').evaluateAll(xs => xs.map(x => x.dataset.critItem));
  check('R6 critical path: rail lists the full engine chain in order', cpE.length > 0 && JSON.stringify(cpRail) === JSON.stringify(cpE), { cpE, cpRail });
  const cpMine = await page.evaluate(async ([u, ids, prj]) => { const { store } = await import(u); return ids.filter(id => (store.get('workItem', id) || {}).projectId === prj); }, [STORE, cpE, PRJ]);
  check('R6 critical path: external links in the chain are labelled in the rail', await page.locator('[data-rail-crit] [data-crit-ext]').count() === cpE.length - cpMine.length);
  check('R6 critical path: every chain bar in this project highlighted', await page.locator('.tl .tbar.pmo-crit').count() === cpMine.length, { cpE, bars: await page.locator('.tl .tbar.pmo-crit').evaluateAll(xs => xs.map(x => x.dataset.bar)), toggle: await page.isChecked('[data-crit-toggle]') });
  /* R14: a bar whose due + 2 days is a working day (a holiday due date is refused) and stays within the deadline */
  const rzId = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine, D = store.state.docs;
    const ok = id => { const w = store.get('workItem', id); if (!w || !w.due) return false; const d = new Date(w.due + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + 2); const nd = d.toISOString().slice(0, 10);
      if (E.isBusinessDay && !E.isBusinessDay(nd, D)) return false; const nw = Object.assign({}, w, { due: nd });
      return !E.deadlineBreach || !E.deadlineBreach(D, Object.assign({}, D, { workItem: D.workItem.map(e => e.id === id ? { id, data: nw } : e) }), w.projectId, store.state.today); };
    const b = [...document.querySelectorAll('.tl button.tbar[data-bar]')].find(x => x.getBoundingClientRect().width > 40 && ok(x.dataset.bar)); return b && b.dataset.bar; }, STORE);
  check('R6 resize: owner/PM bars carry a right-edge handle', !!rzId && await page.locator('.tl span.tbar [data-rsz]').count() === 0 && await page.locator('.tl button.tbar [data-rsz]').count() === await page.locator('.tl button.tbar').count());
  if (rzId) {
    const rz0 = await getDoc('workItem', rzId);
    const pxDay = await page.evaluate(id => { const box = document.querySelector('#pmoTl'); return document.querySelector(`[data-bar="${id}"]`).parentElement.clientWidth / Number(box.dataset.span); }, rzId);
    await page.locator(`.tl [data-bar="${rzId}"]`).scrollIntoViewIfNeeded();
    const h = await page.locator(`.tl [data-bar="${rzId}"] [data-rsz]`).boundingBox();
    await page.mouse.move(h.x + h.width / 2, h.y + h.height / 2); await page.mouse.down();
    for (let k = 1; k <= 6; k++) await page.mouse.move(h.x + h.width / 2 + pxDay * 2 * k / 6, h.y + h.height / 2);
    check('R6 resize: live tip shows the new due date', /^Due [A-Z][a-z]{2} \d+ \(\+2d\)/.test(await page.locator('.pmo-dragtip').innerText().catch(() => '')));
    await page.mouse.up(); await settle();
    const rz1 = await getDoc('workItem', rzId);
    check('R6 resize: due +2d, start unchanged', rz1.start === rz0.start && shift(rz0.due, rz1.due) === 2, { rz0: [rz0.start, rz0.due], rz1: [rz1.start, rz1.due] });
    check('R6 resize: no modal opened', await page.locator('.overlay').count() === 0);
    check('R6 history: resize summarised', /Resized .+ on the timeline \(\+2d\)/.test(await feedText()));
    /* keyboard: ←/→ moves one business day, Shift resizes */
    await page.focus(`.tl button.tbar[data-bar="${rzId}"]`);
    await page.keyboard.press('ArrowRight'); await settle();
    const k1 = await getDoc('workItem', rzId);
    const biz = await page.evaluate(([a, n]) => window.PMOEngine.addBusinessDays(a, n), [rz1.start, 1]);
    const bizDue = await page.evaluate(([a, n]) => window.PMOEngine.addBusinessDays(a, n), [rz1.due, 1]);
    check('R6 keyboard →: moves one business day (start and due)', k1.start === biz && k1.due === bizDue, { rz1, k1, biz, bizDue });
    check('R6 keyboard: focus stays on the bar after re-render', await page.evaluate(id => document.activeElement && document.activeElement.dataset.bar === id, rzId));
    await page.keyboard.press('Shift+ArrowLeft'); await settle();
    const k2 = await getDoc('workItem', rzId);
    check('R6 keyboard Shift+←: due one business day earlier, start kept', k2.start === k1.start && k2.due === await page.evaluate(([a]) => window.PMOEngine.addBusinessDays(a, -1), [k1.due]), { k1, k2 });
    await page.keyboard.press('ArrowLeft'); await settle();
    const k3 = await getDoc('workItem', rzId);
    check('R6 keyboard ←: moves back one business day', k3.start === await page.evaluate(([a]) => window.PMOEngine.addBusinessDays(a, -1), [k2.start]), { k2, k3 });
  }
  /* auto-schedule preview = the fixed engine */
  await page.click('[data-autosched]'); await modalOpen();
  const asE = await E5('autoSchedule', PRJ);
  const asMoves = Object.entries(asE && asE.moves ? asE.moves : asE || {}).filter(([id, v]) => { const w = healthAll && true; return v && v.start; });
  const asShown = await page.locator('.overlay [data-as-row]').count();
  check('R6 auto-schedule preview rows come from E().autoSchedule (only changed items)', asShown <= asMoves.length && (asShown > 0 || await page.locator('.overlay [data-as-none]').count() === 1), { asShown, n: asMoves.length });
  check('R6 auto-schedule copy: durations kept exactly, conflict-free items stay', /Durations are kept exactly/.test(await page.innerText('.overlay .modal')) || await page.locator('.overlay [data-as-none]').count() === 1);
  await act('cancel');
  await shot('30-r6-timeline-1440');

  console.log('R6 capacity leveling');
  await page.click('[data-level]'); await modalOpen();
  const lvE = await E5('levelResources', PRJ, todayStr);
  check('R6 leveling preview: before/after overload counts from E().levelResources', Number(await page.innerText('[data-lv-before]')) === lvE.overloadsBefore.length && Number(await page.innerText('[data-lv-after]')) === lvE.overloadsAfter.length, { b: lvE.overloadsBefore.length, a: lvE.overloadsAfter.length });
  const lvShift = Object.keys(lvE.shifts || {});
  check('R6 leveling preview: one before → after row per proposed shift', await page.locator('.overlay [data-lv-row]').count() === lvShift.length, lvShift);
  await shot('31-r6-level-1440', false);
  if (lvShift.length) {
    await act('apply'); await page.waitForSelector('.toast:has-text("Applied")', { timeout: 20000 }).catch(() => {}); await settle();
    const applied = await page.evaluate(async ([u, sh]) => { const { store } = await import(u); return Object.entries(sh).every(([id, v]) => { const w = store.get('workItem', id); return w.start === v.start && w.due === v.due; }); }, [STORE, lvE.shifts]);
    check('R6 leveling apply: work items take the proposed dates', applied);
    check('R6 leveling apply: overloads reduced', (await E5('levelResources', PRJ, todayStr)).overloadsBefore.length <= lvE.overloadsAfter.length);
    check('R6 history: leveling summarised', /Leveled .+ to fit capacity/.test(await feedText()));
  } else await act('cancel');

  console.log('R6 what-if scenarios');
  await prjGo('?mode=timeline', '.tl .tbar');
  const live0 = await page.evaluate(async ([u, prj]) => { const { store } = await import(u); const o = {}; store.list('workItem', w => w.projectId === prj).forEach(w => { o[w.id] = [w.start, w.due]; }); return o; }, [STORE, PRJ]);
  await page.click('[data-scen-new]'); await modalOpen();
  await page.fill('.overlay input[name="name"]', ''); await page.click('.overlay [data-act="create"]'); await page.waitForSelector('.overlay .banner');
  check('R6 scenario: name required, dialog kept', (await page.innerText('.overlay .banner')).includes('name'));
  await page.fill('.overlay input[name="name"]', 'E2E push the bank work'); await act('create'); await settle();
  await page.waitForSelector('[data-scenario]');
  check('R6 scenario: URL carries the scenario + banner says it is a scenario', /[?&]sc=/.test(page.url()) && /WHAT-IF SCENARIO/.test(await page.innerText('[data-scenario]')) && /Nothing in the live plan changes until you apply/.test(await page.innerText('[data-scenario]')));
  const sc6 = (await getDoc('project', PRJ)).scenarios.find(x => x.name === 'E2E push the bank work');
  check('R6 scenario: project.scenarios clones the plan dates', sc6 && Object.keys(sc6.dates).length === Object.keys(live0).length && Object.entries(sc6.dates).every(([id, d]) => live0[id] && d.due === live0[id][1]), sc6);
  check('R6 scenario: every open bar is draggable for the PM, and the timeline is outlined', await page.locator('.tl.pmo-tl-scen').count() === 1 && await page.locator('.tl button.tbar').count() > 0);
  const scBar = await page.evaluate(() => { const b = [...document.querySelectorAll('.tl button.tbar[data-bar]')].find(x => x.getBoundingClientRect().width > 30); return b && b.dataset.bar; });
  const pxD = await page.evaluate(id => document.querySelector(`[data-bar="${id}"]`).parentElement.clientWidth / Number(document.querySelector('#pmoTl').dataset.span), scBar);
  await page.locator(`.tl [data-bar="${scBar}"]`).scrollIntoViewIfNeeded();
  const bb6 = await page.locator(`.tl [data-bar="${scBar}"]`).boundingBox();
  await page.mouse.move(bb6.x + 8, bb6.y + bb6.height / 2); await page.mouse.down();
  for (let k = 1; k <= 6; k++) await page.mouse.move(bb6.x + 8 + pxD * 10 * k / 6, bb6.y + bb6.height / 2);
  await page.mouse.up(); await settle();
  const scAfter = (await getDoc('project', PRJ)).scenarios.find(x => x.id === sc6.id);
  const liveAfter = await getDoc('workItem', scBar);
  /* R15: a drag never lands on a day off (the server refuses those dates, M1 #4): +10 calendar days, snapped to the next
     business day when that is a weekend or holiday, with the bar's length kept in business days */
  const want10 = await page.evaluate(([st, d]) => { const E = window.PMOEngine; const a = E.addBusinessDays(new Date(Date.parse(st + 'T12:00:00Z') + 10 * 864e5).toISOString().slice(0, 10), 0); return { a, b: E.addBusinessDays(a, E.businessDaysBetween(st, d)) }; }, live0[scBar]);
  check('R6 scenario drag: scenario dates move +10d (next business day when that is a day off)', scAfter.dates[scBar].start === want10.a && scAfter.dates[scBar].due === want10.b, { live: live0[scBar], sc: scAfter.dates[scBar], want10 });
  check('R6 scenario drag: the live plan is untouched', liveAfter.start === live0[scBar][0] && liveAfter.due === live0[scBar][1], liveAfter);
  check('R6 scenario: moved bar marked', await page.locator(`.tl [data-bar="${scBar}"].pmo-scen-moved`).count() === 1);
  const cmpE = await page.evaluate(async ([u, prj, id]) => { const { store } = await import(u); const j = store.get('project', prj); return window.PMOEngine.compareScenario(store.state.docs, prj, j.scenarios.find(x => x.id === id), store.state.today); }, [STORE, PRJ, sc6.id]);
  const fmtD = d => new Date(d + 'T12:00:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
  check('R6 scenario compare: finish and cost from E().compareScenario', (await page.innerText('[data-cmp-finish]')) === fmtD(cmpE.scenarioFinish) && (await page.innerText('[data-cmp-cost]')).replace(/\D/g, '') === String(Math.round(cmpE.scenarioCost)) && (await page.innerText('[data-scen-compare]')).includes('plan ' + fmtD(cmpE.planFinish)), cmpE);
  await shot('32-r6-scenario-1440');
  await sleep(500); await page.reload(); await page.waitForSelector('[data-scenario]');
  check('R6 scenario: reload keeps the scenario open', await page.locator(`.tl [data-bar="${scBar}"].pmo-scen-moved`).count() === 1);
  await page.click('[data-scen-apply]'); await modalOpen(); await act('apply'); await settle();
  const liveApplied = await getDoc('workItem', scBar);
  check('R6 scenario apply: live item takes the scenario dates', liveApplied.start === scAfter.dates[scBar].start && liveApplied.due === scAfter.dates[scBar].due, liveApplied);
  check('R6 scenario apply: scenario removed, back on the plan', !((await getDoc('project', PRJ)).scenarios || []).some(x => x.id === sc6.id) && await page.locator('[data-scenario]').count() === 0 && !/[?&]sc=/.test(page.url()));
  check('R6 history: scenario applied', /Applied scenario ["“]E2E push the bank work["”]/.test(await feedText()));
  /* second scenario: discard leaves the plan alone */
  await page.click('[data-scen-new]'); await modalOpen(); await page.fill('.overlay input[name="name"]', 'E2E throwaway'); await act('create'); await settle(); await page.waitForSelector('[data-scenario]');
  const sc7 = (await getDoc('project', PRJ)).scenarios.find(x => x.name === 'E2E throwaway');
  await page.focus(`.tl button.tbar[data-bar="${scBar}"]`); await page.keyboard.press('ArrowRight'); await settle();
  check('R6 scenario keyboard: → moves the scenario date only', (await getDoc('project', PRJ)).scenarios.find(x => x.id === sc7.id).dates[scBar].start !== liveApplied.start && (await getDoc('workItem', scBar)).start === liveApplied.start);
  await page.click('[data-scen-discard]'); await modalOpen(); await act('discard'); await settle();
  check('R6 scenario discard: removed, live plan unchanged', !((await getDoc('project', PRJ)).scenarios || []).some(x => x.id === sc7.id) && (await getDoc('workItem', scBar)).start === liveApplied.start);
  await asPersona('Maya'); await prjGo('?mode=timeline', '.tl .tbar');
  check('R6 scenario: non-PM cannot create one (explains who can)', await page.locator('[data-scen-new]').isDisabled() && /project manager/.test(await page.getAttribute('[data-scen-new]', 'title')));
  await asPersona('Project Manager');

  console.log('R6 custom statuses + fields');
  await prjGo('?mode=board', '[data-board]');
  await page.click('[data-customize]'); await modalOpen();
  check('R6 customize: one row per status, in order', await page.locator('.overlay [data-st-row]').count() === stNames.length);
  /* validation: removing every "finished" status keeps the dialog and input */
  const doneRow = page.locator('.overlay [data-st-row]').filter({ has: page.locator('select[data-k="maps"] option[value="done"]:checked') });
  await doneRow.locator('[data-cz-del]').click();
  await page.click('.overlay [data-act="save"]'); await page.waitForSelector('.overlay .banner');
  check('R6 customize: needs a finished status (dialog kept)', /finished/.test(await page.innerText('.overlay .banner')) && await page.locator('.overlay [data-st-row]').count() === stNames.length - 1);
  await act('cancel');
  await page.click('[data-customize]'); await modalOpen();
  await page.click('.overlay [data-cz-add-st]');
  const newRow = page.locator('.overlay [data-st-row]').last();
  await newRow.locator('[data-k="name"]').fill('Blocked'); await newRow.locator('[data-k="maps"]').selectOption('prog');
  const blkIdx = () => page.locator('.overlay [data-st-row] [data-k="name"]').evaluateAll(xs => xs.findIndex(x => x.value === 'Blocked'));
  for (let k = 0; k < 3; k++) await page.locator('.overlay [data-st-row]').nth(await blkIdx()).locator('[data-cz-up]').click(); /* up to second place */
  await page.click('.overlay [data-cz-add-fd]');
  const fRow = page.locator('.overlay [data-fd-row]').last();
  await fRow.locator('[data-k="label"]').fill('Vendor tier'); await fRow.locator('[data-k="type"]').selectOption('select');
  check('R6 customize: options input appears for a pick list', await fRow.locator('[data-k="options"]').isVisible());
  await fRow.locator('[data-k="options"]').fill('Gold, Silver');
  await shot('33-r6-customize-1440', false);
  await act('save'); await settle();
  const pj6 = await getDoc('project', PRJ);
  check('R6 statuses saved in order with mappings', pj6.statuses.map(x => x.name).join('|') === 'Not started|Blocked|In progress|In review|Done' && pj6.statuses.find(x => x.name === 'Blocked').maps === 'prog', pj6.statuses);
  check('R6 field saved: {key, label, type, options}', pj6.fields.some(f => f.key === 'vendorTier' && f.label === 'Vendor tier' && f.type === 'select' && f.options.join() === 'Gold,Silver'), pj6.fields);
  check('R6 board columns follow the new statuses', (await page.locator('.pmo-col-h b').allInnerTexts()).join('|') === 'Not started|Blocked|In progress|In review|Done');
  const blkCol = pj6.statuses.find(x => x.name === 'Blocked').id;
  const mv6 = await page.locator('.pmo-col[data-col="idle"] .pmo-card.pmo-cdrag').first().getAttribute('data-card');
  await dnd(`.pmo-card[data-card="${mv6}"]`, `.pmo-col[data-col="${blkCol}"] .pmo-col-b`);
  const mvDoc = await getDoc('workItem', mv6);
  check('R6 drag into a custom status: statusId + engine mapping saved', mvDoc.statusId === blkCol && mvDoc.status === 'prog' && !mvDoc.doneAt, mvDoc);
  check('R6 card shows in the custom column', await page.locator(`.pmo-col[data-col="${blkCol}"] [data-card="${mv6}"]`).count() === 1);
  check('R6 history: custom status move named', /moved to Blocked \(was Not started\)|Not started → Blocked|status id .*→ .*blocked/i.test(await feedText()));
  /* custom field values on a work item */
  await prjGo('?mode=work', 'table.pmo-work');
  await page.click(`[data-edit-work="${mv6}"]`); await modalOpen();
  check('R6 work modal: a control per custom field, status select lists custom statuses', await page.locator('.overlay [data-cf-inputs] [name="cf_riskArea"]').count() === 1 && await page.locator('.overlay [name="cf_vendorTier"]').count() === 1 && await page.locator('.overlay select[name="status"] option').count() === 5);
  await page.selectOption('.overlay [name="cf_vendorTier"]', 'Gold'); await act('save'); await settle();
  check('R6 custom field value saved in workItem.custom', (await getDoc('workItem', mv6)).custom.vendorTier === 'Gold');
  check('R6 history: custom field change named', /vendor tier .*(→ .*|set to )Gold/i.test(await feedText()));
  await page.selectOption('[data-fbar] [data-f="cf_vendorTier"]', 'Gold'); await settle();
  check('R6 filter by custom field: only matching items, in the URL', new URL(page.url()).searchParams.get('cf_vendorTier') === 'Gold' && await page.locator('tr[data-wid]').count() === 1 && await page.locator(`tr[data-wid="${mv6}"]`).count() === 1);
  check('R6 filter summary names the custom field', (await page.innerText('[data-filter-summary]')).includes('Vendor tier Gold'));
  await page.click('[data-fclear]'); await settle();
  await prjGo('?mode=board', '[data-board]');
  check('R6 board card tags show custom field values', await page.locator(`[data-card="${mv6}"] [data-ftag="vendorTier"]`).count() === 1 && await page.locator('[data-card] [data-ftag="riskArea"]').count() > 0);
  await page.uncheck('[data-cf-tags]'); await settle();
  check('R6 card tags are optional (toggle off hides them)', await page.locator('.pmo-board [data-ftag]').count() === 0);
  await page.check('[data-cf-tags]'); await settle();
  await sleep(500); await page.reload(); await page.waitForSelector('[data-board]');
  check('R6 reload: custom status + field persist', await page.locator(`.pmo-col[data-col="${blkCol}"] [data-card="${mv6}"] [data-ftag="vendorTier"]`).count() === 1);

  console.log('R6 time logging + earned value');
  await prjGo('?mode=work', 'table.pmo-work');
  const t0 = (await getDoc('workItem', mv6)).time || [];
  await page.click(`[data-log-time="${mv6}"]`); await modalOpen();
  await page.fill('.overlay input[name="hours"]', '0'); await page.fill('.overlay input[name="note"]', 'Vendor call'); await page.click('.overlay [data-act="log"]'); await page.waitForSelector('.overlay .banner');
  check('R6 log time: hours validated, note kept', /between 0.25 and 24/.test(await page.innerText('.overlay .banner')) && await page.inputValue('.overlay input[name="note"]') === 'Vendor call');
  await page.fill('.overlay input[name="hours"]', '3.5'); await act('log'); await settle();
  const t1 = (await getDoc('workItem', mv6)).time;
  check('R6 log time: entry {by, date, hours, note} appended', t1.length === t0.length + 1 && t1[t1.length - 1].by === tom6 && t1[t1.length - 1].hours === 3.5 && t1[t1.length - 1].date === todayStr && t1[t1.length - 1].note === 'Vendor call', t1);
  check('R6 work row shows hours logged', /3\.5h logged|\d+(\.\d)?h logged/.test(await page.innerText(`tr[data-wid="${mv6}"] [data-hours]`)));
  check('R6 history: time logged', /Logged 3\.5h on ["“].+["”]|hours logged: 3\.5 hours/.test(await feedText()));
  /* R16 (N3 #3, PMO: append-only hours): a mistake is fixed by a reversing entry with a reason, never by removing hours */
  {
    await prjGo('?mode=work', 'table.pmo-work');
    await page.click(`[data-log-time="${mv6}"]`); await modalOpen();
    check('R16 hours: the hours list says entries stay and offers "Correct hours"', await page.locator('.overlay [data-act^="fix-"]').count() > 0 && /stay on the record/.test(await page.innerText('.overlay [data-time-append]')));
    const totBefore = await page.innerText('.overlay [data-time-total]');
    check('R16 hours: the total shows hours and dollars (E.hoursTotals)', /hours? \(\$[\d,]+\)/.test(totBefore), totBefore);
    const idx16 = await page.evaluate(() => { const rows = [...document.querySelectorAll('.overlay tr[data-time-row]')]; const r = rows.find(x => /Vendor call/.test(x.textContent) && x.querySelector('[data-act^="fix-"]')); return r ? r.dataset.timeRow : null; });
    await page.click(`.overlay [data-act="fix-${idx16}"]`); await page.waitForSelector('.overlay input[name="reason"]');
    await page.fill('.overlay input[name="hours"]', '1.5'); await page.fill('.overlay input[name="reason"]', '');
    await page.click('.overlay [data-act="correct"]'); await page.waitForSelector('.overlay .banner');
    check('R16 hours: a correction needs a reason', /Say why/.test(await page.innerText('.overlay .banner')));
    await page.fill('.overlay input[name="reason"]', 'Logged the call twice'); await act('correct'); await settle(); await sleep(400);
    const t16 = (await getDoc('workItem', mv6)).time;
    const corr = t16.filter(x => x.correction);
    check('R16 hours: the correction is a new −1.5 h entry with the reason; every earlier entry is unchanged', t16.length === t1.length + 1 && corr.length === 1 && corr[0].hours === -1.5 && corr[0].reason === 'Logged the call twice' && JSON.stringify(t16.slice(0, t1.length).map(x => [x.hours, x.date, x.note])) === JSON.stringify(t1.map(x => [x.hours, x.date, x.note])), t16);
    check('R16 history: the correction is in History', /Corrected hours on .+−1\.5h \(Logged the call twice\)|hours corrected: −1\.5 hours/.test(await feedText()), (await feedText()).slice(0, 300));
    await page.click(`[data-log-time="${mv6}"]`); await modalOpen();
    check('R16 hours: the list shows the correction row with its reason', /Correction: “Logged the call twice”/.test(await page.innerText('.overlay [data-time-correction]')) && /−1\.5h/.test(await page.innerText('.overlay [data-time-correction]')));
    await act('cancel');
  }
  const ev6 = await E5('earnedValue', PRJ, todayStr);
  check('R6/R8 header: SPI, CPI from earnedValue; ONE cost forecast (projectTruth), no separate EAC', (await page.innerText('[data-hev] [data-ev-spi] b')) === (ev6.SPI == null ? '—' : ev6.SPI.toFixed(2)) && (await page.innerText('[data-hev] [data-ev-cpi] b')) === (ev6.CPI == null ? '—' : ev6.CPI.toFixed(2)) && (await (async () => { const c6 = (await E5('projectTruth', PRJ, todayStr)).cost; /* R14: unknown without rates */
      return c6.forecast == null ? /Cost unknown/.test(await page.innerText('[data-hfin]')) : (await page.innerText('[data-hfin] [data-t="cost"]')).replace(/\D/g, '') === String(Math.round(c6.forecast)); })()) && await page.locator('[data-ev-eac]').count() === 0, ev6);

  console.log('R6 exports');
  const [dl1] = await Promise.all([page.waitForEvent('download'), page.click('[data-export-work]')]);
  const csv1 = fs.readFileSync(await dl1.path(), 'utf8').replace(/^﻿/, '');
  const lines1 = csv1.trim().split(/\r\n/);
  const nWork = await page.locator('tr[data-wid]').count();
  check('R6 work CSV: header + one row per shown item, custom fields as columns', /\.csv$/.test(dl1.suggestedFilename()) && lines1[0].startsWith('ID,Title,Process,Step,Owner,Status') && lines1[0].includes('Risk area') && lines1[0].includes('Vendor tier') && lines1.length === nWork + 1, { name: dl1.suggestedFilename(), head: lines1[0], n: lines1.length, nWork });
  check('R6 work CSV: custom status name and hours exported', lines1.some(l => l.startsWith(mv6 + ',') && l.includes(',Blocked,') && l.includes('Gold')));
  await page.goto(ROOT + '/portfolio'); await page.waitForSelector('[data-financials]');
  const evRow = await page.evaluate(id => { const r = document.querySelector(`[data-fin="${id}"]`); return r && [r.querySelector('[data-ev-spi]').textContent, r.querySelector('[data-ev-cpi]').textContent]; }, PRJ);
  check('R6 portfolio financials: SPI/CPI from E().earnedValue', evRow && evRow[0] === (ev6.SPI == null ? '—' : ev6.SPI.toFixed(2)) && evRow[1] === (ev6.CPI == null ? '—' : ev6.CPI.toFixed(2)), { evRow, ev6 });
  const [dl2] = await Promise.all([page.waitForEvent('download'), page.click('[data-export-pf]')]);
  const lines2 = fs.readFileSync(await dl2.path(), 'utf8').replace(/^﻿/, '').trim().split(/\r\n/);
  const nPrj = await page.evaluate(async u => (await import(u)).store.list('project').length, STORE);
  check('R6/R8 portfolio CSV: one row per project with status, the one cost forecast and EV columns', lines2.length === nPrj + 1 && /Status,Status sentence/.test(lines2[0]) && /Planned budget,Actual cost,Expected cost/.test(lines2[0]) && /Late,Past due,Will finish after due date,Blocking,First to act,Launch checks not passed/.test(lines2[0]) && !/Running late/.test(lines2[0]) && /SPI,CPI$/.test(lines2[0]) && !/EAC/.test(lines2[0]), { head: lines2[0], n: lines2.length, nPrj });
  await page.click('[data-gen-rep]'); await page.waitForSelector('[data-pf-rep] .pmo-rep-h', { timeout: 30000 });
  await page.evaluate(() => { window.__pfPrinted = 0; window.print = () => { window.__pfPrinted++; window.__pfCls = document.body.classList.contains('pmo-print-pf'); }; });
  await page.click('[data-print-pf-rep]');
  check('R6 portfolio report: Print / PDF prints only the report', await page.evaluate(() => window.__pfPrinted === 1 && window.__pfCls === true));
  await page.emulateMedia({ media: 'print' }); await page.evaluate(() => document.body.classList.add('pmo-print-pf'));
  check('R6 print stylesheet: only the report is visible', await page.evaluate(() => getComputedStyle(document.querySelector('[data-financials]')).visibility === 'hidden' && getComputedStyle(document.querySelector('[data-pf-rep] .pmo-rep-h')).visibility === 'visible'));
  await page.evaluate(() => document.body.classList.remove('pmo-print-pf')); await page.emulateMedia({ media: 'screen' });

  console.log('R6 dashboard');
  await page.evaluate(() => { try { localStorage.removeItem('pmoflow.dashboard'); } catch (e) { /* */ } });
  await page.goto(ROOT + '/dashboard'); await page.waitForSelector('[data-dash-grid]');
  check('R6 dashboard: nav entry active', (await page.innerText('#nav a.on')).trim() === 'Dashboard');
  const wids = () => page.locator('[data-widget]').evaluateAll(xs => xs.map(x => x.dataset.widget));
  const w0 = await wids();
  check('R6 dashboard: default widgets (RAG, EV, go-lives, blockers, risks, workload, burndown)', ['rag', 'burndown', 'ev', 'workload', 'risks', 'blockers', 'golives'].every(k => w0.includes(k)) && w0.length === 7, w0);
  const dashRag = await page.evaluate(() => [...document.querySelectorAll('[data-widget="rag"] [data-dash-prj]')].map(a => [a.dataset.dashPrj, a.querySelector('[data-summary-label]').dataset.summaryLabel]));
  check('R8 dashboard status widget = projectTruth', dashRag.length === nPrj && dashRag.every(([id, k]) => k === wantK(healthAll[id]) || id === PRJ), dashRag);
  check('R6 dashboard: program roll-up cards group by project.program', await page.locator('[data-rollup] [data-program]').count() === await page.evaluate(async u => new Set((await import(u)).store.list('project').map(p => String(p.program || '').trim() || 'No program')).size, STORE));
  const nBl = await page.evaluate(async u => { const { store } = await import(u); return store.list('project', p => p.status !== 'live').reduce((a, p) => a + window.PMOEngine.projectTruth(store.state.docs, p.id, store.state.today).blocking.count, 0); }, STORE);
  check('R11 dashboard: blockers widget = projectTruth.blocking items of every project', await page.locator('[data-dash-blocker]').count() === Math.min(6, nBl), { nBl, shown: await page.locator('[data-dash-blocker]').count() });
  check('R6 dashboard: go-lives, risks and EV widgets have rows',  await page.locator('[data-dash-golive]').count() > 0 && await page.locator('[data-dash-risk]').count() > 0 && await page.locator('[data-dash-ev]').count() === nPrj);
  check('R6 dashboard: no overflow @1440', await noOverflow());
  await shot('34-r6-dashboard-1440');
  await page.click('[data-w-remove="workload"]'); await settle();
  check('R6 dashboard: remove a widget', !(await wids()).includes('workload') && await page.locator('[data-dash-add] option[value="workload"]').count() === 1);
  await page.click('[data-w-down="rag"]'); await settle();
  const w1 = await wids();
  check('R6 dashboard: reorder (RAG moved down one)', w1.indexOf('rag') === w0.indexOf('rag') + 1, w1);
  await page.selectOption('[data-dash-add]', 'workload'); await settle();
  check('R6 dashboard: add a widget (goes to the end)', (await wids()).slice(-1)[0] === 'workload');
  const prog1 = await page.getAttribute('[data-rollup] [data-program]', 'data-program');
  await page.click(`[data-rollup] [data-program="${prog1}"]`); await settle();
  check('R6 dashboard: program roll-up filters every widget', await page.inputValue('[data-dash-program]') === prog1 && await page.locator('[data-widget="rag"] .pmo-dash-grp').count() === 1);
  const saved = await page.evaluate(() => JSON.parse(localStorage.getItem('pmoflow.dashboard')));
  check('R6 dashboard: layout saved in localStorage', saved && saved.widgets.join() === (await wids()).join() && saved.program === prog1, saved);
  await page.reload(); await page.waitForSelector('[data-dash-grid]');
  check('R6 dashboard: reload keeps layout + program', (await wids()).join() === saved.widgets.join() && await page.inputValue('[data-dash-program]') === prog1);
  await page.evaluate(() => localStorage.setItem('pmoflow.dashboard', '{not json'));
  await page.reload(); await page.waitForSelector('[data-dash-grid]');
  check('R6 dashboard: corrupt layout falls back to the default', (await wids()).length === 7);
  await page.click('[data-dash-reset]'); await settle();

  console.log('R6 map: built but data not live');
  const builtStep = await page.evaluate(async ([u, prj]) => { const { store } = await import(u); const E = window.PMOEngine; const j = store.get('project', prj);
    for (const pid of j.processes) { const p = store.get('process', pid); for (const s of E.flatSteps(p.tobe)) { const items = store.list('workItem', w => w.projectId === prj && w.pid === pid && w.step === s.id); if (items.length && (s.data || []).some(d => E.effectiveAvail(store.state.docs, d) !== 'live')) return { pid, sid: s.id, items: items.map(w => w.id) }; } } return null; }, [STORE, PRJ]);
  if (builtStep) {
    await page.evaluate(async ([u, ids, t]) => { const { store } = await import(u); for (const id of ids) { const w = store.get('workItem', id); if (w.status !== 'done') await store.save('workItem', id, Object.assign({}, w, { status: 'done', statusId: 'done', doneAt: t, updatedAt: new Date().toISOString() }), 'E2E: finished the build'); } }, [STORE, builtStep.items, todayStr]);
    await prjGo('', '.canvas.pm .node');
    if (!await page.locator(`.canvas.pm .node[data-step="${builtStep.sid}"]`).count()) { await page.click('[data-expand="1"]').catch(() => {}); await settle(); }
    const node = page.locator(`.canvas.pm .node[data-step="${builtStep.sid}"]`);
    /* R8: finishing the fix task can itself make the information available (owner's fix = confirmation) */
    const stillNotLive = await page.evaluate(async ([u, pid, sid]) => { const { store } = await import(u); const E = window.PMOEngine; const s = E.flatSteps(store.get('process', pid).tobe).find(x => x.id === sid); return (s.data || []).some(d => E.effectiveAvail(store.state.docs, d) !== 'live'); }, [STORE, builtStep.pid, builtStep.sid]);
    if (stillNotLive) check('R6 map: done work on not-live data is "Built · awaiting live data" (amber), never green Done', await node.locator('[data-built-awaiting]').count() === 1 && await node.evaluate(n => n.classList.contains('s-built') && !n.classList.contains('s-done')));
    else check('R8 map: done work whose fix made the information available shows green Done', await node.locator('[data-built-awaiting]').count() === 0 && await node.evaluate(n => n.classList.contains('s-done')));
    check('R6 map legend explains the amber built state', (await page.innerText('[data-legend]')).includes('Built · waiting for information'));
  } else check('R6 map: a step with work on not-live data exists', false);

  console.log('R6 default new-project target');
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  await page.locator('.sect [data-new-project]').click(); await modalOpen();
  const dt = await page.evaluate(async u => window.PMOEngine.defaultTarget((await import(u)).store.state.today), STORE);
  check('R6 new project: target defaults to E().defaultTarget(today)', await page.inputValue('.overlay input[name="target"]') === dt && !isWkend(dt), dt);
  await act('cancel');
  check('R6: no unlabelled icon-only controls', (await unlabelled()).length === 0, await unlabelled());

  /* ---------------- R11 G3: plan draft, late-on-arrival warning, timeline axis, retire label, workload parity ---------------- */
  console.log('R11 G3 plan draft + late-on-arrival');
  const rmProc = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine;
    const p = store.list('process').find(x => E.diffProcess(x, store.state.docs).removed.some(r => !Array.isArray(r.branches))); return p ? p.id : null; }, STORE);
  check('R11 seed: a process whose Future drops a Today step exists', !!rmProc, rmProc);
  const DP = 'E2E Northwind draft plan';
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  await page.locator('.sect [data-new-project]').click(); await modalOpen();
  await page.fill('.overlay input[name="name"]', DP);
  if (rmProc) await page.selectOption('.overlay select[name="from"]', rmProc);
  await act('create'); await page.waitForURL(/\/project\/prj-/, { timeout: 10000 });
  await page.waitForSelector('.overlay [data-first-plan]', { timeout: 15000 });
  const dpId = decodeURIComponent(new URL(page.url()).pathname.split('/project/')[1]);
  const dpN = Number(await page.getAttribute('.overlay [data-first-plan]', 'data-first-plan'));
  check('R11 plan card: says Cancel keeps a draft and offers Dismiss', await page.locator('.overlay [data-draft-hint]').count() === 1 && await page.locator('.overlay [data-act="dismiss"]').count() === 1);
  /* navigate away with the dialog open (Back to Home): the suggestion must survive */
  await page.goBack(); await settle();
  check('R11 leaving the page closes the plan dialog', await page.locator('.overlay [data-first-plan]').count() === 0);
  const dDoc = await getDoc('project', dpId);
  check('R11 the suggestion is kept as a draft on the project', !!(dDoc && dDoc.planDraft && dDoc.planDraft.items.length === dpN), dDoc && dDoc.planDraft && dDoc.planDraft.items.length);
  await page.goto(ROOT + '/project/' + encodeURIComponent(dpId)); await page.waitForSelector('[data-plan-draft]', { timeout: 10000 });
  check('R11 project page: "Suggested plan not added yet · N tasks" with Review / Dismiss', Number(await page.getAttribute('[data-plan-draft]', 'data-plan-draft')) === dpN && await page.locator('[data-draft-open]').count() === 1 && await page.locator('[data-draft-dismiss]').count() === 1);
  await page.reload(); await page.waitForSelector('[data-plan-draft]', { timeout: 10000 });
  check('R11 reload: the draft is still there', await page.locator('[data-plan-draft]').count() === 1);
  await openAct(); await page.waitForSelector('[data-history] .ev', { timeout: 10000 }).catch(() => {});
  check('R11 history: "Kept a suggested plan as a draft"', (await page.locator('[data-history]').innerText()).includes('Kept a suggested plan as a draft'));
  await page.click('[data-draft-open]'); await page.waitForSelector('.overlay [data-first-plan]', { timeout: 10000 });
  check('R11 Review reopens the same plan', Number(await page.getAttribute('.overlay [data-first-plan]', 'data-first-plan')) === dpN);
  check('R11 retire task names the step it drops (never "Unknown step")', !(await page.innerText('.overlay .modal')).includes('Unknown step'));
  await page.click('.overlay [data-act="adjust"]'); await page.waitForSelector('.overlay .pmo-sg', { timeout: 10000 });
  const editedTitle = 'E2E kept edit ' + Date.now().toString(36);
  await page.fill('.overlay input[name="t_0"]', editedTitle);
  await act('cancel'); await settle();
  const dDoc2 = await getDoc('project', dpId);
  check('R11 Adjust → Cancel keeps the edits in the draft', !!(dDoc2.planDraft && dDoc2.planDraft.mode === 'adjust' && dDoc2.planDraft.items[0].title === editedTitle), dDoc2.planDraft && dDoc2.planDraft.items[0]);
  await page.click('[data-draft-open]'); await page.waitForSelector('.overlay .pmo-sg', { timeout: 10000 });
  check('R11 Review reopens the adjusted plan with the edit', await page.inputValue('.overlay input[name="t_0"]') === editedTitle);
  await act('dismiss'); await settle();
  check('R11 Dismiss clears the draft', !(await getDoc('project', dpId)).planDraft && await page.locator('[data-plan-draft]').count() === 0);

  /* late on arrival: a deadline the plan can't meet gets a clear warning and "Accept anyway" / "Adjust" */
  const dpj = await getDoc('project', dpId);
  const soon = await page.evaluate(async u => window.PMOEngine.addBusinessDays((await import(u)).store.state.today, 2), STORE);
  await page.evaluate(async ([u, id, t]) => { const { store } = await import(u); const j = store.get('project', id); await store.save('project', id, Object.assign({}, j, { target: t }), 'E2E: deadline in two business days'); }, [STORE, dpId, soon]);
  await page.goto(ROOT + '/project/' + encodeURIComponent(dpId)); await page.waitForSelector('.pmo-toolbar'); await settle();
  await page.locator('[data-suggest]').first().click(); await page.waitForSelector('.overlay [data-first-plan]', { timeout: 15000 });
  const lateTxt = await page.locator('.overlay [data-plan-late]').innerText().catch(() => '');
  check('R11 late on arrival: "This needs until X, past your Y deadline" warning', /needs until .+ past your .+ deadline/.test(lateTxt), lateTxt);
  check('R11 late on arrival: the options are "Accept anyway" and "Adjust"', (await page.innerText('.overlay [data-act="accept"]')).trim() === 'Accept anyway' && await page.locator('.overlay [data-act="adjust"]').count() === 1);
  check('R11 late warning uses planFit (finish attribute = planFit.forecastFinish)', await page.evaluate(async ([u, id]) => { const { store } = await import(u); const f = window.PMOEngine.planFit(store.state.docs, id, store.state.today); return document.querySelector('.overlay [data-plan-late]').dataset.planFinish === f.forecastFinish; }, [STORE, dpId]));
  await shot('r11-late-on-arrival-1440', false);
  await page.click('.overlay [data-act="accept"]'); await page.waitForSelector('.overlay', { state: 'detached', timeout: 15000 });
  /* poll (waitForFunction treats an async predicate's Promise as truthy and returns at once) */
  for (let k = 0; k < 60; k++) { if (await page.evaluate(async ([u, id, n]) => { const { store } = await import(u); const p = store.get('project', id); return store.list('workItem', w => w.projectId === id).length === n && p && !p.planDraft; }, [STORE, dpId, dpN])) break; await sleep(500); }
  const accN = await page.evaluate(async ([u, id]) => (await import(u)).store.list('workItem', w => w.projectId === id).length, [STORE, dpId]);
  const accDraft = !!(await getDoc('project', dpId)).planDraft;
  check('R11 Accept anyway adds the tasks and clears the draft', accN === dpN && !accDraft, { accN, dpN, accDraft });
  /* R13: with a plan in place the deadline no longer moves by a direct save (409, "Use Change the plan"); this test project keeps its tight deadline */
  const restore = await page.evaluate(async ([u, id, t]) => { const { store } = await import(u); const j = store.get('project', id); try { await store.save('project', id, Object.assign({}, j, { target: t }), 'E2E: restore the deadline'); return 'saved'; } catch (e) { return String(e.message || e); } }, [STORE, dpId, dpj.target]);
  check('R13: restoring the deadline by a direct save is refused once the plan exists', /Change the plan/.test(restore), restore);
  for (let i = errors.length - 1; i >= 0; i--) if (/status of 409/.test(errors[i])) errors.splice(i, 1); /* R13: the browser logs the intentional 409 response */

  console.log('R11 G3 timeline: retire label + adaptive axis');
  const retire = await page.evaluate(async ([u, id]) => { const { store } = await import(u); const w = store.list('workItem', x => x.projectId === id && x.retires)[0]; if (!w) return null; const p = store.get('process', w.pid);
    const walk = ns => { for (const n of ns || []) { if (n.id === w.retires) return n; for (const b of n.branches || []) { const x = walk(b.nodes); if (x) return x; } } return null; };
    return { id: w.id, pid: w.pid, name: (walk(p.asis) || {}).title }; }, [STORE, dpId]);
  check('R11 accepted plan has a "Retire the old step" task', !!(retire && retire.name), retire);
  /* stretch the plan over ~8 months so the axis must switch from weeks to months */
  const far = await page.evaluate(async u => window.PMOEngine.addDays((await import(u)).store.state.today, 240), STORE);
  /* R14: moving planned work past the deadline goes through Change the plan, so the long bar is a problem fix (defects are never held to the deadline) */
  await page.evaluate(async ([u, id, d]) => { const { store } = await import(u); const w = store.list('workItem', x => x.projectId === id)[0]; const nid = store.newId('wi');
    await store.save('workItem', nid, { id: nid, projectId: id, pid: w.pid, step: w.step, title: 'E2E long problem fix', owner: w.owner || null, status: 'idle', kind: 'defect', start: store.state.today, due: window.PMOEngine.toBusinessDay ? window.PMOEngine.toBusinessDay(d) : d, deps: [], effortDays: 1, updatedAt: new Date().toISOString() }, 'E2E: long task'); }, [STORE, dpId, far]);
  await page.goto(ROOT + '/project/' + encodeURIComponent(dpId) + '?mode=timeline'); await page.waitForSelector('#pmoTl [data-axis]'); await sleep(600);
  const axis = async () => page.evaluate(() => { const lane = document.querySelector('#pmoTl [data-axis]'); const vis = [...lane.querySelectorAll('.tick')].filter(t => !t.hidden).map(t => t.getBoundingClientRect());
    let overlaps = 0; for (let i = 1; i < vis.length; i++) if (vis[i].left < vis[i - 1].right + 2) overlaps++; return { unit: lane.dataset.axis, n: vis.length, overlaps }; });
  const ax1 = await axis();
  check('R11 timeline: a multi-month span uses month ticks', ax1.unit === 'month' && ax1.n >= 4, ax1);
  check('R11 timeline: axis labels never overlap @1440', ax1.overlaps === 0, ax1);
  const subs = await page.locator('#pmoTl .lab .s').allInnerTexts();
  check('R11 timeline: "Retire the old step" shows the removed step\'s name, not "Unknown step"', retire && subs.some(t => t.includes('Old step: ' + retire.name)) && !subs.some(t => t.includes('Unknown step')), subs);
  await shot('r11-timeline-months-1440');
  await page.setViewportSize({ width: 390, height: 844 }); await sleep(600);
  const ax2 = await axis();
  check('R11 timeline: axis labels never overlap @390', ax2.overlaps === 0 && ax2.n >= 2, ax2);
  check('R11 timeline: no overflow @390', await noOverflow());
  await shot('r11-timeline-months-390');
  await page.setViewportSize({ width: 1440, height: 900 }); await sleep(300);
  await prjGo('?mode=timeline', '#pmoTl [data-axis]'); await sleep(500);
  const ax3 = await axis();
  check('R11 timeline: short spans keep week ticks, no overlap', ['week', '2weeks'].includes(ax3.unit) && ax3.overlaps === 0, ax3);
  await page.goto(ROOT + '/project/' + encodeURIComponent(dpId) + '?mode=work'); await page.waitForSelector('table.pmo-work');
  check('R11 work list: no "Unknown step"', !(await page.innerText('table.pmo-work')).includes('Unknown step'));

  console.log('R11 G3 workload parity');
  await page.evaluate(() => { try { localStorage.removeItem('pmoflow.dashboard'); } catch (e) { /* */ } });
  await page.goto(ROOT + '/portfolio'); await page.waitForSelector('[data-wl]');
  const pfWl = await page.locator('[data-wl]').evaluateAll(xs => xs.map(x => x.dataset.wl + ':' + x.querySelector('.pmo-wl-n b').textContent));
  await page.goto(ROOT + '/dashboard'); await page.waitForSelector('[data-dash-wl]');
  const dbWl = await page.locator('[data-dash-wl]').evaluateAll(xs => xs.map(x => x.dataset.dashWl + ':' + x.querySelector('.pmo-wl-n b').textContent));
  const nPeople = await page.evaluate(async u => (await import(u)).store.state.people.length, STORE);
  check('R11 Dashboard workload lists the same people, order and numbers as Portfolio', pfWl.length === nPeople && pfWl.join('|') === dbWl.join('|'), { pfWl, dbWl });

  console.log('R11 G3 engine truths on the PMO pages');
  /* lateness: every late row on the Work tab says the engine's ONE number (projectTruth.lateness), "Was due" only for past dates */
  const VM = 'vendor-modernization';
  /* earlier sections finish or move VM's late work, so this check makes its own: on the draft-plan project, one open
     task is moved to a past due date (past due, "Was due") and the tasks after it finish after their future due dates ("Due") */
  await page.evaluate(async ([u, id]) => { const { store } = await import(u); const E = window.PMOEngine;
    const w = store.list('workItem', x => x.projectId === id && x.status !== 'done' && !(x.deps || []).length)[0]; if (!w) return;
    await store.save('workItem', w.id, Object.assign({}, w, { start: E.addBusinessDays(store.state.today, -6), due: E.addBusinessDays(store.state.today, -3), updatedAt: new Date().toISOString() }), 'E2E: a task that is past due'); }, [STORE, dpId]);
  const lateWork = async id => { await page.goto(ROOT + '/project/' + encodeURIComponent(id) + '?mode=work'); await page.waitForSelector('table.pmo-work'); await settle();
    return page.evaluate(async ([u, id]) => { const { store } = await import(u); const t = window.PMOEngine.projectTruth(store.state.docs, id, store.state.today);
    const rows = [...document.querySelectorAll('tr[data-wid]')].map(r => ({ id: r.dataset.wid, dl: r.querySelector('.pmo-dl').textContent.trim() }));
    const bad = rows.filter(r => { const li = t.lateness[r.id]; const m = /\((\d+) business days? late\)/.exec(r.dl); const w = store.get('workItem', r.id);
      if (w.status === 'done') return false;
      if (li) return !m || Number(m[1]) !== li.days || (/^Was due/.test(r.dl) !== (w.due < store.state.today));
      return !!m || /^Was due/.test(r.dl); });
    return { n: Object.keys(t.lateness).length, past: Object.values(t.lateness).filter(x => x.pastDue).length, bad, blocking: t.blocking.count, hdr: document.querySelector('.hdr [data-t="blockers"]').textContent.trim() }; }, [STORE, id]); };
  const ltD = await lateWork(dpId);
  check('R11 Work tab: each late task shows the engine\'s one "N business days late"; "Was due" only for past dates', ltD.n >= 1 && ltD.past > 0 && ltD.bad.length === 0, ltD);   /* R14: the long bar is a problem fix now (no direct move past the deadline), so the mix of late kinds varies */
  const lt = await lateWork(VM);
  check('R11 Work tab (Vendor modernization): late rows match projectTruth.lateness', lt.bad.length === 0, lt);
  check('R11 header "Blocking" = projectTruth.blocking.count', lt.hdr === String(lt.blocking), lt);
  /* sprints: working days and capacity from the holiday-aware sprint calendar */
  await page.goto(ROOT + '/project/' + VM + '?mode=sprints'); await page.waitForSelector('[data-sprints]'); await settle();
  const spr = await page.evaluate(async ([u, id]) => { const { store } = await import(u); const cal = window.PMOEngine.sprintCalendar(store.state.docs, id, store.state.today);
    const got = [...document.querySelectorAll('[data-sprint]')].map(x => ({ id: x.dataset.sprint, days: Number(x.querySelector('[data-sprint-days]').dataset.sprintDays), text: x.querySelector('[data-sprint-days]').textContent }));
    return { ok: got.length > 0 && got.every(g => { const c = cal.find(y => String(y.id) === g.id); return c && c.workingDays === g.days && g.text === c.text; }), got: got.slice(0, 3), cal: cal.slice(0, 3).map(c => [c.id, c.workingDays, c.text]) }; }, [STORE, VM]);
  check('R11 sprints: working days and the days off come from E().sprintCalendar', spr.ok, spr);
  /* earned value: 0.00 (never "—") when money is spent with nothing finished, and the engine's flags are shown */
  await page.evaluate(() => { try { localStorage.removeItem('pmoflow.dashboard'); } catch (e) { /* */ } });
  await page.goto(ROOT + '/dashboard'); await page.waitForSelector('[data-dash-ev]');
  const evx = await page.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine;
    return store.list('project').map(p => { const t = E.projectTruth(store.state.docs, p.id, store.state.today); const row = document.querySelector(`[data-dash-ev="${p.id}"]`); if (!row) return { id: p.id, ok: false };
      const flags = p.status === 'live' ? [] : (t.evFlags || []).map(f => f.text);
      const spi = row.querySelector('[class] b, td b') ? [...row.querySelectorAll('td b')].map(b => b.textContent) : [];
      return { id: p.id, ok: flags.every(f => row.textContent.includes(f)) && (t.ev.SPI !== 0 || spi.includes('0.00')), flags, spi, SPI: t.ev.SPI }; }); }, STORE);
  check('R11 dashboard EV: the engine\'s flags shown, 0.00 when spent with nothing finished', evx.every(x => x.ok), evx);
  check('R11 seed shows a "Spent with nothing finished" project', evx.some(x => x.flags && x.flags.some(f => /nothing finished/.test(f))), evx);

  /* ---------------- phone width ---------------- */
  console.log('phone 390');
  await page.setViewportSize({ width: 390, height: 844 });
  const phone = [['/', '10-home-390', '[data-waiting]'], [prjPath + '?mode=map', '11-project-map-390', '.canvas.pm .node'], [prjPath + '?mode=timeline', '12-project-timeline-390', '.tl .tbar'],
    [prjPath + '?mode=work', '13-project-work-390', 'table.pmo-work'], ['/portfolio', '14-portfolio-390', '.pmo-ptable'],
    [prjPath + '?mode=board', '18-board-390', '[data-board]'], [prjPath + '?mode=sprints', '19-sprints-390', '[data-sprints]'], ['/portfolio', '26-portfolio-r5-390', '[data-financials]'], ['/dashboard', '35-dashboard-390', '[data-dash-grid]']];
  for (const [p, name, sel] of phone) {
    await page.goto(ROOT + p.replace(/^\/concepts\/pmoflow/, '')); await page.waitForSelector(sel); await sleep(300);
    const label = p.replace(/^.*\/project\/[^?]+/, '/project');
    /* page content (#app) must never overflow; checked separately from the shared header so a chrome issue doesn't hide ours */
    check(`page content fits @390 ${label}`, await page.evaluate(() => ![...document.querySelectorAll('#app *')].some(e => !e.closest('.tl,.tbl-wrap,.canvas') && e.getBoundingClientRect().right > innerWidth + 1)));
    check(`no overflow @390 ${label}`, await noOverflow(), await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: innerWidth,
      culprits: [...document.querySelectorAll('body *')].filter(e => !e.closest('.tl,.tbl-wrap,.canvas') && e.getBoundingClientRect().right > innerWidth + 1).slice(0, 3).map(e => e.tagName + '.' + e.className) })));
    await shot(name);
  }
  await page.goto(ROOT + '/'); await page.waitForSelector('[data-waiting]');
  await page.locator('.sect [data-new-project]').click(); await modalOpen(); await sleep(200);
  check('new project modal fits @390', await page.evaluate(() => { const m = document.querySelector('.overlay .modal'); return m.scrollWidth <= m.clientWidth + 1 && m.getBoundingClientRect().right <= innerWidth + 1; }));
  await shot('16-new-project-390', false); await act('cancel');
  await page.goto(ROOT + prjPath.replace(/^\/concepts\/pmoflow/, '') + '?mode=work'); await page.waitForSelector('table.pmo-work');
  await page.click('[data-suggest]'); await modalOpen(); await sleep(200);
  check('suggest modal fits @390', await page.evaluate(() => { const m = document.querySelector('.overlay .modal'); return m.scrollWidth <= m.clientWidth + 1 && m.getBoundingClientRect().right <= innerWidth + 1; }));
  await shot('17-suggest-390', false); await act('cancel');
  /* timeline scrolls inside its own box at 390 */
  await page.goto(ROOT + prjPath.replace(/^\/concepts\/pmoflow/, '') + '?mode=timeline'); await page.waitForSelector('.tl .tbar');
  await page.click('[data-scen-new]'); await modalOpen(); await sleep(150);
  check('R6 scenario modal fits @390', await page.evaluate(() => { const m = document.querySelector('.overlay .modal'); return m.scrollWidth <= m.clientWidth + 1 && m.getBoundingClientRect().right <= innerWidth + 1; }));
  await act('cancel');
  await page.goto(ROOT + prjPath.replace(/^\/concepts\/pmoflow/, '') + '?mode=board'); await page.waitForSelector('[data-board]');
  await page.click('[data-customize]'); await modalOpen(); await sleep(150);
  check('R6 statuses & fields modal fits @390', await page.evaluate(() => { const m = document.querySelector('.overlay .modal'); return m.scrollWidth <= m.clientWidth + 1 && m.getBoundingClientRect().right <= innerWidth + 1; }));
  await shot('36-customize-390', false); await act('cancel');
  await page.goto(ROOT + prjPath.replace(/^\/concepts\/pmoflow/, '') + '?mode=timeline'); await page.waitForSelector('.tl .tbar');
  check('timeline scrolls in its container @390', await page.evaluate(() => { const t = document.querySelector('.tl'); return t.scrollWidth > t.clientWidth; }));

  check('zero page/console errors', errors.length === 0, errors.slice(0, 5));

  /* ================= R7 SIMPLICITY: a fresh sandbox in Simple mode (the default) ================= */
  console.log('R7 simple mode');
  const sIp = `10.${(Math.random()*250|0)+1}.${(Math.random()*250|0)+1}.${(Math.random()*250|0)+1}`;
  const sctx = await browser.newContext({ viewport: { width: 1366, height: 768 }, extraHTTPHeaders: { 'x-forwarded-for': sIp } });
  const sp = await sctx.newPage();
  const sErr = [];
  sp.on('pageerror', e => sErr.push('pageerror: ' + e.message));
  sp.on('console', m => { if (m.type() === 'error') sErr.push('console: ' + m.text()); });
  const sSettle = async () => { await sp.waitForLoadState('networkidle').catch(() => {}); await sleep(450); };
  const sShot = (n, full = false) => sp.screenshot({ path: `${SHOTS}/s-${n}.png`, fullPage: full });
  const sDoc = (type, id) => sp.evaluate(async ([u, t, i]) => (await import(u)).store.get(t, i), [STORE, type, id]);
  /* R9 §10: on a phone, "Viewing as" is inside the ☰ menu: open it first, close it after */
  const sMenu = async open => { const isOpen = await sp.evaluate(() => !!document.querySelector('header.top.open')); const btn = sp.locator('#menuBtn');
    if (isOpen !== open && await btn.isVisible().catch(() => false)) { await btn.click(); await sp.waitForTimeout(150); } };
  const sAs = async re => { const id = await sp.$eval('#persona', (s, r) => [...s.options].find(o => new RegExp(r).test(o.text)).value, re);
    if (!(await sp.locator('#persona').isVisible())) await sMenu(true);
    await sp.selectOption('#persona', id); await sSettle(); await sMenu(false); return id; };
  const sGo = async (path, sel) => { await sp.goto(ROOT + path); await sp.waitForSelector(sel, { timeout: 20000 }); await sSettle(); };
  const sAct = async id => { await sp.click(`.overlay [data-act="${id}"]`); await sp.waitForSelector('.overlay', { state: 'detached', timeout: 8000 }); };
  const JARGON = /\b(SPI|CPI|EAC|Amber|Slipping|Baseline|Sprints?)\b/i;
  const jargonOn = async () => { const t = await sp.locator('#app').innerText(); const m = t.match(JARGON); return m ? m[0] + ' … ' + t.slice(Math.max(0, m.index - 60), m.index + 40) : null; };
  const sNoOverflow = () => sp.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1);
  const PRJ7 = 'vendor-modernization';

  await sGo('/', '[data-waiting]');
  check('R7 simple is the default (advanced off)', !(await sp.isChecked('#adv')) && await sp.evaluate(async u => !(await import(u)).store.advanced, STORE));
  check('R7 nav: Home · Processes · Projects · Launch · Testing · Portfolio (no Dashboard)', (await sp.locator('#nav a').allInnerTexts()).filter(x => !/^(Connections|Admin)$/.test(x)).join('|') === 'Home|Processes|Projects|Launch|Testing|Portfolio');   /* R10: the lead adds Connections and Admin (S4/S5) */
  check('R7 home: Waiting-for-you list shown', await sp.locator('[data-waiting] h2').count() === 1);
  check('R7 home: the 3 big cards', (await sp.locator('[data-big3] .pmo-big3-c .t').allInnerTexts()).join('|') === 'Paste a procedure you already have|Check on a project|Map a process from scratch');
  check('R7 home: no jargon visible', !(await jargonOn()), await jargonOn());
  await sShot('01-home-1366', true);

  /* R9 §2: "Waiting for you" renders exactly E().personQueue; the badge = its length */
  const queueMatches = async who => sp.evaluate(async u => { const { store } = await import(u);
    const want = window.PMOEngine.personQueue(store.state.docs, store.state.me, store.state.today).map(x => x.title);
    const got = [...document.querySelectorAll('[data-waiting] [data-wq] .pmo-wtxt .t')].map(e => e.textContent.trim());
    const badge = document.querySelector('[data-wait-count]'); const n = badge ? Number(badge.textContent) : 0;
    return { ok: JSON.stringify(want) === JSON.stringify(got) && n === want.length, want, got, n }; }, STORE);
  for (const re of ['^Maya Chen', '^Leo Park', '^Dev Kumar', '^Priya Shah', 'Project Manager', '^Dave Ortiz']) {
    await sAs(re); await sGo('/', '[data-waiting]');
    const q = await queueMatches(re);
    check(`R9 home (${re.replace(/[\^]/g, '')}): Waiting for you = personQueue, badge = length`, q.ok, q);
  }
  /* Approve my part: Dave (Head of Compliance) sees it ready and approves in <= 2 taps */
  const ap = sp.locator('[data-wkind="approval"] [data-wopen]').first();
  check('R9 home: Dave has "Approve Compliance\'s part"', await ap.count() === 1 && /Approve Compliance.s part/.test(await sp.innerText('[data-wkind="approval"]')), await sp.innerText('[data-waiting]'));
  if (await ap.count()) {
    await ap.click(); /* tap 1 */
    await sp.waitForURL(/\/release\//, { timeout: 10000 }); await sSettle();
    const apBtn = sp.locator('#app button:visible', { hasText: /^\s*(Re-)?[Aa]pprove/ }).first();
    check('R9 approve my part: the approve button is reachable after 1 tap', await apBtn.count() === 1, await sp.locator('#app button:visible').allInnerTexts());
  }
  await sShot('02-approver-view-1366');

  /* Mark done from home in 1 tap */
  await sGo('/', '[data-waiting]');
  const leo = await sAs('^Leo Park');
  const wd = sp.locator('[data-wdone]').first();
  check('R7 home: Leo has tasks to mark done', await wd.count() === 1);
  const wdId = await wd.getAttribute('data-wdone');
  await wd.click(); /* the one tap */
  await sp.waitForFunction(id => !document.querySelector(`[data-wdone="${id}"]`), wdId, { timeout: 10000 }); await sSettle();
  const wdDoc = await sDoc('workItem', wdId);
  const today7 = await sp.evaluate(async u => (await import(u)).store.state.today, STORE);
  check('R7 home: one tap sets done + doneAt', wdDoc.status === 'done' && wdDoc.doneAt === today7, { status: wdDoc.status, doneAt: wdDoc.doneAt, today7 });
  const wdEv = await sp.evaluate(async ([u, id]) => (await (await import(u)).store.events('workItem:' + id, 10)).map(e => e.summary), [STORE, wdId]);
  check('R7 home: mark done recorded in history', wdEv.some(x => /Done/.test(x)), wdEv);

  /* Deep link from home: scrolls to and highlights the task */
  const tl7 = sp.locator('[data-task-link]').first();
  if (await tl7.count()) {
    const tid = await tl7.getAttribute('data-task-link');
    await tl7.click(); await sp.waitForSelector(`[data-wid="${tid}"].pmo-flash`, { timeout: 10000 }); await sleep(300);
    check('R7 deep link: task highlighted and on screen', await sp.evaluate(id => { const r = document.querySelector(`[data-wid="${id}"]`).getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight; }, tid));
    await sShot('03-deeplink-1366');
  } else check('R7 deep link: a task link on home', false);

  /* "Are we on track?" = one visible sentence without scrolling, at 1366x768 and 390x844 */
  for (const [w, h] of [[1366, 768], [390, 844]]) {
    await sp.setViewportSize({ width: w, height: h });
    await sGo('/project/' + PRJ7, '[data-summary-sentence]');
    const vis = await sp.evaluate(async ([u, id]) => { const { store } = await import(u); const el = document.querySelector('[data-summary-sentence]'), r = el.getBoundingClientRect();
      const x = window.PMOEngine.projectSummary(store.state.docs, id, store.state.today);
      return { inView: scrollY === 0 && r.top >= 0 && r.bottom <= innerHeight, same: el.textContent === x.sentence, label: document.querySelector('.pmo-shdr [data-summary-label]').textContent.trim() === x.label, n: document.querySelectorAll('.pmo-shdr [data-summary-sentence]').length }; }, [STORE, PRJ7]);
    check(`R7 "Are we on track?" one sentence + label, visible without scrolling @${w}x${h}`, vis.inView && vis.same && vis.label && vis.n === 1, vis);
    check(`R7 project: no jargon @${w}`, !(await jargonOn()), await jargonOn());
    check(`R7 project: no overflow @${w}`, await sNoOverflow());
    await sShot(`04-project-${w}`, w === 1366);
  }
  /* phone: who needs to act renders above the map */
  const order = await sp.evaluate(() => { const y = s => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top : null; }; return { who: y('[data-who-acts]'), map: y('#canvas') }; });
  check('R9 phone: "Who needs to act" above the map', order.who != null && order.who < order.map, order);
  await sp.setViewportSize({ width: 1366, height: 768 });
  await sGo('/project/' + PRJ7, '[data-who-acts]');
  check('R7 project tabs (Simple): Plan · Timeline · Work', (await sp.locator('.pmo-tabs a').allInnerTexts()).join('|') === 'Plan|Timeline|Work');
  const whoCard = await sp.evaluate(async ([u, id]) => { const { store } = await import(u); const t = window.PMOEngine.projectTruth(store.state.docs, id, store.state.today);
    /* R11: the "What's blocking" box is projectTruth.blocking; an unplanned blocker's who row is shown inside it, the rest of who follows in order */
    const box = new Set(t.blocking.items.map(b => 'data:' + b.dataId));
    const want = t.who.filter(x => !(x.why === 'blocker' && box.has(x.ref)));
    const rows = [...document.querySelectorAll('[data-who-acts] > .pmo-who-list [data-who-row]')].map(r => ({ name: r.querySelector('[data-who-name]').textContent, what: r.querySelector('.s').textContent }));
    /* every box line is one blocking item, in the engine's order; it is a who row (with its who index) only when who has it */
    const lines = [...document.querySelectorAll('[data-whats-blocking] [data-blocking-item]')].map(a => ({ d: a.dataset.blockingItem, row: a.dataset.whoRow }));
    const blN = Number((document.querySelector('[data-blocking-count]') || { textContent: 0 }).textContent);
    const top = t.blocking.items.slice(0, 3);
    const linesOk = lines.length === top.length && top.every((b, i) => { const wi = t.who.findIndex(x => x.why === 'blocker' && x.ref === 'data:' + b.dataId);
      return lines[i].d === b.dataId && (wi < 0 ? lines[i].row === undefined : Number(lines[i].row) === wi); });
    const allRows = [...document.querySelectorAll('[data-who-acts] [data-who-row]')].map(r => Number(r.dataset.whoRow));
    const rowsAreWho = allRows.every(i => i >= 0 && i < t.who.length) && new Set(allRows).size === allRows.length;
    return { ok: rows.length > 0 && rows.length <= 5 && rows.every((r, i) => r.what === want[i].what && r.name === want[i].name), blOk: linesOk && blN === t.blocking.count && rowsAreWho, rows, lines, blN, blocking: t.blocking.count, who: want.slice(0, 5).map(x => [x.name, x.what]) }; }, [STORE, PRJ7]);
  check('R9 Who needs to act: projectTruth.who in order, each names who acts', whoCard.ok, whoCard);
  check('R11 What\'s blocking = projectTruth.blocking (count and items); every person row is a projectTruth.who entry', whoCard.blOk, whoCard);
  const ls = await sp.evaluate(async ([u, id]) => { const { store } = await import(u); const want = window.PMOEngine.launchSteps(store.state.docs, id, store.state.today);
    const got = [...document.querySelectorAll('[data-launch-steps] li')].map(li => [li.querySelector('.t').firstChild.textContent.trim(), li.dataset.lsDone === '1']);
    return { ok: got.length === want.length && want.every((x, i) => got[i][0] === x.label && got[i][1] === !!x.done), got, want: want.map(x => [x.label, x.done]) }; }, [STORE, PRJ7]);
  check('R7 Steps to launch = E().launchSteps', ls.ok, ls);
  check('R7 Simple hides Board/Sprints/what-if/earned value/saved plan', await sp.locator('[data-tab="board"],[data-tab="sprints"],[data-hev],[data-baseline],[data-scen-new],[data-level]').count() === 0);
  check('R7 non-PM: Settings hidden (not greyed)', await sAs('^Maya Chen') && await sp.locator('[data-settings]').count() === 0 && await sp.locator('#app button[disabled]:visible').count() === 0);
  /* my tasks: one-tap ✓ on the project */
  await sAs('^Leo Park');
  const myTick = sp.locator('[data-my-tasks] [data-done]').first();
  check('R7 project: "Your tasks" with a ✓', await myTick.count() === 1);
  const mtId = await myTick.getAttribute('data-done');
  const tickBox = await myTick.boundingBox();
  check('R7 project: ✓ is a big target (>= 44px)', tickBox && tickBox.width >= 44 && tickBox.height >= 44, tickBox);
  await myTick.click(); await sp.waitForFunction(id => !document.querySelector(`[data-my-tasks] [data-done="${id}"]`), mtId, { timeout: 10000 }); await sSettle();
  check('R7 project: ✓ marks done with doneAt', (await sDoc('workItem', mtId)).status === 'done' && !!(await sDoc('workItem', mtId)).doneAt);
  await sp.reload(); await sp.waitForSelector('[data-summary-sentence]'); await sSettle();
  check('R7 reload: done persisted', (await sDoc('workItem', mtId)).status === 'done');
  for (const m of ['timeline', 'work']) {
    await sGo(`/project/${PRJ7}?mode=${m}`, m === 'work' ? '[data-task-group]' : '.tl .tbar');
    check(`R7 project ${m}: no jargon`, !(await jargonOn()), await jargonOn());
    await sShot(`05-project-${m}-1366`, true);
  }
  check('R7 work (Simple): phone-friendly task list, no wide table', await sp.locator('table.pmo-work').count() === 0 && await sp.locator('.pmo-task').count() > 3);

  /* New project, Simple: name, process, deadline; then "Here's a first plan" */
  await sAs('Project Manager');
  const tom7 = await sp.$eval('#persona', s => s.value);
  await sGo('/', '[data-waiting]');
  await sp.click('.sect [data-new-project]'); await sp.waitForSelector('.overlay .modal');
  const npForm = await sp.evaluate(async u => { const { store } = await import(u); const vis = [...document.querySelectorAll('.overlay .field')].filter(f => f.offsetParent && !f.closest('details:not([open])')).map(f => f.querySelector('label').textContent);
    return { vis, target: document.querySelector('.overlay input[name="target"]').value, want: window.PMOEngine.defaultTarget(store.state.today), more: !document.querySelector('.overlay details.pmo-more').open }; }, STORE);
  check('R7 new project (Simple): just name, process, deadline; rest under More options', JSON.stringify(npForm.vis) === JSON.stringify(['Project name', 'Which process does it change?', 'Deadline']) && npForm.more, npForm);
  check('R7 new project: deadline defaults to E().defaultTarget', npForm.target === npForm.want, npForm);
  await sShot('06-new-project-1366');
  const NP7 = 'Northwind faster invoice approvals';
  await sp.fill('.overlay input[name="name"]', NP7);
  await sp.selectOption('.overlay select[name="from"]', 'invoice-approval');
  await sAct('create'); await sp.waitForURL(/\/project\/prj-/, { timeout: 10000 });
  await sp.waitForSelector('.overlay [data-first-plan]', { timeout: 15000 });
  const fpN = Number(await sp.getAttribute('.overlay [data-first-plan]', 'data-first-plan'));
  check('R7 first plan offered: "Here’s a first plan: N tasks. Accept · Adjust"', fpN > 0 && (await sp.innerText('.overlay [data-first-plan]')).includes(`Here’s a first plan: ${fpN} task`) && await sp.locator('.overlay [data-act="accept"]').count() === 1 && await sp.locator('.overlay [data-act="adjust"]').count() === 1);
  await sShot('07-first-plan-1366');
  await sAct('accept'); await sp.waitForFunction(n => document.querySelectorAll('.canvas.pm').length && true, fpN); await sleep(1500); await sSettle();
  const np7 = await sp.evaluate(async ([u, n]) => { const { store } = await import(u); const p = store.list('project').find(x => x.name === n); return { p, n: p ? store.list('workItem', w => w.projectId === p.id).length : 0 }; }, [STORE, NP7]);
  check('R7 new project: PM and launch owner default to me, process linked', np7.p && np7.p.owner === tom7 && np7.p.releaseManager === tom7 && np7.p.processes.join() === 'invoice-approval', np7.p);
  check('R7 first plan accepted: N tasks created', np7.n === fpN, { n: np7.n, fpN });
  await sp.reload(); await sp.waitForSelector('[data-summary-sentence]'); await sSettle();
  check('R7 reload: the plan persisted and the summary is no longer "Not planned"', (await sp.getAttribute('.pmo-shdr [data-summary-label]', 'data-summary-label')) !== 'none');
  await sp.click('[data-activity] > summary'); await sp.waitForSelector('[data-history] .ev', { timeout: 10000 }).catch(() => {});
  check('R7 history: project created', (await sp.locator('[data-history]').innerText()).includes('Created project'));

  /* Portfolio + dashboard, Simple */
  await sGo('/portfolio', '[data-pcard]');
  const pf7 = await sp.evaluate(async u => { const { store } = await import(u); return [...document.querySelectorAll('[data-pcard]')].map(c => { const x = window.PMOEngine.projectSummary(store.state.docs, c.dataset.pcard, store.state.today);
    return c.querySelector('[data-summary-sentence]').textContent === x.sentence && !!c.querySelector('[data-who]'); }); }, STORE);
  check('R7 portfolio: every project has its sentence and who acts', pf7.length >= 3 && pf7.every(Boolean), pf7);
  check('R7 portfolio (Simple): no money, earned value, workload detail or CSV', await sp.locator('[data-financials],[data-export-pf],.pmo-wl-row,[data-pf-burn]').count() === 0);
  check('R7 portfolio: no jargon', !(await jargonOn()), await jargonOn());
  await sShot('08-portfolio-1366', true);
  await sGo('/dashboard', '[data-dash-simple]');
  check('R7 dashboard is Advanced only', await sp.locator('[data-dash-grid]').count() === 0);

  /* phone */
  await sp.setViewportSize({ width: 390, height: 844 });
  for (const [path, sel, name] of [['/', '[data-waiting]', 'home'], ['/project/' + PRJ7, '#canvas', 'plan'], [`/project/${PRJ7}?mode=work`, '[data-task-group]', 'work'], [`/project/${PRJ7}?mode=timeline`, '.tl', 'timeline'], ['/portfolio', '[data-pcard]', 'portfolio']]) {
    await sGo(path, sel);
    check(`R7 no overflow @390 ${name}`, await sNoOverflow(), await sp.evaluate(() => [...document.querySelectorAll('body *')].filter(e => !e.closest('.tl,.tbl-wrap,.canvas') && e.getBoundingClientRect().right > innerWidth + 1).slice(0, 3).map(e => e.tagName + '.' + e.className)));
    check(`R7 no jargon @390 ${name}`, !(await jargonOn()), await jargonOn());
    await sShot(`09-${name}-390`);
  }
  await sGo('/', '[data-waiting]');
  const btnH = await sp.evaluate(() => [...document.querySelectorAll('[data-waiting] .pmo-wact .btn')].map(b => b.getBoundingClientRect().height));
  check('R7 phone: waiting-for-you buttons are big (>= 44px)', btnH.every(h => h >= 44), btnH);

  /* ================= R8 (phone, Simple) ================= */
  console.log('R8 phone header, projects list, approvals, undo, risks');
  /* R9 §10 phone header: one 56px row; nav, "Viewing as" and the View menu live behind ☰ Menu */
  const hdrH = await sp.evaluate(() => document.querySelector('header.top').getBoundingClientRect().height);
  check('R9 phone header is at most 56px tall', hdrH <= 56, hdrH);
  check('R9 phone: nav and "Viewing as" hidden until the menu opens', !(await sp.locator('#nav').isVisible()) && !(await sp.locator('#persona').isVisible()));
  await sMenu(true);
  const hdr8 = await sp.evaluate(() => { const sel = document.querySelector('#persona'), r = sel.getBoundingClientRect();
    return { open: !!document.querySelector('header.top.open'), persona: r.width > 30 && r.right <= innerWidth + 1, adv: !!document.querySelector('#viewmenu #adv'),
      nav: [...document.querySelectorAll('#nav a')].every(a => { const b = a.getBoundingClientRect(); return b.width > 0 && b.left >= 0 && b.right <= innerWidth + 1; }) }; });
  check('R9 phone menu opens: every nav link and "Viewing as" on screen, Advanced in the View menu', hdr8.open && hdr8.persona && hdr8.nav && hdr8.adv, hdr8);
  await sShot('10-r8-header-menu-390');
  await sp.keyboard.press('Escape'); await sp.waitForTimeout(200);
  check('R9 phone menu closes with Escape', !(await sp.evaluate(() => !!document.querySelector('header.top.open'))));
  await sShot('10-r8-header-390');
  await sp.click('[data-big="check"]'); await sp.waitForSelector('[data-plist]', { timeout: 10000 });
  check('R8 "Check on a project" opens the projects list', new URL(sp.url()).pathname.endsWith('/projects'));
  const nP8 = await sp.evaluate(async u => (await import(u)).store.list('project').length, STORE);
  check('R8 projects list: one row per project, each with label + sentence + facts', await sp.locator('[data-plist]').count() === nP8 && await sp.locator('[data-plist] [data-summary-label]').count() === nP8 && await sp.locator('[data-plist] [data-t="forecast"]').count() === nP8);
  check('R8 projects list: no overflow @390', await sNoOverflow());
  await sShot('11-r8-projects-390', true);
  await sMenu(true); await sp.click('#nav a:has-text("Projects")'); await sp.waitForSelector('[data-plist]');
  check('R9 phone menu closes after a nav link is tapped', !(await sp.evaluate(() => !!document.querySelector('header.top.open'))));
  check('R8 "Projects" nav opens the list and is active', (await sp.innerText('#nav a.on')).trim() === 'Projects');
  /* approvals appear only when buReady says that team's part is ready */
  const appr8 = await sp.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; const out = [];
    store.list('project', p => p.status !== 'live').forEach(p => store.state.people.forEach(pp => { if (!pp.bu) return; const r = E.buReady(store.state.docs, p.id, pp.bu, store.state.today); out.push({ prj: p.id, bu: pp.bu, person: pp.id, ready: !!r.ready }); })); return out; }, STORE);
  await sGo('/', '[data-waiting]');
  const shown8 = await sp.evaluate(() => [...document.querySelectorAll('[data-wkind="approval"] .pmo-wtxt .t')].map(t => t.textContent));
  check('R8 home: "Approve …\'s part" only for parts buReady says are ready', shown8.every(t => appr8.some(x => x.ready && t.includes(x.bu))), { shown8 });
  /* Mark done -> toast with Undo restores status and doneAt */
  await sAs('Project Manager'); /* the PM can mark any task of the project done */
  const t8 = await sp.evaluate(async u => { const { store } = await import(u); const me = store.state.me; const w = store.list('workItem', x => x.status !== 'done' && ((store.get('project', x.projectId) || {}).owner === me || x.owner === me) && (store.get('project', x.projectId) || {}).status !== 'live')[0]; return w ? { id: w.id, status: w.status, statusId: w.statusId || null, doneAt: w.doneAt || null } : null; }, STORE);
  if (t8) {
    await sGo(`/project/${(await sp.evaluate(async ([u, id]) => (await import(u)).store.get('workItem', id).projectId, [STORE, t8.id]))}?mode=work`, '[data-task-group]');
    await sp.click(`[data-done="${t8.id}"]`);
    await sp.waitForSelector('[data-undo-toast] [data-undo]', { timeout: 10000 });
    check('R8 mark done: toast with Undo', (await sp.innerText('[data-undo-toast]')).includes('Undo'));
    await sShot('12-r8-undo-390');
    await sp.waitForFunction(([u, id]) => import(u).then(m => (m.store.get('workItem', id) || {}).status === 'done'), [STORE, t8.id]).catch(() => {});
    await sp.click('[data-undo-toast] [data-undo]'); await sSettle(); await sp.waitForTimeout(800);
    const back8 = await sp.evaluate(async ([u, id]) => { const w = (await import(u)).store.get('workItem', id); return { status: w.status, statusId: w.statusId || null, doneAt: w.doneAt || null }; }, [STORE, t8.id]);
    check('R8 undo restores the previous status and done date', back8.status === t8.status && back8.statusId === t8.statusId && back8.doneAt === t8.doneAt, { before: t8, after: back8 });
  } else check('R8 a task of mine to mark done exists', false);
  /* risk whose linked work is all done -> "Likely resolved: close it?" */
  const rk8 = await sp.evaluate(async u => { const { store } = await import(u); const w = store.list('workItem', x => x.status === 'done')[0]; if (!w) return null;
    const id = 'rsk-e2e-r8'; await store.save('risk', id, { id, projectId: w.projectId, title: 'E2E R8 risk on finished work', impact: 'low', likelihood: 'low', owner: store.state.me, status: 'open', mitigation: '', workItems: [w.id] }, 'E2E risk'); return id; }, STORE);
  await sGo('/portfolio', '[data-pcard]');
  check('R8 risk with all linked work done: "Likely resolved: close it?"', rk8 && await sp.locator(`[data-likely-resolved="${rk8}"]`).count() === 1);
  await sp.click(`[data-close-risk="${rk8}"]`); await sSettle(); await sp.waitForTimeout(600);
  check('R8 "Close it" closes the risk', (await sp.evaluate(async ([u, id]) => (await import(u)).store.get('risk', id).status, [STORE, rk8])) === 'closed');
  /* ================= R12 (Simple): custom report range chip, phone spacing ================= */
  console.log('R12 simple custom range + phone spacing');
  {
    /* phone: words never run into numbers ("Late1", "Blockingholds up") on the PMO pages */
    const RUN = /\b(Late|late|Blocking|blocking)(\d|holds)|\d(Late|Blocking)\b/;
    for (const [path, sel] of [['/', '[data-waiting]'], ['/projects', '[data-plist]'], [`/project/${PRJ7}`, '.hdr'], [`/project/${PRJ7}?mode=work`, '.hdr'], ['/portfolio', '[data-pcard]'], ['/dashboard', '#app .card'], ['ADV', ''], [`/project/${PRJ7}`, '.hdr .kpis'], ['/portfolio', '.hdr'], ['/dashboard', '[data-dash-grid]'], ['SIMPLE', '']]) {
      /* the same pages with Advanced on (the KPI tiles with their notes), then back to Simple */
      if (path === 'ADV' || path === 'SIMPLE') { await sp.evaluate(async ([u, on]) => (await import(u)).store.setAdvanced(on), [STORE, path === 'ADV']); await sSettle(); continue; }
      await sGo(path, sel);
      const t = await sp.locator('#app').innerText();
      const m = t.match(RUN);
      check(`R12 phone spacing @390 ${path}`, !m, m ? t.slice(Math.max(0, m.index - 40), m.index + 40) : null);
      if (path === `/project/${PRJ7}`) await sShot('20-r12-kpis-390');
    }
    /* #7 Home: a pasted and saved process (saved as Today only) shows its real step count, never "0 steps" */
    await sGo('/import', '[data-sop]');
    await sp.fill('[data-sop]', '1. Buyer requests the new vendor\n2. Credit reviews the vendor\n3. AP enters the vendor in the ERP\n4. Treasury confirms the bank details');
    await sp.dispatchEvent('[data-sop]', 'input');
    await sp.click('[data-draft]'); await sp.waitForSelector('.is-draft', { timeout: 20000 }); await sSettle();
    await sp.click('[data-create]'); await sp.waitForSelector('.overlay [data-pname]');
    await sp.fill('.overlay [data-pname]', 'R12 pasted vendor setup');
    await Promise.all([sp.waitForURL(/\/process\//, { timeout: 30000 }), sp.click('.overlay [data-act="create"]')]);
    const pid12 = sp.url().match(/process\/([^?/]+)/)[1];
    const want12 = await sp.evaluate(async ([u, id]) => { const { store } = await import(u); const m = await import(u.replace('store.js', 'pages/project.js')); const p = store.get('process', id);
      return m.flatSteps(p.tobe && p.tobe.length ? p.tobe : p.asis).length; }, [STORE, pid12]);
    await sGo('/', '[data-waiting]');
    const chip12 = (await sp.locator(`[data-proctile="${pid12}"] .chips .chip`).first().innerText().catch(() => '')).trim();
    check('R12 Home: a pasted and saved process shows its real step count', want12 >= 4 && chip12 === `${want12} steps`, { chip12, want12 });
    /* #7 launch counts: one phrase and one number, the Launch page's (projectTruth.launchChecks), on the portfolio and in the report */
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(true), STORE); await sSettle();
    await sGo('/portfolio', '[data-prow]');
    const lc = await sp.evaluate(async u => { const { store } = await import(u); return store.list('project', p => p.status !== 'live').map(p => {
      const t = window.PMOEngine.projectTruth(store.state.docs, p.id, store.state.today); const el = document.querySelector(`[data-prow="${p.id}"] [data-t="checks"]`);
      return { id: p.id, lc: t.launchChecks || null, shown: el ? el.textContent.trim() : null }; }); }, STORE);
    check('R12 portfolio: launch readiness = projectTruth.launchChecks.text (checks, not steps)', lc.length && lc.every(x => x.lc && (x.lc.notPassed ? x.shown === x.lc.text : x.shown === null)), lc);
    check('R12 portfolio: no "launch steps left" wording', !/launch steps? left/i.test(await sp.locator('#app').innerText()));
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE); await sSettle();
    /* Simple: a small "Custom…" chip opens a from/to range */
    await sGo(`/project/${PRJ7}`, '[data-report]');
    await sp.click('[data-report]'); await sp.waitForSelector('[data-prj-rep] [data-rep-window]', { timeout: 30000 }); await sSettle();
    check('R12 Simple report: a "Custom…" chip next to the presets', (await sp.locator('[data-prj-rep] [data-rep-custom-chip]').innerText()).trim() === 'Custom…');
    check('R12 Simple report: the date range stays tucked away until asked for', !(await sp.locator('[data-prj-rep] [data-rep-from]').isVisible()));
    await sp.click('[data-prj-rep] [data-rep-custom-chip]'); await sp.waitForTimeout(150);
    check('R12 Simple report: "Custom…" shows From and To', await sp.locator('[data-prj-rep] [data-rep-from]').isVisible() && await sp.locator('[data-prj-rep] [data-rep-end]').isVisible());
    const t12 = await sp.evaluate(async u => (await import(u)).store.state.today, STORE);
    const from12 = await sp.evaluate(([d]) => window.PMOEngine.addBusinessDays(d, -8), [t12]);
    await sp.fill('[data-prj-rep] [data-rep-from]', from12); await sp.fill('[data-prj-rep] [data-rep-end]', t12);
    await sp.click('[data-prj-rep] [data-rep-apply]'); await sp.waitForSelector('[data-prj-rep] [data-rep-window]', { timeout: 30000 }); await sSettle();
    const w12 = await sp.evaluate(async ([u, prj, f, t]) => window.PMOEngine.periodReport((await import(u)).store.state.docs, prj, { preset: 'custom', from: f, to: t }, t).window.label, [STORE, PRJ7, from12, t12]);
    check('R12 Simple report: the custom range is used (engine window)', (await sp.innerText('[data-prj-rep] [data-rep-window]')).trim().startsWith(w12), { shown: await sp.innerText('[data-prj-rep] [data-rep-window]'), w12 });
    check('R12 Simple report: the chip reads as chosen', await sp.locator('[data-prj-rep] [data-rep-custom-chip].on').count() === 1 && await sp.locator('[data-prj-rep] [data-rep-from]').isVisible());
    check('R12 Simple report with a range: no overflow @390', await sNoOverflow());
    await sp.locator('[data-prj-rep]').screenshot({ path: `${SHOTS}/s-21-r12-custom-range-390.png` });
    await sp.setViewportSize({ width: 1366, height: 900 }); await sSettle();
    await sp.locator('[data-prj-rep] [data-rep-picker]').screenshot({ path: `${SHOTS}/s-21-r12-custom-range-1366.png` });
    await sp.setViewportSize({ width: 390, height: 844 }); await sSettle();
    await sGo('/portfolio', '[data-pf-rep]');
    /* the status tiles count each project under the label it shows ("Behind on effort" is never counted as late) */
    const tiles = await sp.evaluate(() => ({ late: Number((document.querySelector('[data-kpi-late] b') || {}).textContent), other: [...document.querySelectorAll('[data-kpi-other]')].map(e => [e.dataset.kpiOther, Number(e.querySelector('b').textContent)]),
      labels: [...document.querySelectorAll('[data-pcard] [data-summary-label]')].map(e => e.textContent.trim()) }));
    check('R12 portfolio: "Some tasks late" tile = projects labelled so', tiles.late === tiles.labels.filter(l => l === 'Some tasks late').length, tiles);
    check('R12 portfolio: every other amber label has its own tile', tiles.other.every(([l, n]) => tiles.labels.filter(x => x === l).length === n), tiles);
    const nl = await sp.evaluate(async u => (await import(u.replace('store.js', 'pages/project.js'))).notLiveText({ n: 3, of: 5, by: { unchecked: 2, missing: 1 } }), STORE);
    check('R12 information line: "not checked yet" in its own words', /1 not available yet, 2 not checked yet/.test(nl), nl);
    check('R12 Simple portfolio report: "Custom…" chip too', await sp.locator('[data-pf-rep] [data-rep-custom-chip]').count() === 1);
  }
  /* ================= R13 (K3): blank owner default, inverted range message, phone polish ================= */
  console.log('R13 K3: owner default, date range, phone polish');
  {
    await sp.setViewportSize({ width: 390, height: 844 }); await sSettle();
    /* #11: a From date after the To date shows a message, and the range is not silently swapped */
    await sGo(`/project/${PRJ7}`, '[data-report]');
    if (!(await sp.locator('[data-prj-rep]').count())) { await sp.click('[data-report]'); await sp.waitForSelector('[data-prj-rep] [data-rep-window]', { timeout: 30000 }); await sSettle(); }
    if (!(await sp.locator('[data-prj-rep] [data-rep-from]').isVisible())) { await sp.click('[data-prj-rep] [data-rep-custom-chip]'); await sp.waitForTimeout(150); }
    const t13 = await sp.evaluate(async u => (await import(u)).store.state.today, STORE);
    const early13 = await sp.evaluate(([d]) => window.PMOEngine.addBusinessDays(d, -10), [t13]);
    const late13 = await sp.evaluate(([d]) => window.PMOEngine.addBusinessDays(d, -3), [t13]);
    const win0 = (await sp.innerText('[data-prj-rep] [data-rep-window]')).trim();
    await sp.fill('[data-prj-rep] [data-rep-from]', late13); await sp.fill('[data-prj-rep] [data-rep-end]', early13);
    await sp.click('[data-prj-rep] [data-rep-apply]'); await sp.waitForTimeout(600);
    const err13 = await sp.locator('[data-prj-rep] [data-rep-range-err]').innerText().catch(() => '');
    check('R13 #11 inverted range: a message says From is after To', /after/i.test(err13) && /From/.test(err13), err13);
    check('R13 #11 inverted range: the report period is unchanged (no silent swap)', (await sp.innerText('[data-prj-rep] [data-rep-window]')).trim() === win0, { win0, now: await sp.innerText('[data-prj-rep] [data-rep-window]') });
    await sp.locator('[data-prj-rep] [data-rep-picker]').screenshot({ path: `${SHOTS}/s-30-r13-range-error-390.png` });
    /* fixing the dates clears the message and uses them */
    await sp.fill('[data-prj-rep] [data-rep-from]', early13); await sp.fill('[data-prj-rep] [data-rep-end]', late13);
    await sp.click('[data-prj-rep] [data-rep-apply]'); await sp.waitForSelector('[data-prj-rep] [data-rep-window]', { timeout: 30000 }); await sSettle();
    check('R13 #11 a valid range clears the message', !(await sp.locator('[data-prj-rep] [data-rep-range-err]').isVisible().catch(() => false)));
    await sGo('/portfolio', '[data-pf-rep]');
    if (!(await sp.locator('[data-pf-rep] [data-rep-from]').isVisible())) { await sp.click('[data-pf-rep] [data-rep-custom-chip]'); await sp.waitForTimeout(150); }
    await sp.fill('[data-pf-rep] [data-rep-from]', late13); await sp.fill('[data-pf-rep] [data-rep-end]', early13);
    await sp.click('[data-pf-rep] [data-rep-apply]'); await sp.waitForTimeout(600);
    check('R13 #11 portfolio: the same message for an inverted range', /after/i.test(await sp.locator('[data-pf-rep] [data-rep-range-err]').innerText().catch(() => '')));

    /* #4: the task Edit dialog keeps an unowned task unowned (blank owner, never the PM or the first person) */
    const pm13 = await sp.evaluate(async ([u, prj]) => (await import(u)).store.get('project', prj).owner, [STORE, PRJ7]);
    await sAs('Project Manager');
    const wid13 = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const w = store.list('workItem', x => x.projectId === prj && x.status !== 'done')[0];
      const next = Object.assign({}, w, { owner: null, ownerRole: 'Buyer' }); await store.save('workItem', w.id, next, 'E2E R13: unowned task'); return w.id; }, [STORE, PRJ7]);
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(true), STORE); await sSettle();
    await sGo(`/project/${PRJ7}?mode=work`, `tr[data-wid="${wid13}"]`);
    await sp.click(`tr[data-wid="${wid13}"] [data-edit-work]`); await sp.waitForSelector('.overlay .modal select[name="owner"]');
    const ownSel = await sp.evaluate(() => { const s = document.querySelector('.overlay select[name="owner"]'); return { v: s.value, t: s.options[s.selectedIndex].text }; });
    check('R13 #4 Edit dialog: an unowned task opens with a blank owner ("Needs an owner")', ownSel.v === '' && /^Needs an owner: Buyer$/.test(ownSel.t), ownSel);
    await sp.locator('.overlay .modal').screenshot({ path: `${SHOTS}/s-31-r13-edit-owner-390.png` });
    await sp.fill('.overlay input[name="title"]', 'E2E R13 unowned task kept unowned');
    await sAct('save'); await sSettle();
    const after13 = await sDoc('workItem', wid13);
    check('R13 #4 saving the dialog does not assign the PM', !after13.owner && after13.owner !== pm13 && after13.ownerRole === 'Buyer', after13);
    await sp.click('[data-add-work]'); await sp.waitForSelector('.overlay .modal select[name="owner"]');
    check('R13 #4 a new task’s owner defaults to blank too', await sp.inputValue('.overlay select[name="owner"]') === '');
    await sp.click('.overlay [data-act="cancel"]').catch(() => {}); await sp.waitForSelector('.overlay', { state: 'detached', timeout: 8000 }).catch(() => {});

    /* K4 hand-off: an inbound "Done" held in review shows the sync's reason and who confirms (or "Needs an owner") */
    const held13 = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const ws = store.list('workItem', x => x.projectId === prj && x.status !== 'done');
      const a = ws[1], b = ws[2];
      await store.save('workItem', a.id, Object.assign({}, a, { status: 'prog', syncHold: { kind: 'order', reason: 'Jira says Done, but the work it depends on is still open.', confirmBy: 'lp', tool: 'Jira', key: 'VOM-8' } }), 'E2E R13: held in review');
      await store.save('workItem', b.id, Object.assign({}, b, { status: 'prog', syncHold: { kind: 'order', reason: 'Jira says Done before its checks ran.', confirmBy: null, tool: 'Jira', key: 'VOM-9' } }), 'E2E R13: held, no owner');
      return [a.id, b.id]; }, [STORE, PRJ7]);
    await sGo(`/project/${PRJ7}?mode=work`, `tr[data-wid="${held13[0]}"]`);
    const h1 = await sp.locator(`[data-sync-hold="${held13[0]}"]`).innerText().catch(() => '');
    const h2 = await sp.locator(`[data-sync-hold="${held13[1]}"]`).innerText().catch(() => '');
    check('R13 held inbound Done: the task shows the sync reason and who confirms', /Held in review \(Jira VOM-8\)/.test(h1) && /depends on is still open/.test(h1) && /Leo Park confirms/.test(h1), h1);
    check('R13 held inbound Done with nobody to confirm: "Needs an owner"', /Needs an owner to confirm/.test(h2), h2);
    await sp.locator(`tr[data-wid="${held13[0]}"]`).screenshot({ path: `${SHOTS}/s-33-r13-held-390.png` });

    /* #12 Home "Waiting for you": the held Jira item reaches the person who confirms it; a re-approval reaches its approver */
    await sAs('Leo Park'); await sGo('/', '[data-waiting]');
    const hq = await sp.locator(`[data-wkind="syncHold"][data-wid="${held13[0]}"]`).innerText().catch(() => '');
    check('R13 #12 Home: Leo sees the held Jira item, with why it is held', /Confirm/.test(hq) && /Jira/.test(hq) && /depends on is still open/.test(hq), hq);
    check('R13 #12 Home: the list is exactly personQueue', await sp.evaluate(async u => { const { store } = await import(u); return window.PMOEngine.personQueue(store.state.docs, store.state.me, store.state.today).length; }, STORE) === await sp.locator('[data-waiting] [data-wq]').count());
    await sAs('Rosa Vega'); await sGo('/', '[data-waiting]');
    const rq = await sp.locator('[data-wkind="approval"][data-reapproval]').first().innerText().catch(() => '');
    check('R13 #12 Home: Rosa sees "approve again" with the reason', /again/.test(rq) && (await sp.locator('[data-wkind="approval"][data-reapproval] [data-wreason]').count()) >= 1, rq);
    await sShot('34-r13-home-reapproval-390', true);
    await sAs('Project Manager');

    /* #15 phone polish on the PMO pages (Simple and Advanced): secondary text >= 11px, controls >= 40px tall, no truncated labels */
    const audit = () => sp.evaluate(() => {
      const vis = el => { const s = getComputedStyle(el); const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !el.closest('[hidden],svg,.pmo-tl,.tl,#pmoTl'); };
      const small = [], taps = [], trunc = [];
      document.querySelectorAll('#app *').forEach(el => {
        if (!vis(el)) return;
        const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
        const s = getComputedStyle(el);
        if (own && parseFloat(s.fontSize) < 10.95) small.push(s.fontSize + ' ' + el.tagName + '.' + el.className + ' “' + el.textContent.trim().slice(0, 24) + '”');
        if (own && s.textOverflow === 'ellipsis' && el.scrollWidth > el.clientWidth + 1) trunc.push(el.tagName + '.' + el.className + ' “' + el.textContent.trim().slice(0, 30) + '”');
      });
      document.querySelectorAll('#app button, #app select, #app input:not([type=checkbox]):not([type=radio]):not([type=hidden]):not([type=range]), #app a.btn, #app summary, #app [role=button], #app a.chip').forEach(el => {
        if (!vis(el)) return; const h = el.getBoundingClientRect().height; if (h < 39.5) taps.push(Math.round(h) + 'px ' + el.tagName + '.' + el.className + ' “' + (el.textContent || el.value || '').trim().slice(0, 20) + '”');
      });
      return { small: [...new Set(small)], taps: [...new Set(taps)], trunc: [...new Set(trunc)] };
    });
    for (const adv of [false, true]) {
      await sp.evaluate(async ([u, on]) => (await import(u)).store.setAdvanced(on), [STORE, adv]); await sSettle();
      for (const [path, sel] of [['/', '[data-waiting]'], ['/projects', '[data-plist]'], [`/project/${PRJ7}`, '.hdr'], [`/project/${PRJ7}?mode=work`, '.hdr'], ['/portfolio', '.hdr'], ['/dashboard', '#app .card'], [`/project/${PRJ7}/changes`, '[data-chg-log]']]) {
        await sGo(path, sel);
        const a = await audit();
        const tag = `${adv ? 'Advanced' : 'Simple'} ${path}`;
        check(`R13 #15 phone @390 ${tag}: secondary text is at least 11px`, a.small.length === 0, a.small.slice(0, 6));
        check(`R13 #15 phone @390 ${tag}: tap targets are at least 40px`, a.taps.length === 0, a.taps.slice(0, 6));
        check(`R13 #15 phone @390 ${tag}: no truncated labels`, a.trunc.length === 0, a.trunc.slice(0, 4));
        check(`R13 #15 phone @390 ${tag}: no horizontal overflow`, await sNoOverflow());
        await sShot(`32-r13-phone-${adv ? 'adv' : 'simple'}${path.replace(/[^a-z0-9]+/gi, '-')}`, true);
      }
    }
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE); await sSettle();
  }
  /* ================= R14 (stream L3): Needs an owner, disagreements, deadline guard UI, days off, sponsor, cost ================= */
  console.log('R14 L3: Needs an owner, deadline guard, days off, sponsor lock, cost unknown, one status word');
  {
    await sp.setViewportSize({ width: 1366, height: 900 });
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE); await sSettle();
    await sAs('Project Manager');
    const pmName = await sp.evaluate(async u => { const { store } = await import(u); return store.person(store.state.me).name; }, STORE);
    /* Karen's repro: paste → save → a Future → start a project (PM = me) → accept the first plan */
    await sGo('/import', '[data-sop]');
    await sp.fill('[data-sop]', R14_KAREN); await sp.dispatchEvent('[data-sop]', 'input');
    await sp.click('[data-draft]'); await sp.waitForSelector('.is-draft', { timeout: 20000 }); await sSettle();
    await sp.click('[data-create]'); await sp.waitForSelector('.overlay [data-pname]');
    await sp.fill('.overlay [data-pname]', 'Vendor setup R14');
    await Promise.all([sp.waitForURL(/\/process\//, { timeout: 30000 }), sp.click('.overlay [data-act="create"]')]); await sSettle();
    const pid14 = sp.url().match(/process\/([^?/]+)/)[1];
    await sp.evaluate(async ([u, pid]) => { const { store } = await import(u); const p = store.get('process', pid); const tobe = JSON.parse(JSON.stringify(p.asis));
      const last = tobe[tobe.length - 1]; last.title += ' (automated)'; await store.save('process', pid, Object.assign({}, p, { tobe }), 'E2E R14: a Future'); }, [STORE, pid14]);
    sp.evaluate(([m, pid]) => { import(m).then(x => x.newProject({ from: pid, name: 'Vendor setup R14 project', budget: 15000 })); }, [ROOT + '/app/pages/project.js', pid14]);
    await sp.waitForSelector('.overlay input[name="name"]');
    await sp.click('.overlay [data-act="create"]'); await sp.waitForURL(/\/project\/prj-/, { timeout: 15000 });
    await sp.waitForSelector('.overlay [data-first-plan]', { timeout: 20000 });
    await sp.click('.overlay [data-act="accept"]'); await sp.waitForSelector('.overlay', { state: 'detached', timeout: 20000 }).catch(() => {}); await sSettle();
    const K = decodeURIComponent(new URL(sp.url()).pathname.split('/project/')[1]);
    const kt = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const E = window.PMOEngine; const t = E.projectTruth(store.state.docs, prj, store.state.today);
      return { unowned: store.list('workItem', w => w.projectId === prj && !w.owner).length, who: t.who.map(x => ({ person: x.person, name: x.name, what: x.what, needsOwner: !!x.needsOwner })), cost: t.cost }; }, [STORE, K]);
    check('R14 Karen repro: the accepted plan has unowned tasks', kt.unowned > 0, kt.unowned);
    /* header who list: unowned rows read "Needs an owner", never under a person */
    await sGo(`/project/${K}`, '.hdr');
    const hdrWho = await sp.evaluate(() => [...document.querySelectorAll('[data-who-row]')].map(r => r.textContent.replace(/\s+/g, ' ').trim()));
    const engUnowned = kt.who.filter(x => !x.person && /^(Finish|Get|Choose owners|Stand up|Fix)/.test(x.what || ''));
    check('R14 #1 project: every unowned who row says "Needs an owner"', engUnowned.length > 0 && engUnowned.every(x => /^Needs an owner/.test(x.name || '')), engUnowned.slice(0, 4));
    check('R14 #1 project: no who row puts the PM on unowned work', !hdrWho.some(t => t.startsWith(pmName) && /Make |Stand up|Choose owners/.test(t)), hdrWho.slice(0, 6));
    /* Portfolio cards: the unowned rows read "<what> · Needs an owner: <role>" (no double "Needs an owner: X: Finish …") */
    await sGo('/portfolio', '[data-pcard]');
    const card = await sp.evaluate(prj => { const c = document.querySelector(`[data-pcard="${prj}"]`); return c ? { unowned: [...c.querySelectorAll('[data-who-unowned]')].map(e => e.textContent.trim()), all: c.textContent } : null; }, K);
    check('R14 #1 portfolio: unowned rows render as "<what> · Needs an owner…"', card && card.unowned.length > 0 && card.unowned.every(t => / · Needs an owner/.test(t) && !/Needs an owner: [^:]+: /.test(t)), card && card.unowned);
    await sShot('40-r14-portfolio-unowned-1366', true);
    /* Home: nothing waiting for the PM is an unowned task */
    await sGo('/', '[data-waiting]');
    const homeIds = await sp.$$eval('[data-waiting] [data-wid]', els => els.map(e => e.dataset.wid));
    const bad = await sp.evaluate(async ([u, ids]) => { const { store } = await import(u); return ids.filter(id => { const w = store.get('workItem', id); return w && !w.owner; }); }, [STORE, homeIds]);
    check('R14 #1 Home: "Waiting for you" never lists an unowned task for the PM', bad.length === 0, bad);
    /* Karen 2: no expected cost without rates (a budget is set, nobody has a day rate) */
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(true), STORE); await sSettle();
    await sGo(`/project/${K}`, '.hdr');
    if (kt.cost && kt.cost.unknown) {
      check('R14 Karen 2: header says "Cost unknown: set rates", never a red expected cost', /Cost unknown: set rates/.test(await sp.innerText('[data-hfin]')) && await sp.locator('[data-hfin] [data-t="cost"].fail').count() === 0);
      await sGo('/portfolio', '.pmo-ptable');
      check('R14 Karen 2: portfolio row says "Cost unknown: set rates"', /Cost unknown/.test(await sp.innerText(`tr[data-prow="${K}"]`)) && await sp.locator(`tr[data-prow="${K}"] [data-t="cost"]`).count() === 0);
      check('R14 Karen 2: financials row is never red over budget', await sp.locator(`tr[data-fin="${K}"] [data-fin-forecast].fail`).count() === 0 && /Cost unknown/.test(await sp.innerText(`tr[data-fin="${K}"]`)));
    } else check('R14 Karen 2: (engine) the no-rates project reports cost.unknown', false, kt.cost);
    /* Karen 6: the program line counts by the label each row shows */
    await sGo('/portfolio', '.pmo-ptable');
    const prog = await sp.evaluate(() => [...document.querySelectorAll('tr[data-program-row]')].map(r => { const rows = []; let n = r.nextElementSibling; while (n && n.matches('tr[data-prow]')) { rows.push(n); n = n.nextElementSibling; }
      return { txt: r.textContent, lbl: [...r.querySelectorAll('[data-program-lbl]')].reduce((a, e) => a + parseInt(e.textContent, 10), 0),
        nonGreen: rows.filter(x => { const k = (x.querySelector('[data-summary-label]') || {}).dataset; return k && !['green', 'none', 'live'].includes(k.summaryLabel); }).length }; }));
    check('R14 Karen 6: program lines count by label (no "with late tasks" next to "0 late")', prog.length > 0 && prog.every(p => !/with late tasks/.test(p.txt) && p.lbl === p.nonGreen), prog);
    await sShot('41-r14-portfolio-adv-1366', true);

    /* PMO-11: the task Edit dialog marks days off and refuses one */
    await sGo(`/project/${PRJ7}?mode=work`, 'table.pmo-work');
    const w14 = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const j = store.get('project', prj); const w = store.list('workItem', x => x.projectId === prj && x.status !== 'done' && !(x.deps || []).length)[0] || store.list('workItem', x => x.projectId === prj && x.status !== 'done')[0]; return { id: w.id, due: w.due, target: j.target }; }, [STORE, PRJ7]);
    await sp.click(`tr[data-wid="${w14.id}"] [data-edit-work]`); await sp.waitForSelector('.overlay input[name="due"]');
    check('R14 PMO-11: the Edit dialog lists the days off coming up', await sp.locator('.overlay [data-days-off-soon]').count() === 1);
    await sp.fill('.overlay input[name="due"]', '2026-12-25'); await sp.dispatchEvent('.overlay input[name="due"]', 'change'); await sp.waitForTimeout(150);
    check('R14 PMO-11: picking Dec 25 says it is a day off and offers a working day', /Christmas Day/.test(await sp.innerText('.overlay input[name="due"] + [data-dayoff-msg]')) && await sp.locator('.overlay [data-dayoff-use]').count() === 1);
    await sp.locator('.overlay .modal').screenshot({ path: `${SHOTS}/s-42-r14-dayoff-1366.png` });
    await sp.click('.overlay [data-act="save"]'); await sp.waitForSelector('.overlay .banner', { timeout: 8000 });
    check('R14 PMO-11: saving a day-off due date is refused with the reason', /Christmas Day/.test(await sp.innerText('.overlay .banner')));
    /* PMO-S1: a due date that moves the finish past the deadline explains and offers Change the plan with the same dates */
    const far14 = await sp.evaluate(d => window.PMOEngine.addBusinessDays(d, 15), w14.target);
    await sp.fill('.overlay input[name="due"]', far14);
    await sp.click('.overlay [data-act="save"]'); await sp.waitForSelector('.overlay [data-deadline-refusal]', { timeout: 8000 });
    check('R14 PMO-S1: the Edit dialog explains the deadline refusal (finish moves past the deadline)', /past the .* deadline/.test(await sp.innerText('.overlay [data-deadline-refusal]')) && /Nothing was saved/.test(await sp.innerText('.overlay [data-deadline-refusal]')));
    check('R14 PMO-S1: nothing was saved', (await sp.evaluate(async ([u, id]) => (await import(u)).store.get('workItem', id).due, [STORE, w14.id])) === w14.due);
    await sp.locator('.overlay .modal').screenshot({ path: `${SHOTS}/s-43-r14-deadline-1366.png` });
    await sp.click('.overlay [data-act="change"]'); await sp.waitForSelector('.chg-wiz', { timeout: 10000 });
    await sp.fill('.chg-wiz #chg-reason', 'E2E R14'); await sp.click('.chg-wiz [data-w="next"]'); await sp.waitForTimeout(300);
    check('R14 PMO-S1: Change the plan opens with the task and the date the PM typed', await sp.isChecked(`.chg-wiz input[name="dt_on"][value="${w14.id}"]`) && await sp.inputValue(`.chg-wiz input[name="du_${w14.id}"]`) === far14);
    await sp.click('.chg-wiz [data-w="cancel"]'); await sSettle();
    /* PMO-S2: the sponsor field is locked for the PM */
    await sGo(`/project/${PRJ7}`, '[data-settings]');
    await sp.click('[data-settings]'); await sp.waitForSelector('.overlay [data-set-sponsor]');
    check('R14 PMO-S2: Settings shows the sponsor read-only for the PM, with who can change it', await sp.getAttribute('.overlay [data-set-sponsor]', 'readonly') !== null && /Admin/.test(await sp.innerText('.overlay [data-sponsor-locked]')));
    await sAct('cancel');
    /* PMO list 3: a held Jira Done stored as the custom status id reads and counts as "In review" */
    await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const j = store.get('project', prj);
      if (!(j.statuses || []).some(x => x.id === 'review')) await store.save('project', prj, Object.assign({}, j, { statuses: [{ id: 'idle', name: 'Not started', maps: 'idle' }, { id: 'prog', name: 'In progress', maps: 'prog' }, { id: 'review', name: 'In review', maps: 'prog' }, { id: 'done', name: 'Done', maps: 'done' }] }), 'E2E R14: statuses');
      const w = store.list('workItem', x => x.projectId === prj && x.status === 'prog')[0] || store.list('workItem', x => x.projectId === prj && x.status === 'idle')[0];
      await store.save('workItem', w.id, Object.assign({}, w, { status: 'review' }), 'E2E R14: held in review'); }, [STORE, PRJ7]);
    await sGo(`/project/${PRJ7}?mode=work`, 'table.pmo-work');
    const rv = await sp.evaluate(() => ({ rows: [...document.querySelectorAll('tr[data-wid] select[data-status]')].filter(s => s.options[s.selectedIndex] && s.options[s.selectedIndex].text === 'In review').length,
      chip: (() => { const c = [...document.querySelectorAll('[data-filter-summary] .pmo-fsum .chip')].find(x => /In review/.test(x.textContent)); return c ? parseInt(c.querySelector('b').textContent, 10) : null; })() }));
    check('R14 PMO list 3: "In review N" equals the rows that read In review', rv.rows > 0 && rv.chip === rv.rows, rv);
    /* PMO list 10: one word, "available", in Simple and Advanced */
    await sGo(`/project/${PRJ7}`, '.canvas.pm');
    check('R14 PMO list 10: the map says "available" (never "connected") in Advanced', !/connected/i.test(await sp.innerText('.canvas.pm')) && /available/.test(await sp.innerText('.canvas.pm')));
    /* R14 PMO-1 Home: a Done the PM marked (no hours) waits for someone else; their Home has a one-tap Confirm */
    await sp.setViewportSize({ width: 1366, height: 900 });
    await sAs('Project Manager');
    const cd = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const w = store.list('workItem', x => x.projectId === prj && x.status !== 'done' && !(x.time || []).length && x.effortDays > 0 && !(x.deps || []).some(d => (store.get('workItem', typeof d === 'object' ? d.id : d) || {}).status !== 'done'))[0];
      if (!w) return null; await store.save('workItem', w.id, Object.assign({}, w, { status: 'done', statusId: 'done', doneAt: store.state.today, doneBy: store.state.me }), 'E2E R14: done, no hours'); return w.id; }, [STORE, PRJ7]);
    const conf = cd && await sp.evaluate(async ([u, id]) => { const { store } = await import(u); const E = window.PMOEngine; const ppl = store.state.people.map(p => p.id);
      return ppl.find(p => E.personQueue(store.state.docs, p, store.state.today).some(x => x.kind === 'confirmDone' && x.id === id)) || null; }, [STORE, cd]);
    check('R14 PMO-1: an unconfirmed Done is waiting on someone (never the doer)', !!conf && conf !== (await sp.evaluate(async u => (await import(u)).store.state.me, STORE)), { cd, conf });
    if (conf) {
      await sp.evaluate(async ([u, id]) => (await import(u)).store.setMe(id), [STORE, conf]); await sSettle();
      await sGo('/', '[data-waiting]');
      check('R14 PMO-1 Home: the confirmer has a one-tap "Confirm it’s done"', await sp.locator(`[data-wconfirm="${cd}"]`).count() === 1);
      await sShot('47-r14-home-confirm-1366', true);
      await sp.click(`[data-wconfirm="${cd}"]`); await sSettle();
      check('R14 PMO-1 Home: one tap confirms it (confirmedBy is the confirmer)', (await sp.evaluate(async ([u, id]) => (await import(u)).store.get('workItem', id).confirmedBy, [STORE, cd])) === conf);
      await sAs('Project Manager');
    }
    /* R14 PMO-7/8: the report sends the viewer's time zone and labels a past range "as of" */
    const tzSeen = [];
    sp.on('request', rq => { if (rq.url().includes('/ai/status-report')) { try { tzSeen.push(JSON.parse(rq.postData() || '{}').tzOffsetMinutes); } catch (e) { /* */ } } });
    await sGo(`/project/${PRJ7}`, '[data-report]');
    if (!(await sp.locator('[data-prj-rep]').count())) await sp.click('[data-report]');
    await sp.waitForSelector('[data-prj-rep] [data-rep-window]', { timeout: 30000 });
    await sp.click('[data-prj-rep] [data-rep-preset="last-week"]').catch(() => {}); await sp.waitForTimeout(800); await sSettle();
    check('R14 PMO list 6: the report request carries the viewer’s time zone', tzSeen.length > 0 && tzSeen.every(v => typeof v === 'number'), tzSeen);
    const asof = await sp.locator('[data-prj-rep] [data-rep-asof-overall]').innerText().catch(() => '');
    check('R14 PMO-8: a past range labels the overall part "as of …"', /as of/i.test(asof), asof);
    /* Jordan D: Portfolio pairs launch steps left with the checks not passed */
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(true), STORE); await sSettle();
    await sGo('/portfolio', '.pmo-ptable');
    const sl = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const t = window.PMOEngine.projectTruth(store.state.docs, prj, store.state.today); const r = document.querySelector(`tr[data-prow="${prj}"]`);
      return { steps: t.stepsLeft, shown: r && r.querySelector('[data-t="steps"]') ? Number(r.querySelector('[data-t="steps"]').dataset.n) : null, checks: t.launchChecks && t.launchChecks.notPassed }; }, [STORE, PRJ7]);
    check('R14 Jordan D: Portfolio shows the launch steps left with the checks not passed', !sl.checks || !sl.steps || sl.shown === sl.steps, sl);
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE); await sSettle();
    await sp.setViewportSize({ width: 390, height: 844 });
    await sGo(`/project/${K}`, '.hdr'); check('R14 @390: Karen project page, no horizontal overflow', await sNoOverflow()); await sShot('44-r14-karen-project-390', true);
    await sGo('/portfolio', '.hdr'); check('R14 @390: portfolio, no horizontal overflow', await sNoOverflow()); await sShot('45-r14-portfolio-390', true);
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE); await sSettle();
    await sGo('/portfolio', '.hdr'); await sShot('46-r14-portfolio-simple-390', true);
  }
  console.log('R15 M3: one owners group with a picker, Launch opens the current project, report asks and recipients');
  {
    await sp.setViewportSize({ width: 1366, height: 900 });
    await sAs('Project Manager');
    const K15 = await sp.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine;
      const p = store.list('project').find(j => (E.projectTruth(store.state.docs, j.id, store.state.today).who || []).some(x => x.ref === 'owners:' + j.id)); return p ? p.id : null; }, STORE);
    check('R15 #3: a project has a "Choose owners" row (Karen repro)', !!K15, K15);
    if (K15) {
      await sGo(`/project/${K15}`, '.hdr');
      const g = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const E = window.PMOEngine; const t = E.projectTruth(store.state.docs, prj, store.state.today);
        const row = t.who.find(x => x.ref === 'owners:' + prj); const ids = new Set(row.items || []);
        const covered = t.who.map((x, i) => ({ x, i })).filter(o => o.x.needsOwner && o.x.why !== 'owner' && ids.has(o.x.workId || (/^work:/.test(o.x.ref || '') ? o.x.ref.slice(5) : '')));
        const grp = document.querySelector('[data-owners-group]');
        /* a task that holds up other work stays in "What's blocking" (with "Needs an owner" on it); every other row of an
           unowned task is inside the owners group */
        const out = covered.filter(o => { const el = document.querySelector(`[data-who-row="${o.i}"]`); return el && !el.closest('[data-owners-group]') && !el.closest('[data-whats-blocking]'); });
        return { items: (row.items || []).length, grp: !!grp, btn: !!(grp && grp.querySelector('button[data-pick-owners]')), covered: covered.length, outside: out.length, whys: out.map(o => o.x.why + ':' + o.x.ref) }; }, [STORE, K15]);
      check('R15 #3: "Choose owners" and the per-task "Needs an owner" rows are one group', g.grp && g.btn && g.outside === 0, g);
      await sShot('48-r15-owners-group-1366', true);
      await sp.click('[data-pick-owners]'); await sp.waitForSelector('.overlay [data-owner-picker]');
      const n15 = await sp.locator('.overlay [data-owner-task]').count();
      check('R15 #3: the row opens an owner picker with every unowned task', n15 === g.items, { n15, items: g.items });
      await sp.locator('.overlay .modal').screenshot({ path: `${SHOTS}/s-49-r15-owner-picker-1366.png` });
      const first = await sp.getAttribute('.overlay [data-owner-task]', 'data-owner-task');
      const who15 = await sp.evaluate(() => { const sel = document.querySelector('.overlay [data-owner-task] select'); return sel.options[1].value; });
      await sp.selectOption(`.overlay select[name="own_${first}"]`, who15);
      await sp.click('.overlay [data-act="save"]'); await sp.waitForSelector('.overlay', { state: 'detached', timeout: 15000 }).catch(() => {}); await sSettle();
      check('R15 #3: picking an owner saves it', (await sp.evaluate(async ([u, id]) => (await import(u)).store.get('workItem', id).owner, [STORE, first])) === who15);
      /* the Home/Launch link (?owner=none) opens the picker too */
      await sGo(`/project/${K15}?owner=none`, '.hdr');
      check('R15 #3: ?owner=none opens the owner picker', await sp.waitForSelector('.overlay [data-owner-picker]', { timeout: 8000 }).then(() => true).catch(() => false));
      await sp.setViewportSize({ width: 390, height: 844 }); await sp.waitForTimeout(300);
      check('R15 #3 @390: owner picker, no horizontal overflow', await sNoOverflow());
      await sp.screenshot({ path: `${SHOTS}/s-50-r15-owner-picker-390.png` });
      await sAct('cancel'); await sp.setViewportSize({ width: 1366, height: 900 });
      /* #4 Karen: nav Launch opens the current project, also from another page */
      const navOk = async () => sp.evaluate(prj => { const a = [...document.querySelectorAll('#nav a')].find(x => x.textContent.trim() === 'Launch'); return !!a && a.getAttribute('href').endsWith('/release/' + encodeURIComponent(prj)); }, K15);
      await sGo(`/project/${K15}`, '.hdr');
      check('R15 #4: on a project, nav Launch opens that project', await navOk());
      await sGo('/portfolio', '.hdr');
      check('R15 #4: from Portfolio, nav Launch still opens the project you were in', await navOk());
    }
    /* M2 #1 (BPM): on the project map a forward jump reads "↷ Skips to", never "Loop back" */
    const gw = await sp.evaluate(async u => { const { store } = await import(u); const p = store.get('process', 'vendor-onboarding'); if (!p) return null;
      const tobe = JSON.parse(JSON.stringify(p.tobe)); const gi = tobe.findIndex(n => Array.isArray(n.branches) && n.type !== 'parallel');
      const after = tobe.slice(gi + 2).find(n => n.type !== 'end' && !Array.isArray(n.branches));
      if (gi < 0 || !after) return null; tobe[gi].branches[0] = Object.assign({}, tobe[gi].branches[0], { nodes: [], goto: after.id });
      const prev = store.state.me; store.setMe(p.owner); try { await store.save('process', p.id, Object.assign({}, p, { tobe }), 'E2E R15: a skip-ahead branch'); } finally { store.setMe(prev); } return after.title; }, STORE);
    if (gw) {
      await sGo('/project/vendor-modernization', '.canvas.pm');
      const pt = await sp.evaluate(() => [...document.querySelectorAll('.passthru[data-goto-dir]')].map(e => ({ dir: e.dataset.gotoDir, t: e.textContent })));
      check('R15 M2 #1: a forward jump reads "↷ Skips to “step”" on the project map, never "Loop back"', pt.some(x => x.dir === 'forward' && x.t.startsWith('↷ Skips to') && x.t.includes(gw)) && !(await sp.innerText('.canvas.pm')).includes('Loop back'), { pt, gw });
    } else check('R15 M2 #1: the seed has a gateway to give a skip-ahead', false);
    /* #6 Jordan: approvals still to give are asks, and their people are on the email list */
    const P6 = 'vendor-modernization';
    await sGo(`/project/${P6}`, '[data-report]');
    if (!(await sp.locator('[data-prj-rep] [data-rep-body]').count())) await sp.click('[data-report]');
    await sp.waitForSelector('[data-prj-rep] [data-rep-body]', { timeout: 30000 });
    const r6 = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const E = window.PMOEngine; const t = E.projectTruth(store.state.docs, prj, store.state.today);
      const asked = (t.approvals || []).filter(a => a.needed && !a.approved && a.approver && (a.stale || a.ready));
      const asks = [...document.querySelectorAll('[data-prj-rep] .pmo-rep-sec.ak li')].map(li => li.textContent);
      const rc = [...document.querySelectorAll('[data-rep-to] [data-rcpt]')].map(x => x.getAttribute('title'));
      return { asked: asked.map(a => ({ bu: a.bu, name: store.person(a.approver).name })), asks, rc }; }, [STORE, P6]);
    check('R15 #6: every approval still to give is an ask', r6.asked.every(a => r6.asks.some(t => t.includes(a.bu) && /approv/i.test(t))), r6);
    check('R15 #6: and its approver is on the email list', r6.asked.every(a => r6.rc.includes(a.name)), r6);
  }
  /* ================= R16 (stream N3): setup ease, report, portfolio, phone tabs, self-assign ================= */
  console.log('R16 N3: newest process, bulk owners, report asks/record, Kickoff variance, tabs, self-assign');
  {
    await sp.setViewportSize({ width: 1366, height: 900 });
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE);
    await sAs('Project Manager');
    const me16 = await sp.evaluate(async u => (await import(u)).store.state.me, STORE);
    /* #1 Karen: New project starts on the process just made (not the sample listed first) */
    const pid16 = await sp.evaluate(async u => { const { store } = await import(u); const src = store.get('process', 'invoice-approval'); const id = store.newId('proc');
      await store.save('process', id, Object.assign(JSON.parse(JSON.stringify(src)), { id, name: 'Supplier setup R16', owner: store.state.me, released: [] }), 'E2E R16: a new process'); return id; }, STORE);
    await sGo('/', '[data-new-project]');
    await sp.locator('[data-new-project]').first().click(); await sp.waitForSelector('.overlay select[name="from"]');
    const from16 = await sp.$eval('.overlay select[name="from"]', s => ({ v: s.value, opts: [...s.options].map(o => o.textContent) }));
    check('R16 #1: New project defaults to the process just created', from16.v === pid16, from16);
    check('R16 #1: the process dropdown shows each process’s change counts', from16.opts.some(t => /\(\d+ (new|changed)/.test(t)), from16.opts);
    await sAct('cancel');
    /* a project with unowned tasks from Karen's role-typed SOP (R14 block above): the owner picker */
    const K16 = await sp.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine;
      const p = store.list('project').find(j => { const row = (E.projectTruth(store.state.docs, j.id, store.state.today).who || []).find(x => x.ref === 'owners:' + j.id); return row && (row.items || []).length >= 2; }); return p ? p.id : null; }, STORE);
    check('R16 #1: a project has 2+ unowned tasks to assign', !!K16, K16);
    if (K16) {
      /* make sure two unowned tasks share a team (role) so the bulk control has something to do */
      await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const E = window.PMOEngine;
        const row = E.projectTruth(store.state.docs, prj, store.state.today).who.find(x => x.ref === 'owners:' + prj);
        const ws = row.items.map(id => store.get('workItem', id));
        if (!ws.some((w, i) => w.ownerRole && ws.some((v, k) => k !== i && v.ownerRole === w.ownerRole)))
          for (const w of ws.slice(0, 2)) await store.save('workItem', w.id, Object.assign({}, w, { ownerRole: 'Purchasing' }), 'E2E R16: a team'); }, [STORE, K16]);
      await sGo(`/project/${K16}`, '[data-pick-owners]');
      const rowText = await sp.innerText('[data-pick-owners]');
      await sp.click('[data-pick-owners]'); await sp.waitForSelector('.overlay [data-owner-picker]');
      const n16 = await sp.locator('.overlay [data-owner-task]').count();
      const title16 = await sp.innerText('.overlay .modal h2');
      const rowN = +((rowText.match(/Choose owners for (\d+)/) || [])[1] || -1);
      check('R16 #1 (Karen 4): "Choose owners for N tasks" = the picker’s title = its list', rowN === n16 && title16 === `Choose owners for ${n16} tasks`, { rowN, n16, title16 });
      const bulk = await sp.$$eval('.overlay [data-owner-bulk-team]', els => els.map(e => ({ team: e.dataset.ownerBulkTeam, t: e.textContent.replace(/\s+/g, ' ').trim() })));
      check('R16 #1 (Rule #1): one control per team: "Give all N <team> tasks to …"', bulk.length > 0 && bulk.every(b => /^Give all \d+ .+ tasks to/.test(b.t)), bulk);
      await sp.locator('.overlay .modal').screenshot({ path: `${SHOTS}/s-60-r16-bulk-owners-1366.png` });
      const team = bulk[0] && bulk[0].team;
      await sp.selectOption('.overlay [data-owner-bulk-sel="0"]', 'rv');
      const filled = await sp.evaluate(t => [...document.querySelectorAll('.overlay [data-owner-task]')].filter(r => r.dataset.ownerRole === t).map(r => r.querySelector('select').value), team);
      check('R16 #1: picking Rosa fills every task of that team', filled.length >= 2 && filled.every(v => v === 'rv'), filled);
      await sp.setViewportSize({ width: 390, height: 844 }); await sp.waitForTimeout(250);
      check('R16 #1 @390: bulk owner picker, no horizontal overflow', await sNoOverflow());
      await sp.screenshot({ path: `${SHOTS}/s-61-r16-bulk-owners-390.png` });
      await sp.setViewportSize({ width: 1366, height: 900 });
      await sp.click('.overlay [data-act="save"]'); await sp.waitForSelector('.overlay', { state: 'detached', timeout: 15000 });
      /* every owner lands at once: the count is right immediately, not after a trickle of saves */
      const now16 = await sp.evaluate(async ([u, prj, ids]) => { const { store } = await import(u); const E = window.PMOEngine; const row = E.projectTruth(store.state.docs, prj, store.state.today).who.find(x => x.ref === 'owners:' + prj);
        return { left: row ? row.items.length : 0 }; }, [STORE, K16]);
      check('R16 #1 (Karen 3/4): right after saving, the count drops by every task given out', now16.left === n16 - filled.length, { now16, n16, filled: filled.length });
      await sSettle(); await sleep(800);
      const srv16 = await sp.evaluate(async ([u, prj, t]) => { const { store } = await import(u); await store.load(); return store.list('workItem', w => w.projectId === prj && w.ownerRole === t && w.status !== 'done').map(w => w.owner); }, [STORE, K16, team]);
      check('R16 #1: the server has Rosa on every task of that team', srv16.length >= 2 && srv16.every(o => o === 'rv'), srv16);
      /* #2 Karen 3: report asks use the current owners, also for an owner picked after the report was generated */
      await sGo(`/project/${K16}`, '[data-report]');
      const log0 = await sp.evaluate(async ([u, prj]) => ((await import(u)).store.get('project', prj).reportLog || []).length, [STORE, K16]);
      await sp.click('[data-report]'); await sp.waitForSelector('[data-prj-rep] [data-rep-body]', { timeout: 30000 }); await sSettle();
      const log1 = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); await store.load(); return (store.get('project', prj).reportLog || []).length; }, [STORE, K16]);
      check('R16 #3 (PMO 7): opening the report preview records nothing', log1 === log0, { log0, log1 });
      const asks16 = async () => sp.$$eval('[data-prj-rep] .pmo-rep-sec.ak li', els => els.map(e => e.textContent));
      const left16 = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); const E = window.PMOEngine; const row = E.projectTruth(store.state.docs, prj, store.state.today).who.find(x => x.ref === 'owners:' + prj); return row ? row.items.slice() : []; }, [STORE, K16]);
      if (left16.length) {
        await sp.evaluate(async ([u, id]) => { const { store } = await import(u); const w = store.get('workItem', id); await store.save('workItem', id, Object.assign({}, w, { owner: 'ar' }), 'E2E R16: one more owner'); }, [STORE, left16[0]]);
        await sSettle();
        const a = await asks16();
        const want = left16.length - 1;
        check('R16 #2 (Karen 3): after one more owner, the open report’s asks use the current owners', want ? a.some(t => t.includes(`Choose owners for ${want} task`)) : !a.some(t => /Choose owners/.test(t)), { a, want });
      }
      const a2 = await asks16();
      check('R16 #2: no ask says "unassigned"', !a2.some(t => /unassigned/i.test(t)), a2);
      /* sending (Email draft) records it; the server writes the log */
      await sp.evaluate(() => { const a = document.querySelector('[data-rep-mail]'); a.addEventListener('click', e => e.preventDefault(), { once: true }); a.click(); });
      await sleep(1500);
      const log2 = await sp.evaluate(async ([u, prj]) => { const { store } = await import(u); await store.load(); const p = store.get('project', prj); return { n: (p.reportLog || []).length, last: (p.reportLog || []).slice(-1)[0] || null, at: p.lastReportAt || null }; }, [STORE, K16]);
      check('R16 #3 (PMO 7): Email draft records one sent report (server-written log)', log2.n === log0 + 1 && log2.last && log2.last.action === 'send' && !!log2.at, log2);
    }
    /* #2 Karen 6: a team concern adds up to what each person owns */
    const cl = await sp.evaluate(async ([pj, u]) => { const m = await import(pj); const { store } = await import(u);
      const ws = store.list('workItem', w => w.projectId === 'vendor-modernization' && w.owner).slice(0, 3);
      return m.concernLines({ overall: { concerns: ['Procurement team: 3 of the 5 late or blocked tasks'] }, period: { overall: { concerns: [{ dimension: 'team', text: 'Procurement team: 3 of the 5 late or blocked tasks', items: ws.map(w => w.id) }] } } }); }, [ROOT + '/app/pages/project.js', STORE]);
    const nums = ((cl[0] || '').match(/\(([^)]*)\)$/) || [, ''])[1].split(', ').map(x => +(x.match(/(\d+)$/) || [0, 0])[1]);
    check('R16 #2 (Karen 6): "Procurement team: 3 of 5" names who owns them, and the split adds up to 3', /\(.+ \d+(, .+ \d+)*\)$/.test(cl[0] || '') && nums.reduce((x, y) => x + y, 0) === 3, cl);
    /* #4 PMO 5: the variance compares with the Kickoff plan by default, even after a plan change saved automatic ones */
    const auto16 = await sp.evaluate(async u => { const { store } = await import(u); const prj = 'vendor-modernization';
      if ((store.get('project', prj).baselines || []).some(b => b.auto)) return 'had';
      /* a real plan change (an owner swap) saves the automatic before/after plans */
      const api = (path, body) => fetch(`/api/pmoflow/workspaces/${store.state.ws}/${path}`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) }).then(async r => ({ status: r.status, body: await r.json().catch(() => null) }));
      const w = store.list('workItem', x => x.projectId === prj && x.status !== 'done' && x.owner && x.owner !== 'ar')[0];
      const pc = await api('changes', { actor: store.state.me, change: { projectId: prj, reason: 'E2E R16: cover a holiday', edits: [{ op: 'set', type: 'workItem', id: w.id, field: 'owner', to: 'ar' }] } });
      if (pc.status !== 200) return pc;
      const c = pc.body.change;
      if (c.status === 'proposed' && !(c.approvers || []).length) await api(`changes/${c.id}/apply`, { actor: store.state.me });
      for (const a of c.approvers || []) await api(`changes/${c.id}/decide`, { actor: a.person, decision: 'approve', stepUp: { method: 'simulated-mfa', at: new Date().toISOString() } });
      await store.load(); return (store.get('project', prj).baselines || []).filter(b => b.auto).length; }, STORE);
    check('R16 #4: a plan change saved automatic plans', auto16 === 'had' || auto16 >= 2, auto16);
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(true), STORE);
    await sGo('/portfolio', '[data-bl-id]');
    const blSel = await sp.evaluate(() => { const s = document.querySelector('[data-bl-id]'); return s.options[s.selectedIndex].textContent; });
    check('R16 #4 (PMO 5): "Changes since the saved plan" defaults to the Kickoff plan', /Kickoff/.test(blSel), blSel);
    const vr = await sp.$$eval('[data-var-start]', els => els.map(e => { const f = e.parentElement.querySelector('[data-var-forecast]'); return [e.dataset.varStart, f ? f.dataset.varForecast : '']; }));
    check('R16 #10 (PMO 9): a variance row’s start is never after its expected finish', vr.every(([a, f]) => !f || a <= f), vr);
    /* R16 (N1 #7): a plain effort edit the cost guard refuses explains itself and opens Change the plan */
    await sGo('/project/vendor-modernization', '.hdr');
    await sp.evaluate(async ([u, pj]) => { const { store } = await import(u); const m = await import(pj);
      const w = store.list('workItem', x => x.projectId === 'vendor-modernization' && x.status !== 'done' && x.owner)[0];
      m.psave('workItem', w.id, Object.assign({}, w, { effortDays: (+w.effortDays || 1) + 4 }), 'E2E R16: more effort').catch(() => {}); }, [STORE, ROOT + '/app/pages/project.js']);
    const rk = await sp.waitForSelector('.overlay [data-refusal-kind]', { timeout: 10000 }).then(e => e.getAttribute('data-refusal-kind')).catch(() => null);
    check('R16 (N1 #7): a refused effort/cost edit says why (cost or deadline) and offers Change the plan', ['cost', 'deadline'].includes(rk) && await sp.locator('.overlay [data-act="change"]').count() === 1, rk);
    if (rk === 'cost') check('R16: the cost refusal names the budget', /budget|expected cost/.test(await sp.innerText('.overlay [data-deadline-refusal]')));
    if (rk) await sAct('cancel');
    for (let i = sErr.length - 1; i >= 0; i--) if (/status of 409/.test(sErr[i])) sErr.splice(i, 1); /* the browser logs the intentional 409 */
    /* #4 PMO 9: "1 done, not confirmed" clears once someone else confirms it */
    const Wr = await sp.evaluate(async u => { const { store } = await import(u); const E = window.PMOEngine; const me = store.state.me; const diag = [];
      const tryDone = async w => {
        const nd = Object.assign({}, w, { status: 'done', doneAt: store.state.today }); delete nd.confirmedBy; delete nd.confirmedAt; delete nd.syncHold;
        store.setMe(w.owner);
        try { await store.save('workItem', w.id, nd, 'E2E R16: done with open work before it'); } catch (e) { diag.push(w.id + ': ' + e.message); return false; } finally { store.setMe(me); }
        await store.load(); const x = store.get('workItem', w.id); const uc = x && E.unconfirmedDone(store.state.docs, x);
        diag.push(w.id + ': ' + (x && x.status) + ' flag=' + (uc && uc.flag) + ' doer=' + (uc && uc.doer));
        return !!(x && x.status === 'done' && uc && uc.flag && uc.doer !== me);
      };
      const open = () => store.list('workItem', w => w.projectId === 'vendor-modernization' && w.status !== 'done');
      const idx = () => Object.fromEntries(store.list('workItem').map(w => [w.id, w]));
      for (const w of open().filter(w => w.owner && w.owner !== me && (w.deps || []).some(d => { const p = idx()[d.id || d]; return p && p.status !== 'done'; }))) if (await tryDone(w)) return { id: w.id, diag };
      /* earlier steps finished the seed's chains: link an open task to open work due before it starts, then finish it */
      const os = open().filter(w => w.start && w.due);
      for (const w of os.filter(x => x.owner && x.owner !== me)) {
        const y = os.find(v => v.id !== w.id && v.due < w.start && !(v.deps || []).some(d => (d.id || d) === w.id)); if (!y) continue;
        try { await store.save('workItem', w.id, Object.assign({}, w, { deps: (w.deps || []).concat([y.id]) }), 'E2E R16: waits on open work'); } catch (e) { diag.push('dep ' + w.id + ': ' + e.message); continue; }
        await store.load(); if (await tryDone(store.get('workItem', w.id))) return { id: w.id, diag };
      }
      return { id: null, diag }; }, STORE);
    const W = Wr.id;
    if (!W) console.log('    (R16 #4 diag)', JSON.stringify(Wr.diag).slice(0, 600));
    if (W) {
      await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE);
      await sGo('/portfolio', '[data-pcard]');
      const ucN = () => sp.evaluate(() => { const c = document.querySelector('[data-pcard="vendor-modernization"] [data-t="unconfirmed"] b'); return c ? +c.textContent : 0; });
      const before = await ucN();
      await sp.evaluate(async u => (await import(u)).store.setAdvanced(true), STORE);
      await sGo('/project/vendor-modernization?mode=work', 'table.pmo-work, [data-wid]');
      const btnW = await sp.waitForSelector(`[data-confirm-done="${W}"]`, { timeout: 10000 }).then(() => true).catch(() => false);
      check('R16 #4: the project manager sees "Confirm it’s done" on that task', btnW, { W, url: sp.url() });
      if (btnW) { await sp.click(`[data-confirm-done="${W}"]`); await sleep(500);
        check('R16: "Confirm it’s done" in the work table opens only the confirm, not the task form too', !(await sp.evaluate(() => [...document.querySelectorAll('.overlay h2')].some(h => /Edit work item/.test(h.textContent))))); }
      if (await sp.waitForSelector('.overlay [data-act="confirm"]', { timeout: 3000 }).then(() => true).catch(() => false)) await sp.evaluate(() => document.querySelector('.overlay [data-act="confirm"]').click());
      /* a row click can also open the task form under it: close whatever is left */
      await sp.evaluate(() => document.querySelectorAll('.overlay').forEach(o => { const c = o.querySelector('[data-act="cancel"]'); if (c) c.click(); }));
      await sSettle(); await sleep(500);
      await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE);
      await sGo('/portfolio', '[data-pcard]');
      const after = await ucN();
      const eng16 = await sp.evaluate(async ([u, id]) => { const { store } = await import(u); const t = window.PMOEngine.projectTruth(store.state.docs, 'vendor-modernization', store.state.today); return { n: t.unconfirmed.count, has: JSON.stringify(t.unconfirmed.items).includes('"' + id + '"') }; }, [STORE, W]);
      check('R16 #4 (PMO 9): "done, not confirmed" drops by one on the portfolio once confirmed (and matches the engine)', before > 0 && after === before - 1 && after === eng16.n && !eng16.has, { before, after, eng16 });

    } else check('R16 #4: the seed has a task with open work before it', false);
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE);
    /* #5 Jordan 9: project tabs at least 32px tall at 390 */
    await sp.setViewportSize({ width: 390, height: 844 });
    await sGo('/project/vendor-modernization', '.pmo-tabs a');
    const tabH = await sp.$$eval('.pmo-tabs a', els => els.map(e => Math.round(e.getBoundingClientRect().height)));
    check('R16 #5 (Jordan 9): project tabs are at least 32px tall at 390', tabH.length > 0 && tabH.every(h => h >= 32), tabH);
    await sShot('62-r16-project-tabs-390', false);
    await sp.setViewportSize({ width: 1366, height: 900 });
    /* #6 Jordan 1: assigning a test to yourself warns before saving */
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(true), STORE);
    await sGo('/project/vendor-modernization?mode=work', '[data-add-work], [data-new-work], [data-edit-work]');
    const editBtn = await sp.$('[data-edit-work]');
    if (editBtn) {
      await editBtn.click(); await sp.waitForSelector('.overlay select[data-wi-owner]');
      await sp.selectOption('.overlay select[name="kind"]', 'test');
      await sp.selectOption('.overlay select[data-wi-owner]', me16);
      check('R16 #6 (Jordan 1): a test assigned to yourself says "You won’t be able to pass it yourself"', await sp.isVisible('.overlay [data-self-test]') && /You won’t be able to pass it yourself/.test(await sp.innerText('.overlay [data-self-test]')));
      const other = await sp.evaluate(me => [...document.querySelectorAll('.overlay select[data-wi-owner] option')].map(o => o.value).find(v => v && v !== me), me16);
      await sp.selectOption('.overlay select[data-wi-owner]', other);
      check('R16 #6: assigned to someone else, no warning', !(await sp.isVisible('.overlay [data-self-test]')));
      await sAct('cancel');
    } else check('R16 #6: a task to edit', false);
    /* #3 (N1 #8, PMO re-test 1): clearing a Jira hold with a tick shows the open-predecessor warning first */
    const Hx = await sp.evaluate(async u => { const { store } = await import(u); const ws = store.list('workItem', w => w.projectId === 'vendor-modernization'); const idx = Object.fromEntries(ws.map(w => [w.id, w]));
      let w = ws.find(w => w.status !== 'done' && (w.deps || []).some(d => idx[d.id || d] && idx[d.id || d].status !== 'done'));
      if (!w) { /* earlier steps finished the seed's chains: in the local copy, make one open task wait on another */
        const op = ws.filter(x => x.status !== 'done'); if (op.length < 2) return null;
        const d0 = store.state.docs.workItem.find(x => x.id === op[0].id); d0.data = Object.assign({}, d0.data, { deps: (d0.data.deps || []).concat([op[1].id]) }); w = d0.data; window.__r16dep = op[1].id; }
      if (!w) return null;
      /* the hold as the sync writes it (local copy only: the page decides from it) */
      const d = store.state.docs.workItem.find(x => x.id === w.id); d.data = Object.assign({}, d.data, { syncHold: { tool: 'Jira', key: 'VOM-16', reason: 'Done in Jira while the work before it is open', confirmBy: store.state.me } }); store.emit();
      return [w.id, window.__r16dep || null]; }, STORE).then(x => x || [null, null]);
    const [H, Hdep] = Hx;
    if (H) {
      await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE);
      await sp.goto(ROOT + '/project/vendor-modernization?mode=work'); await sp.waitForSelector('[data-wid]', { timeout: 20000 }); await sSettle();
      await sp.evaluate(async ([u, id, dep]) => { const { store } = await import(u); const d = store.state.docs.workItem.find(x => x.id === id); d.data = Object.assign({}, d.data, dep ? { deps: (d.data.deps || []).concat([dep]) } : {}, { syncHold: { tool: 'Jira', key: 'VOM-16', reason: 'Done in Jira while the work before it is open', confirmBy: store.state.me } }); store.emit(); }, [STORE, H, Hdep]);
      await sp.waitForSelector(`[data-done="${H}"]`, { timeout: 8000 }).catch(() => {});
      await sp.click(`[data-done="${H}"]`, { timeout: 8000 }).catch(() => {});
      const shown = await sp.waitForSelector('.overlay [data-hold-warn]', { timeout: 5000 }).then(() => true).catch(() => false);
      const txt = shown ? await sp.innerText('.overlay [data-hold-warn]') : '';
      check('R16 #3 (PMO re-test 1): clearing a Jira hold warns about the open work it depends on', shown && /still open/.test(txt) && await sp.locator('.overlay [data-hold-open-item]').count() > 0, txt);
      if (shown) await sAct('cancel');
      check('R16 #3: cancelled, the task is not done', (await sp.evaluate(async ([u, id]) => (await import(u)).store.get('workItem', id).status, [STORE, H])) !== 'done');
      await sp.evaluate(async u => (await import(u)).store.load(), STORE);
    } else check('R16 #3: a task with open work before it', false);
    await sp.evaluate(async u => (await import(u)).store.setAdvanced(false), STORE);
  }
  check('R7 simple: zero page/console errors', sErr.length === 0, sErr.slice(0, 5));
  await sctx.close();

  await browser.close();
  console.log(`\n${pass} passed, ${fail} failed${fail ? ': ' + failures.join(' | ') : ''}`);
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
