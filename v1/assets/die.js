/* v1 hero: a dot-matrix schematic of the die (RTX 5090: 170 SMs, 4 SMSPs each).
   Under the probe the dots resolve into text; the text is supplied by the page
   (the SASS lines printed in the notes and their 128-bit encodings). */
(() => {
  const host = document.querySelector('[data-die]');
  if (!host) return;
  const cv = host.querySelector('canvas');
  const ctx = cv.getContext('2d');
  const listing = JSON.parse(host.querySelector('script').textContent);
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const COLS = 96, ROWS = 60, N = COLS * ROWS, LEVELS = 7, NSM = 170;
  const PAD = 1, SM = 2, L2 = 3, IO = 4, HUB = 5;
  const INK = '#f5f5f2', ACC = '#4ee6a0';

  /* ── floorplan, in dots ─────────────────────────────────────────────── */
  const kind = new Uint8Array(N), base = new Float32Array(N), smOf = new Int16Array(N).fill(-1), quad = new Uint8Array(N);
  const put = (x, y, k, b) => { const i = y * COLS + x; kind[i] = k; base[i] = b; return i; };
  for (let x = 0; x < COLS; x += 2) { put(x, 0, PAD, .3); put(x + 1, ROWS - 1, PAD, .3); }
  for (let y = 0; y < ROWS; y += 2) { put(0, y, PAD, .3); put(COLS - 1, y + 1, PAD, .3); }
  // two banks of 17 × 5 SMs; each SM is 4 × 4 dots, one 2 × 2 block per SMSP
  for (let bank = 0; bank < 2; bank++) for (let j = 0; j < 5; j++) for (let i = 0; i < 17; i++) {
    const x0 = 6 + i * 5, y0 = (bank ? 34 : 2) + j * 5, id = bank * 85 + j * 17 + i;
    for (let dy = 0; dy < 4; dy++) for (let dx = 0; dx < 4; dx++) {
      const c = put(x0 + dx, y0 + dy, SM, .47);
      smOf[c] = id; quad[c] = (dx >> 1) + 2 * (dy >> 1);
    }
  }
  // spine between the banks: cache stripes around a hub
  for (let y = 27; y <= 32; y++) for (let x = 6; x <= 89; x++) {
    if (x >= 42 && x <= 53) { if (x > 42 && x < 53) put(x, y, HUB, .62); }
    else put(x, y, L2, (x & 1) ? .2 : .36);
  }
  // I/O down both sides
  for (let y = 2; y <= 57; y++) if ((y - 2) % 7 < 6) for (let x = 2; x <= 4; x++) { put(x, y, IO, .3); put(COLS - 1 - x, y, IO, .3); }

  /* ── per-SM motion ──────────────────────────────────────────────────── */
  let seed = 120;
  const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
  const ph = new Float32Array(NSM * 5), fq = new Float32Array(NSM * 5);
  for (let i = 0; i < NSM * 5; i++) { ph[i] = rnd() * 6.2832; fq[i] = (i % 5 ? 1.4 + rnd() * 2.4 : .25 + rnd() * .5) / 1000; }
  const act = new Float32Array(NSM), flick = new Float32Array(NSM * 4), hot = new Uint8Array(NSM * 4), gain = new Float32Array(NSM);
  for (let s = 0; s < NSM; s++) gain[s] = .8 + .4 * rnd();

  /* ── geometry ───────────────────────────────────────────────────────── */
  let p = 8, W = 0, H = 0, ox = 0, dpr = 1, sprites = [], cw = 8, chh = 16, R = 110, Rin = 80, font = '';
  let sized = '';
  function size() {
    const avail = host.clientWidth;
    if (!avail || sized === avail + '@' + devicePixelRatio) return;      // resizing the canvas clears it
    sized = avail + '@' + devicePixelRatio;
    dpr = Math.min(2, window.devicePixelRatio || 1);
    p = Math.min(11, Math.floor(avail / COLS));
    if (p < 6) { p = 6; W = avail; ox = Math.round((avail - COLS * p) / 2); }   // phones: crop to the middle of the die
    else { W = COLS * p; ox = 0; }
    H = ROWS * p;
    cv.style.width = W + 'px'; cv.style.height = H + 'px'; cv.style.aspectRatio = 'auto';
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    cw = Math.max(8, p); chh = 2 * cw;
    font = `500 ${Math.round(chh * .8 * dpr)}px "Geist Mono", ui-monospace, Menlo, monospace`;
    R = Math.max(74, Math.min(150, H * .27)); Rin = R * .7;
    sprites = [dots('245,245,242'), dots('78,230,160')];
    if (!tx) { tx = lx = W * .64; ty = ly = H * .4; }
    kick();
  }

  // one sprite per brightness level; the bright ones carry a halo
  function dots(rgb) {
    const out = [], sz = Math.ceil(p * dpr) * 2, mid = sz / 2;
    for (let L = 0; L <= LEVELS; L++) {
      const c = document.createElement('canvas'); c.width = c.height = sz;
      const g = c.getContext('2d'), r = (L ? .15 + .04 * L : .09) * p * dpr;
      if (L >= 5) {
        const halo = g.createRadialGradient(mid, mid, r * .6, mid, mid, mid);
        halo.addColorStop(0, `rgba(${rgb},${.1 * (L - 4)})`); halo.addColorStop(1, `rgba(${rgb},0)`);
        g.fillStyle = halo; g.fillRect(0, 0, sz, sz);
      }
      g.fillStyle = L ? `rgba(${rgb},${(.26 + .74 * Math.pow(L / LEVELS, 1.25)).toFixed(3)})` : `rgba(${rgb},.1)`;
      g.beginPath(); g.arc(mid, mid, r, 0, 6.2832); g.fill();
      out.push(c);
    }
    return out;
  }

  /* ── frame ──────────────────────────────────────────────────────────── */
  let lx = 0, ly = 0, tx = 0, ty = 0, hover = false, lastMove = -1e9, t0 = 0, last = 0, raf = 0, onscreen = true;
  function draw(now) {
    if (!t0) t0 = now;
    const t = now - t0, g = ctx;
    g.clearRect(0, 0, cv.width, cv.height);

    if (!still && !hover && now - lastMove > 1600) {            // nobody probing: wander
      tx = W * (.56 + .3 * Math.sin(now * .00019)); ty = H * (.5 + .27 * Math.sin(now * .00027 + 1.3));
    }
    const ease = still ? 1 : .15;
    lx += (tx - lx) * ease; ly += (ty - ly) * ease;

    const front = still ? ROWS + 9 : Math.min(1, t / 1200) * (ROWS + 9);  // first paint: scan in, top to bottom
    const sheen = still ? 52 : (t * .017) % 250 - 40;                    // a band of light crossing the die
    const wave = still ? -1 : ((t + 4300) % 6800) / 1500 * NSM;          // a launch rippling through the SMs
    for (let s = 0; s < NSM; s++) {
      let a = .16 * (.5 + .5 * Math.sin(t * fq[s * 5] + ph[s * 5])), lit = 0;
      const w = wave - s;
      if (w > 0 && w < 16) { a += .6 * (1 - w / 16); lit = w < 9 ? 1 : 0; }
      act[s] = a;
      for (let q = 1; q < 5; q++) {
        const f = fq[s * 5 + q], o = ph[s * 5 + q], spark = !still && Math.sin(t * f * .4 + o * 3.1) > .9972;  // a stray emission
        flick[s * 4 + q - 1] = still ? 0 : spark ? .55 : .06 * Math.sin(t * f + o);
        hot[s * 4 + q - 1] = lit || spark ? 1 : 0;
      }
    }

    const R2 = R * R, half = p / 2;
    let alpha = 1;
    g.globalAlpha = 1;
    for (let y = 0; y < ROWS && y <= front; y++) {
      const py = y * p + half, lead = front - y < 3 ? (3 - (front - y)) * .22 : 0;
      for (let x = 0; x < COLS; x++) {
        const px = ox + x * p + half;
        if (px < -half || px > W + half) continue;
        let a = 1;
        const dx = px - lx, dy = py - ly, d2 = dx * dx + dy * dy;
        if (d2 < R2) {                                                   // inside the probe the dots give way to text
          a = (Math.sqrt(d2) - Rin) / (R - Rin);
          if (a <= .03) continue;
          a = a * a * (3 - 2 * a);
        }
        const i = y * COLS + x, k = kind[i];
        let L = 0, set = 0;
        if (k) {
          const sd = x + y * .85 - sheen;
          let v = base[i] * (.56 + .86 * Math.exp(-sd * sd / 420)) + lead;
          if (k === SM) { const s = smOf[i], q = s * 4 + quad[i]; v = v * gain[s] + act[s] + flick[q]; set = hot[q]; }
          else if (k === L2) v += .05 * Math.sin(t * .002 + x * .7);
          L = v * LEVELS + .5 | 0;
          if (L < 1) L = 1; else if (L > LEVELS) L = LEVELS;
        }
        if (a !== alpha) g.globalAlpha = alpha = a;
        g.drawImage(sprites[set][L], Math.round((px - p) * dpr), Math.round((py - p) * dpr));
      }
    }

    // the listing under the probe
    g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle';
    const c0 = Math.floor((lx - R - ox) / cw), c1 = Math.ceil((lx + R - ox) / cw);
    const r0 = Math.max(0, Math.floor((ly - R) / chh)), r1 = Math.min(Math.ceil((ly + R) / chh), Math.floor(H / chh));
    for (let r = r0; r < r1; r++) {
      const line = listing[r % listing.length], span = line.length + 3, row = r % 4;   // asm, hex, bits, bits
      const cy = r * chh + chh / 2;
      if (cy > front * p) break;
      g.fillStyle = row ? ACC : INK;
      for (let c = Math.max(0, c0); c < c1; c++) {
        const ch = line[c % span];
        if (!ch || ch === ' ') continue;
        const cx = ox + c * cw + cw / 2, d = Math.hypot(cx - lx, cy - ly);
        if (d >= R) continue;
        let a = 1 - Math.max(0, (d - Rin) / (R - Rin));
        a = a * a * (3 - 2 * a);
        g.globalAlpha = a * (row > 1 ? .5 : 1);
        g.fillText(ch, cx * dpr, cy * dpr);
      }
    }
    // probe ring
    g.globalAlpha = Math.min(1, front / ROWS);
    g.lineWidth = dpr; g.strokeStyle = 'rgba(78,230,160,.42)';
    g.beginPath(); g.arc(lx * dpr, ly * dpr, R * dpr, 0, 6.2832);
    for (const [ax, ay] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      g.moveTo((lx + ax * (R + 5)) * dpr, (ly + ay * (R + 5)) * dpr);
      g.lineTo((lx + ax * (R + 12)) * dpr, (ly + ay * (R + 12)) * dpr);
    }
    g.stroke();
    g.globalAlpha = 1;
  }

  function loop(now) {
    raf = 0;
    if (now - last < 30) { raf = requestAnimationFrame(loop); return; }  // ~30 fps is plenty for dots
    last = now;
    draw(now);
    if (!still && onscreen && !document.hidden) raf = requestAnimationFrame(loop);
  }
  function kick() { if (!raf) raf = requestAnimationFrame(loop); }

  const aim = e => {
    const r = cv.getBoundingClientRect();
    tx = e.clientX - r.left; ty = e.clientY - r.top; hover = true; lastMove = performance.now();
    kick();
  };
  cv.addEventListener('pointermove', aim);
  cv.addEventListener('pointerdown', aim);
  cv.addEventListener('pointerleave', () => { hover = false; lastMove = performance.now(); });
  cv.addEventListener('pointercancel', () => { hover = false; lastMove = performance.now(); });

  new ResizeObserver(size).observe(host);
  new IntersectionObserver(es => { onscreen = es[0].isIntersecting; if (onscreen) kick(); }).observe(host);
  document.addEventListener('visibilitychange', kick);
  if (document.fonts && document.fonts.load) document.fonts.load('500 13px "Geist Mono"').then(kick, () => {});
  size();
})();
