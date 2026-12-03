/* LOLCorp preview motion engine. Visual design is bespoke per page; this file only moves things.
 * Needs (deferred, before this file): gsap, ScrollTrigger, SplitText, Lenis.
 * In <head>: <script>(r=>{r.classList.add('js','m-wait');setTimeout(()=>{if(!r.classList.contains('m-on'))r.classList.add('m-off');r.classList.remove('m-wait')},2500)})(document.documentElement)</script>
 * Page CSS hides the start state only under .m-wait, so nothing stays hidden if a CDN fails.
 * Attributes:
 *   data-intro           full-screen curtain; children [data-intro-word] rise, then the curtain lifts (once per session)
 *   data-hero            plays after the intro, in DOM order (split heads, fades)
 *   data-split="lines|words|chars"  masked text reveal on enter; add data-scrub to tie it to scroll
 *   data-reveal="up|fade|clip|clip-left|scale"  add data-stagger to animate the children instead
 *   data-parallax="12"   drift in yPercent while it crosses the screen (img in a clipped frame gets scaled to cover)
 *   data-grow            frame opens from an inset clip to full bleed as it scrolls in
 *   data-marquee         content loops; speed follows scroll velocity and direction
 *   data-horizontal      pinned section; its [data-track] slides sideways (wide screens only)
 *   data-stack           pinned section; each later [data-stack-item] wipes up over the last (wide screens only)
 *   data-magnetic        leans toward a fine pointer
 *   data-progress        scaleX tied to page scroll
 *   data-hover-img="src" row shows a floating image that trails the pointer (fine pointers)
 *   body[data-cursor]    custom cursor; [data-cursor-label="View"] shows a label
 */
