"""MotionSites-authentic motion-graphics engine across all 500 Gallerielle templates.

Models the clean, cinematic visual language observed in live MotionSites previews:
- Pure atmospheric mist aura (no busy spinning wires or dot webs behind text)
- Exponential masked hero rise (sharp typography, zero blur fade)
- Smooth pointer-following precision cursor ring (desktop standalone views)
- Scroll-synced parallax & slow camera drift on hero photography
- Staggered scroll choreography, 3D tilt + cursor specular glare on cards
- Frosted glass live-status ping pulses & top-lit sheen CTA pills
"""

MOTION_GRAPHICS_CSS = """
    /* === MotionSites Live-Preview Motion System (Zero-SVG, GPU-Composited) === */
    body { isolation: isolate; }
    .mg-scroll-progress {
      position: fixed; top: 0; left: 0; right: 0; height: 2.5px; z-index: 995;
      background: linear-gradient(90deg, var(--accent), var(--accent2));
      transform-origin: 0 50%; transform: scaleX(0); pointer-events: none;
      box-shadow: 0 0 10px color-mix(in srgb, var(--accent) 50%, transparent);
    }
    /* Subtle atmospheric mist (Mossline/Krung style — clean, zero cluttered rings) */
    .mg-backdrop {
      position: fixed; inset: 0; z-index: -1; pointer-events: none; overflow: hidden;
    }
    .mg-mist {
      position: absolute; border-radius: 50%; will-change: transform;
      filter: blur(76px); opacity: 0.42;
    }
    .mg-mist-a {
      width: clamp(320px, 44vw, 640px); height: clamp(320px, 44vw, 640px);
      top: -16%; right: -10%;
      background: radial-gradient(circle, color-mix(in srgb, var(--accent) 26%, transparent) 0%, transparent 72%);
      animation: msMistA 18s ease-in-out infinite alternate;
    }
    .mg-mist-b {
      width: clamp(280px, 38vw, 560px); height: clamp(280px, 38vw, 560px);
      bottom: -18%; left: -10%;
      background: radial-gradient(circle, color-mix(in srgb, var(--accent2) 22%, transparent) 0%, transparent 72%);
      animation: msMistB 22s ease-in-out infinite alternate;
    }
    body.mg-style-1 .mg-mist-a { top: 8%; left: -12%; right: auto; }
    body.mg-style-2 .mg-mist-a { opacity: 0.34; transform-origin: center; }
    body.mg-style-3 .mg-mist-b { bottom: auto; top: 28%; left: 55%; }
    body.mg-style-4 .mg-mist-a { width: clamp(360px, 50vw, 700px); opacity: 0.38; }

    /* Precision Cursor Follower (Krung Travel desktop signature) */
    .ms-cursor-dot, .ms-cursor-ring {
      position: fixed; top: 0; left: 0; pointer-events: none; z-index: 998;
      border-radius: 50%; opacity: 0; transition: opacity 0.2s ease;
      transform: translate3d(-100px, -100px, 0);
    }
    .ms-cursor-dot {
      width: 7px; height: 7px; margin: -3.5px 0 0 -3.5px;
      background: var(--accent);
    }
    .ms-cursor-ring {
      width: 30px; height: 30px; margin: -15px 0 0 -15px;
      border: 1.5px solid color-mix(in srgb, var(--accent) 55%, var(--text));
      transition: width 0.22s cubic-bezier(0.16, 1, 0.3, 1),
                  height 0.22s cubic-bezier(0.16, 1, 0.3, 1),
                  margin 0.22s cubic-bezier(0.16, 1, 0.3, 1),
                  border-color 0.2s ease, opacity 0.2s ease;
    }
    body.ms-cursor-active .ms-cursor-dot,
    body.ms-cursor-active .ms-cursor-ring { opacity: 1; }
    body.ms-cursor-hover .ms-cursor-ring {
      width: 46px; height: 46px; margin: -23px 0 0 -23px;
      border-color: var(--accent);
      background: color-mix(in srgb, var(--accent) 8%, transparent);
    }

    @keyframes msMistA { 0% { transform: translate3d(0,0,0) scale(1); } 100% { transform: translate3d(-36px, 28px, 0) scale(1.08); } }
    @keyframes msMistB { 0% { transform: translate3d(0,0,0) scale(1); } 100% { transform: translate3d(34px, -28px, 0) scale(1.08); } }
    @keyframes msCrispRise {
      0% { opacity: 0.94; transform: translate3d(0, 10px, 0); }
      100% { opacity: 1; transform: translate3d(0, 0, 0); }
    }
    @keyframes msCameraFloat {
      0% { transform: scale(1) translate3d(0, 0, 0); }
      50% { transform: scale(1.038) translate3d(-0.8%, -0.6%, 0); }
      100% { transform: scale(1.015) translate3d(0.6%, -0.8%, 0); }
    }
    @keyframes msSheenSweep {
      0% { transform: translateX(-140%) skewX(-18deg); }
      40%, 100% { transform: translateX(260%) skewX(-18deg); }
    }
    @keyframes msPing {
      0% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--accent) 55%, transparent); }
      70% { box-shadow: 0 0 0 10px transparent; }
      100% { box-shadow: 0 0 0 0 transparent; }
    }
    @keyframes msModalPop {
      from { opacity: 0; transform: scale(0.95) translateY(12px); }
      to { opacity: 1; transform: scale(1) translateY(0); }
    }

    /* Masked Headline Crisp Entrance + Top-Lit Glossy Sheen Pills */
    h1 { animation: msCrispRise 0.55s cubic-bezier(0.2, 0.8, 0.2, 1) both; }
    .ms-glow-accent { color: var(--accent); }
    .dot-live { animation: msPing 2.2s ease-out infinite; }
    .btn-primary {
      position: relative; overflow: hidden;
      box-shadow: inset 0 1px 0 rgba(255,255,255,0.42), 0 10px 24px -10px color-mix(in srgb, var(--accent) 55%, transparent);
      transition: transform 0.22s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.2s, box-shadow 0.22s ease;
    }
    .btn-primary:hover {
      transform: translateY(-2px);
      box-shadow: inset 0 1px 0 rgba(255,255,255,0.55), 0 14px 30px -10px color-mix(in srgb, var(--accent) 70%, transparent);
    }
    .btn-primary:active { transform: scale(0.985); }
    .btn-primary::after {
      content: ""; position: absolute; top: 0; bottom: 0; left: 0; width: 44%;
      background: linear-gradient(100deg, transparent 25%, rgba(255,255,255,0.38) 50%, transparent 75%);
      transform: translateX(-140%) skewX(-18deg);
      animation: msSheenSweep 3.6s ease-in-out infinite;
      pointer-events: none;
    }

    /* 3D Perspective Tilt + Cursor Specular Glare + Scroll Parallax Media */
    [data-project-card] {
      position: relative; overflow: hidden;
      transform-style: preserve-3d; will-change: transform;
      transition: transform 0.38s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.35s ease, border-color 0.25s ease;
    }
    [data-project-card]::after {
      content: ""; position: absolute; inset: 0; pointer-events: none; opacity: 0;
      background: radial-gradient(380px circle at var(--mg-mx, 50%) var(--mg-my, 50%),
        color-mix(in srgb, var(--accent) 14%, rgba(255,255,255,0.12)) 0%, transparent 65%);
      transition: opacity 0.28s ease; z-index: 2;
    }
    [data-project-card]:hover::after { opacity: 1; }
    [data-project-card]:hover {
      box-shadow: 0 22px 46px -18px color-mix(in srgb, var(--accent) 38%, rgba(0,0,0,0.45));
      border-color: color-mix(in srgb, var(--accent) 55%, var(--border));
    }
    [data-project-card] img { transition: transform 0.65s cubic-bezier(0.16, 1, 0.3, 1); }
    [data-project-card]:hover img { transform: scale(1.055); }
    .t-photo img, .aww-preview img, .hero-photo img, .ds-portrait img, .ex-portrait img {
      animation: msCameraFloat 18s ease-in-out infinite alternate;
    }

    /* Below-the-fold Staggered Scroll Choreography */
    .mg-reveal-pending {
      opacity: 0; transform: translate3d(0, 20px, 0) scale(0.985);
      transition: opacity 0.6s ease, transform 0.68s cubic-bezier(0.2, 0.8, 0.2, 1);
    }
    .mg-reveal-in { opacity: 1 !important; transform: translate3d(0, 0, 0) scale(1) !important; }
    .p-modal.open .p-modal-box { animation: msModalPop 0.34s cubic-bezier(0.16, 1, 0.3, 1) both; }

    @media (hover: none), (pointer: coarse) {
      .ms-cursor-dot, .ms-cursor-ring { display: none !important; }
    }
    @media (prefers-reduced-motion: reduce) {
      .mg-mist, .btn-primary::after, h1, .dot-live, .t-photo img, .aww-preview img, .hero-photo img, .ds-portrait img, .ex-portrait img {
        animation: none !important;
      }
      .mg-reveal-pending { opacity: 1; transform: none; transition: none; }
      [data-project-card], [data-project-card] img { transition: none; }
      .ms-cursor-dot, .ms-cursor-ring { display: none !important; }
    }
"""

