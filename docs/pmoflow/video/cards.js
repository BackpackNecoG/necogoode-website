const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const OUT = '/home/claude/video2/cards';
const css = `*{margin:0;box-sizing:border-box}html,body{width:1920px;height:1080px;font-family:Inter,'Inter Display',sans-serif;-webkit-font-smoothing:antialiased;color:#fff}
.stage{position:absolute;inset:0;background:radial-gradient(1200px 700px at 78% 18%,rgba(124,108,255,.30),transparent 60%),radial-gradient(900px 600px at 8% 100%,rgba(56,189,248,.13),transparent 60%),linear-gradient(160deg,#0d0e22 0%,#14123a 55%,#0b0c1d 100%)}
.wrap{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 190px}
.big{font-family:'Inter Display',Inter;font-weight:750;font-size:104px;letter-spacing:-.035em;line-height:1.04}
.mid{font-family:'Inter Display',Inter;font-weight:700;font-size:68px;letter-spacing:-.025em;line-height:1.12}
.sub{margin-top:26px;font-size:36px;color:#c9c8ff;font-weight:500;line-height:1.35;max-width:1350px}
.red{color:#ff8f8f}.acc{color:#b4a9ff}
.num{font:700 30px Inter;color:#a99dff;letter-spacing:.12em;text-transform:uppercase;margin-bottom:18px}
.brand{position:absolute;right:64px;bottom:36px;font:600 24px Inter;color:rgba(255,255,255,.6);display:flex;gap:12px;align-items:center}.brand i{width:28px;height:28px;border-radius:8px;background:#6d5dfc}
.cast{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;margin-top:46px}
.p{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:30px}
.av{width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 28px Inter;margin-bottom:18px}
.p h3{font:700 30px Inter}.p .r{font:600 18px Inter;color:#a99dff;text-transform:uppercase;letter-spacing:.06em;margin:6px 0 14px}.p p{font-size:23px;line-height:1.4;color:#dcdbff}
.fine{position:absolute;left:190px;bottom:40px;font-size:20px;color:rgba(255,255,255,.45)}
.btn{margin-top:46px;display:inline-flex;gap:18px;align-items:center;background:#6d5dfc;border-radius:22px;padding:24px 40px;font:700 48px Inter;width:fit-content;box-shadow:0 20px 60px rgba(109,93,252,.5)}
.out{margin-top:30px;display:flex;gap:40px;font-size:30px;color:#dcdbff}.out span::before{content:'✓ ';color:#6ee7a8;font-weight:700}`;
const BR = '<div class="brand"><i></i>PMOFlow</div>';
const page = b => `<html><head><style>${css}</style></head><body><div class="stage"></div>${b}${BR}</body></html>`;
const cards = {
  'hook-1': `<div class="wrap"><div class="big">The process changed<br>on Monday.</div></div>`,
  'hook-2': `<div class="wrap"><div class="big">The process changed<br>on Monday.</div><div class="mid" style="margin-top:34px;color:#c9c8ff">AP found out on Friday.</div></div>`,
  'hook-3': `<div class="wrap"><div class="big">The process changed<br>on Monday.</div><div class="mid" style="margin-top:34px;color:#c9c8ff">AP found out on Friday. <span class="red">From a vendor.</span></div></div>`,
  'hook-4': `<div class="wrap"><div class="mid">Most PMO tools track <span style="color:#8f8dbb">tasks</span>.</div><div class="mid" style="margin-top:14px">PMOFlow tracks <span class="acc">the change itself</span>,<br>from the procedure to go-live.</div></div>`,
  'cast': `<div class="wrap"><div class="num">Meet the Northwind team</div><div class="mid">One change. Four people who need it to go right.</div><div class="cast">
     <div class="p"><div class="av" style="background:#7c3aed">MC</div><h3>Maya Chen</h3><div class="r">Process owner</div><p>Owns the procedure. Needs the change done right.</p></div>
     <div class="p"><div class="av" style="background:#0891b2">TA</div><h3>Tom Alvarez</h3><div class="r">Project manager</div><p>Needs to know what is late, without another status meeting.</p></div>
     <div class="p"><div class="av" style="background:#db2777">RV</div><h3>Rosa Vega</h3><div class="r">Approver</div><p>Has to sign off. Does not want to read the whole procedure.</p></div>
     <div class="p"><div class="av" style="background:#ea580c">LP</div><h3>Leo Park</h3><div class="r">Builds the change</div><p>Needs to know what is blocking him, before it is late.</p></div></div></div><div class="fine">Fictional demo team and data.</div>`,
  'ch1': ['1 · Start from what is true', 'Your existing procedure is the source.', 'PMOFlow builds on what the team already does. Nothing is invented.'],
  'ch2': ['2 · Change it', 'See exactly what changes, and the ripple.', 'Every difference, every person and every project it touches.'],
  'ch3': ['3 · No boxes to tick', 'The plan writes itself.', 'Owners, dates and what is left before launch come from the change.'],
  'ch4': ['4 · Everyone sees their part', 'Nobody chases anybody.', 'Each person sees what they owe, with only the detail they need.'],
  'ch5': ['5 · Tested before anyone signs', 'Tests write themselves.', 'From your rules and your real data, edge cases included.'],
  'ch6': ['6 · It watches the work', 'Problems find you, not the other way round.', 'What is blocking, who acts next, and a history nobody can rewrite.'],
  'ch7': ['7 · AI you can trust', 'AI that sticks to the facts.', 'It writes only from what is in PMOFlow, and tells you so.'],
  'ch8': ['8 · Your tools, or ours', 'Already on Jira or Azure DevOps? Keep it.', 'Or start fresh with us. PMOFlow does the heavy lifting either way.'],
  'cta': `<div class="wrap"><div class="mid">No surprises at go-live.<br>No chasing sign-offs. No guessing where it stands.</div><div class="out"><span>From a Word doc</span><span>to an approved, tested launch</span><span>in one place</span></div><div class="btn">Try the live demo &nbsp;→&nbsp; necogoode.com/pmoflow</div><div class="sub" style="font-size:28px;margin-top:22px">No sign-up. Your own private sandbox with fictional sample data.</div></div>`,
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const [k, v] of Object.entries(cards)) {
    const html = Array.isArray(v) ? `<div class="wrap"><div class="num">${v[0]}</div><div class="big" style="font-size:92px">${v[1]}</div><div class="sub">${v[2]}</div></div>` : v;
    await p.setContent(page(html)); await p.waitForTimeout(120); await p.screenshot({ path: `${OUT}/${k}.png` });
  }
  await b.close(); console.log('cards ok');
})();