(() => {
  const root = document.documentElement;
  const done = () => root.classList.remove('m-wait');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (reduce || !window.gsap || !window.ScrollTrigger) { root.classList.add('m-off'); done(); return; }
  root.classList.add('m-on');
  const { gsap } = window;
  gsap.registerPlugin(ScrollTrigger);
  if (window.SplitText) gsap.registerPlugin(SplitText);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const EXPO = 'expo.out', INOUT = 'expo.inOut';

  /* smooth scroll */
  let lenis;
  if (window.Lenis) {
    lenis = new Lenis({ lerp: 0.1, wheelMultiplier: 1 });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
      const id = a.getAttribute('href'); if (id.length < 2) return;
      const t = document.querySelector(id); if (!t) return;
      e.preventDefault(); lenis.scrollTo(t, { offset: -16, duration: 1.4 });
    }));
  }

  /* split helpers */
  const split = (el, type) => {
    if (!window.SplitText) return [el];
    const s = new SplitText(el, { type: type === 'chars' ? 'words,chars' : type === 'words' ? 'words' : 'lines', mask: type === 'chars' ? 'words' : type, linesClass: 'm-line', wordsClass: 'm-word', charsClass: 'm-char' });
    return type === 'chars' ? s.chars : type === 'words' ? s.words : s.lines;
  };
  const fromFor = kind => ({
    up: { y: 48, autoAlpha: 0 }, fade: { autoAlpha: 0 }, scale: { scale: 0.94, autoAlpha: 0 },
    clip: { clipPath: 'inset(100% 0% 0% 0%)' }, 'clip-left': { clipPath: 'inset(0% 100% 0% 0%)' }
  }[kind] || { y: 48, autoAlpha: 0 });
  const toFor = kind => kind.startsWith('clip') ? { clipPath: 'inset(0% 0% 0% 0%)' } : { y: 0, scale: 1, autoAlpha: 1 };

  /* build every tween paused first, so start states are set before the page is shown */
  const heroTl = gsap.timeline({ paused: true });
  $$('[data-split]').forEach(el => {
    const parts = split(el, el.dataset.split);
    const hero = el.closest('[data-hero]') || el.hasAttribute('data-hero');
    const vars = { yPercent: 110, duration: 1.2, ease: EXPO, stagger: el.dataset.split === 'chars' ? 0.025 : 0.09 };
    if (hero) { heroTl.from(parts, vars, heroTl.duration() ? '<0.12' : 0); return; }
    if (el.hasAttribute('data-scrub')) gsap.from(parts, { ...vars, ease: 'none', scrollTrigger: { trigger: el, start: 'top 98%', end: 'bottom bottom', scrub: 0.4 } });
    else gsap.from(parts, { ...vars, scrollTrigger: { trigger: el, start: 'top 86%', once: true } });
  });
  $$('[data-reveal]').forEach(el => {
    const kind = el.dataset.reveal, targets = el.hasAttribute('data-stagger') ? [...el.children] : [el];
    const vars = { ...fromFor(kind), duration: kind.startsWith('clip') ? 1.4 : 1.1, ease: kind.startsWith('clip') ? INOUT : EXPO, stagger: 0.08 };
    if (el.closest('[data-hero]')) { heroTl.fromTo(targets, vars, { ...toFor(kind), duration: vars.duration, ease: vars.ease, stagger: 0.08 }, '<0.15'); return; }
    gsap.fromTo(targets, vars, { ...toFor(kind), duration: vars.duration, ease: vars.ease, stagger: 0.08, scrollTrigger: { trigger: el, start: 'top 85%', once: true } });
  });
  $$('[data-parallax]').forEach(el => {
    const n = parseFloat(el.dataset.parallax) || 10;
    if (el.tagName === 'IMG') gsap.set(el, { scale: 1 + n / 50 });
    gsap.fromTo(el, { yPercent: -n }, { yPercent: n, ease: 'none', scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });
  $$('[data-grow]').forEach(el => gsap.fromTo(el, { clipPath: 'inset(14% 10% 14% 10%)' }, { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none', scrollTrigger: { trigger: el, start: 'top 95%', end: 'top 25%', scrub: true } }));
  $$('[data-progress]').forEach(el => gsap.fromTo(el, { scaleX: 0 }, { scaleX: 1, ease: 'none', transformOrigin: 'left', scrollTrigger: { start: 0, end: 'max', scrub: true } }));

  /* marquee */
  $$('[data-marquee]').forEach(m => {
    const inner = m.firstElementChild; if (!inner) return;
    inner.append(...[...inner.children].map(c => { const k = c.cloneNode(true); k.setAttribute('aria-hidden', 'true'); return k; }));
    const loop = gsap.to(inner, { xPercent: -50, ease: 'none', duration: parseFloat(m.dataset.marquee) || 30, repeat: -1 });
    ScrollTrigger.create({ onUpdate: s => {
      const v = s.getVelocity() / 300, dir = s.direction;
      gsap.to(loop, { timeScale: dir * Math.min(4, 1 + Math.abs(v)), duration: 0.25, overwrite: true });
      gsap.to(loop, { timeScale: dir, duration: 1.2, delay: 0.25 });
    } });
  });

  /* pinned horizontal scenes, wide screens only */
  ScrollTrigger.matchMedia({ '(min-width: 961px)': () => {
    $$('[data-horizontal]').forEach(sec => {
      const track = sec.querySelector('[data-track]'); if (!track) return;
      const dist = () => track.scrollWidth - sec.clientWidth;
      gsap.to(track, { x: () => -dist(), ease: 'none', scrollTrigger: { trigger: sec, start: 'top top', end: () => '+=' + dist(), pin: true, scrub: 0.6, invalidateOnRefresh: true, anticipatePin: 1 } });
    });
    $$('[data-stack]').forEach(sec => {
      const items = $$('[data-stack-item]', sec).slice(1); if (!items.length) return;
      gsap.set(items, { clipPath: 'inset(100% 0% 0% 0%)' });
      const tl = gsap.timeline({ scrollTrigger: { trigger: sec, start: 'top top', end: () => '+=' + innerHeight * items.length, pin: true, scrub: 0.6, anticipatePin: 1 } });
      items.forEach(it => tl.to(it, { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none' }));
    });
  } });

  /* pointer niceties */
  if (fine) {
    $$('[data-magnetic]').forEach(m => {
      const x = gsap.quickTo(m, 'x', { duration: 0.6, ease: 'elastic.out(1, 0.4)' }), y = gsap.quickTo(m, 'y', { duration: 0.6, ease: 'elastic.out(1, 0.4)' });
      m.addEventListener('pointermove', e => { const r = m.getBoundingClientRect(); x((e.clientX - r.left - r.width / 2) * 0.3); y((e.clientY - r.top - r.height / 2) * 0.4); });
      m.addEventListener('pointerleave', () => { x(0); y(0); });
    });
    const rows = $$('[data-hover-img]');
    if (rows.length) {
      const fl = document.createElement('div'); fl.className = 'm-float'; fl.setAttribute('aria-hidden', 'true');
      const im = document.createElement('img'); im.alt = ''; fl.append(im); document.body.append(fl);
      gsap.set(fl, { xPercent: -50, yPercent: -50, scale: 0.6, autoAlpha: 0, rotate: -6 });
      const fx = gsap.quickTo(fl, 'x', { duration: 0.7, ease: 'power3' }), fy = gsap.quickTo(fl, 'y', { duration: 0.7, ease: 'power3' });
      addEventListener('pointermove', e => { fx(e.clientX); fy(e.clientY); });
      rows.forEach(r => {
        r.addEventListener('pointerenter', () => { im.src = r.dataset.hoverImg; gsap.to(fl, { autoAlpha: 1, scale: 1, rotate: 0, duration: 0.5, ease: EXPO }); });
        r.addEventListener('pointerleave', () => gsap.to(fl, { autoAlpha: 0, scale: 0.6, rotate: -6, duration: 0.35, ease: 'power2.out' }));
      });
    }
    if (document.body.hasAttribute('data-cursor')) {
      const c = document.createElement('div'); c.className = 'm-cursor'; c.setAttribute('aria-hidden', 'true');
      const dot = document.createElement('i'); const lab = document.createElement('span'); c.append(dot, lab); document.body.append(c);
      gsap.set(c, { xPercent: -50, yPercent: -50 });
      const cx = gsap.quickTo(c, 'x', { duration: 0.35, ease: 'power3' }), cy = gsap.quickTo(c, 'y', { duration: 0.35, ease: 'power3' });
      addEventListener('pointermove', e => { cx(e.clientX); cy(e.clientY); c.classList.add('on'); });
      document.addEventListener('pointerleave', () => c.classList.remove('on'));
      document.addEventListener('pointerover', e => {
        const t = e.target.closest('a, button, [data-cursor-label]');
        c.classList.toggle('big', !!t);
        lab.textContent = t && t.dataset.cursorLabel ? t.dataset.cursorLabel : '';
        c.classList.toggle('label', !!lab.textContent);
      });
    }
  }

  /* intro curtain, once per session, then the hero */
  const intro = document.querySelector('[data-intro]');
  let seen = false; try { seen = sessionStorage.getItem('m-intro-' + location.pathname) === '1'; } catch (e) {}
  done();
  if (intro && !seen) {
    try { sessionStorage.setItem('m-intro-' + location.pathname, '1'); } catch (e) {}
    lenis && lenis.stop();
    const words = $$('[data-intro-word]', intro).flatMap(w => split(w, 'chars'));
    gsap.timeline({ onComplete: () => { intro.remove(); lenis && lenis.start(); } })
      .from(words, { yPercent: 120, duration: 0.9, ease: EXPO, stagger: 0.03 })
      .to(words, { yPercent: -120, duration: 0.6, ease: 'power3.in', stagger: 0.015 }, '+=0.25')
      .to(intro, { yPercent: -100, duration: 1, ease: INOUT }, '-=0.2')
      .add(() => { root.classList.add('m-hero'); heroTl.play(); }, '-=0.55');
  } else {
    intro && intro.remove();
    root.classList.add('m-hero'); heroTl.play();
  }
  addEventListener('load', () => ScrollTrigger.refresh());
})();
