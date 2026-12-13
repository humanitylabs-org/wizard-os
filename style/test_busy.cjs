/* Busy state for a button that starts work (style/busy.js, wizard-ux#2879): at once, ignores double taps, restores,
 * shows the error on failure and clears it on the next try. A tiny fake DOM is enough: the helper only touches the
 * button, its children and the element right after it. */
const assert = require('node:assert/strict');
const B = require('./busy.js');

function fakeDoc() {
  const doc = {
    createElement(tag) {
      const el = {
        tagName: tag.toUpperCase(), ownerDocument: doc, parentNode: null, childNodes: [], attrs: {}, style: { minWidth: '' },
        className: '', hidden: false, textContent: '',
        classList: { contains: c => el.className.split(/\s+/).includes(c) },
        setAttribute(k, v) { el.attrs[k] = String(v); }, getAttribute(k) { return k in el.attrs ? el.attrs[k] : null; },
        removeAttribute(k) { delete el.attrs[k]; },
        replaceChildren(...kids) { el.childNodes = kids; },
        getBoundingClientRect: () => ({ width: 120 }),
        get nextElementSibling() { const s = el.parentNode && el.parentNode.kids; return s ? s[s.indexOf(el) + 1] || null : null; },
      };
      if (tag === 'button') el.disabled = false;
      return el;
    },
  };
  return doc;
}
function setup() {
  const doc = fakeDoc();
  const parent = { kids: [], insertBefore(n, ref) { n.parentNode = parent; const i = ref ? parent.kids.indexOf(ref) : -1; parent.kids.splice(i < 0 ? parent.kids.length : i, 0, n); } };
  const button = doc.createElement('button');
  const icon = { nodeType: 1, name: 'icon' }, text = { nodeType: 3, data: 'Import' };
  button.childNodes = [icon, text];
  parent.insertBefore(button, null);
  return { doc, parent, button, icon, text };
}
const deferred = () => { let resolve, reject; const p = new Promise((a, b) => { resolve = a; reject = b; }); return { p, resolve, reject }; };

(async () => {
  // At once (before the work answers): disabled, aria-busy, the short label, width kept; second tap ignored.
  {
    const { button, icon, text } = setup();
    const d = deferred(); let calls = 0;
    const first = B.run(button, () => { calls++; return d.p; }, { label: 'Importing…' });
    assert.equal(button.disabled, true);
    assert.equal(button.getAttribute('aria-busy'), 'true');
    assert.equal(button.childNodes.length, 1);
    assert.equal(button.childNodes[0].textContent, 'Importing…');
    assert.equal(button.childNodes[0].className, 'wz-busy-label');
    assert.equal(button.style.minWidth, '120px');
    assert.equal(B.isBusy(button), true);
    const second = B.run(button, () => { calls++; return 'again'; }, { label: 'Importing…' });
    assert.equal(second, first, 'a tap while busy hands back the same run');
    assert.equal(calls, 1, 'a double tap never starts the work twice');
    d.resolve(42);
    assert.equal(await first, 42);
    assert.equal(button.disabled, false);
    assert.equal(button.getAttribute('aria-busy'), null);
    assert.deepEqual(button.childNodes, [icon, text], 'the same child nodes come back (listeners intact)');
    assert.equal(button.style.minWidth, '');
    assert.equal(B.isBusy(button), false);
  }
  // A button that was already disabled stays disabled afterwards; no label keeps the text and only adds the spinner.
  {
    const { button, icon, text } = setup();
    button.disabled = true;
    const p = B.run(button, () => 'ok');
    assert.deepEqual(button.childNodes, [icon, text]);
    assert.equal(button.getAttribute('aria-busy'), 'true');
    assert.equal(await p, 'ok');
    assert.equal(button.disabled, true);
  }
  // Failure: the button comes back and the message shows right under it (role=alert); the next try clears it.
  {
    const { button, parent, icon, text } = setup();
    let told = null;
    const r = await B.run(button, async () => { throw new Error('Instagram did not answer.'); }, { label: 'Importing…', onError: e => { told = e.message; } });
    assert.equal(r, undefined);
    assert.equal(told, 'Instagram did not answer.');
    assert.equal(button.disabled, false);
    assert.deepEqual(button.childNodes, [icon, text]);
    const slot = parent.kids[1];
    assert.equal(slot.className, 'wz-busy-error');
    assert.equal(slot.getAttribute('role'), 'alert');
    assert.equal(slot.textContent, 'Instagram did not answer.');
    assert.equal(slot.hidden, false);
    // Sync throw, empty message: plain fallback; the same slot is reused (no second one).
    await B.run(button, () => { throw new Error(''); });
    assert.equal(parent.kids.length, 2);
    assert.equal(slot.textContent, 'That did not work. Try again.');
    // Next try clears it at once.
    const d = deferred();
    const p = B.run(button, () => d.p);
    assert.equal(slot.textContent, ''); assert.equal(slot.hidden, true);
    d.resolve(); await p;
  }
  // An app-owned error element (opts.error) is used instead of a new one.
  {
    const { button, parent, doc } = setup();
    const mine = doc.createElement('p');
    await B.run(button, () => Promise.reject('Name not found'), { error: mine });
    assert.equal(mine.textContent, 'Name not found');
    assert.equal(parent.kids.length, 1);
  }
  // A link styled as a button (no disabled property) gets aria-disabled and has it removed after.
  {
    const { doc, parent } = setup();
    const a = doc.createElement('a'); parent.insertBefore(a, null);
    const d = deferred();
    const p = B.run(a, () => d.p);
    assert.equal(a.getAttribute('aria-disabled'), 'true');
    d.resolve(); await p;
    assert.equal(a.getAttribute('aria-disabled'), null);
  }
  assert.equal(B.message({ message: '  ' }), 'That did not work. Try again.');
  console.log('busy.js: all checks passed');
})().catch(e => { console.error(e); process.exit(1); });
