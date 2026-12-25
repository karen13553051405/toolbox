'use strict';
const MAX = 10, LABEL = { etsy: 'Etsy', amazon: 'Amazon', shopify: 'Shopify', ebay: 'eBay', instagram: 'Instagram' };
let files = [], urls = [], busy = false;
const drop = $('drop'), input = $('file');
const isHeic = f => /\.(heic|heif)$/i.test(f.name) || /hei[cf]/i.test(f.type);
const sets = () => [...document.querySelectorAll('#mk input:checked')].map(x => x.value);
const ready = () => { $('run').disabled = busy || !files.length || !sets().length; };
function clear() { urls.forEach(u => URL.revokeObjectURL(u)); urls = []; $('res').textContent = ''; $('warns').textContent = ''; }
function add(list) {
  if (busy) return;
  const all = [...list], heic = all.some(isHeic); files = all.filter(f => f.type.startsWith('image/') && !isHeic(f)); clear();
  $('status').textContent = t('selected', files.length) + (files.length > MAX ? ' ' + t('limit') : '');
  if (heic) $('warns').textContent = t('heic');
  ready();
}
drop.onclick = () => input.click();
drop.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } };
drop.ondragover = e => { e.preventDefault(); drop.classList.add('over'); };
drop.ondragleave = () => drop.classList.remove('over');
drop.ondrop = e => { e.preventDefault(); drop.classList.remove('over'); add(e.dataTransfer.files); };
input.onchange = () => { add(input.files); input.value = ''; };
$('mk').onchange = ready;
function open(f) {
  return new Promise((res, rej) => { const u = URL.createObjectURL(f), i = new Image(); i.onload = () => res({ s: i, w: i.naturalWidth, h: i.naturalHeight, done: () => URL.revokeObjectURL(u) }); i.onerror = () => { URL.revokeObjectURL(u); rej(new Error('unreadable')); }; i.src = u; });
}
function spec(k, w, h) {
  if (k === 'etsy') return { W: 2000, H: 2000, max: 1e6 };
  if (k === 'amazon') return { W: 2000, H: 2000 };
  if (k === 'shopify') return { W: 2048, H: 2048 };
  if (k === 'instagram') return { W: 1080, H: 1350 };
  const r = 1600 / Math.max(w, h); return { W: Math.max(1, Math.round(w * r)), H: Math.max(1, Math.round(h * r)), exact: true };
}
const toBlob = (c, q) => new Promise((r, j) => c.toBlob(b => b ? r(b) : j(new Error('encode')), 'image/jpeg', q));
async function make(p, k, mode) {
  const s = spec(k, p.w, p.h), c = document.createElement('canvas'); c.width = s.W; c.height = s.H;
  const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, s.W, s.H); x.imageSmoothingQuality = 'high';
  const r = mode === 'cover' ? Math.max(s.W / p.w, s.H / p.h) : Math.min(s.W / p.w, s.H / p.h), w = s.exact ? s.W : p.w * r, h = s.exact ? s.H : p.h * r;
  x.drawImage(p.s, (s.W - w) / 2, (s.H - h) / 2, w, h);
  let q = .9, b = await toBlob(c, q); while (s.max && b.size > s.max && q > .2) { q -= .08; b = await toBlob(c, q); }
  c.width = c.height = 0; return { b, W: s.W, H: s.H, up: r > 1.05 };
}
const slug = s => s.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-+|-+$/g, '');
$('run').onclick = async () => {
  const ks = sets(), mode = $('mode').value, batch = files.slice(0, MAX), base = slug($('base').value), used = new Set(), bad = [], soft = []; let n = 0;
  clear(); busy = true; ready();
  for (const [i, f] of batch.entries()) {
    $('status').textContent = t('working', i + 1, batch.length);
    let p; try {
      p = await open(f);
      const name = base ? base + '-' + String(i + 1).padStart(2, '0') : slug(f.name.replace(/\.[^.]+$/, '')) || 'photo'; let u = name, z = 2; while (used.has(u)) u = name + '-' + z++; used.add(u);
      const row = document.createElement('div'), im = document.createElement('img'), d = document.createElement('div'), nm = document.createElement('div');
      row.className = 'row'; im.alt = ''; nm.textContent = f.name; d.append(nm); row.append(im, d); let up = false;
      for (const k of ks) {
        const o = await make(p, k, mode), l = URL.createObjectURL(o.b); urls.push(l); up ||= o.up; im.src ||= l; n++;
        const a = document.createElement('a'); a.href = l; a.download = u + '-' + k + '.jpg'; a.textContent = LABEL[k]; a.title = o.W + '×' + o.H; a.setAttribute('aria-label', a.download); d.append(a);
      }
      if (up) soft.push(f.name); $('res').append(row);
    } catch { bad.push(f.name); } finally { p?.done(); }
  }
  busy = false; ready(); $('status').textContent = t('done', n);
  $('warns').textContent = [bad.length && t('skipped', bad.join(', ')), soft.length && t('soft', soft.join(', '))].filter(Boolean).join(' ');
};
