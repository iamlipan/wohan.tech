// Home page carousel: autoplay, tabs, pause button, swipe and arrow keys.
(() => {
  const root = document.querySelector('.carousel');
  if (!root) return;
  const slides = [...root.querySelectorAll('.slide')];
  const tabs = [...root.querySelectorAll('.tabs button')];
  const pause = root.querySelector('.pause');
  const DELAY = 6500;
  let at = 0, left = DELAY, last = 0;
  let playing = !matchMedia('(prefers-reduced-motion:reduce)').matches;
  let held = false;

  const show = n => {
    at = (n + slides.length) % slides.length;
    slides.forEach((s, i) => { s.classList.toggle('on', i === at); s.inert = i !== at; });
    tabs.forEach((t, i) => { t.setAttribute('aria-current', i === at); t.style.setProperty('--p', 0); });
    left = DELAY;
  };
  const setPlaying = on => {
    playing = on;
    root.classList.toggle('paused', !on);
    pause.setAttribute('aria-label', on ? pause.dataset.pause : pause.dataset.play);
  };
  const tick = now => {
    const dt = Math.min(now - last, 100); last = now;
    if (playing && !held) {
      left -= dt;
      if (left <= 0) show(at + 1);
      tabs[at].style.setProperty('--p', 1 - left / DELAY);
    }
    requestAnimationFrame(tick);
  };

  tabs.forEach((t, i) => t.addEventListener('click', () => show(i)));
  pause.addEventListener('click', () => setPlaying(!playing));
  root.addEventListener('focusin', e => { held = e.target.matches(':focus-visible') && e.target !== pause; });
  root.addEventListener('focusout', () => { held = false; });
  root.addEventListener('keydown', e => {
    const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (d) { show(at + d); if (tabs.includes(document.activeElement)) tabs[at].focus(); }
  });
  let x0 = null, y0 = 0;
  root.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  root.addEventListener('touchend', e => {
    const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) show(at + (dx < 0 ? 1 : -1));
  }, { passive: true });

  root.classList.add('js');
  const start = tabs.findIndex((_, i) => location.hash === '#slide-' + (i + 1));
  show(Math.max(start, 0));
  setPlaying(playing);
  requestAnimationFrame(t => { last = t; tick(t); });
})();
