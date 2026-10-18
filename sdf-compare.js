/* Shared Design Framework · "What the sites share" comparison.
   The panel pins while the page scrolls; scrolling moves through Hero → Content → Call to action → Button corners.
   The pills jump to a pattern. Without JS every pattern is listed in order, and the full table is always available. */
(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-sdf-compare]').forEach(root => {
    const track = root.querySelector('.sc-track');
    const pin = root.querySelector('.sc-pin');
    const slides = [...root.querySelectorAll('.sc-slide')];
    const tabs = [...root.querySelectorAll('.sc-tab')];
    const bar = root.querySelector('.sc-progress i');
    const n = slides.length;
    let current = -1;
    root.classList.add('is-ready');

    const headerH = () => (document.querySelector('header')?.getBoundingClientRect().height || 0);
    const pinTop = () => headerH() + 12;
    const perStep = () => Math.max(260, innerHeight * 0.55);

    function setActive(i) {
      if (i === current) return;
      current = i;
      slides.forEach((s, k) => {
        const on = k === i;
        s.classList.toggle('is-active', on);
        s.setAttribute('aria-hidden', String(!on));
        on ? s.removeAttribute('inert') : s.setAttribute('inert', '');
      });
      tabs.forEach((t, k) => t.setAttribute('aria-current', k === i ? 'step' : 'false'));
    }

    function layout() {
      root.style.setProperty('--sc-top', pinTop() + 'px');
      track.style.height = (pin.offsetHeight + perStep() * (n - 1)) + 'px';
      update();
    }

    function update() {
      const r = track.getBoundingClientRect();
      const span = Math.max(1, r.height - pin.offsetHeight);
      const p = Math.min(1, Math.max(0, (pinTop() - r.top) / span));
      bar.style.transform = `scaleX(${p})`;
      setActive(Math.min(n - 1, Math.round(p * (n - 1))));
    }

    tabs.forEach((t, k) => t.addEventListener('click', () => {
      const r = track.getBoundingClientRect();
      const span = r.height - pin.offsetHeight;
      scrollTo({ top: scrollY + r.top - pinTop() + span * (k / (n - 1)) + 1, behavior: reduced ? 'auto' : 'smooth' });
    }));

    let queued = false;
    addEventListener('scroll', () => {
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => { queued = false; update(); });
    }, { passive: true });
    addEventListener('resize', layout);
    addEventListener('load', layout);
    document.fonts?.ready.then(layout);
    layout();

    const dialog = root.querySelector('.sc-dialog');
    const open = root.querySelector('.sc-open');
    open?.addEventListener('click', () => dialog.showModal());
    root.querySelector('.sc-close')?.addEventListener('click', () => dialog.close());
    dialog?.addEventListener('click', e => { if (e.target === dialog) { const r=dialog.getBoundingClientRect(); if(e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom) dialog.close(); } });
    dialog?.addEventListener('close', () => open.focus());
  });

  /* Site recordings in the hero: the shared scrollytelling script marks the active step;
     this plays the matching video, pauses the others, and honours the pause button and reduced motion. */
  document.querySelectorAll('[data-sdf-videos]').forEach(block => {
    const steps = [...block.querySelectorAll('.fb-sty__step')];
    const vids = [...block.querySelectorAll('video')];
    const btn = block.querySelector('.sdf-vid-toggle');
    let paused = reduced, visible = false, active = -1;
    const label = () => { btn.dataset.paused = String(paused); btn.setAttribute('aria-label', paused ? 'Play preview' : 'Pause preview'); };
    const sync = () => {
      const i = Math.max(0, steps.findIndex(s => s.classList.contains('is-active')));
      vids.forEach((v, k) => {
        const on = k === i;
        v.classList.toggle('is-active', on);
        v.setAttribute('aria-hidden', String(!on));
        if (on && visible && !paused && !document.hidden) v.play().catch(() => {}); else v.pause();
        if (!on && i !== active) v.currentTime = 0;
      });
      active = i;
    };
    const mo = new MutationObserver(sync);
    steps.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; sync(); }, { threshold: .25 }).observe(block.querySelector('.fb-sty__frame'));
    btn.addEventListener('click', () => { paused = !paused; label(); sync(); });
    vids.forEach((v, k) => v.addEventListener('play', () => {
      if (k !== active || paused || !visible || document.hidden) v.pause();
    }));
    document.addEventListener('visibilitychange', sync);
    matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', e => {
      if (e.matches) { paused = true; label(); sync(); }
    });
    label(); sync();
  });
})();
