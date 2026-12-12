// Particle name. The dots live on a canvas that covers the whole intro (behind the portrait),
// and gather into a dot-matrix "EYLÜL" inside the #pfbox placeholder.
// Hover over the name: the cursor sweeps dots out, they drift across the intro and stay loose
// while the cursor is on the name; when it leaves they slowly come back. Click scatters everything.
(() => {
  const c = document.getElementById('pf'), box = document.getElementById('pfbox');
  if (!c || !box) return;
  const host = c.parentElement;
  const x = c.getContext('2d');
  const rm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const WORD = 'EYLÜL';
  let W, H, D, P = [], T = [], step, r, mx = -1e4, my = -1e4, vis = true, inZone = false;
  let gatherAt = 0, gatherDur = 700, scatterUntil = -1, kMul = 1;
  const noise = (a, b, t) => Math.sin(a * .004 + t * .00013) * Math.cos(b * .005 - t * .0001) + Math.sin((a + b) * .002 + t * .00007);

  // hand-drawn 5x7 dot-matrix glyphs (+2 rows for the umlaut); each cell = 2x2 dots
  const G = {
    E: ['00000','00000','11111','10000','10000','11110','10000','10000','11111'],
    Y: ['00000','00000','10001','10001','01010','00100','00100','00100','00100'],
    L: ['00000','00000','10000','10000','10000','10000','10000','10000','11111'],
    'Ü': ['01010','00000','10001','10001','10001','10001','10001','10001','01110'],
  };
  function targets() {
    const cb = c.getBoundingClientRect(), bb = box.getBoundingClientRect();
    const ox = bb.left - cb.left, oy = bb.top - cb.top, bw = bb.width, bh = bb.height;
    const S = 2, cols = (WORD.length * 6 - 1) * S, rows = 9 * S;
    step = Math.min(bw * .96 / cols, bh * .9 / rows);
    r = Math.max(1, step * .34);
    const y0 = oy + (bh - rows * step) / 2, out = [];
    [...WORD].forEach((ch, li) => {
      const g = G[ch]; if (!g) return;
      g.forEach((row, ry) => [...row].forEach((v, rx) => {
        if (v !== '1') return;
        for (let sy = 0; sy < S; sy++) for (let sx = 0; sx < S; sx++)
          out.push({ x: ox + ((li * 6 + rx) * S + sx + .5) * step, y: y0 + (ry * S + sy + .5) * step });
      }));
    });
    return out;
  }

  function size() {
    D = Math.min(devicePixelRatio || 1, 2);
    W = Math.max(1, Math.round(c.clientWidth)); H = Math.max(1, Math.round(c.clientHeight));
    c.width = W * D; c.height = H * D; x.setTransform(D, 0, 0, D, 0, 0);
    T = targets();
    const n = Math.round(T.length * 1.15);
    while (P.length < n) P.push({ x: Math.random() * W, y: Math.random() * H, vx: 0, vy: 0 });
    P.length = n;
    const idx = P.map((_, i) => i).sort(() => Math.random() - .5);
    P.forEach(p => p.t = null);
    T.forEach((t, i) => P[idx[i]].t = t);
  }

  const t0 = performance.now();
  function draw(now) {
    const t = now - t0;
    let pull = 0;
    if (t >= scatterUntil) pull = Math.min(1, Math.max(0, (t - gatherAt) / gatherDur));
    if (rm) pull = 1;
    x.clearRect(0, 0, W, H); x.fillStyle = '#fff';
    for (const p of P) {
      if (rm) { if (p.t) { p.x = p.t.x; p.y = p.t.y; } }
      else if (p.t && pull > 0 && !p.free) {
        const k = (.04 + .14 * pull * pull) * kMul;
        p.vx = (p.vx + (p.t.x - p.x) * k) * .72; p.vy = (p.vy + (p.t.y - p.y) * k) * .72;
        p.x += p.vx; p.y += p.vy;
      } else {
        // loose: drift gently with the current, no wrapping or bouncing for name dots
        const a = noise(p.x, p.y, t) * Math.PI;
        p.vx = p.vx * .965 + Math.cos(a) * .02; p.vy = p.vy * .965 + Math.sin(a) * .02;
        p.x += p.vx; p.y += p.vy;
        if (!p.t) { if (p.x < -20) p.x = W + 20; if (p.x > W + 20) p.x = -20; if (p.y < -20) p.y = H + 20; if (p.y > H + 20) p.y = -20; }
      }
      if (!rm && inZone) {
        const dx = p.x - mx, dy = p.y - my, d2 = dx * dx + dy * dy;
        if (d2 < 3600) { const dd = Math.sqrt(d2) + .01, k = (60 - dd) * .35 / dd; p.x += dx * k; p.y += dy * k;
          const f = 1.6 + 2.6 * Math.random(); p.vx += dx / dd * f; p.vy += dy / dd * f; p.free = true; }
      }
      const sz = p.t ? r * (0.75 + .25 * pull) : r * .75;
      x.globalAlpha = (!p.t && pull > .5) ? Math.max(0, 1 - (pull - .5) * 1.4) : 1;
      x.beginPath(); x.arc(p.x, p.y, sz, 0, 7); x.fill();
    }
    x.globalAlpha = 1;
    if (!rm && vis) requestAnimationFrame(draw);
  }

  function regather(dur) {
    const t = performance.now() - t0;
    P.forEach(p => p.free = false);
    scatterUntil = Math.max(scatterUntil, t); gatherAt = Math.max(gatherAt, scatterUntil); gatherDur = dur; kMul = .55;
  }
  new IntersectionObserver(e => { const v = e[0].isIntersecting; if (v && !vis) { vis = true; requestAnimationFrame(draw); } else vis = v; }).observe(c);
  addEventListener('pointermove', e => {
    const cb = c.getBoundingClientRect(), bb = box.getBoundingClientRect();
    mx = e.clientX - cb.left; my = e.clientY - cb.top;
    const z = e.clientX > bb.left - 30 && e.clientX < bb.right + 30 && e.clientY > bb.top - 30 && e.clientY < bb.bottom + 30;
    if (inZone && !z) regather(1600);
    inZone = z;
  }, { passive: true });
  document.addEventListener('pointerleave', () => { if (inZone) regather(1600); inZone = false; mx = my = -1e4; });
  box.addEventListener('click', e => {
    if (rm) return;
    const cb = c.getBoundingClientRect(), cx = e.clientX - cb.left, cy = e.clientY - cb.top, t = performance.now() - t0;
    for (const p of P) { const dx = p.x - cx, dy = p.y - cy, d = Math.sqrt(dx * dx + dy * dy) + 1, f = 5 + 9 * Math.random();
      p.vx += dx / d * f + (Math.random() - .5) * 2; p.vy += dy / d * f + (Math.random() - .5) * 2; }
    scatterUntil = t + 2200; gatherAt = scatterUntil; gatherDur = 1600; kMul = .55;
  });
  let rt; const re = () => { clearTimeout(rt); rt = setTimeout(size, 150); };
  addEventListener('resize', re); if (window.ResizeObserver) new ResizeObserver(re).observe(host);
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => { size(); requestAnimationFrame(draw); });
})();
