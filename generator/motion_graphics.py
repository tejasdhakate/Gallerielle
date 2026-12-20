"""Handcrafted MotionSites-grade motion, transitions, and structural variant engine.

Applied universally across all 500 Gallerielle templates (`templates/portfolio-*.html`):
- 5 structural & surface theme variants (`tpl-var-0`..`tpl-var-4`) so templates sharing
  a layout family have distinct geometry, hero splits, and masonry rhythm
- CSS `@property` rotating conic border-beam on hovered cards & showcase frames
- Smooth transition animations on tab switches, filter changes, pricing toggles & modals
- Magnetic CTA buttons with expanding click ripple waves
- Bespoke infinite kinetic marquee ribbon per template (`skills`, `specialty`, `city`)
- Smooth scroll-linked camera parallax, pointer-reactive mist, animated stat counters,
  precision desktop cursor ring, and floating scroll-progress HUD dock
"""

import html

MOTION_GRAPHICS_CSS = """
    /* === Handcrafted Motion, Transitions & Structural Variations (Zero-SVG) === */
    @property --mg-beam-deg {
      syntax: '<angle>';
      initial-value: 0deg;
      inherits: false;
    }
    body { isolation: isolate; }

    .mg-scroll-progress {
      position: fixed; top: 0; left: 0; right: 0; height: 2.5px; z-index: 996;
      background: linear-gradient(90deg, var(--accent), var(--accent2));
      transform-origin: 0 50%; transform: scaleX(0); pointer-events: none;
      box-shadow: 0 0 12px color-mix(in srgb, var(--accent) 55%, transparent);
    }

    /* Ambient Atmospheric Mist & Variant Grid Layer */
    .mg-backdrop {
      position: fixed; inset: 0; z-index: -1; pointer-events: none; overflow: hidden;
    }
    .mg-mist {
      position: absolute; border-radius: 50%; will-change: transform;
      filter: blur(78px); opacity: 0.42; transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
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
    .mg-tex-grid {
      position: absolute; inset: 0; opacity: 0;
      background-image: radial-gradient(color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px);
      background-size: 28px 28px;
      mask-image: radial-gradient(ellipse at 50% 25%, black 10%, transparent 72%);
      -webkit-mask-image: radial-gradient(ellipse at 50% 25%, black 10%, transparent 72%);
    }
    body.tpl-var-4 .mg-tex-grid { opacity: 0.32; }
    body.mg-style-1 .mg-mist-a { top: 6%; left: -12%; right: auto; }
    body.mg-style-2 .mg-mist-a { opacity: 0.36; }
    body.mg-style-3 .mg-mist-b { bottom: auto; top: 28%; left: 55%; }
    body.mg-style-4 .mg-mist-a { width: clamp(360px, 50vw, 700px); opacity: 0.4; }

    /* Structural Diversity Variants (tpl-var-0..4) */
    @media (min-width: 900px) {
      body.tpl-var-1 .bento-grid .t-photo { order: -1; }
      body.tpl-var-1 .fv-hero > div:first-child,
      body.tpl-var-1 .ds-hero > div:first-child,
      body.tpl-var-1 .ex-hero > div:first-child { order: 2; }
      body.tpl-var-3 .grid-2 > :nth-child(even),
      body.tpl-var-3 .fv-grid > :nth-child(even) { transform: translateY(16px); }
    }
    body.tpl-var-1 [data-project-card],
    body.tpl-var-1 .tile { border-radius: 10px !important; }
    body.tpl-var-2 [data-project-card],
    body.tpl-var-2 .tile,
    body.tpl-var-2 .fv-calc {
      border-radius: 26px !important;
      backdrop-filter: blur(14px);
      box-shadow: inset 0 1px 0 rgba(255,255,255,0.12), 0 14px 36px -22px rgba(0,0,0,0.45);
    }
    body.tpl-var-3 [data-project-card] {
      border-radius: 16px !important;
      border-top: 2px solid color-mix(in srgb, var(--accent) 55%, var(--border)) !important;
    }
    body.tpl-var-4 [data-project-card],
    body.tpl-var-4 .tile { border-radius: 6px !important; }

    /* Precision Desktop Cursor Follower */
    .ms-cursor-dot, .ms-cursor-ring {
      position: fixed; top: 0; left: 0; pointer-events: none; z-index: 998;
      border-radius: 50%; opacity: 0;
      transform: translate3d(-100px, -100px, 0);
    }
    .ms-cursor-dot {
      width: 7px; height: 7px; margin: -3.5px 0 0 -3.5px;
      background: var(--accent); transition: opacity 0.2s ease;
    }
    .ms-cursor-ring {
      width: 32px; height: 32px; margin: -16px 0 0 -16px;
      border: 1.5px solid color-mix(in srgb, var(--accent) 58%, var(--text));
      transition: width 0.24s cubic-bezier(0.16, 1, 0.3, 1),
                  height 0.24s cubic-bezier(0.16, 1, 0.3, 1),
                  margin 0.24s cubic-bezier(0.16, 1, 0.3, 1),
                  border-color 0.2s ease, opacity 0.2s ease, background 0.2s ease;
    }
    body.ms-cursor-active .ms-cursor-dot,
    body.ms-cursor-active .ms-cursor-ring { opacity: 1; }
    body.ms-cursor-hover .ms-cursor-ring {
      width: 48px; height: 48px; margin: -24px 0 0 -24px;
      border-color: var(--accent);
      background: color-mix(in srgb, var(--accent) 10%, transparent);
    }

    /* Kinetic Marquee Ribbon */
    .ms-marquee-wrap {
      width: 100%; overflow: hidden; margin: 34px 0 42px; padding: 14px 0;
      border-top: 1px solid var(--border); border-bottom: 1px solid var(--border);
      background: color-mix(in srgb, var(--surface) 75%, transparent);
      mask-image: linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent);
      -webkit-mask-image: linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent);
    }
    .ms-marquee-track {
      display: flex; width: max-content; gap: 28px; align-items: center;
      animation: msMarqueeScroll 26s linear infinite;
    }
    .ms-marquee-wrap:hover .ms-marquee-track { animation-play-state: paused; }
    .ms-mq-item {
      display: inline-flex; align-items: center; gap: 10px; white-space: nowrap;
      font-family: var(--font-display); font-size: 0.92rem; font-weight: 600;
      letter-spacing: 0.02em; color: var(--text); opacity: 0.88;
    }
    .ms-mq-dot {
      width: 6px; height: 6px; border-radius: 50%; background: var(--accent);
      box-shadow: 0 0 8px var(--accent);
    }

    /* Floating Scroll Progress & Back-to-Top HUD Dock */
    .ms-scroll-dock {
      position: fixed; right: 20px; bottom: 20px; z-index: 940;
      display: inline-flex; align-items: center; gap: 10px;
      padding: 8px 14px; border-radius: 999px;
      background: color-mix(in srgb, var(--surface) 84%, transparent);
      color: var(--text); border: 1px solid var(--border);
      backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
      font-size: 0.76rem; font-weight: 700; cursor: pointer;
      box-shadow: 0 12px 28px -12px rgba(0,0,0,0.45);
      opacity: 0; transform: translateY(14px) scale(0.95); pointer-events: none;
      transition: opacity 0.28s ease, transform 0.32s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.2s ease;
    }
    .ms-scroll-dock.show { opacity: 1; transform: translateY(0) scale(1); pointer-events: auto; }
    .ms-scroll-dock:hover { border-color: var(--accent); transform: translateY(-2px); }
    .ms-scroll-dock b { color: var(--accent); font-variant-numeric: tabular-nums; }

    /* Keyframes */
    @keyframes msMistA { 0% { transform: translate3d(0,0,0) scale(1); } 100% { transform: translate3d(-36px, 28px, 0) scale(1.08); } }
    @keyframes msMistB { 0% { transform: translate3d(0,0,0) scale(1); } 100% { transform: translate3d(34px, -28px, 0) scale(1.08); } }
    @keyframes msBeamSpin { from { --mg-beam-deg: 0deg; } to { --mg-beam-deg: 360deg; } }
    @keyframes msCrispRise {
      0% { opacity: 0.92; transform: translate3d(0, 12px, 0); }
      100% { opacity: 1; transform: translate3d(0, 0, 0); }
    }
    @keyframes msCameraFloat {
      0% { transform: scale(1) translate3d(0, 0, 0); }
      50% { transform: scale(1.04) translate3d(-0.8%, -0.6%, 0); }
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
    @keyframes msMarqueeScroll {
      from { transform: translate3d(0, 0, 0); }
      to { transform: translate3d(-50%, 0, 0); }
    }
    @keyframes msPanelSwap {
      from { opacity: 0; transform: translate3d(0, 10px, 0) scale(0.99); }
      to { opacity: 1; transform: translate3d(0, 0, 0) scale(1); }
    }
    @keyframes msModalBackdropIn { from { opacity: 0; } to { opacity: 1; } }
    @keyframes msModalPop {
      from { opacity: 0; transform: scale(0.93) translateY(18px); }
      to { opacity: 1; transform: scale(1) translateY(0); }
    }
    @keyframes msRippleOut {
      from { transform: translate(-50%, -50%) scale(0); opacity: 0.55; }
      to { transform: translate(-50%, -50%) scale(3.2); opacity: 0; }
    }

    /* Typography, Buttons, Magnetic & Ripple Transitions */
    h1 { animation: msCrispRise 0.52s cubic-bezier(0.2, 0.8, 0.2, 1) both; }
    .dot-live { animation: msPing 2.2s ease-out infinite; }
    .btn-primary, .btn-ghost {
      position: relative; overflow: hidden;
      transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1), opacity 0.2s, border-color 0.22s, box-shadow 0.25s ease;
    }
    .btn-primary {
      box-shadow: inset 0 1px 0 rgba(255,255,255,0.42), 0 10px 24px -10px color-mix(in srgb, var(--accent) 55%, transparent);
    }
    .btn-primary:hover {
      box-shadow: inset 0 1px 0 rgba(255,255,255,0.55), 0 16px 34px -10px color-mix(in srgb, var(--accent) 72%, transparent);
    }
    .btn-primary::after {
      content: ""; position: absolute; top: 0; bottom: 0; left: 0; width: 44%;
      background: linear-gradient(100deg, transparent 25%, rgba(255,255,255,0.38) 50%, transparent 75%);
      transform: translateX(-140%) skewX(-18deg);
      animation: msSheenSweep 3.6s ease-in-out infinite;
      pointer-events: none;
    }
    .ms-ripple {
      position: absolute; width: 90px; height: 90px; border-radius: 50%;
      background: rgba(255,255,255,0.38); pointer-events: none;
      animation: msRippleOut 0.55s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    /* Rotating Conic Border-Beam + 3D Specular Hover on Cards */
    [data-project-card] {
      position: relative; overflow: hidden;
      transform-style: preserve-3d; will-change: transform;
      transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.38s ease, border-color 0.25s ease;
    }
    [data-project-card]::before {
      content: ""; position: absolute; inset: 0; border-radius: inherit; padding: 1.5px;
      background: conic-gradient(from var(--mg-beam-deg),
        transparent 0deg 255deg,
        color-mix(in srgb, var(--accent) 85%, white) 315deg,
        var(--accent2) 345deg,
        transparent 360deg);
      -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
      -webkit-mask-composite: xor;
      mask-composite: exclude;
      opacity: 0; pointer-events: none; z-index: 3;
      transition: opacity 0.28s ease;
      animation: msBeamSpin 4s linear infinite;
    }
    [data-project-card]:hover::before { opacity: 1; }
    [data-project-card]::after {
      content: ""; position: absolute; inset: 0; pointer-events: none; opacity: 0;
      background: radial-gradient(380px circle at var(--mg-mx, 50%) var(--mg-my, 50%),
        color-mix(in srgb, var(--accent) 16%, rgba(255,255,255,0.12)) 0%, transparent 65%);
      transition: opacity 0.28s ease; z-index: 2;
    }
    [data-project-card]:hover::after { opacity: 1; }
    [data-project-card]:hover {
      box-shadow: 0 24px 48px -18px color-mix(in srgb, var(--accent) 42%, rgba(0,0,0,0.48));
    }
    [data-project-card] img { transition: transform 0.68s cubic-bezier(0.16, 1, 0.3, 1); }
    [data-project-card]:hover img { transform: scale(1.06); }
    .t-photo img, .aww-preview img, .hero-photo img, .ds-portrait img, .ex-portrait img {
      animation: msCameraFloat 18s ease-in-out infinite alternate;
    }

    /* Panel, Filter & Modal Transitions */
    .ms-panel-swap { animation: msPanelSwap 0.38s cubic-bezier(0.22, 1, 0.36, 1) both; }
    .mg-reveal-pending {
      opacity: 0; transform: translate3d(0, 22px, 0) scale(0.985);
      transition: opacity 0.6s ease, transform 0.68s cubic-bezier(0.2, 0.8, 0.2, 1);
    }
    .mg-reveal-in { opacity: 1 !important; transform: translate3d(0, 0, 0) scale(1) !important; }
    .p-modal.open { animation: msModalBackdropIn 0.24s ease both; }
    .p-modal.open .p-modal-box { animation: msModalPop 0.36s cubic-bezier(0.16, 1, 0.3, 1) both; }
    .p-modal.open .p-modal-visual img { animation: msCameraFloat 12s ease-in-out infinite alternate; }
    .p-modal-visual .vis-dash-top, .p-modal-visual .vis-bar { padding-right: 48px; }
    .p-modal-visual .vis-corner { right: 62px; }

    @media (hover: none), (pointer: coarse) {
      .ms-cursor-dot, .ms-cursor-ring { display: none !important; }
    }
    @media (prefers-reduced-motion: reduce) {
      .mg-mist, .btn-primary::after, h1, .dot-live, .ms-marquee-track,
      .t-photo img, .aww-preview img, .hero-photo img, .ds-portrait img, .ex-portrait img,
      [data-project-card]::before {
        animation: none !important;
      }
      .mg-reveal-pending { opacity: 1; transform: none; transition: none; }
      [data-project-card], [data-project-card] img, .btn-primary, .btn-ghost { transition: none; }
      .ms-cursor-dot, .ms-cursor-ring { display: none !important; }
    }
"""


