/* v1 post pages: dotted reading-progress line and the active section in the contents rail. */
(() => {
  const bar = document.querySelector('.progress');
  const links = [...document.querySelectorAll('.toc a')];
  const heads = links.map(a => document.getElementById(a.hash.slice(1)));
  let queued = false;

  function update() {
    queued = false;
    const max = document.documentElement.scrollHeight - innerHeight;
    const done = max > 0 ? Math.min(1, scrollY / max) : 0;
    if (bar) bar.style.setProperty('--p', Math.round(done * innerWidth / 8) * 8 + 'px');   // whole dots only
    let current = -1;
    heads.forEach((h, i) => { if (h && h.getBoundingClientRect().top < innerHeight * .3) current = i; });
    links.forEach((a, i) => a.classList.toggle('on', i === current));
  }
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  update();
})();
