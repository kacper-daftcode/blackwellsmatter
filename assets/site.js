/* blackwellsmatter.com: optional extras on top of plain HTML.
   Every page reads fine without this file.

   - note pages: a contents rail built from the section headings
   - a diagram or listing that is a little too wide is set slightly smaller
   - home: the register diagram answers when you point at it, and the title
     block reads the latest note and the note count off the list below it */
(() => {
  const $ = (sel, el = document) => el.querySelector(sel);
  const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];

  /* ── note pages: contents rail ──────────────────────────────────────── */
  const article = $('.article');
  const heads = article ? $$(':scope > h2', article) : [];
  if (heads.length > 1) {
    const toc = document.createElement('nav');
    toc.className = 'toc';
    toc.setAttribute('aria-label', 'Contents');

    // "← blackwellsmatter.com / #005 · 2026-12-05" → "#005 · 2026-12-05"
    const crumb = $('.article-crumb', article);
    const title = document.createElement('div');
    title.className = 'toc-title';
    title.textContent = crumb && crumb.textContent.includes('/') ? crumb.textContent.split('/').pop().trim() : 'Contents';

    const list = document.createElement('ol');
    const links = heads.map((h, i) => {
      const idx = $('.idx', h);
      const n = idx ? idx.textContent.trim() : String(i + 1).padStart(2, '0');
      if (!h.id) h.id = 's' + n;
      const text = h.cloneNode(true);
      if ($('.idx', text)) $('.idx', text).remove();
      const a = document.createElement('a'), num = document.createElement('span'), li = document.createElement('li');
      a.href = '#' + h.id;
      num.textContent = n;
      a.append(num, text.textContent.trim());
      li.append(a);
      list.append(li);
      return a;
    });
    toc.append(title, list);

    const home = crumb && $('a', crumb);
    if (home) {
      const back = document.createElement('a');
      back.className = 'toc-back';
      back.href = home.getAttribute('href').split('#')[0] + '#posts';
      back.textContent = '← all notes';
      toc.append(back);
    }
    const head = $('.article-head', article);
    article.insertBefore(toc, head ? head.nextSibling : article.firstChild);

    // a link to #s03 arrives before the ids exist: honour it now
    if (location.hash.length > 1) {
      const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (target) target.scrollIntoView();
    }

    let queued = false;
    const mark = () => {
      queued = false;
      let current = -1;
      heads.forEach((h, i) => { if (h.getBoundingClientRect().top < innerHeight * .3) current = i; });
      links.forEach((a, i) => a.classList.toggle('on', i === current));
    };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(mark); } };
    addEventListener('scroll', queue, { passive: true });
    addEventListener('resize', queue);
    mark();
  }

  /* ── diagrams and listings that are only a little too wide ──────────── */
  // Set the block slightly smaller so that nothing is cut off. If that would
  // take the type under 10px (a phone), leave it alone: it scrolls sideways.
  const blocks = $$('.article pre, .ascii-strip');
  const fit = () => blocks.forEach(pre => {
    const set = px => px ? pre.style.setProperty('--fit', px.toFixed(2) + 'px') : pre.style.removeProperty('--fit');
    set(0);
    if (pre.scrollWidth <= pre.clientWidth) return;
    const cs = getComputedStyle(pre);
    const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
    let size = parseFloat(cs.fontSize) * (pre.clientWidth - pad) / (pre.scrollWidth - pad);
    if (size < 10) return;
    set(size);
    while (pre.scrollWidth > pre.clientWidth && size > 10) set(size -= .05);
    if (pre.scrollWidth > pre.clientWidth) set(0);
  });
  if (blocks.length) {
    // the widths are only final once the web fonts are in
    let pending = 0;
    const refit = () => { cancelAnimationFrame(pending); pending = requestAnimationFrame(fit); };
    fit();
    addEventListener('load', refit);
    addEventListener('resize', refit);
    if (document.fonts) {
      document.fonts.ready.then(refit);
      document.fonts.addEventListener('loadingdone', refit);
    }
  }

  /* ── home: figure 1 ─────────────────────────────────────────────────── */
  // Hovering a field (or an operand in the SASS line) highlights every piece
  // of that field and prints how it decodes.
  const fig = $('[data-word]');
  if (fig) {
    const readout = $('.readout', fig);
    const parts = $$('.f', fig);
    const show = name => {
      let text = readout.dataset.idle;
      parts.forEach(el => {
        const on = name !== null && el.dataset.f === name;
        el.classList.toggle('on', on);
        if (on && el.dataset.d) text = el.dataset.d;
      });
      readout.textContent = text;
    };
    parts.forEach(el => {
      el.addEventListener('pointerenter', () => show(el.dataset.f));
      el.addEventListener('focus', () => show(el.dataset.f));
      el.addEventListener('blur', () => show(null));
    });
    fig.addEventListener('pointerleave', () => show(null));
  }

  /* ── home: title block follows the list ─────────────────────────────── */
  const notes = $$('.post-item');
  const latest = $('[data-latest]'), count = $('[data-count]');
  if (notes.length && latest) {
    const num = $('.post-num', notes[0]), date = num && num.nextElementSibling;
    if (num && date) {
      latest.textContent = `${num.textContent.trim()} · ${date.textContent.trim()}`;
      latest.setAttribute('href', notes[0].getAttribute('href'));
    }
  }
  if (notes.length && count) count.textContent = `${notes.length} published`;
})();
