"""MotionSites-inspired universal motion-graphics engine across all 500 templates.

Combines exponential blur-to-sharp typography & section reveals
(cubic-bezier(0.16, 1, 0.3, 1)), shifting gradient headlines with optical bloom,
top-lit sheen CTA pills, smooth camera pan/scroll parallax on imagery,
3D perspective hover tilt + cursor-tracking specular glare on project cards,
ambient kinetic backdrop layers, and an interactive HTML5 canvas constellation
(automatically paused inside gallery grid thumbnails for peak performance).
"""

MOTION_GRAPHICS_CSS = """
    /* === MotionSites-Style Motion Graphics Engine (Zero-SVG, GPU-Composited) === */
    body { isolation: isolate; }
    .mg-scroll-progress {
      position: fixed; top: 0; left: 0; right: 0; height: 3px; z-index: 995;
      background: linear-gradient(90deg, var(--accent), var(--accent2));
      transform-origin: 0 50%; transform: scaleX(0); pointer-events: none;
      box-shadow: 0 0 14px color-mix(in srgb, var(--accent) 60%, transparent);
    }
    .mg-backdrop {
      position: fixed; inset: 0; z-index: -1; pointer-events: none; overflow: hidden;
    }
    .mg-canvas {
      position: absolute; inset: 0; width: 100%; height: 100%; display: block; opacity: 0.72;
    }
    .mg-orb {
      position: absolute; border-radius: 50%; will-change: transform;
      filter: blur(60px); opacity: 0.62;
    }
    .mg-orb-a {
      width: clamp(280px, 38vw, 560px); height: clamp(280px, 38vw, 560px);
      top: -12%; right: -6%;
      background: radial-gradient(circle, color-mix(in srgb, var(--accent) 28%, transparent) 0%, transparent 70%);
      animation: mgDriftA 15s ease-in-out infinite alternate;
    }
    .mg-orb-b {
      width: clamp(250px, 35vw, 500px); height: clamp(250px, 35vw, 500px);
      bottom: -14%; left: -8%;
      background: radial-gradient(circle, color-mix(in srgb, var(--accent2) 26%, transparent) 0%, transparent 72%);
      animation: mgDriftB 19s ease-in-out infinite alternate;
    }
    .mg-orb-c {
      width: clamp(190px, 25vw, 360px); height: clamp(190px, 25vw, 360px);
      top: 40%; left: 50%;
      background: radial-gradient(circle, color-mix(in srgb, var(--accent) 18%, transparent) 0%, transparent 70%);
      animation: mgDriftC 17s ease-in-out infinite alternate;
    }

    /* Kinetic Geometric Rings & Satellites */
    .mg-orbit {
      position: absolute; border-radius: 50%;
      border: 1px dashed color-mix(in srgb, var(--accent) 22%, transparent);
      will-change: transform;
    }
    .mg-orbit::after {
      content: ""; position: absolute; top: -4px; left: 50%;
      width: 8px; height: 8px; margin-left: -4px; border-radius: 50%;
      background: var(--accent);
      box-shadow: 0 0 12px var(--accent), 0 0 24px color-mix(in srgb, var(--accent) 55%, transparent);
    }
    .mg-orbit-1 {
      width: clamp(260px, 32vw, 440px); height: clamp(260px, 32vw, 440px);
      top: -90px; right: 4%;
      animation: mgSpinCW 28s linear infinite;
    }
    .mg-orbit-2 {
      width: clamp(170px, 21vw, 290px); height: clamp(170px, 21vw, 290px);
      top: -15px; right: calc(4% + 75px);
      border-style: solid;
      border-color: color-mix(in srgb, var(--accent2) 18%, transparent);
      animation: mgSpinCCW 20s linear infinite;
    }
    .mg-orbit-2::after { background: var(--accent2); box-shadow: 0 0 10px var(--accent2); width: 6px; height: 6px; top: -3px; margin-left: -3px; }

    /* Diagonal Kinetic Beam */
    .mg-beam {
      position: absolute; inset: -30% -20%;
      background: linear-gradient(115deg,
        transparent 40%,
        color-mix(in srgb, var(--accent) 8%, transparent) 49%,
        color-mix(in srgb, var(--accent2) 10%, transparent) 51%,
        transparent 60%);
      animation: mgBeamSweep 10s ease-in-out infinite;
    }

    /* Kinetic Shape Variants (mg-style-0..4) */
    .mg-shape { position: absolute; pointer-events: none; will-change: transform, border-radius; opacity: 0.45; }
    body.mg-style-1 .mg-orbit { border-radius: 26%; }
    body.mg-style-1 .mg-shape {
      inset: 0; opacity: 0.28;
      background-image: radial-gradient(color-mix(in srgb, var(--accent) 34%, transparent) 1.2px, transparent 1.2px);
      background-size: 34px 34px;
      mask-image: radial-gradient(circle at 75% 22%, black 0%, transparent 62%);
      -webkit-mask-image: radial-gradient(circle at 75% 22%, black 0%, transparent 62%);
      animation: mgGridFloat 14s ease-in-out infinite alternate;
    }
    body.mg-style-2 .mg-orb-a {
      border-radius: 42% 58% 63% 37% / 44% 40% 60% 56%;
      animation: mgDriftA 15s ease-in-out infinite alternate, mgMorph 12s ease-in-out infinite alternate;
    }
    body.mg-style-2 .mg-orbit-1 { display: none; }
    body.mg-style-2 .mg-shape {
      width: 240px; height: 240px; bottom: 12%; right: 8%; border-radius: 46% 54% 39% 61% / 55% 42% 58% 45%;
      border: 1.5px solid color-mix(in srgb, var(--accent2) 28%, transparent);
      animation: mgMorph 10s ease-in-out infinite alternate, mgSpinCW 30s linear infinite;
    }
    body.mg-style-3 .mg-shape {
      width: 340px; height: 340px; top: 8%; right: 8%; border-radius: 50%;
      background: conic-gradient(from 0deg, transparent 0deg 220deg, color-mix(in srgb, var(--accent) 26%, transparent) 300deg, transparent 360deg);
      mask-image: radial-gradient(circle, transparent 58%, black 59%, black 62%, transparent 63%);
      -webkit-mask-image: radial-gradient(circle, transparent 58%, black 59%, black 62%, transparent 63%);
      animation: mgSpinCW 9s linear infinite;
      opacity: 0.85;
    }
    body.mg-style-4 .mg-shape {
      width: 48vw; height: 2px; top: 22%; right: -10%;
      background: linear-gradient(90deg, transparent, var(--accent), var(--accent2), transparent);
      transform: rotate(-18deg);
      box-shadow: 0 28px 0 color-mix(in srgb, var(--accent2) 35%, transparent), 0 56px 0 color-mix(in srgb, var(--accent) 22%, transparent);
      animation: mgRibbonSlide 8s ease-in-out infinite alternate;
    }

    /* Keyframes */
    @keyframes mgDriftA { 0% { transform: translate3d(0,0,0) scale(1); } 100% { transform: translate3d(-45px, 38px, 0) scale(1.12); } }
    @keyframes mgDriftB { 0% { transform: translate3d(0,0,0) scale(1); } 100% { transform: translate3d(42px, -36px, 0) scale(1.1); } }
    @keyframes mgDriftC { 0% { transform: translate3d(-50%, -50%, 0) scale(0.95); } 100% { transform: translate3d(-42%, -58%, 0) scale(1.14); } }
    @keyframes mgSpinCW { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
    @keyframes mgSpinCCW { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }
    @keyframes mgBeamSweep { 0%, 100% { transform: translateX(-28%); opacity: 0.25; } 50% { transform: translateX(28%); opacity: 0.72; } }
    @keyframes mgGridFloat { 0% { transform: translate3d(0,0,0); } 100% { transform: translate3d(-18px, 18px, 0); } }
    @keyframes mgMorph {
      0% { border-radius: 42% 58% 63% 37% / 44% 40% 60% 56%; }
      50% { border-radius: 58% 42% 41% 59% / 57% 62% 38% 43%; }
      100% { border-radius: 39% 61% 54% 46% / 48% 39% 61% 52%; }
    }
    @keyframes mgRibbonSlide { 0% { transform: rotate(-18deg) translateX(24px); opacity: 0.35; } 100% { transform: rotate(-18deg) translateX(-36px); opacity: 0.75; } }
    @keyframes mgCrispRise {
      0% { opacity: 0.92; transform: translate3d(0, 8px, 0); }
      100% { opacity: 1; transform: translate3d(0, 0, 0); }
    }
    @keyframes mgGradientShift {
      0%, 100% { background-position: 10% 30%; }
      50% { background-position: 90% 70%; }
    }
    @keyframes mgCameraPan {
      0% { transform: scale(1) translate3d(0, 0, 0); }
      50% { transform: scale(1.055) translate3d(-1.4%, -0.9%, 0); }
      100% { transform: scale(1.02) translate3d(1%, -1.2%, 0); }
    }
    @keyframes mgModalPop { from { opacity: 0; transform: scale(0.94) translateY(14px); filter: blur(4px); } to { opacity: 1; transform: scale(1) translateY(0); filter: blur(0); } }
    @keyframes mgSheenSweep { 0% { transform: translateX(-140%) skewX(-18deg); } 42%, 100% { transform: translateX(260%) skewX(-18deg); } }
    @keyframes mgFloatPill { 0%, 100% { transform: translate3d(0, 0, 0); } 50% { transform: translate3d(0, -4px, 0); } }

    /* MotionSites Typography Bloom, Badges & Top-Lit Sheen Buttons */
    h1 { animation: mgCrispRise 0.42s cubic-bezier(0.16, 1, 0.3, 1) both; }
    .ms-glow-word {
      position: relative; display: inline-block; padding-right: 0.04em;
      background: linear-gradient(120deg, var(--text) 0%, var(--accent) 42%, var(--accent2) 78%, var(--text) 100%);
      background-size: 220% 220%;
      -webkit-background-clip: text; background-clip: text; color: transparent;
      animation: mgGradientShift 6s ease-in-out infinite;
    }
    .ms-glow-word::after {
      content: attr(data-text); position: absolute; inset: 0; z-index: -1;
      background: inherit; background-size: inherit;
      -webkit-background-clip: text; background-clip: text; color: transparent;
      filter: blur(12px); opacity: 0.48; pointer-events: none;
      animation: mgGradientShift 6s ease-in-out infinite;
    }
    .p-badge.accent, .mono-tag {
      position: relative;
      animation: mgFloatPill 4.5s ease-in-out infinite;
    }
    .btn-primary {
      position: relative; overflow: hidden;
      box-shadow: inset 0 1px 0 rgba(255,255,255,0.45), 0 10px 26px -10px color-mix(in srgb, var(--accent) 55%, transparent);
      transition: transform 0.22s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.2s, box-shadow 0.22s ease;
    }
    .btn-primary:hover {
      transform: translateY(-2px);
      box-shadow: inset 0 1px 0 rgba(255,255,255,0.55), 0 14px 32px -10px color-mix(in srgb, var(--accent) 70%, transparent);
    }
    .btn-primary:active { transform: scale(0.985); }
    .btn-primary::after {
      content: ""; position: absolute; top: 0; bottom: 0; left: 0; width: 44%;
      background: linear-gradient(100deg, transparent 25%, rgba(255,255,255,0.42) 50%, transparent 75%);
      transform: translateX(-140%) skewX(-18deg);
      animation: mgSheenSweep 3.6s ease-in-out infinite;
      pointer-events: none;
    }

    /* 3D Perspective Tilt + Cursor Specular Spotlight + Camera Motion on Cards */
    [data-project-card] {
      position: relative; overflow: hidden;
      transform-style: preserve-3d; will-change: transform;
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.35s ease, border-color 0.25s ease;
    }
    [data-project-card]::after {
      content: ""; position: absolute; inset: 0; pointer-events: none; opacity: 0;
      background: radial-gradient(360px circle at var(--mg-mx, 50%) var(--mg-my, 50%),
        color-mix(in srgb, var(--accent) 16%, rgba(255,255,255,0.14)) 0%, transparent 65%);
      transition: opacity 0.28s ease; z-index: 2;
    }
    [data-project-card]:hover::after { opacity: 1; }
    [data-project-card]:hover {
      box-shadow: 0 24px 48px -18px color-mix(in srgb, var(--accent) 44%, rgba(0,0,0,0.48));
      border-color: color-mix(in srgb, var(--accent) 60%, var(--border));
    }
    [data-project-card] img { transition: transform 0.65s cubic-bezier(0.16, 1, 0.3, 1); }
    [data-project-card]:hover img { transform: scale(1.06); }
    .t-photo img, .aww-preview img, .hero-photo img, .fv-card:first-child img, .ad-card:first-child img {
      animation: mgCameraPan 16s ease-in-out infinite alternate;
    }

    /* Scroll Reveal (Exponential Crisp Slide) */
    .mg-reveal-pending {
      opacity: 0; transform: translate3d(0, 20px, 0) scale(0.985);
      transition: opacity 0.55s ease, transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .mg-reveal-in { opacity: 1 !important; transform: translate3d(0, 0, 0) scale(1) !important; }
    .p-modal.open .p-modal-box { animation: mgModalPop 0.35s cubic-bezier(0.16, 1, 0.3, 1) both; }

    @media (prefers-reduced-motion: reduce) {
      .mg-orb, .mg-orbit, .mg-beam, .mg-shape, .btn-primary::after, h1, .ms-glow-word, .ms-glow-word::after,
      .p-badge.accent, .mono-tag, .t-photo img, .aww-preview img, .hero-photo img, .fv-card:first-child img, .ad-card:first-child img {
        animation: none !important;
      }
      .mg-reveal-pending { opacity: 1; transform: none; filter: none; transition: none; }
      [data-project-card], [data-project-card] img { transition: none; }
    }
"""

