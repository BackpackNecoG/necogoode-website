/* PMOFlow promo v2 recorder: drives the real app with a visible cursor, highlight rings and callouts,
   and records it with the DevTools screencast at 1920x1080 (frames + timestamps -> CFR 30 mp4). */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const B = 'http://localhost:8981/concepts/pmoflow';

const OVERLAY_CSS = `
#pf-cursor{position:fixed;left:0;top:0;width:30px;height:30px;z-index:2147483647;pointer-events:none;transition:transform .75s cubic-bezier(.22,.8,.26,1);filter:drop-shadow(0 3px 6px rgba(0,0,0,.35))}
#pf-cursor.click::after{content:'';position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;border:3px solid #7c6cff;animation:pfring .5s ease-out forwards}
@keyframes pfring{from{transform:scale(.4);opacity:1}to{transform:scale(1.8);opacity:0}}
.pf-ring{position:fixed;z-index:2147483646;pointer-events:none;border:3px solid #7c6cff;border-radius:12px;box-shadow:0 0 0 6px rgba(124,108,255,.22),0 0 40px rgba(124,108,255,.35);opacity:0;transition:opacity .35s}
.pf-note{position:fixed;z-index:2147483646;pointer-events:none;max-width:460px;background:#15123a;color:#fff;font:600 19px/1.35 Inter,sans-serif;padding:14px 18px;border-radius:14px;box-shadow:0 18px 40px rgba(10,8,40,.45);opacity:0;transform:translateY(6px);transition:opacity .35s,transform .35s}
.pf-note b{color:#b7adff;font-weight:700}
.pf-note .who{display:block;font:600 13px Inter;letter-spacing:.06em;text-transform:uppercase;color:#a99dff;margin-bottom:4px}
.pf-show{opacity:1!important;transform:none!important}
.demo-footer{display:none!important}`;
const CURSOR_SVG = `<svg viewBox="0 0 24 24" width="30" height="30"><path d="M4 2l15 9.5-6.6 1.4 3.9 7.4-3 1.6-3.9-7.5L4 19z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>`;

