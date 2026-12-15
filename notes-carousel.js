/* Vina Skomina · "Zapisi iz kleti": an endlessly drifting strip of blog links.
   Drifts on its own, stops while hovered, keyboard-focused or touched, and can be swiped by hand.
   Without JS or with reduced motion the list stays a static grid (styles.css). */
(() => {
  const SPEED_PX_PER_SEC = 28;
  const RESUME_AFTER_TOUCH_MS = 2500;
  const MAX_FRAME_MS = 64;
  const DRIFT_TOLERANCE_PX = 2;
  const SETTLE_MS = 160;
  const COPIES = 2;

  const list = document.getElementById('notesList');
  if (!list) return;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const originals = Array.from(list.children);
  if (reduceMotion.matches || originals.length < 2) return;

  // Two copies of the set: the strip rests in the middle set, so a fast fling has a whole set of
  // painted content in either direction. Copies stay out of the accessibility tree and tab order.
  for (let i = 0; i < COPIES; i += 1) {
    originals.forEach((item) => {
      const copy = item.cloneNode(true);
      copy.setAttribute('aria-hidden', 'true');
      copy.querySelectorAll('a').forEach((link) => link.setAttribute('tabindex', '-1'));
      list.appendChild(copy);
    });
  }
  list.classList.add('is-drifting');

  const state = { hovered: false, focused: false, touching: false, holding: false, inView: false, motionOff: false };
  let position = 0;
  let lastTime = 0;
  let frame = 0;
  let holdTimer = 0;
  let loopWidth = 0;
  let settleTimer = 0;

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
    if (loopWidth > 0 && position > 2 * loopWidth) position -= loopWidth;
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

  // Once a hand scroll has settled, jump back into the middle set (loopWidth, 2 * loopWidth].
  // Jumping by one set looks identical; doing it only after the fling ends keeps iOS momentum intact.
  const recentre = () => {
    if (loopWidth <= 0 || state.touching) return;
    let left = list.scrollLeft;
    while (left > 2 * loopWidth) left -= loopWidth;
    while (left <= loopWidth) left += loopWidth;
    if (left !== list.scrollLeft) list.scrollLeft = left;
  };

  const onScroll = () => {
    if (!state.touching && !state.holding && !state.hovered) return;
    // A fling still coasting after the finger lifted keeps the drift on hold.
    if (state.holding) holdThenResume();
    clearTimeout(settleTimer);
    settleTimer = setTimeout(recentre, SETTLE_MS);
  };

  list.addEventListener('pointerenter', (event) => { if (event.pointerType === 'mouse') set('hovered', true); });
  list.addEventListener('pointerleave', (event) => { if (event.pointerType === 'mouse') set('hovered', false); });
  list.addEventListener('focusin', () => set('focused', list.matches(':has(:focus-visible)')));
  list.addEventListener('focusout', (event) => set('focused', list.contains(event.relatedTarget)));
  list.addEventListener('touchstart', () => { clearTimeout(holdTimer); state.holding = false; set('touching', true); }, { passive: true });
  list.addEventListener('touchend', () => { state.touching = false; holdThenResume(); }, { passive: true });
  list.addEventListener('touchcancel', () => { state.touching = false; holdThenResume(); }, { passive: true });
  list.addEventListener('scroll', onScroll, { passive: true });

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
  list.scrollLeft = loopWidth + 1;
})();
