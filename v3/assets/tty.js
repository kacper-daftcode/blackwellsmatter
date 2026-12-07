/* v3: keyboard driving, the phosphor switch, the note filter and the reading meter.
   Everything here is an extra; the pages are plain links without it. */
(() => {
  const root = document.documentElement;
  const $ = (sel, el = document) => el.querySelector(sel);

  /* ── phosphor: amber → green → white, remembered ────────────────────── */
  const PHOSPHORS = ['amber', 'green', 'white'];
  const phBtn = $('[data-ph]');
  const phosphor = () => root.dataset.ph || 'amber';
  function setPhosphor(name) {
    if (name === 'amber') delete root.dataset.ph; else root.dataset.ph = name;
    if (phBtn) phBtn.textContent = name;
    try { localStorage.setItem('bm-phosphor', name); } catch (e) { /* private mode */ }
  }
  const cyclePhosphor = () => setPhosphor(PHOSPHORS[(PHOSPHORS.indexOf(phosphor()) + 1) % PHOSPHORS.length]);
  if (phBtn) { phBtn.textContent = phosphor(); phBtn.addEventListener('click', cyclePhosphor); }

  /* ── home: move through the notes, filter them ──────────────────────── */
  const notes = [...document.querySelectorAll('.note')];
  const shown = () => notes.filter(n => !n.parentElement.hidden);
  function move(step) {
    const list = shown();
    if (!list.length) return;
    const at = list.indexOf(document.activeElement);
    const next = at < 0 ? (step > 0 ? 0 : list.length - 1) : Math.max(0, Math.min(list.length - 1, at + step));
    list[next].focus({ preventScroll: true });
    list[next].scrollIntoView({ block: 'nearest' });
  }
  const filter = $('.filter'), field = filter && $('input', filter), count = filter && $('.count', filter);
  function applyFilter() {
    const q = field.value.trim().toLowerCase();
    let n = 0;
    notes.forEach(a => { const hit = !q || a.textContent.toLowerCase().includes(q); a.parentElement.hidden = !hit; n += hit; });
    count.textContent = q ? `${n}/${notes.length}` : '';
  }
  function openFilter() { filter.hidden = false; field.focus(); }
  function closeFilter() { field.value = ''; applyFilter(); filter.hidden = true; field.blur(); }
  if (field) {
    field.addEventListener('input', applyFilter);
    field.addEventListener('keydown', e => {
      if (e.key === 'Escape') { e.preventDefault(); closeFilter(); }
      if (e.key === 'Enter') { e.preventDefault(); move(1); }
    });
  }

  /* ── notes: reading meter in the status bar ─────────────────────────── */
  const meter = $('.prog');
  if (meter) {
    const CELLS = 12;
    let queued = false;
    const paint = () => {
      queued = false;
      const max = root.scrollHeight - innerHeight;
      const done = max > 0 ? Math.min(1, scrollY / max) : 0, on = Math.round(done * CELLS);
      meter.textContent = `[${'█'.repeat(on)}${'░'.repeat(CELLS - on)}] ${String(Math.round(done * 100)).padStart(3)}%`;
    };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
    addEventListener('scroll', queue, { passive: true });
    addEventListener('resize', queue);
    paint();
  }

  /* ── key map and its help card ──────────────────────────────────────── */
  const go = key => { const a = $(`[data-key="${key}"]`); if (a) location.href = a.href; };
  const toc = $('.toc');
  const keys = notes.length ? [
    ['j / k', 'next / previous note', null],
    ['enter', 'open the selected note', null],
    ['g / G', 'first / last note', null],
    ['/', 'filter notes (esc clears)', null],
  ] : [
    ['[ / ]', 'previous / next note', null],
    ['u', 'back to all notes', null],
    ['t', 'show or hide contents', null],
  ];
  keys.push(['p', 'phosphor: amber, green, white', null], ['?', 'this card', null]);

  const help = $('.help');
  if (help) {
    const box = document.createElement('div');
    const title = document.createElement('b');
    title.textContent = 'keys';
    const dl = document.createElement('dl');
    keys.forEach(([k, what]) => {
      const dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = k; dd.textContent = what;
      dl.append(dt, dd);
    });
    box.append(title, dl);
    help.append(box);
    help.addEventListener('click', () => { help.hidden = true; });
  }

  addEventListener('keydown', e => {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey) return;
    const t = e.target;
    if (t instanceof HTMLElement && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    if (help && !help.hidden) { help.hidden = true; if (e.key === 'Escape' || e.key === '?') return; }
    switch (e.key) {
      case 'p': cyclePhosphor(); break;
      case '?': if (help) help.hidden = false; break;
      case 'j': if (notes.length) move(1); break;
      case 'k': if (notes.length) move(-1); break;
      case 'g': if (notes.length) { const l = shown(); if (l[0]) { l[0].focus(); } } break;
      case 'G': if (notes.length) { const l = shown(); if (l.length) { l[l.length - 1].focus(); } } break;
      case '/': if (filter) { e.preventDefault(); openFilter(); } break;
      case 'Escape': if (filter && !filter.hidden) closeFilter(); break;
      case '[': case ']': case 'u': go(e.key); break;
      case 't': if (toc) { toc.open = !toc.open; if (toc.open) toc.scrollIntoView({ block: 'nearest' }); } break;
      default: return;
    }
  });
})();