MOTION_GRAPHICS_HTML = """
  <div class="mg-scroll-progress" id="mgScrollBar" aria-hidden="true"></div>
  <div class="mg-backdrop" aria-hidden="true">
    <div class="mg-orb mg-orb-a"></div>
    <div class="mg-orb mg-orb-b"></div>
    <div class="mg-orb mg-orb-c"></div>
    <div class="mg-beam"></div>
    <div class="mg-orbit mg-orbit-1"></div>
    <div class="mg-orbit mg-orbit-2"></div>
    <div class="mg-shape"></div>
    <canvas id="mgCanvas" class="mg-canvas"></canvas>
  </div>
"""

MOTION_GRAPHICS_JS = """
<script>
(function() {
  const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let isThumbFrame = false;
  try {
    isThumbFrame = !!(window.frameElement && window.frameElement.classList && window.frameElement.classList.contains('shot-iframe'));
  } catch (_) {}

  // 1. Shift-gradient optical glow on the final hero word (MotionSites headline effect)
  const h1 = document.querySelector('h1');
  if (h1 && !reduceMotion && !h1.querySelector('input, button, .ms-glow-word')) {
    const walker = document.createTreeWalker(h1, NodeFilter.SHOW_TEXT, null);
    let lastTextNode = null, node;
    while ((node = walker.nextNode())) {
      if (node.nodeValue && node.nodeValue.trim().length > 1) lastTextNode = node;
    }
    if (lastTextNode) {
      const txt = lastTextNode.nodeValue;
      const m = txt.match(/^(.*\\s+)(\\S+\\s*)$/);
      const prefix = m ? m[1] : '';
      const rawWord = (m ? m[2] : txt).trim();
      if (rawWord.length >= 2 && rawWord.length <= 24) {
        const frag = document.createDocumentFragment();
        if (prefix) frag.appendChild(document.createTextNode(prefix));
        const sp = document.createElement('span');
        sp.className = 'ms-glow-word';
        sp.setAttribute('data-text', rawWord);
        sp.textContent = rawWord;
        frag.appendChild(sp);
        if (m && /\\s+$/.test(m[2])) frag.appendChild(document.createTextNode(' '));
        lastTextNode.parentNode.replaceChild(frag, lastTextNode);
      }
    }
  }

  // 2. Scroll progress beam + smooth hero media parallax
  const bar = document.getElementById('mgScrollBar');
  const parallaxTargets = !reduceMotion && !isThumbFrame
    ? Array.from(document.querySelectorAll('.t-photo img, .aww-preview img, .hero-photo img'))
    : [];
  const updScroll = () => {
    const sy = window.scrollY || 0;
    if (bar) {
      const h = document.documentElement.scrollHeight - window.innerHeight;
      const pct = h > 0 ? Math.min(1, Math.max(0, sy / h)) : 0;
      bar.style.transform = 'scaleX(' + pct + ')';
    }
    for (let i = 0; i < parallaxTargets.length; i++) {
      const off = Math.min(28, sy * 0.06);
      parallaxTargets[i].style.objectPosition = '50% ' + (50 + off * 0.45) + '%';
    }
  };
  if (bar || parallaxTargets.length) {
    window.addEventListener('scroll', updScroll, { passive: true });
    updScroll();
  }

  // 3. Cursor-tracking 3D tilt + radial spotlight sheen on project cards
  if (!reduceMotion && !isThumbFrame) {
    document.querySelectorAll('[data-project-card]').forEach(card => {
      card.addEventListener('mousemove', e => {
        const r = card.getBoundingClientRect();
        const px = e.clientX - r.left;
        const py = e.clientY - r.top;
        card.style.setProperty('--mg-mx', px + 'px');
        card.style.setProperty('--mg-my', py + 'px');
        const rx = ((py / r.height) - 0.5) * -5.5;
        const ry = ((px / r.width) - 0.5) * 5.5;
        card.style.transform = 'perspective(950px) rotateX(' + rx.toFixed(2) + 'deg) rotateY(' + ry.toFixed(2) + 'deg) translateY(-5px)';
      });
      card.addEventListener('mouseleave', () => {
        card.style.transform = '';
      });
    });
  }

  // 4. Below-the-fold staggered blur-to-sharp entrance
  if (!reduceMotion && !isThumbFrame && 'IntersectionObserver' in window) {
    const targets = document.querySelectorAll('[data-project-card], .tile, .bento-case, .fv-card, .hud-card, section');
    const vh = window.innerHeight || 800;
    const revIo = new IntersectionObserver((entries) => {
      entries.forEach(en => {
        if (en.isIntersecting) {
          en.target.classList.add('mg-reveal-in');
          en.target.classList.remove('mg-reveal-pending');
          revIo.unobserve(en.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -24px 0px' });
    targets.forEach((el, idx) => {
      const rect = el.getBoundingClientRect();
      if (rect.top > vh * 0.94) {
        el.style.transitionDelay = ((idx % 4) * 55) + 'ms';
        el.classList.add('mg-reveal-pending');
        revIo.observe(el);
      }
    });
  }

  // 5. Interactive HTML5 Canvas particle constellation (full views & Preview modal)
  const canvas = document.getElementById('mgCanvas');
  if (!canvas || reduceMotion || isThumbFrame) return;
  const ctx = canvas.getContext('2d');
  if (!ctx) return;

  const cs = getComputedStyle(document.documentElement);
  const c1 = (cs.getPropertyValue('--accent') || '#ea4c89').trim();
  const c2 = (cs.getPropertyValue('--accent2') || '#6366f1').trim();
  let w = 0, h = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
  let mx = -9999, my = -9999;

  function resize() {
    w = window.innerWidth;
    h = window.innerHeight;
    canvas.width = Math.floor(w * dpr);
    canvas.height = Math.floor(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resize();
  window.addEventListener('resize', resize, { passive: true });
  window.addEventListener('mousemove', e => { mx = e.clientX; my = e.clientY; }, { passive: true });
  window.addEventListener('mouseleave', () => { mx = -9999; my = -9999; }, { passive: true });

  const count = w < 720 ? 18 : 30;
  const nodes = Array.from({ length: count }, (_, i) => ({
    x: Math.random() * w,
    y: Math.random() * h,
    vx: (Math.random() - 0.5) * 0.42,
    vy: (Math.random() - 0.5) * 0.42,
    r: 1.5 + (i % 3) * 0.9,
    col: i % 2 === 0 ? c1 : c2
  }));

  let rafId = null;
  function frame() {
    ctx.clearRect(0, 0, w, h);
    for (let i = 0; i < nodes.length; i++) {
      const p = nodes[i];
      p.x += p.vx;
      p.y += p.vy;
      if (p.x < 0 || p.x > w) p.vx *= -1;
      if (p.y < 0 || p.y > h) p.vy *= -1;

      const dxm = mx - p.x;
      const dym = my - p.y;
      const dm = Math.hypot(dxm, dym);
      if (dm < 140 && dm > 1) {
        p.x -= (dxm / dm) * 0.65;
        p.y -= (dym / dm) * 0.65;
      }

      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = p.col;
      ctx.globalAlpha = 0.36;
      ctx.fill();

      for (let j = i + 1; j < nodes.length; j++) {
        const q = nodes[j];
        const dist = Math.hypot(p.x - q.x, p.y - q.y);
        if (dist < 135) {
          ctx.beginPath();
          ctx.moveTo(p.x, p.y);
          ctx.lineTo(q.x, q.y);
          ctx.strokeStyle = p.col;
          ctx.globalAlpha = (1 - dist / 135) * 0.16;
          ctx.lineWidth = 1;
          ctx.stroke();
        }
      }
    }
    ctx.globalAlpha = 1;
    rafId = requestAnimationFrame(frame);
  }
  frame();
  document.addEventListener('visibilitychange', () => {
    if (document.hidden && rafId) { cancelAnimationFrame(rafId); rafId = null; }
    else if (!document.hidden && !rafId) frame();
  });
})();
</script>
"""
