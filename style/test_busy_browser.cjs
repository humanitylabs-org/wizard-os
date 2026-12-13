/* Real-browser check for the busy state (style/ui.css + style/busy.js, wizard-ux#2879), at phone size (412 px).
 * 1. Tap: in the same tap the button is disabled, aria-busy, shows "Importing…" and a spinning ring in its own text
 *    colour; it is not faded like a plain disabled button and keeps its width.
 * 2. A second tap while it works does not start the work again.
 * 3. It fails: the button comes back with its own text and the message shows under it; the next tap clears it.
 * 4. A plain button and an icon button with aria-busy="true" (no helper) get the same ring.
 * Requires: PLAYWRIGHT_PATH / QA_PLAYWRIGHT (or a resolvable `playwright`). Optional: STYLE_ROOT, QA_SHOTS. */
'use strict';
const fs = require('node:fs'), path = require('node:path'), http = require('node:http');
const pw = require('../tools/acceptance/router/qa-playwright.cjs');
const root = process.env.STYLE_ROOT || __dirname;
const shots = process.env.QA_SHOTS ? path.resolve(process.env.QA_SHOTS) : '';
if (shots) fs.mkdirSync(shots, { recursive: true });
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
const page = `<!doctype html><html data-skin="nebula"><meta charset=utf-8><meta name=viewport content="width=device-width">
<link rel=stylesheet href="/tokens.css"><link rel=stylesheet href="/ui.css"><body style="margin:0">
<main class="wz-scroll" style="padding:16px"><section class="wz-card"><h2 style="margin-top:0">Connect X</h2>
<div class="wz-actions"><button class="wz-button" id="go" type="button">Import follows</button>
<button class="wz-button secondary" id="plain" type="button">See your feed</button>
<button class="wz-icon-button" id="icon" type="button" aria-label="Refresh"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div>
</section></main><script src="/busy.js"></script>`;

function serve() {
  return new Promise(res => {
    const s = http.createServer((req, rsp) => {
      const u = new URL(req.url, 'http://x');
      if (u.pathname === '/') { rsp.writeHead(200, { 'content-type': 'text/html' }); return rsp.end(page); }
      const f = path.join(root, path.basename(u.pathname));
      if (!fs.existsSync(f)) { rsp.writeHead(404); return rsp.end(); }
      rsp.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'text/plain', 'cache-control': 'no-store' }); rsp.end(fs.readFileSync(f));
    }).listen(0, '127.0.0.1', () => res(s));
  });
}

const fails = [];
const check = (name, ok, detail) => { if (ok) console.log('ok  ', name); else { console.log('FAIL', name, detail === undefined ? '' : JSON.stringify(detail)); fails.push(name); } };

function wireWork() {
  // The box: each tap's work waits until the test answers it.
  window.calls = 0; window.answer = null;
  const go = document.getElementById('go');
  go.addEventListener('click', () => {
    window.WzBusy.run(go, () => { window.calls++; return new Promise((ok, no) => { window.answer = { ok, no }; }); }, { label: 'Importing…' });
    window.sameTap = { busy: go.getAttribute('aria-busy'), disabled: go.disabled, text: go.textContent };
  });
}
function look(id) {
  const b = document.getElementById(id), cs = getComputedStyle(b), ring = getComputedStyle(b, '::before');
  return { busy: b.getAttribute('aria-busy'), disabled: b.disabled, text: b.textContent.trim(), width: b.getBoundingClientRect().width,
    opacity: cs.opacity, color: cs.color, ringContent: ring.content, ringColor: ring.borderTopColor, ringRight: ring.borderRightColor,
    ringAnim: ring.animationName, ringW: ring.width, svg: b.querySelector('svg') ? getComputedStyle(b.querySelector('svg')).display : null };
}

(async () => {
  const server = await serve();
  const base = `http://127.0.0.1:${server.address().port}/`;
  const browser = await pw.chromium.launch();
  try {
    const ctx = await browser.newContext({ viewport: { width: 412, height: 600 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 });
    const p = await ctx.newPage();
    await p.goto(base);
    await p.evaluate(wireWork);
    const before = await p.evaluate(look, 'go');
    if (shots) await p.screenshot({ path: path.join(shots, 'before.png') });
    await p.tap('#go');
    const tap = await p.evaluate(() => window.sameTap);
    check('same tap: busy, disabled, short label', tap.busy === 'true' && tap.disabled === true && tap.text === 'Importing…', tap);
    const busy = await p.evaluate(look, 'go');
    check('spinner ring in the button text colour, open on one side, spinning', busy.ringContent === '""' && busy.ringColor === busy.color && busy.ringRight === 'rgba(0, 0, 0, 0)' && busy.ringAnim === 'wz-busy-spin', busy);
    check('not faded like a plain disabled button', Number(busy.opacity) >= 0.8, busy.opacity);
    check('keeps its width', busy.width >= before.width - 0.5, [before.width, busy.width]);
    if (shots) await p.screenshot({ path: path.join(shots, 'after.png') });
    await p.locator('#go').dispatchEvent('click');
    await p.tap('#go', { force: true }).catch(() => {});
    check('double tap ignored', await p.evaluate(() => window.calls) === 1, await p.evaluate(() => window.calls));
    await p.evaluate(() => window.answer.no(new Error('X did not answer. Try again in a minute.')));
    await p.waitForFunction(() => !document.getElementById('go').hasAttribute('aria-busy'));
    const back = await p.evaluate(look, 'go');
    const err = await p.evaluate(() => { const e = document.querySelector('#go + .wz-busy-error'); return e && { text: e.textContent, role: e.getAttribute('role'), shown: !e.hidden && e.getBoundingClientRect().height > 0, color: getComputedStyle(e).color }; });
    check('fails: button back with its own text, enabled, no ring', back.text === 'Import follows' && back.disabled === false && back.ringContent === 'none', back);
    check('fails: message shown under the button', err && err.text === 'X did not answer. Try again in a minute.' && err.role === 'alert' && err.shown, err);
    if (shots) await p.screenshot({ path: path.join(shots, 'error.png') });
    await p.tap('#go');
    check('next tap clears the message', await p.evaluate(() => document.querySelector('.wz-busy-error').hidden && document.querySelector('.wz-busy-error').textContent === ''));
    await p.evaluate(() => window.answer.ok('done'));
    await p.waitForFunction(() => !document.getElementById('go').hasAttribute('aria-busy'));
    check('success: button back as it was', (await p.evaluate(look, 'go')).text === 'Import follows');
    // Pattern without the helper: aria-busy alone gives the same ring; an icon button swaps its icon for it.
    await p.evaluate(() => { for (const id of ['plain', 'icon']) document.getElementById(id).setAttribute('aria-busy', 'true'); });
    const plain = await p.evaluate(look, 'plain'), icon = await p.evaluate(look, 'icon');
    check('aria-busy alone draws the ring', plain.ringAnim === 'wz-busy-spin' && plain.ringColor === plain.color, plain);
    check('icon button shows the ring instead of its icon', icon.ringAnim === 'wz-busy-spin' && icon.svg === 'none', icon);
  } finally { await browser.close(); server.close(); }
  if (fails.length) { console.log(`${fails.length} failed`); process.exit(1); }
  console.log('busy browser: all checks passed');
})().catch(e => { console.error(e); process.exit(1); });
