/* Each act is recorded in its own sandbox and process: node acts.js <act> */
const { start } = require('./rec.js'); const fs = require('fs');
const act = process.argv[2];
const SOP = fs.readFileSync('/home/claude/pmoflow-video-src/tests/pmoflow/fixtures/r15-vendor-sop.txt', 'utf8').trim();
const IP = { source: 31, change: 32, plan: 33, persona: 34, tests: 35, watch: 36, ai: 37, tools: 38 };
const ACTS = {
  /* Act 1: it starts from the source */
  async source(R) {
    const p = R.page;
    await R.go('/import'); await R.rec();
    await R.ring('textarea', '<span class="who">Maya Chen · process owner</span>Starts with the procedure the team <b>already follows</b>, straight from Word.', { side: 'right', hold: 2400 });
    await R.clear();
    await R.click('textarea', { after: 300 }); await p.locator('textarea').first().fill(SOP); await R.wait(900);
    await R.click(p.getByRole('button', { name: /Turn into a process/ }), { after: 3200 });
    await R.ring(p.getByText(/We found \d+ steps/).first(), 'PMOFlow reads it into steps, <b>who does each one</b>, choices and systems. Only from what is written.', { side: 'left', hold: 3200 });
    await R.clear();
    await R.ring(p.getByText('Who: Purchasing').first(), 'Every step is checked by a person <b>before anything is saved</b>.', { side: 'left', hold: 2600 });
    return R.stop(500);
  },
  /* Act 2: the change, and the ripple */
  async change(R) {
    const p = R.page;
    await R.go('/process/vendor-onboarding'); await R.rec(); await R.wait(500);
    await R.click(p.getByText('What changed', { exact: true }).first(), { after: 1600 });
    await R.ring(p.getByText(/^was: /).first().locator('..'), 'Maya marks how the step should work. <b>Every difference</b> is tracked: was → now.', { side: 'right', hold: 3000 });
    await R.clear();
    await R.ring(p.getByText('NEW', { exact: true }).first(), 'New steps stand out, so <b>nobody is surprised</b> at go-live.', { side: 'right', hold: 2200, pad: 6 });
    await R.clear();
    await R.click(p.getByText(/More$/).first(), { after: 700 });
    await R.click(p.locator('[data-mode="impact"]').first(), { after: 2200 });
    await R.ring(p.getByText(/projects with open work/).first().locator('..'), 'Before anything changes, see the <b>ripple</b>: shared information, other projects, conflicts.', { side: 'bottom', hold: 3200 });
    return R.stop(400);
  },
  /* Act 3: the plan is worked out, not typed in */
  async plan(R) {
    const p = R.page;
    await R.go('/project/vendor-modernization'); await R.rec(); await R.wait(400);
    await R.scroll(820);
    await R.ring(p.getByText('Capture banking details').last().locator('../..'), 'Each changed step became <b>owned, dated work</b>, automatically. No one typed a task list.', { side: 'right', hold: 3200 });
    await R.clear();
    await R.ring(p.getByText(/Steps to launch/i).first().locator('..'), 'What is left before launch is <b>worked out for you</b>. Nobody ticks the boxes.', { side: 'left', hold: 3200 });
    return R.stop(400);
  },
  /* Act 4: everyone sees their part */
  async persona(R) {
    const p = R.page;
    await R.go('/'); await R.rec(); await R.wait(500);
    await R.ring('#persona', 'Switch to <b>Rosa Vega</b>, Head of Procurement.', { side: 'bottom', hold: 1600, pad: 4 });
    await R.clear();
    await R.click('#persona', { after: 200 }); await p.selectOption('#persona', 'rv'); await p.waitForTimeout(2200); await R.inject();
    await R.ring(p.getByText('Waiting for you').first().locator('..'), '<span class="who">Rosa Vega · approver</span>Her Home <b>already knows</b> what she owes. Nobody had to chase her.', { side: 'bottom', hold: 3000 });
    await R.clear();
    await R.click(p.getByText(/Procurement/).filter({ hasText: /pprove/ }).first(), { after: 2400 });
    await R.ring(p.getByText(/What changed in your part/i).first().locator('..'), 'She signs off on <b>her part only</b>, with exactly what changed in front of her.', { side: 'right', hold: 3400 });
    return R.stop(400);
  },
  /* Act 5: tests are written for you */
  async tests(R) {
    const p = R.page;
    await R.go('/testing/vendor-modernization'); await R.rec(); await R.wait(400);
    const add = p.getByRole('button', { name: /^Add tests$/ }).first();
    await R.ring(add, 'One press writes the test cases from <b>the rules and real sample data</b>.', { side: 'right', hold: 2000, pad: 6 });
    await R.clear();
    await R.click(add, { after: 5500 });
    await R.click(p.getByText(/See the tests for each piece of information/).first(), { after: 1200 });
    await R.scroll(420);
    await R.ring(p.getByText('999999.99', { exact: true }).first().locator('..'), 'Edge cases included: <b>just below the minimum</b>, too long, wrong type, blank.', { side: 'right', hold: 3200 });
    return R.stop(400);
  },
  /* Act 6: it watches the work move */
  async watch(R) {
    const p = R.page;
    await R.go('/project/vendor-modernization'); await R.rec(); await R.wait(400);
    await R.ring(p.locator('h1').first().locator('xpath=following-sibling::*[1]'), 'Where it stands, in one sentence. <b>Worked out live</b>, never typed in.', { side: 'bottom', hold: 2800 });
    await R.clear();
    await R.ring(p.getByText(/What.s blocking/i).first().locator('..'), 'It spots what is blocking, and <b>who has to act</b>, before the deadline slips.', { side: 'bottom', hold: 2800 });
    await R.clear();
    await R.click(p.getByText(/Blocking · planned/).first(), { after: 2600 });
    await R.ring(p.locator('h1').first().locator('..'), 'Click any problem and it <b>traces back to its source</b>: the step and the information it depends on.', { side: 'bottom', hold: 3200 });
    await R.clear();
    await R.go('/admin/history'); await R.rec(); await R.wait(300);
    await R.ring(p.getByText('History is intact').first().locator('xpath=ancestor::*[2]'), 'Every change is recorded. A <b>tamper check</b> proves nothing was rewritten.', { side: 'bottom', hold: 3000 });
    return R.stop(400);
  },
  /* Act 7: AI grounded in the facts */
  async ai(R) {
    const p = R.page;
    await R.go('/project/vendor-modernization'); await R.rec(); await R.wait(300);
    await R.click(p.getByText('Status report', { exact: true }).first(), { after: 2400 });
    await R.click(p.getByText('Last 2 weeks', { exact: true }).first(), { after: 2400 });
    await R.ring(p.getByText(/Written from the project.s facts/).first(), 'The report writes itself <b>only from the project\'s facts</b>, and says so. If it isn\'t in PMOFlow, it isn\'t in the report.', { side: 'right', hold: 3600, pad: 6 });
    await R.clear();
    await R.ring(p.getByText(/^asks$/i).first().locator('..'), 'Real asks, for real people, <b>ready to send</b>.', { side: 'left', hold: 2600 });
    return R.stop(400);
  },
  /* Act 8: keep your tools */
  async tools(R) {
    const p = R.page;
    await R.go('/connections'); await R.rec(); await R.wait(300);
    await R.ring(p.getByText(/Already using Jira or Azure DevOps\? Keep your workflow/).first(), 'Keep Jira or Azure DevOps: <b>syncs both ways</b>. Or run it all in PMOFlow.', { side: 'bottom', hold: 3200 });
    return R.stop(400);
  },
};
(async () => {
  const R = await start(act, IP[act]); await R.go('/');
  const res = await ACTS[act](R); console.log(act, JSON.stringify(res));
})().catch(e => { console.error(act, 'FAILED', e.message.split('\n')[0]); process.exit(1); });
