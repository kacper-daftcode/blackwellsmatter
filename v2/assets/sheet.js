/* v2: the register diagram answers when you point at it, and the contents
   column marks the section being read. Both are optional extras. */
(() => {
  // Figure 1: hovering a field (or an operand in the SASS line) highlights every
  // piece of that field and prints how it decodes.
  const fig = document.querySelector('[data-word]');
  if (fig) {
    const readout = fig.querySelector('.readout');
    const parts = [...fig.querySelectorAll('.f')];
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

  // Contents column on note pages.
  const links = [...document.querySelectorAll('.toc ol a')];
  if (links.length) {
    const heads = links.map(a => document.getElementById(a.hash.slice(1)));
    let queued = false;
    const update = () => {
      queued = false;
      let current = -1;
      heads.forEach((h, i) => { if (h && h.getBoundingClientRect().top < innerHeight * .3) current = i; });
      links.forEach((a, i) => a.classList.toggle('on', i === current));
    };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
    addEventListener('scroll', queue, { passive: true });
    addEventListener('resize', queue);
    update();
  }
})();
