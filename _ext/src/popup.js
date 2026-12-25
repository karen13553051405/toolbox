'use strict';
const HID = /[\u00AD\u034F\u061C\u180E\u200B-\u200F\u2028-\u202E\u2060-\u2064\uFEFF]/g;
const LIM = [['Amazon', 75], ['eBay', 80], ['Etsy', 140]];
const IDS = ['title', 'tags', 'price', 'ship', 'cost'];
function el(tag, cls, text) { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
function titles() {
  const v = $('title').value.trim(), n = [...v].length, box = $('meters'); box.textContent = '';
  for (const [name, max] of LIM) {
    const m = el('div', 'm' + (n > max ? ' bad' : '')), bar = el('div', 'bar'), i = el('i');
    i.style.width = Math.min(100, n / max * 100) + '%'; bar.append(i);
    m.append(el('span', '', name + ' ' + max), bar, el('span', 'r', n > max ? t('over', n - max) : t('left', max - n))); box.append(m);
  }
  const h = (v.match(HID) || []).length; $('hid').hidden = !h; if (h) $('hid').firstElementChild.textContent = t('hidden', h);
}
function tags() {
  const a = $('tags').value.split(/[,，\n]/).map(x => x.trim()).filter(Boolean), out = [], seen = new Set(), dup = new Set();
  for (const x of a) { const k = x.toLowerCase(); seen.has(k) ? dup.add(x) : seen.add(k); }
  const long = a.filter(x => [...x].length > 20);
  if (a.length > 13) out.push(t('tagsMany', a.length));
  if (long.length) out.push(t('tagsLong', long.join(', ')));
  if (dup.size) out.push(t('tagsDup', [...dup].join(', ')));
  $('tagOut').className = 'note' + (out.length ? ' warn' : '');
  $('tagOut').textContent = !a.length ? '' : out.length ? out.join(' ') : t('tagsOk', a.length);
}
const usd = x => (x < 0 ? '-$' : '$') + Math.abs(x).toFixed(2);
function fee() {
  const p = +$('price').value || 0, s = +$('ship').value || 0, c = +$('cost').value || 0;
  if (!p) { $('feeOut').textContent = ''; return; }
  const r = x => Math.round((x + 1e-9) * 100) / 100, g = p + s, f = .2 + r(g * .065) + r(g * .03 + .25);
  $('feeOut').textContent = t('feeOut', usd(f), usd(g - f - c));
}
function all() { titles(); tags(); fee(); }
try { const d = JSON.parse(localStorage.getItem('draft') || '{}'); for (const i of IDS) if (d[i]) $(i).value = d[i]; } catch { /* start empty */ }
document.addEventListener('input', () => { all(); try { localStorage.setItem('draft', JSON.stringify(Object.fromEntries(IDS.map(i => [i, $(i).value])))); } catch { /* not saved */ } });
$('clean').onclick = () => { $('title').value = $('title').value.replace(HID, ''); $('title').dispatchEvent(new Event('input', { bubbles: true })); };
$('open').onclick = () => { api.tabs.create({ url: api.runtime.getURL('photos.html') }); window.close(); };
all();