MOTION_GRAPHICS_HTML = """
  <div class="mg-scroll-progress" id="mgScrollBar" aria-hidden="true"></div>
  <div class="mg-backdrop" aria-hidden="true">
    <div class="mg-mist mg-mist-a"></div>
    <div class="mg-mist mg-mist-b"></div>
  </div>
  <div class="ms-cursor-dot" id="msCursorDot" aria-hidden="true"></div>
  <div class="ms-cursor-ring" id="msCursorRing" aria-hidden="true"></div>
"""

MOTION_GRAPHICS_JS = """
<script>
(function() {
  const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let isThumbFrame = false;
  try {
    isThumbFrame = !!(window.frameElement && window.frameElement.classList && window.frameElement.classList.contains('shot-iframe'));
  } catch (_) {}

  // 1. Scroll progress bar & smooth hero photo camera parallax
  const bar = document.getElementById('mgScrollBar');
  const parallaxImgs = !reduceMotion && !isThumbFrame
    ? Array.from(document.querySelectorAll('.t-photo img, .aww-preview img, .hero-photo img, .ds-portrait img, .ex-portrait img'))
    : [];
  const updScroll = () => {
    const sy = window.scrollY || 0;
    if (bar) {
      const h = document.documentElement.scrollHeight - window.innerHeight;
      const pct = h > 0 ? Math.min(1, Math.max(0, sy / h)) : 0;
      bar.style.transform = 'scaleX(' + pct + ')';
    }
    for (let i = 0; i < parallaxImgs.length; i++) {
      const shift = Math.min(18, sy * 0.03);
      parallaxImgs[i].style.objectPosition = '50% ' + (50 + shift * 0.4) + '%';
    }
  };
  if (bar || parallaxImgs.length) {
    window.addEventListener('scroll', updScroll, { passive: true });
    updScroll();
  }

  // 2. Smooth precision cursor dot + ring (desktop standalone & modal views)
  const dot = document.getElementById('msCursorDot');
  const ring = document.getElementById('msCursorRing');
  const hasFinePointer = window.matchMedia && window.matchMedia('(pointer: fine)').matches;
  if (dot && ring && hasFinePointer && !reduceMotion && !isThumbFrame) {
    let tx = -100, ty = -100, rx = -100, ry = -100, active = false, raf = null;
    const stepCursor = () => {
      rx += (tx - rx) * 0.18;
      ry += (ty - ry) * 0.18;
      dot.style.transform = 'translate3d(' + tx + 'px,' + ty + 'px,0)';
      ring.style.transform = 'translate3d(' + rx.toFixed(1) + 'px,' + ry.toFixed(1) + 'px,0)';
      if (Math.abs(tx - rx) > 0.2 || Math.abs(ty - ry) > 0.2) {
        raf = requestAnimationFrame(stepCursor);
      } else {
        raf = null;
      }
    };
    window.addEventListener('mousemove', e => {
      tx = e.clientX;
      ty = e.clientY;
      if (!active) {
        rx = tx; ry = ty; active = true;
        document.body.classList.add('ms-cursor-active');
      }
      if (!raf) raf = requestAnimationFrame(stepCursor);
    }, { passive: true });
    document.addEventListener('mouseleave', () => {
      active = false;
      document.body.classList.remove('ms-cursor-active', 'ms-cursor-hover');
    });
    document.addEventListener('mouseover', e => {
      const hit = e.target && e.target.closest('a, button, [data-project-card], input, summary');
      document.body.classList.toggle('ms-cursor-hover', !!hit);
    });
  }

  // 3. Cursor-tracking 3D tilt + radial specular spotlight on project cards
  if (!reduceMotion && !isThumbFrame) {
    document.querySelectorAll('[data-project-card]').forEach(card => {
      card.addEventListener('mousemove', e => {
        const r = card.getBoundingClientRect();
        const px = e.clientX - r.left;
        const py = e.clientY - r.top;
        card.style.setProperty('--mg-mx', px + 'px');
        card.style.setProperty('--mg-my', py + 'px');
        const rx = ((py / r.height) - 0.5) * -4.5;
        const ry = ((px / r.width) - 0.5) * 4.5;
        card.style.transform = 'perspective(950px) rotateX(' + rx.toFixed(2) + 'deg) rotateY(' + ry.toFixed(2) + 'deg) translateY(-4px)';
      });
      card.addEventListener('mouseleave', () => {
        card.style.transform = '';
      });
    });
  }

  // 4. Below-the-fold staggered crisp entrance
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
})();
</script>
"""
