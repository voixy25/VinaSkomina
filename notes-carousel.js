/* Vina Skomina · "Zapisi iz kleti": an endlessly drifting strip of blog links.
   Drifts on its own, stops while hovered, keyboard-focused or touched, and can be swiped by hand.
   Without JS or with reduced motion the list stays a static grid (styles.css). */
(() => {
  const SPEED_PX_PER_SEC = 28;
  const RESUME_AFTER_TOUCH_MS = 2500;
  const MAX_FRAME_MS = 64;
  const DRIFT_TOLERANCE_PX = 2;

  const list = document.getElementById('notesList');
  if (!list) return;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const originals = Array.from(list.children);
  if (reduceMotion.matches || originals.length < 2) return;

  // One copy of the set makes the loop seamless; copies stay out of the accessibility tree and tab order.
  originals.forEach((item) => {
    const copy = item.cloneNode(true);
    copy.setAttribute('aria-hidden', 'true');
    copy.querySelectorAll('a').forEach((link) => link.setAttribute('tabindex', '-1'));
    list.appendChild(copy);
  });
  list.classList.add('is-drifting');

  const state = { hovered: false, focused: false, touching: false, holding: false, inView: false, motionOff: false };
  let position = 0;
  let lastTime = 0;
  let frame = 0;
  let holdTimer = 0;
  let loopWidth = 0;

  // Distance from the first original to the first copy: scrolling by exactly this looks unchanged.
  const measure = () => {
    loopWidth = list.children[originals.length].getBoundingClientRect().left - originals[0].getBoundingClientRect().left;
  };

  const paused = () => state.motionOff || state.hovered || state.focused || state.touching || state.holding
    || !state.inView || document.hidden;

  const tick = (time) => {
    frame = 0;
    if (paused()) return;
    const elapsed = lastTime ? Math.min(time - lastTime, MAX_FRAME_MS) : 0;
    lastTime = time;
    if (Math.abs(list.scrollLeft - position) > DRIFT_TOLERANCE_PX) position = list.scrollLeft;
    position += (SPEED_PX_PER_SEC * elapsed) / 1000;
    if (loopWidth > 0 && position > loopWidth) position -= loopWidth;
    list.scrollLeft = position;
    frame = requestAnimationFrame(tick);
  };

  const sync = () => {
    if (paused()) {
      if (frame) cancelAnimationFrame(frame);
      frame = 0;
      return;
    }
    if (frame) return;
    lastTime = 0;
    position = list.scrollLeft;
    frame = requestAnimationFrame(tick);
  };

  const set = (key, value) => {
    state[key] = value;
    sync();
  };

  const holdThenResume = () => {
    clearTimeout(holdTimer);
    set('holding', true);
    holdTimer = setTimeout(() => set('holding', false), RESUME_AFTER_TOUCH_MS);
  };

  // Hand scrolling past either end jumps by one set, which looks identical.
  // The strip lives in (0, loopWidth]: never at 0, so a backward swipe always has room to scroll.
  const wrap = () => {
    if (loopWidth <= 0 || !paused()) return;
    if (list.scrollLeft > loopWidth) list.scrollLeft -= loopWidth;
    else if (list.scrollLeft <= 0) list.scrollLeft += loopWidth;
  };

  list.addEventListener('pointerenter', (event) => { if (event.pointerType === 'mouse') set('hovered', true); });
  list.addEventListener('pointerleave', (event) => { if (event.pointerType === 'mouse') set('hovered', false); });
  list.addEventListener('focusin', () => set('focused', list.matches(':has(:focus-visible)')));
  list.addEventListener('focusout', (event) => set('focused', list.contains(event.relatedTarget)));
  list.addEventListener('touchstart', () => { clearTimeout(holdTimer); state.holding = false; set('touching', true); }, { passive: true });
  list.addEventListener('touchend', () => { state.touching = false; holdThenResume(); }, { passive: true });
  list.addEventListener('touchcancel', () => { state.touching = false; holdThenResume(); }, { passive: true });
  list.addEventListener('scroll', wrap, { passive: true });

  document.addEventListener('visibilitychange', sync);
  // Back/forward cache: pointerleave and blur never fired when the visitor followed a link.
  window.addEventListener('pageshow', () => {
    state.hovered = list.matches(':hover');
    state.focused = list.matches(':has(:focus-visible)');
    sync();
  });
  reduceMotion.addEventListener('change', (event) => set('motionOff', event.matches));

  new ResizeObserver(measure).observe(list);
  new IntersectionObserver((entries) => set('inView', entries.some((entry) => entry.isIntersecting))).observe(list);
  measure();
  list.scrollLeft = 1;
})();