def build_kinetic_marquee(p: dict) -> str:
    items = list(p.get("skills", [])) + [
        p.get("specialty", ""),
        p.get("cityShort", ""),
        p.get("availability", ""),
    ]
    clean = [x.strip() for x in items if x and x.strip()]
    if not clean:
        return ""
    # Duplicate items twice for seamless -50% infinite loop
    track_items = "".join(
        f'<span class="ms-mq-item"><i class="ms-mq-dot" aria-hidden="true"></i>{html.escape(txt)}</span>'
        for txt in (clean * 2)
    )
    return f"""
  <div class="ms-marquee-wrap" aria-label="Capabilities highlight strip">
    <div class="ms-marquee-track">{track_items}</div>
  </div>
"""


MOTION_GRAPHICS_HTML = """
  <div class="mg-scroll-progress" id="mgScrollBar" aria-hidden="true"></div>
  <div class="mg-backdrop" aria-hidden="true">
    <div class="mg-mist mg-mist-a"></div>
    <div class="mg-mist mg-mist-b"></div>
    <div class="mg-tex-grid"></div>
  </div>
  <button id="msScrollDock" type="button" class="ms-scroll-dock" aria-label="Scroll back to top">
    <b id="msScrollPct">0%</b>
    <span>↑ Top</span>
  </button>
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

  // 1. Scroll progress bar, floating dock HUD, and hero camera parallax
  const bar = document.getElementById('mgScrollBar');
  const dock = document.getElementById('msScrollDock');
  const dockPct = document.getElementById('msScrollPct');
  const parallaxImgs = !reduceMotion && !isThumbFrame
    ? Array.from(document.querySelectorAll('.t-photo img, .aww-preview img, .hero-photo img, .ds-portrait img, .ex-portrait img'))
    : [];
  const updScroll = () => {
    const sy = window.scrollY || 0;
    const h = document.documentElement.scrollHeight - window.innerHeight;
    const pct = h > 0 ? Math.min(1, Math.max(0, sy / h)) : 0;
    if (bar) bar.style.transform = 'scaleX(' + pct + ')';
    if (dock && dockPct && !isThumbFrame) {
      dockPct.textContent = Math.round(pct * 100) + '%';
      dock.classList.toggle('show', sy > 180);
    }
    for (let i = 0; i < parallaxImgs.length; i++) {
      const shift = Math.min(20, sy * 0.035);
      parallaxImgs[i].style.objectPosition = '50% ' + (50 + shift * 0.42) + '%';
    }
  };
  if (dock && !isThumbFrame) {
    dock.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  }
  window.addEventListener('scroll', updScroll, { passive: true });
  updScroll();

  if (reduceMotion || isThumbFrame) return;

  // 2. Smooth precision cursor dot + ring & subtle mist pointer parallax
  const dot = document.getElementById('msCursorDot');
  const ring = document.getElementById('msCursorRing');
  const mistA = document.querySelector('.mg-mist-a');
  const hasFinePointer = window.matchMedia && window.matchMedia('(pointer: fine)').matches;
  if (dot && ring && hasFinePointer) {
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
      if (mistA) {
        const mx = ((tx / (window.innerWidth || 1200)) - 0.5) * -24;
        const my = ((ty / (window.innerHeight || 800)) - 0.5) * -18;
        mistA.style.marginLeft = mx.toFixed(1) + 'px';
        mistA.style.marginTop = my.toFixed(1) + 'px';
      }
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

  // 3. Magnetic CTA buttons & click ripple feedback
  document.querySelectorAll('.btn-primary, .btn-ghost').forEach(btn => {
    btn.addEventListener('mousemove', e => {
      const r = btn.getBoundingClientRect();
      const dx = (e.clientX - (r.left + r.width / 2)) * 0.16;
      const dy = (e.clientY - (r.top + r.height / 2)) * 0.22;
      btn.style.transform = 'translate3d(' + dx.toFixed(1) + 'px,' + (dy - 1.5).toFixed(1) + 'px,0)';
    });
    btn.addEventListener('mouseleave', () => {
      btn.style.transform = '';
    });
    btn.addEventListener('click', e => {
      const r = btn.getBoundingClientRect();
      const rip = document.createElement('span');
      rip.className = 'ms-ripple';
      rip.style.left = (e.clientX ? e.clientX - r.left : r.width / 2) + 'px';
      rip.style.top = (e.clientY ? e.clientY - r.top : r.height / 2) + 'px';
      btn.appendChild(rip);
      setTimeout(() => rip.remove(), 580);
    });
  });

  // 4. Cursor-tracking 3D tilt + radial specular spotlight on project cards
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

  // 5. Smooth transition animations whenever interactive tabs, filters, or toggles switch
  function animateSwap(el) {
    if (!el) return;
    el.classList.remove('ms-panel-swap');
    void el.offsetWidth;
    el.classList.add('ms-panel-swap');
  }
  document.addEventListener('click', e => {
    const t = e.target && e.target.closest(
      '[data-svc-tab], [data-spec-tab], [data-roas-btn], [data-term-cmd], [data-niche-tab], [data-api-ep], [data-ai-prompt], [data-pick-btn], #engageToggle, #saasPlanToggle'
    );
    if (t) {
      ['svcDetailBox', 'specPanel', 'roasPanel', 'termOutput', 'nicheTabPanel', 'apiJsonOut', 'aiStreamOut', 'engagePrice'].forEach(id => {
        animateSwap(document.getElementById(id));
      });
    }
    const fbtn = e.target && e.target.closest('[data-filter-btn]');
    if (fbtn) {
      setTimeout(() => {
        let step = 0;
        document.querySelectorAll('[data-project-card]').forEach(c => {
          if (c.style.display !== 'none') {
            c.style.animationDelay = (step * 45) + 'ms';
            animateSwap(c);
            step++;
          }
        });
      }, 15);
    }
  });

  // 6. Below-the-fold staggered entrance + animated stat counters
  if ('IntersectionObserver' in window) {
    const targets = document.querySelectorAll('[data-project-card], .tile, .bento-case, .fv-card, .hud-card, section, .ms-marquee-wrap');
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

    // Smooth numeric count-up for hero / stat numbers
    const statEls = document.querySelectorAll('.ex-stats strong, .stats strong, .fv-calc strong');
    const statIo = new IntersectionObserver((entries) => {
      entries.forEach(en => {
        if (!en.isIntersecting) return;
        statIo.unobserve(en.target);
        const raw = (en.target.textContent || '').trim();
        const m = raw.match(/^([^0-9.-]*)([0-9]+(?:\\.[0-9]+)?)(.*)$/);
        if (!m) return;
        const prefix = m[1], target = parseFloat(m[2]), suffix = m[3];
        if (!isFinite(target) || target <= 0 || target > 100000) return;
        const isFloat = m[2].includes('.');
        let frameIdx = 0;
        const totalFrames = 24;
        const tick = () => {
          frameIdx++;
          const val = target * (1 - Math.pow(1 - frameIdx / totalFrames, 3));
          en.target.textContent = prefix + (isFloat ? val.toFixed(1) : Math.round(val)) + suffix;
          if (frameIdx < totalFrames) requestAnimationFrame(tick);
          else en.target.textContent = raw;
        };
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.2 });
    statEls.forEach(el => statIo.observe(el));
  }
})();
</script>
"""