async function start(name, ip) {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 810 }, deviceScaleFactor: 4 / 3, extraHTTPHeaders: { 'x-forwarded-for': '198.51.100.' + ip } });
  const page = await ctx.newPage();
  const dir = `/home/claude/video2/frames/${name}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const frames = []; let recording = false; let n = 0;
  const cdp = await ctx.newCDPSession(page);
  cdp.on('Page.screencastFrame', async f => {
    try { await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }); } catch (e) {}
    if (!recording) return;
    const file = `${dir}/${String(n++).padStart(5, '0')}.jpg`; fs.writeFileSync(file, Buffer.from(f.data, 'base64'));
    frames.push({ file, t: f.metadata.timestamp });
  });
  const R = {
    page, B,
    async go(route, wait = 2600) { await page.goto(B + route); await page.waitForTimeout(wait); await R.inject(); },
    async inject() {
      await page.addStyleTag({ content: OVERLAY_CSS }).catch(() => {});
      await page.evaluate(svg => { if (!document.getElementById('pf-cursor')) { const c = document.createElement('div'); c.id = 'pf-cursor'; c.innerHTML = svg; c.style.transform = `translate(${window.__pfx || 1200}px,${window.__pfy || 700}px)`; document.body.appendChild(c); } }, CURSOR_SVG);
    },
    async rec() { if (recording) return; recording = true; await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: 1920, maxHeight: 1080, everyNthFrame: 1 }); await page.waitForTimeout(300); },
    async wait(ms) { await R.nudge(); await page.waitForTimeout(ms); },
    /* force a fresh frame so holds are timestamped */
    async nudge() { await page.evaluate(() => { const c = document.getElementById('pf-cursor'); if (c) c.style.opacity = c.style.opacity === '0.999' ? '1' : '0.999'; }).catch(() => {}); },
    async box(loc) { const l = typeof loc === 'string' ? page.locator(loc).first() : loc; await l.scrollIntoViewIfNeeded().catch(() => {}); return l.boundingBox(); },
    async move(loc, dx = 0.5, dy = 0.5) {
      await R.inject(); const b = await R.box(loc); if (!b) throw new Error('no box for ' + loc);
      const x = b.x + b.width * dx, y = b.y + b.height * dy;
      await page.evaluate(([x, y]) => { window.__pfx = x; window.__pfy = y; const c = document.getElementById('pf-cursor'); c.style.transform = `translate(${x}px,${y}px)`; }, [x, y]);
      await page.waitForTimeout(850); return { x, y };
    },
    async click(loc, opts = {}) {
      const { x, y } = await R.move(loc, opts.dx, opts.dy);
      await page.evaluate(() => { const c = document.getElementById('pf-cursor'); c.classList.remove('click'); void c.offsetWidth; c.classList.add('click'); });
      await page.waitForTimeout(180); await page.mouse.click(x, y); await page.waitForTimeout(opts.after || 1200); await R.inject();
    },
    async ring(loc, note, opts = {}) {
      let b = null; try { b = await (typeof loc === 'string' ? page.locator(loc).first() : loc).boundingBox({ timeout: 4000 }); } catch (e) { b = null; }
      if (!b) { console.error('  ring skipped (not found):', String(note).replace(/<[^>]+>/g, '').slice(0, 60)); return; }
      try { await (typeof loc === 'string' ? page.locator(loc).first() : loc).scrollIntoViewIfNeeded({ timeout: 2000 }); b = await (typeof loc === 'string' ? page.locator(loc).first() : loc).boundingBox(); } catch (e) {}
      await page.evaluate(([b, note, opts]) => {
        const pad = opts.pad == null ? 8 : opts.pad;
        const r = document.createElement('div'); r.className = 'pf-ring'; Object.assign(r.style, { left: (b.x - pad) + 'px', top: (b.y - pad) + 'px', width: (b.width + pad * 2) + 'px', height: (b.height + pad * 2) + 'px' }); document.body.appendChild(r);
        let n = null;
        if (note) {
          n = document.createElement('div'); n.className = 'pf-note'; n.innerHTML = note; document.body.appendChild(n);
          const W = innerWidth, H = innerHeight, nw = Math.min(460, n.offsetWidth), nh = n.offsetHeight;
          let side = opts.side || (b.x + b.width + nw + 40 < W ? 'right' : b.x - nw - 40 > 0 ? 'left' : b.y > H / 2 ? 'top' : 'bottom');
          let L, T;
          if (side === 'right') { L = b.x + b.width + pad + 18; T = b.y; }
          else if (side === 'left') { L = b.x - pad - 18 - nw; T = b.y; }
          else if (side === 'top') { L = b.x; T = b.y - pad - 14 - nh; }
          else { L = b.x; T = b.y + b.height + pad + 14; }
          n.style.left = Math.max(16, Math.min(W - nw - 16, L)) + 'px'; n.style.top = Math.max(16, Math.min(H - nh - 16, T)) + 'px';
        }
        requestAnimationFrame(() => { r.classList.add('pf-show'); if (n) n.classList.add('pf-show'); });
      }, [b, note, opts]);
      await page.waitForTimeout(opts.hold || 2200);
    },
    async clear() { await page.evaluate(() => document.querySelectorAll('.pf-ring,.pf-note').forEach(e => { e.classList.remove('pf-show'); setTimeout(() => e.remove(), 400); })); await page.waitForTimeout(450); },
    async scroll(dy, steps = 12) { for (let i = 0; i < steps; i++) { await page.mouse.wheel(0, dy / steps); await page.waitForTimeout(40); } await page.waitForTimeout(400); },
    async stop(holdEnd = 600) {
      await R.nudge(); await page.waitForTimeout(holdEnd); await R.nudge(); await page.waitForTimeout(120);
      await cdp.send('Page.stopScreencast').catch(() => {}); recording = false; await browser.close();
      /* concat list with real durations; last frame held 0.1s */
      const list = frames.map((f, i) => `file '${f.file}'\nduration ${Math.max(0.001, ((frames[i + 1] ? frames[i + 1].t : f.t + 0.1) - f.t)).toFixed(4)}`).join('\n') + `\nfile '${frames[frames.length - 1].file}'\n`;
      fs.writeFileSync(`${dir}/list.txt`, list);
      const out = `/home/claude/video2/raw/${name}.mp4`, tmp = out.replace('.mp4', '.tmp.mp4');
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', `${dir}/list.txt`, '-vf', 'scale=1920:1080:flags=lanczos,fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-r', '30', tmp]);
      fs.renameSync(tmp, out);
      return { frames: frames.length, secs: frames.length ? (frames[frames.length - 1].t - frames[0].t).toFixed(1) : 0 };
    },
  };
  return R;
}
module.exports = { start };
