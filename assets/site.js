// flat label colours; reflectance and permittivity sit on the material tiles, written by tools/build.py
const INK = { brick: '#b22222', glass: '#00e5e5', steel: '#ffa500', tiles: '#c0392b', limestone: '#ffee00', plaster: '#ffd700', concrete: '#b04fc4', wood: '#c98a4b', cobblestone: '#ff8c00', slate: '#5b7bff', asphalt: '#a9a9a9', plastic: '#ff6fb5', gravel: '#8f6bd1', unknown: '#c4c4c4' };
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const city = $('.city'), out = $('#readout'), hello = out.innerHTML;
let mode = 'photo', held = null;

const M = Object.fromEntries($$('.tiles button').map(b => [b.dataset.m, b.dataset]));
$$('.b', city).forEach(b => {
  const m = b.dataset.m;
  b.style.setProperty('--mc', INK[m]);
  if (M[m].rho) b.style.setProperty('--scan', `url(#scan-${m})`);
});

const FROM = { proxy: 'Measured on similar materials.', estimate: 'An engineering estimate, with no samples behind it.' };
function describe(m, place) {
  const { rho, src, e } = M[m], b = document.createElement('b');
  b.textContent = m[0].toUpperCase() + m.slice(1) + '. ';
  let t = place && !place.startsWith('Letter') ? place + '. ' : '';
  if (!rho) t += 'No reflectance value, so a LiDAR scan leaves it blank.';
  else {
    t += `Reflects about ${Math.round(rho * 100)}% of LiDAR light at 904 nm. `;
    if (mode === 'lidar') t += FROM[src] || `Average of ${src} measured samples.`;
    else if (e) t += e === 'metal' ? 'A conductor.' : `Permittivity ${e} at 3.5 GHz.`;
  }
  out.replaceChildren(b, t);
}
const idle = () => {
  if (held) return describe(held);
  if (mode === 'photo') out.innerHTML = hello;
  else out.textContent = mode === 'material' ? 'One flat colour per class, close to the label masks in UR-MAT. Point at a surface.' : 'Bigger, redder dots mean a stronger echo. Dry surfaces at 904 nm, with no angle or distance effects.';
};
city.addEventListener('pointerover', e => { const b = e.target.closest('.b'); b ? describe(b.dataset.m, b.dataset.p) : idle(); });
city.addEventListener('pointerleave', idle);

$$('.modes button').forEach(b => b.addEventListener('click', () => {
  mode = b.dataset.mode; hold(null);
  city.classList.toggle('material', mode === 'material'); city.classList.toggle('lidar', mode === 'lidar');
  $$('.modes button').forEach(x => x.setAttribute('aria-pressed', x === b)); idle();
}));
function hold(m) {
  held = m;
  $$('.b', city).forEach(b => b.classList.toggle('dim', !!m && b.dataset.m !== m));
  $$('.tiles button').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m));
}
$$('.tiles button').forEach(b => b.addEventListener('click', () => {
  hold(held === b.dataset.m ? null : b.dataset.m); idle();
  if (!held) return;
  const first = $(`.b[data-m="${held}"]`, city), sc = $('.scroller');
  scrollTo({ top: 0 });
  if (first) sc.scrollLeft += first.getBoundingClientRect().left - innerWidth / 3;
}));
addEventListener('keydown', e => { if (e.key === 'Escape' && held) { hold(null); idle(); } });

// tabs follow the address (#papers), so each one can be linked and the Back button works
const root = document.documentElement, tabs = $$('.strip nav a'), title = document.title;
function show() {
  const v = location.hash.slice(1) || 'home', tab = tabs.find(a => a.hash === '#' + v);
  if (!tab) return; // another anchor, such as the skip link
  const moved = root.dataset.view !== v;
  root.dataset.view = v;
  tabs.forEach(a => a === tab ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  document.title = v === 'home' ? title : `${tab.textContent} | Debora Russo`;
  if (moved) { if (held) hold(null); idle(); }
  scrollTo({ top: 0, behavior: 'instant' });
}
addEventListener('hashchange', show);
tabs.forEach(a => a.addEventListener('click', () => { if (a.hash === location.hash) scrollTo({ top: 0 }); }));
show();

// a slow pan along the street; it waits while someone is pointing, scrolling or looking for a material
(() => {
  const sc = $('.scroller'), btn = $('.pan');
  let on = !matchMedia('(prefers-reduced-motion: reduce)').matches, over = false, seen = true, dir = 1, x = 0, last = 0;
  const label = () => { btn.textContent = on ? 'Pause' : 'Play'; btn.setAttribute('aria-label', on ? 'Pause the moving street' : 'Move along the street'); };
  const stop = () => { if (on) { on = false; label(); } };
  btn.hidden = false; label();
  btn.addEventListener('click', () => { on = !on; label(); });
  sc.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') over = true; });
  sc.addEventListener('pointerleave', () => { over = false; });
  sc.addEventListener('touchstart', stop, { passive: true });
  sc.addEventListener('wheel', e => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) stop(); }, { passive: true });
  sc.addEventListener('keydown', stop);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(sc);
  requestAnimationFrame(function step(t) {
    const dt = Math.min(50, t - last); last = t;
    if (on && !over && seen && !held) {
      const end = sc.scrollWidth - sc.clientWidth;
      if (Math.abs(sc.scrollLeft - x) > 2) x = sc.scrollLeft; // moved by hand or by a material tile
      x += dir * dt * .028;
      if (x >= end) { x = end; dir = -1; } else if (x <= 0) { x = 0; dir = 1; }
      sc.scrollLeft = x;
    }
    requestAnimationFrame(step);
  });
})();

// the sun and the buses look at the pointer
const pupils = $$('.pu', city);
addEventListener('pointermove', e => {
  if (scrollY > innerHeight || e.pointerType === 'touch' || !city.getClientRects().length) return;
  for (const p of pupils) {
    const r = p.getBoundingClientRect(), a = Math.atan2(e.clientY - r.y, e.clientX - r.x), k = p.getBBox().width * .42;
    p.style.transform = `translate(${Math.cos(a) * k}px,${Math.sin(a) * k}px)`;
  }
}, { passive: true });

$$('[data-bib]').forEach(b => b.addEventListener('click', async () => {
  const was = b.textContent;
  try { await navigator.clipboard.writeText(b.dataset.bib); b.textContent = 'Copied'; } catch { prompt('BibTeX', b.dataset.bib); }
  setTimeout(() => b.textContent = was, 1600);
}));

// Visitors by country: put the Flag Counter handle ("s05/XXXX") in data-counter. Loads on the public site only.
(() => {
  const c = document.getElementById('counter');
  if (!c || !c.dataset.counter || (location.hostname !== 'dera8.github.io' && location.search !== '?counter')) return;
  const [host, id] = c.dataset.counter.split('/'), i = new Image();
  i.alt = 'Visitors by country, with flags'; i.loading = 'lazy';
  i.src = `https://${host}.flagcounter.com/count2/${id}/bg_FFFFFF/txt_111111/border_FFFFFF/columns_3/maxflags_12/viewers_3/labels_0/pageviews_0/flags_0/percent_0/`;
  c.replaceChildren(i);
})();
