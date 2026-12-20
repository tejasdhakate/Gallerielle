import html
import json
import os
from extended_layouts import EXTENDED_JS, EXTENDED_RENDERERS
from extended_layouts_301_500 import NICHE_301_JS, NICHE_301_RENDERERS
from motion_graphics import MOTION_GRAPHICS_CSS, MOTION_GRAPHICS_HTML, MOTION_GRAPHICS_JS, build_kinetic_marquee
from ui_mockups import SHARED_VISUAL_CSS, get_project_photo, img_tag, render_project_visual, resolve_src

SHARED_JS = """
<script>
(function() {
  const modal = document.getElementById('projectModal');
  const modalTitle = document.getElementById('modalTitle');
  const modalCat = document.getElementById('modalCat');
  const modalMetric = document.getElementById('modalMetric');
  const modalSummary = document.getElementById('modalSummary');
  const modalVisual = document.getElementById('modalVisual');
  const closeBtn = document.getElementById('modalClose');

  function openProject(el) {
    if (!modal) return;
    modalTitle.textContent = el.dataset.title;
    modalCat.textContent = el.dataset.cat + ' · ' + el.dataset.year;
    modalMetric.textContent = el.dataset.metric;
    modalSummary.textContent = el.dataset.summary;
    const vis = el.querySelector('.vis-photo-wrap, .vis-split-photo, .vis-ui, .proj-media, .ad-img, .bl-img, .shop-img, .ce-img, .ks-img, .he-img, .cm-img, img');
    modalVisual.innerHTML = vis ? vis.outerHTML : '';
    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  document.querySelectorAll('[data-project-card]').forEach(el => {
    el.addEventListener('click', () => openProject(el));
  });

  function closeModal() {
    if (!modal) return;
    modal.classList.remove('open');
    document.body.style.overflow = '';
  }
  if (closeBtn) closeBtn.addEventListener('click', closeModal);
  if (modal) {
    modal.addEventListener('click', e => { if (e.target === modal) closeModal(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });
  }

  // Filter buttons
  document.querySelectorAll('[data-filter-btn]').forEach(btn => {
    btn.addEventListener('click', () => {
      const cat = btn.dataset.filterBtn;
      document.querySelectorAll('[data-filter-btn]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('[data-project-card]').forEach(card => {
        card.style.display = (cat === 'all' || card.dataset.cat.toLowerCase().includes(cat.toLowerCase())) ? '' : 'none';
      });
    });
  });

  // Copy email
  document.querySelectorAll('[data-copy-email]').forEach(btn => {
    btn.addEventListener('click', () => {
      const email = btn.dataset.copyEmail;
      if (navigator.clipboard) navigator.clipboard.writeText(email).catch(() => {});
      const orig = btn.textContent;
      btn.textContent = 'Copied: ' + email;
      setTimeout(() => { btn.textContent = orig; }, 2200);
    });
  });

  // Awwwards hover-swap project preview
  const previewSlot = document.getElementById('awwPreviewSlot');
  document.querySelectorAll('[data-hover-preview]').forEach(row => {
    row.addEventListener('mouseenter', () => {
      document.querySelectorAll('[data-hover-preview]').forEach(r => r.classList.remove('active'));
      row.classList.add('active');
      if (previewSlot) {
        previewSlot.textContent = '';
        const pImg = document.createElement('img');
        pImg.src = row.dataset.img || '';
        pImg.alt = '';
        pImg.style.cssText = 'width:100%;height:100%;object-fit:cover;display:block;';
        pImg.onerror = function() { this.onerror = null; this.src = row.dataset.fb || ''; };
        const cap = document.createElement('div');
        cap.className = 'aww-cap';
        const sp = document.createElement('span');
        sp.textContent = row.dataset.cat || '';
        const st = document.createElement('strong');
        st.textContent = row.dataset.metric || '';
        cap.appendChild(sp);
        cap.appendChild(st);
        previewSlot.appendChild(pImg);
        previewSlot.appendChild(cap);
      }
    });
  });

  // Executive interactive service tabs
  document.querySelectorAll('[data-svc-tab]').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('[data-svc-tab]').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      const out = document.getElementById('svcDetailBox');
      if (out) {
        out.innerHTML = '<span style="color:var(--accent);font-weight:700;font-size:0.85rem;">DISCIPLINE ' + tab.dataset.num + '</span><h3 style="font-size:1.8rem;margin:10px 0 12px;">' + tab.dataset.title + '</h3><p style="color:var(--muted);font-size:1.02rem;line-height:1.7;">' + tab.dataset.desc + '</p>';
      }
    });
  });

  // Gradient SaaS Pricing/Engagement Toggle
  const toggleBtn = document.getElementById('engageToggle');
  if (toggleBtn) {
    toggleBtn.addEventListener('click', () => {
      const isRetainer = toggleBtn.dataset.mode === 'sprint';
      toggleBtn.dataset.mode = isRetainer ? 'retainer' : 'sprint';
      toggleBtn.textContent = isRetainer ? 'Switch to Fixed Sprint' : 'Switch to Monthly Retainer';
      const priceEl = document.getElementById('engagePrice');
      const descEl = document.getElementById('engageDesc');
      if (priceEl && descEl) {
        priceEl.textContent = isRetainer ? '$7,800 / mo' : '$12,500 / sprint';
        descEl.textContent = isRetainer
          ? 'Embedded senior design & frontend velocity with weekly shipping cadence and Slack access.'
          : '4-week focused zero-to-one product launch, design system, or high-converting flagship site.';
      }
    });
  }

  // Spotlight cursor glow
  document.querySelectorAll('.spot-card').forEach(card => {
    card.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      card.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  // Minimal Terminal Command Palette (Cmd/Ctrl + K)
  const cmdOverlay = document.getElementById('cmdPalette');
  const cmdTrigger = document.getElementById('cmdTrigger');
  if (cmdOverlay) {
    const toggleCmd = () => cmdOverlay.classList.toggle('open');
    if (cmdTrigger) cmdTrigger.addEventListener('click', toggleCmd);
    document.addEventListener('keydown', e => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        toggleCmd();
      } else if (e.key === 'Escape') {
        cmdOverlay.classList.remove('open');
      }
    });
    cmdOverlay.addEventListener('click', e => { if (e.target === cmdOverlay) cmdOverlay.classList.remove('open'); });
  }

  // Live clock for Bento OS
  const clockEl = document.getElementById('liveClock');
  if (clockEl) {
    const tick = () => {
      clockEl.textContent = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
    };
    tick();
    setInterval(tick, 1000);
  }

  // Contact form
  const form = document.getElementById('contactForm');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const status = document.getElementById('formStatus');
      if (status) {
        status.textContent = 'Message delivered — expect a response within 24 hours.';
        status.style.opacity = '1';
      }
      form.reset();
    });
  }
})();
</script>
"""


def common_modal_html() -> str:
    return """
  <div id="projectModal" class="p-modal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="p-modal-box">
      <button id="modalClose" class="p-modal-close" aria-label="Close modal">&times;</button>
      <div id="modalVisual" class="p-modal-visual"></div>
      <div class="p-modal-body">
        <div class="p-modal-meta">
          <span id="modalCat" class="p-badge"></span>
          <span id="modalMetric" class="p-badge accent"></span>
        </div>
        <h3 id="modalTitle"></h3>
        <p id="modalSummary"></p>
      </div>
    </div>
  </div>
"""


def project_attrs(pr: dict) -> str:
    return (
        f'data-project-card data-title="{html.escape(pr["title"])}" '
        f'data-cat="{html.escape(pr["category"])}" data-year="{html.escape(pr["year"])}" '
        f'data-metric="{html.escape(pr["metric"])}" data-summary="{html.escape(pr["summary"])}"'
    )


def base_css(p: dict) -> str:
    pal = p["palette"]
    fonts = p["fonts"]
    return f"""
    :root {{
      --bg: {pal['bg']};
      --surface: {pal['surface']};
      --surface2: {pal['surface2']};
      --text: {pal['text']};
      --muted: {pal['muted']};
      --accent: {pal['accent']};
      --accent2: {pal['accent2']};
      --border: {pal['border']};
      --font-display: {fonts['display']};
      --font-body: {fonts['body']};
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      background: var(--bg); color: var(--text); font-family: var(--font-body);
      line-height: 1.6; -webkit-font-smoothing: antialiased; overflow-x: hidden;
    }}
    a {{ color: inherit; text-decoration: none; }}
    img {{ max-width: 100%; display: block; }}
    h1, h2, h3, h4 {{ font-family: var(--font-display); line-height: 1.08; letter-spacing: -0.025em; }}
    .container {{ width: min(1200px, 92vw); margin: 0 auto; }}
    {SHARED_VISUAL_CSS}
    .btn-primary {{
      display: inline-flex; align-items: center; gap: 8px;
      background: var(--accent); color: #fff; padding: 12px 22px;
      border-radius: 999px; font-weight: 600; font-size: 0.92rem; border: none; cursor: pointer;
      transition: transform 0.2s ease, opacity 0.2s ease;
    }}
    .btn-primary:hover {{ transform: translateY(-2px); opacity: 0.92; }}
    .btn-ghost {{
      display: inline-flex; align-items: center; gap: 8px;
      background: transparent; color: var(--text); padding: 11px 20px;
      border-radius: 999px; font-weight: 600; font-size: 0.92rem;
      border: 1px solid var(--border); cursor: pointer; transition: border-color 0.2s ease;
    }}
    .btn-ghost:hover {{ border-color: var(--accent); }}
    .dot-live {{
      width: 8px; height: 8px; border-radius: 50%; background: #10b981; display: inline-block;
      box-shadow: 0 0 0 4px rgba(16,185,129,0.22);
    }}
    .p-modal {{
      position: fixed; inset: 0; background: rgba(0,0,0,0.75); backdrop-filter: blur(10px);
      display: none; align-items: center; justify-content: center; padding: 20px; z-index: 999;
    }}
    .p-modal.open {{ display: flex; }}
    .p-modal-box {{
      width: min(740px, 95vw); background: var(--surface); color: var(--text);
      border: 1px solid var(--border); border-radius: 22px; overflow: hidden; position: relative;
      box-shadow: 0 32px 80px rgba(0,0,0,0.5);
    }}
    .p-modal-close {{
      position: absolute; top: 14px; right: 14px; width: 38px; height: 38px; border-radius: 50%;
      border: 1px solid var(--border); background: var(--surface); color: var(--text);
      font-size: 1.4rem; cursor: pointer; z-index: 5;
    }}
    .p-modal-body {{ padding: 26px 28px; }}
    .p-modal-meta {{ display: flex; gap: 10px; margin-bottom: 10px; }}
    .p-badge {{ font-size: 0.76rem; padding: 4px 11px; border-radius: 999px; background: var(--surface2); color: var(--muted); font-weight: 600; }}
    .p-badge.accent {{ color: var(--accent); background: color-mix(in srgb, var(--accent) 16%, transparent); }}
    .p-modal-body h3 {{ font-size: 1.7rem; margin-bottom: 8px; }}
    .p-modal-body p {{ color: var(--muted); }}
    """


# 1. BENTO ENGINEER (5 Distinct Bento OS Compositions across instances)
def render_bento_engineer(p: dict) -> str:
    bvar = ((p["index"] - 1) // 10) % 5
    cells = []
    for i in range(7 * 14):
        lvl = (p["index"] * 13 + i * 7) % 5
        op = [0.08, 0.25, 0.45, 0.72, 1.0][lvl]
        cells.append(f'<i style="opacity:{op};background:var(--accent);"></i>')
    heatmap = "".join(cells)
    rows = ""
    for idx, pr in enumerate(p["projects"]):
        vis = render_project_visual(pr, p)
        rev = "row-rev" if idx % 2 == 1 else ""
        rows += f'''<article class="bento-case {rev}" {project_attrs(pr)}>
          <div class="bento-case-vis">{vis}</div>
          <div class="bento-case-copy">
            <span class="mono-tag">0{idx+1} · {html.escape(pr['category'])} · {html.escape(pr['year'])}</span>
            <h3>{html.escape(pr['title'])}</h3>
            <p>{html.escape(pr['summary'])}</p>
            <div class="bento-case-foot"><strong>{html.escape(pr['metric'])}</strong><span>Inspect Case Study ↗</span></div>
          </div>
        </article>'''

    variant_css = ""
    if bvar == 1:
        variant_css = """
        .bento-grid { grid-template-columns: 320px 1fr 270px; align-items: stretch; }
        .t-photo { grid-column: 1; grid-row: 1 / span 3; min-height: 440px; }
        .t-intro { grid-column: 2; grid-row: 1 / span 3; min-height: 440px; }
        .t-clock { grid-column: 3; grid-row: 1; }
        .t-stack { grid-column: 3; grid-row: 2; }
        .t-heat { grid-column: 3; grid-row: 3; }
        .heat-grid { grid-template-columns: repeat(10, 1fr); }
        .bento-work-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; }
        .bento-work-grid .bento-case { grid-template-columns: 1fr; margin-bottom: 0; }
        .bento-work-grid .bento-case.row-rev .bento-case-vis { order: 0; }
        """
    elif bvar == 2:
        variant_css = """
        .bento-grid { grid-template-columns: repeat(12, 1fr); }
        .t-stack { grid-column: span 4; grid-row: 1; }
        .t-clock { grid-column: span 3; grid-row: 1; }
        .t-heat { grid-column: span 5; grid-row: 1; }
        .t-intro { grid-column: span 7; grid-row: 2; }
        .t-photo { grid-column: span 5; grid-row: 2; min-height: 320px; }
        """
    elif bvar == 3:
        variant_css = """
        .bento-grid { grid-template-columns: repeat(12, 1fr); }
        .t-intro { grid-column: span 12; text-align: center; align-items: center; min-height: 290px; }
        .t-intro p { margin-left: auto; margin-right: auto; }
        .t-intro .bento-cta-row { justify-content: center; }
        .t-photo { grid-column: span 4; min-height: 240px; }
        .t-heat { grid-column: span 5; }
        .t-stack { grid-column: span 3; }
        .t-clock { grid-column: span 12; flex-direction: row !important; align-items: center; }
        """
    elif bvar == 4:
        variant_css = """
        .bento-grid { grid-template-columns: 360px 1fr; }
        .t-photo { grid-column: 1; grid-row: 1; min-height: 280px; }
        .t-clock { grid-column: 1; grid-row: 2; }
        .t-intro { grid-column: 2; grid-row: 1; min-height: 280px; }
        .t-heat { grid-column: 2; grid-row: 2; }
        .t-stack { grid-column: 1 / span 2; }
        .bento-work-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; }
        .bento-work-grid .bento-case { grid-template-columns: 1fr; margin-bottom: 0; }
        """

    work_cls = "bento-work-grid" if bvar in (1, 4) else ""

    css = base_css(p) + """
    .bento-top { padding: 26px 0 18px; display: flex; justify-content: space-between; align-items: center; font-size: 0.88rem; }
    .bento-grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 16px; margin-bottom: 64px; }
    .tile { background: var(--surface); border: 1px solid var(--border); border-radius: 24px; padding: 26px; overflow: hidden; position: relative; }
    .t-intro { grid-column: span 8; display: flex; flex-direction: column; justify-content: space-between; min-height: 340px; }
    .t-intro h1 { font-size: clamp(2.2rem, 4.4vw, 3.6rem); margin: 16px 0; }
    .t-photo { grid-column: span 4; padding: 0; min-height: 340px; }
    .t-photo img { width: 100%; height: 100%; object-fit: cover; }
    .t-photo-cap { position: absolute; bottom: 14px; left: 14px; right: 14px; background: rgba(9,9,11,0.78); backdrop-filter: blur(10px); padding: 10px 14px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.12); display: flex; justify-content: space-between; font-size: 0.8rem; }
    .t-heat { grid-column: span 5; }
    .heat-grid { display: grid; grid-template-columns: repeat(14, 1fr); gap: 4px; margin-top: 14px; }
    .heat-grid i { aspect-ratio: 1; border-radius: 3px; display: block; }
    .t-stack { grid-column: span 4; }
    .t-clock { grid-column: span 3; display: flex; flex-direction: column; justify-content: space-between; }
    .mono-tag { font-family: 'JetBrains Mono', monospace; font-size: 0.76rem; color: var(--accent); text-transform: uppercase; letter-spacing: 0.06em; }
    .stack-pills { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 14px; }
    .stack-pills span { font-size: 0.78rem; padding: 5px 10px; border-radius: 8px; background: var(--surface2); border: 1px solid var(--border); }
    .bento-case { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 28px; align-items: center; background: var(--surface); border: 1px solid var(--border); border-radius: 24px; overflow: hidden; margin-bottom: 24px; cursor: pointer; transition: border-color 0.25s; }
    .bento-case:hover { border-color: var(--accent); }
    .bento-case.row-rev .bento-case-vis { order: 2; }
    .bento-case-copy { padding: 32px; }
    .bento-case-copy h3 { font-size: 1.85rem; margin: 10px 0 12px; }
    .bento-case-copy p { color: var(--muted); margin-bottom: 22px; }
    .bento-case-foot { display: flex; justify-content: space-between; align-items: center; padding-top: 16px; border-top: 1px solid var(--border); font-size: 0.9rem; }
    .bento-case-foot strong { color: var(--accent); }
    """ + variant_css + """
    @media (max-width: 900px) { .bento-grid, .bento-work-grid { grid-template-columns: 1fr !important; } .t-intro, .t-photo, .t-heat, .t-stack, .t-clock { grid-column: auto !important; grid-row: auto !important; } .bento-case { grid-template-columns: 1fr; } .bento-case.row-rev .bento-case-vis { order: 0; } }
    """
    return f"""
    <div class="container" style="padding-bottom:64px;">
      <header class="bento-top">
        <strong style="font-family:var(--font-display);">{html.escape(p['name'])} <span style="color:var(--muted);font-weight:400;">/ {html.escape(p['handle'])}</span></strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">{html.escape(p['email'])}</button>
      </header>
      <section class="bento-grid">
        <div class="tile t-intro">
          <div>
            <span class="mono-tag"><span class="dot-live"></span> {html.escape(p['availability'])}</span>
            <h1>{html.escape(p['role'])} building <span style="color:var(--accent);">{html.escape(p['specialty'])}</span>.</h1>
          </div>
          <div>
            <p style="color:var(--muted);max-width:600px;margin-bottom:20px;">{html.escape(p['tagline'])} {html.escape(p['bio'])}</p>
            <div class="bento-cta-row" style="display:flex;gap:12px;flex-wrap:wrap;"><a href="#work" class="btn-primary">View Shipped Work</a><button class="btn-ghost" data-copy-email="{html.escape(p['email'])}">Copy Email</button></div>
          </div>
        </div>
        <div class="tile t-photo">
          {img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}
          <div class="t-photo-cap"><span>{html.escape(p['city'])}</span><strong style="color:var(--accent);">{html.escape(p['stats'][0]['value'])}</strong></div>
        </div>
        <div class="tile t-heat">
          <div style="display:flex;justify-content:space-between;align-items:center;"><span class="mono-tag">Shipping Activity</span><span style="font-size:0.8rem;color:var(--muted);">{html.escape(p['stats'][1]['value'])}</span></div>
          <div class="heat-grid">{heatmap}</div>
        </div>
        <div class="tile t-stack">
          <span class="mono-tag">Core Stack</span>
          <div class="stack-pills">{"".join(f'<span>{html.escape(s)}</span>' for s in p['skills'])}</div>
        </div>
        <div class="tile t-clock">
          <span class="mono-tag">Local Time</span>
          <strong id="liveClock" style="font-family:'JetBrains Mono',monospace;font-size:1.7rem;margin:10px 0;">00:00:00</strong>
          <span style="color:var(--muted);font-size:0.84rem;">{html.escape(p['cityShort'])} · {html.escape(p['stats'][2]['value'])} CSAT</span>
        </div>
      </section>
      <section id="work">
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:24px;">
          <h2 style="font-size:2.1rem;">Selected Architecture & Products</h2>
          <span class="mono-tag">Click row to inspect</span>
        </div>
        <div class="{work_cls}">{rows}</div>
      </section>
      <footer style="margin-top:48px;padding-top:24px;border-top:1px solid var(--border);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;color:var(--muted);font-size:0.88rem;">
        <span>© 2026 {html.escape(p['name'])}</span><span>{html.escape(p['clients'][0])} · {html.escape(p['clients'][1])} · {html.escape(p['clients'][2])}</span>
      </footer>
    </div>""", css


# 2. AWWWARDS EDITORIAL (Dark Luxury + Hover-Reveal Interactive Project Table)
def render_awwwards_editorial(p: dict) -> str:
    first_src, first_fb = get_project_photo(p['projects'][0], p)
    table_rows = ""
    for i, pr in enumerate(p["projects"]):
        p_src, p_fb = get_project_photo(pr, p)
        active = "active" if i == 0 else ""
        table_rows += f'''<div class="aww-row {active}" data-hover-preview data-img="{html.escape(resolve_src(p_src))}" data-fb="{html.escape(resolve_src(p_fb))}" {project_attrs(pr)}>
          <span class="aww-num">0{i+1}</span>
          <div class="aww-main"><h3>{html.escape(pr['title'])}</h3><p>{html.escape(pr['summary'])}</p></div>
          <span class="aww-cat">{html.escape(pr['category'])}</span>
          <span class="aww-met">{html.escape(pr['metric'])} ↗</span>
        </div>'''
    css = base_css(p) + """
    .aww-nav { display: flex; justify-content: space-between; align-items: center; padding: 26px 0; border-bottom: 1px solid var(--border); font-size: 0.82rem; text-transform: uppercase; letter-spacing: 0.12em; }
    .aww-hero { padding: 64px 0 40px; }
    .aww-hero h1 { font-size: clamp(2.8rem, 6.4vw, 5.4rem); line-height: 0.95; margin-bottom: 28px; }
    .aww-hero h1 em { font-style: italic; color: var(--accent); font-weight: 500; }
    .aww-banner { width: 100%; aspect-ratio: 21 / 8; border-radius: 18px; overflow: hidden; border: 1px solid var(--border); position: relative; }
    .aww-banner img { width: 100%; height: 100%; object-fit: cover; }
    .aww-work { padding: 72px 0; display: grid; grid-template-columns: 1.25fr 0.75fr; gap: 40px; align-items: start; border-bottom: 1px solid var(--border); }
    .aww-row { display: grid; grid-template-columns: 44px 1fr auto auto; gap: 16px; align-items: center; padding: 24px 14px; border-bottom: 1px solid var(--border); cursor: pointer; transition: background 0.2s, padding-left 0.2s; }
    .aww-row:hover, .aww-row.active { background: var(--surface); padding-left: 22px; }
    .aww-num { font-family: 'JetBrains Mono', monospace; color: var(--accent); font-size: 0.85rem; }
    .aww-main h3 { font-size: 1.45rem; margin-bottom: 4px; }
    .aww-main p { color: var(--muted); font-size: 0.88rem; }
    .aww-cat { color: var(--muted); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.08em; }
    .aww-met { color: var(--accent); font-weight: 700; font-size: 0.88rem; white-space: nowrap; }
    .aww-sticky { position: sticky; top: 32px; aspect-ratio: 4 / 5; border-radius: 20px; overflow: hidden; border: 1px solid var(--border); background: var(--surface); }
    .aww-cap { position: absolute; bottom: 16px; left: 16px; right: 16px; background: rgba(8,8,10,0.82); backdrop-filter: blur(10px); padding: 12px 16px; border-radius: 12px; display: flex; justify-content: space-between; font-size: 0.85rem; }
    .aww-bio { padding: 64px 0; display: grid; grid-template-columns: 180px 1fr 1fr; gap: 36px; align-items: start; }
    .aww-bio img { width: 180px; aspect-ratio: 1; object-fit: cover; border-radius: 16px; }
    @media (max-width: 900px) { .aww-work, .aww-bio, .aww-row { grid-template-columns: 1fr; } .aww-sticky { display: none; } }
    """
    return f"""
    <div class="container">
      <header class="aww-nav">
        <span>{html.escape(p['name'])}</span>
        <span>{html.escape(p['role'])}</span>
        <a href="#contact" style="color:var(--accent);">{html.escape(p['availability'])} ↗</a>
      </header>
      <section class="aww-hero">
        <h1>{html.escape(p['tagline'].split(',')[0])}, <em>{html.escape(p['cityShort'])}</em>.</h1>
        <div class="aww-banner">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
      </section>
      <section class="aww-work">
        <div>
          <span style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.15em;color:var(--accent);display:block;margin-bottom:14px;">Selected Index (Hover or Click)</span>
          {table_rows}
        </div>
        <aside id="awwPreviewSlot" class="aww-sticky">
          {img_tag(first_src, first_fb, '', style='width:100%;height:100%;object-fit:cover;display:block;', lazy=False)}
          <div class="aww-cap"><span>{html.escape(p['projects'][0]['category'])}</span><strong>{html.escape(p['projects'][0]['metric'])}</strong></div>
        </aside>
      </section>
      <section id="contact" class="aww-bio">
        {img_tag(p['portrait'], p['portraitFallback'], p['name'])}
        <div>
          <h2 style="font-size:1.8rem;margin-bottom:12px;">Practice & Philosophy</h2>
          <p style="color:var(--muted);">{html.escape(p['bio'])}</p>
        </div>
        <div>
          <h2 style="font-size:1.8rem;margin-bottom:12px;">Direct Inquiry</h2>
          <p style="color:var(--muted);margin-bottom:18px;">“{html.escape(p['testimonials'][0]['quote'])}” — {html.escape(p['testimonials'][0]['author'])}</p>
          <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">{html.escape(p['email'])}</button>
        </div>
      </section>
    </div>""", css


# 3. SWISS BRUTALIST (0px corners, 1px Gridlines, Marquee, Spec Matrix)
def render_swiss_brutalist(p: dict) -> str:
    cards = ""
    for i, pr in enumerate(p["projects"]):
        vis = render_project_visual(pr, p)
        cards += f'''<article class="sw-cell" {project_attrs(pr)}>
          <div class="sw-cell-head"><span>PROJECT 0{i+1}</span><span>{html.escape(pr['year'])}</span></div>
          {vis}
          <div class="sw-cell-body">
            <h3>{html.escape(pr['title'])}</h3>
            <p>{html.escape(pr['summary'])}</p>
            <div class="sw-spec"><span>{html.escape(pr['category'])}</span><strong>{html.escape(pr['metric'])}</strong></div>
          </div>
        </article>'''
    css = base_css(p) + """
    .sw-wrap { border-inline: 1px solid var(--text); max-width: 1240px; margin: 0 auto; }
    .sw-top { display: grid; grid-template-columns: 1fr auto auto; border-bottom: 1px solid var(--text); }
    .sw-top > * { padding: 18px 22px; border-right: 1px solid var(--text); font-family: 'JetBrains Mono', monospace; font-size: 0.82rem; text-transform: uppercase; }
    .sw-top > *:last-child { border-right: none; background: var(--accent); color: #fff; font-weight: 700; cursor: pointer; }
    .sw-hero { display: grid; grid-template-columns: 1.5fr 0.75fr; border-bottom: 1px solid var(--text); }
    .sw-hero-l { padding: 44px 32px; border-right: 1px solid var(--text); }
    .sw-hero-l h1 { font-size: clamp(2.8rem, 6vw, 5.2rem); text-transform: uppercase; line-height: 0.92; margin-bottom: 24px; }
    .sw-hero-r { display: grid; grid-template-rows: 1fr auto; }
    .sw-hero-r img { width: 100%; height: 280px; object-fit: cover; border-bottom: 1px solid var(--text); }
    .sw-marquee { overflow: hidden; white-space: nowrap; border-bottom: 1px solid var(--text); padding: 12px 0; background: var(--text); color: var(--bg); font-family: 'JetBrains Mono', monospace; font-size: 0.85rem; text-transform: uppercase; }
    .sw-marquee span { display: inline-block; padding-left: 100%; animation: mq 22s linear infinite; }
    @keyframes mq { 0% { transform: translateX(0); } 100% { transform: translateX(-100%); } }
    .sw-grid { display: grid; grid-template-columns: repeat(2, 1fr); }
    .sw-cell { border-right: 1px solid var(--text); border-bottom: 1px solid var(--text); cursor: pointer; background: var(--surface); }
    .sw-cell:nth-child(2n) { border-right: none; }
    .sw-cell-head { display: flex; justify-content: space-between; padding: 12px 18px; border-bottom: 1px solid var(--text); font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; }
    .sw-cell-body { padding: 22px; }
    .sw-cell-body h3 { font-size: 1.5rem; text-transform: uppercase; margin-bottom: 8px; }
    .sw-cell-body p { color: var(--muted); font-size: 0.92rem; margin-bottom: 16px; }
    .sw-spec { display: flex; justify-content: space-between; padding-top: 12px; border-top: 1px solid var(--border); font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; }
    .sw-spec strong { color: var(--accent); }
    .sw-svcs { display: grid; grid-template-columns: repeat(4, 1fr); border-bottom: 1px solid var(--text); }
    .sw-svc-box { padding: 24px; border-right: 1px solid var(--text); }
    .sw-svc-box:last-child { border-right: none; }
    @media (max-width: 860px) { .sw-hero, .sw-grid, .sw-svcs, .sw-top { grid-template-columns: 1fr; } .sw-hero-l, .sw-cell, .sw-svc-box, .sw-top > * { border-right: none; } }
    """
    svcs = "".join(f'<div class="sw-svc-box"><span style="color:var(--accent);font-family:JetBrains Mono,monospace;font-size:0.8rem;">{s["num"]}</span><h3 style="margin:8px 0;font-size:1.05rem;">{html.escape(s["title"])}</h3><p style="color:var(--muted);font-size:0.86rem;">{html.escape(s["desc"])}</p></div>' for s in p["services"])
    return f"""
    <div class="sw-wrap">
      <header class="sw-top">
        <strong>{html.escape(p['name'])} — #{p['code']}</strong>
        <span>{html.escape(p['city'])}</span>
        <button style="border:none;" data-copy-email="{html.escape(p['email'])}">CONTACT ↗</button>
      </header>
      <section class="sw-hero">
        <div class="sw-hero-l">
          <p style="font-family:'JetBrains Mono',monospace;color:var(--accent);margin-bottom:14px;">// {html.escape(p['role'])}</p>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);max-width:560px;">{html.escape(p['bio'])}</p>
        </div>
        <div class="sw-hero-r">
          {img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}
          <div style="padding:18px 22px;font-family:'JetBrains Mono',monospace;font-size:0.8rem;display:flex;justify-content:space-between;">
            <span>{html.escape(p['stats'][0]['value'])} SHIPPED</span>
            <span style="color:var(--accent);">{html.escape(p['stats'][1]['value'])}</span>
          </div>
        </div>
      </section>
      <div class="sw-marquee"><span>{html.escape(p['name'])} · {html.escape(p['specialty'])} · {html.escape(p['availability'])} · {" · ".join(html.escape(s) for s in p['skills'])}</span></div>
      <section class="sw-grid">{cards}</section>
      <section class="sw-svcs">{svcs}</section>
      <footer style="padding:24px 28px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-family:'JetBrains Mono',monospace;font-size:0.82rem;">
        <span>{html.escape(p['email'])}</span><span>{html.escape(p['handle'])}</span>
      </footer>
    </div>""", css


# 4. MINIMAL TERMINAL (740px Paco Coursey / Read.cv Engineer + Cmd+K Palette)
def render_minimal_terminal(p: dict) -> str:
    proj_list = ""
    for pr in p["projects"]:
        proj_list += f'''<div class="mt-proj" {project_attrs(pr)}>
          <div class="mt-proj-top"><strong>{html.escape(pr['title'])}</strong><span>{html.escape(pr['metric'])} · {html.escape(pr['year'])}</span></div>
          <p>{html.escape(pr['summary'])}</p>
          <div class="mt-proj-vis">{render_project_visual(pr, p)}</div>
        </div>'''
    css = base_css(p) + """
    .mt-col { width: min(760px, 92vw); margin: 0 auto; padding: 56px 0 80px; }
    .mt-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 44px; gap: 16px; }
    .mt-user { display: flex; align-items: center; gap: 16px; }
    .mt-user img { width: 58px; height: 58px; border-radius: 50%; object-fit: cover; border: 1px solid var(--border); }
    .cmd-btn { font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; padding: 7px 12px; border-radius: 8px; border: 1px solid var(--border); background: var(--surface); color: var(--muted); cursor: pointer; }
    .mt-intro { font-size: 1.12rem; color: var(--muted); margin-bottom: 42px; line-height: 1.7; }
    .mt-intro strong { color: var(--text); font-weight: 600; }
    .mt-sec-title { font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.1em; color: var(--accent); margin: 44px 0 18px; }
    .mt-proj { padding: 20px; border: 1px solid var(--border); background: var(--surface); border-radius: 14px; margin-bottom: 18px; cursor: pointer; transition: border-color 0.2s; }
    .mt-proj:hover { border-color: var(--accent); }
    .mt-proj-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
    .mt-proj-top span { font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; color: var(--accent); }
    .mt-proj p { color: var(--muted); font-size: 0.92rem; margin-bottom: 14px; }
    .mt-proj-vis { border-radius: 10px; overflow: hidden; border: 1px solid var(--border); }
    .mt-exp { display: flex; justify-content: space-between; padding: 12px 0; border-bottom: 1px solid var(--border); font-size: 0.92rem; }
    .cmd-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.55); backdrop-filter: blur(6px); display: none; align-items: flex-start; justify-content: center; padding-top: 14vh; z-index: 900; }
    .cmd-overlay.open { display: flex; }
    .cmd-box { width: min(460px, 92vw); background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 16px; box-shadow: 0 24px 60px rgba(0,0,0,0.3); }
    .cmd-item { display: flex; justify-content: space-between; padding: 10px 12px; border-radius: 8px; cursor: pointer; font-size: 0.9rem; }
    .cmd-item:hover { background: var(--surface2); }
    """
    exp_rows = "".join(f'<div class="mt-exp"><strong>{html.escape(s["title"])}</strong><span style="color:var(--muted);">{html.escape(p["clients"][i])}</span></div>' for i, s in enumerate(p["services"]))
    return f"""
    <main class="mt-col">
      <header class="mt-head">
        <div class="mt-user">
          {img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}
          <div><h1 style="font-size:1.35rem;">{html.escape(p['name'])}</h1><span style="color:var(--muted);font-size:0.88rem;">{html.escape(p['role'])} · {html.escape(p['cityShort'])}</span></div>
        </div>
        <button id="cmdTrigger" class="cmd-btn">⌘K Menu</button>
      </header>
      <p class="mt-intro"><strong>{html.escape(p['tagline'])}</strong> {html.escape(p['bio'])}</p>
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-bottom:24px;">
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">{html.escape(p['email'])}</button>
        <span style="align-self:center;font-size:0.86rem;color:var(--muted);"><span class="dot-live"></span> {html.escape(p['availability'])}</span>
      </div>
      <div class="mt-sec-title">// Selected Releases & Architecture</div>
      {proj_list}
      <div class="mt-sec-title">// Capabilities & Advisory</div>
      {exp_rows}
      <footer style="margin-top:44px;color:var(--muted);font-size:0.84rem;display:flex;justify-content:space-between;">
        <span>{html.escape(p['handle'])}</span><span>{html.escape(p['stats'][0]['value'])} Shipped</span>
      </footer>
    </main>
    <div id="cmdPalette" class="cmd-overlay">
      <div class="cmd-box">
        <div style="font-family:'JetBrains Mono',monospace;font-size:0.75rem;color:var(--muted);padding:4px 10px 10px;">QUICK ACTIONS</div>
        <div class="cmd-item" data-copy-email="{html.escape(p['email'])}"><span>Copy Email Address</span><span>{html.escape(p['email'])}</span></div>
        <div class="cmd-item" onclick="window.scrollTo({{top:0,behavior:'smooth'}});document.getElementById('cmdPalette').classList.remove('open')"><span>Scroll to Top</span><span>↑</span></div>
        <div class="cmd-item" onclick="document.getElementById('cmdPalette').classList.remove('open')"><span>Close Menu</span><span>ESC</span></div>
      </div>
    </div>""", css


# 5. STICKY SPLIT (Left 38% Fixed Panel + Right 62% Full-Bleed Scroll)
def render_split_sticky(p: dict) -> str:
    pal = p["palette"]
    side_bg = pal["text"] if not pal["isDark"] else pal["surface"]
    side_fg = "#ffffff"
    cards = ""
    for i, pr in enumerate(p["projects"]):
        cards += f'''<article class="sp-case" {project_attrs(pr)}>
          {render_project_visual(pr, p)}
          <div class="sp-case-meta">
            <div><span style="color:var(--accent);font-size:0.78rem;font-weight:700;">0{i+1} · {html.escape(pr['category'])}</span><h3>{html.escape(pr['title'])}</h3><p>{html.escape(pr['summary'])}</p></div>
            <strong class="sp-pill">{html.escape(pr['metric'])}</strong>
          </div>
        </article>'''
    accordions = "".join(f'<details class="sp-det" {"open" if i==0 else ""}><summary>{s["num"]} — {html.escape(s["title"])}</summary><p>{html.escape(s["desc"])}</p></details>' for i, s in enumerate(p["services"]))
    css = base_css(p) + f"""
    .sp-shell {{ display: grid; grid-template-columns: 390px 1fr; min-height: 100vh; }}
    .sp-left {{ background: {side_bg}; color: {side_fg}; padding: 40px 34px; position: sticky; top: 0; height: 100vh; display: flex; flex-direction: column; justify-content: space-between; }}
    .sp-left img {{ width: 96px; height: 96px; border-radius: 20px; object-fit: cover; margin-bottom: 18px; }}
    .sp-right {{ padding: 48px 52px; }}
    .sp-case {{ background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; margin-bottom: 32px; cursor: pointer; }}
    .sp-case-meta {{ padding: 24px 28px; display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; }}
    .sp-case-meta h3 {{ font-size: 1.5rem; margin: 4px 0 6px; }}
    .sp-case-meta p {{ color: var(--muted); font-size: 0.92rem; }}
    .sp-pill {{ background: color-mix(in srgb, var(--accent) 14%, transparent); color: var(--accent); padding: 6px 12px; border-radius: 999px; font-size: 0.8rem; white-space: nowrap; }}
    .sp-det {{ border-bottom: 1px solid var(--border); padding: 16px 0; }}
    .sp-det summary {{ font-family: var(--font-display); font-weight: 600; font-size: 1.1rem; cursor: pointer; }}
    .sp-det p {{ color: var(--muted); margin-top: 8px; font-size: 0.94rem; }}
    @media (max-width: 960px) {{ .sp-shell {{ grid-template-columns: 1fr; }} .sp-left {{ position: static; height: auto; }} .sp-right {{ padding: 28px 20px; }} }}
    """
    return f"""
    <div class="sp-shell">
      <aside class="sp-left">
        <div>
          {img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}
          <h1 style="font-size:2rem;margin-bottom:8px;">{html.escape(p['name'])}</h1>
          <p style="opacity:0.75;font-size:0.92rem;margin-bottom:20px;">{html.escape(p['role'])} · {html.escape(p['cityShort'])}</p>
          <p style="opacity:0.85;font-size:0.94rem;line-height:1.6;">{html.escape(p['tagline'])}</p>
        </div>
        <div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:20px;font-size:0.82rem;">
            <div><strong style="font-size:1.3rem;display:block;color:var(--accent);">{html.escape(p['stats'][0]['value'])}</strong>{html.escape(p['stats'][0]['label'])}</div>
            <div><strong style="font-size:1.3rem;display:block;color:var(--accent);">{html.escape(p['stats'][2]['value'])}</strong>{html.escape(p['stats'][2]['label'])}</div>
          </div>
          <button class="btn-primary" style="width:100%;justify-content:center;" data-copy-email="{html.escape(p['email'])}">{html.escape(p['email'])}</button>
        </div>
      </aside>
      <main class="sp-right">
        <h2 style="font-size:2.2rem;margin-bottom:24px;">Selected Work</h2>
        {cards}
        <h2 style="font-size:2rem;margin:48px 0 18px;">Capabilities</h2>
        {accordions}
      </main>
    </div>""", css


# 6. GRADIENT SAAS (Mesh Aura + Overlapping Product Showcases + Interactive Engagement Toggle)
def render_gradient_saas(p: dict) -> str:
    cards = "".join(f'<article class="gs-proj" {project_attrs(pr)}>{render_project_visual(pr, p)}<div class="gs-pbody"><span>{html.escape(pr["category"])}</span><h3>{html.escape(pr["title"])}</h3><p>{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = base_css(p) + """
    body { background: radial-gradient(circle at 12% 10%, color-mix(in srgb, var(--accent2) 22%, var(--bg)), transparent 42%), radial-gradient(circle at 88% 18%, color-mix(in srgb, var(--accent) 18%, var(--bg)), var(--bg)); }
    .gs-nav { display: flex; justify-content: space-between; align-items: center; padding: 18px 24px; margin: 22px auto 34px; background: color-mix(in srgb, var(--surface) 78%, transparent); backdrop-filter: blur(16px); border: 1px solid var(--border); border-radius: 999px; }
    .gs-hero { text-align: center; padding: 28px 0 42px; }
    .gs-hero h1 { font-size: clamp(2.6rem, 5.2vw, 4.3rem); max-width: 840px; margin: 16px auto; }
    .gs-showcase { position: relative; max-width: 980px; margin: 28px auto 64px; border-radius: 26px; overflow: hidden; border: 1px solid var(--border); box-shadow: 0 30px 70px rgba(15,23,42,0.14); }
    .gs-showcase img { width: 100%; aspect-ratio: 16 / 8; object-fit: cover; }
    .gs-float { position: absolute; bottom: 20px; left: 20px; background: rgba(255,255,255,0.92); color: #0f172a; padding: 12px 18px; border-radius: 16px; display: flex; align-items: center; gap: 12px; box-shadow: 0 12px 30px rgba(0,0,0,0.15); }
    .gs-float img { width: 44px; height: 44px; border-radius: 50%; object-fit: cover; }
    .gs-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; margin-bottom: 56px; }
    .gs-proj { background: color-mix(in srgb, var(--surface) 84%, transparent); backdrop-filter: blur(14px); border: 1px solid var(--border); border-radius: 22px; overflow: hidden; cursor: pointer; transition: transform 0.25s; }
    .gs-proj:hover { transform: translateY(-4px); }
    .gs-pbody { padding: 22px 24px; }
    .gs-pbody span { font-size: 0.76rem; font-weight: 700; color: var(--accent); text-transform: uppercase; }
    .gs-pbody h3 { font-size: 1.35rem; margin: 6px 0; }
    .gs-pbody p { color: var(--muted); font-size: 0.92rem; }
    .engage-box { background: var(--surface); border: 1px solid var(--border); border-radius: 26px; padding: 36px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 24px; }
    @media (max-width: 860px) { .gs-grid { grid-template-columns: 1fr; } }
    """
    return f"""
    <div class="container" style="padding-bottom:64px;">
      <header class="gs-nav">
        <strong style="font-family:var(--font-display);">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Book Intro Call</button>
      </header>
      <section class="gs-hero">
        <span style="padding:6px 14px;border-radius:999px;background:var(--surface);border:1px solid var(--border);font-size:0.82rem;font-weight:600;"><span class="dot-live"></span> {html.escape(p['role'])} · {html.escape(p['cityShort'])}</span>
        <h1>{html.escape(p['tagline'])}</h1>
        <p style="color:var(--muted);max-width:620px;margin:0 auto 24px;">{html.escape(p['bio'])}</p>
        <div class="gs-showcase">
          {img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}
          <div class="gs-float">
            {img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}
            <div style="text-align:left;"><strong style="display:block;font-size:0.9rem;">{html.escape(p['name'])}</strong><span style="font-size:0.78rem;color:#475569;">{html.escape(p['stats'][0]['value'])} Products Shipped</span></div>
          </div>
        </div>
      </section>
      <section class="gs-grid">{cards}</section>
      <section class="engage-box">
        <div>
          <span style="color:var(--accent);font-weight:700;font-size:0.82rem;">ENGAGEMENT MODEL</span>
          <h2 id="engagePrice" style="font-size:2.3rem;margin:6px 0;">$12,500 / sprint</h2>
          <p id="engageDesc" style="color:var(--muted);max-width:520px;">4-week focused zero-to-one product launch, design system, or high-converting flagship site.</p>
        </div>
        <div style="display:flex;gap:12px;flex-wrap:wrap;">
          <button id="engageToggle" data-mode="sprint" class="btn-ghost">Switch to Monthly Retainer</button>
          <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Reserve Slot</button>
        </div>
      </section>
    </div>""", css


# 7. DARK SPOTLIGHT (Centered Monumental Hero + Horizontal Flagship Ribbon + 3-Col Spotlight Grid)
def render_dark_spotlight(p: dict) -> str:
    flag = p["projects"][0]
    rest = p["projects"][1:]
    rest_cards = "".join(f'''<article class="spot-card" {project_attrs(pr)}>
      {render_project_visual(pr, p)}
      <div style="padding:20px 22px;">
        <div style="display:flex;justify-content:space-between;font-size:0.76rem;color:var(--accent);margin-bottom:6px;"><span>{html.escape(pr['category'])}</span><strong>{html.escape(pr['metric'])}</strong></div>
        <h3 style="font-size:1.25rem;margin-bottom:6px;">{html.escape(pr['title'])}</h3>
        <p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr['summary'])}</p>
      </div>
    </article>''' for pr in rest)
    css = base_css(p) + """
    .ds-nav { display: flex; justify-content: space-between; align-items: center; padding: 24px 0; border-bottom: 1px solid var(--border); }
    .ds-hero { text-align: center; padding: 54px 0 42px; max-width: 820px; margin: 0 auto; }
    .ds-avatar-chip { display: inline-flex; align-items: center; gap: 10px; padding: 6px 14px 6px 6px; border-radius: 999px; border: 1px solid var(--border); background: var(--surface); margin-bottom: 16px; font-size: 0.84rem; }
    .ds-avatar-chip img { width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }
    .ds-hero h1 { font-size: clamp(2.6rem, 5.4vw, 4.4rem); margin: 8px 0 16px; }
    .spot-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; cursor: pointer; position: relative;
      background-image: radial-gradient(420px circle at var(--mx, 50%) var(--my, 50%), color-mix(in srgb, var(--accent) 14%, transparent), transparent 60%);
    }
    .flag-grid { display: grid; grid-template-columns: 1.15fr 0.85fr; align-items: center; margin-bottom: 24px; }
    .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
    @media (max-width: 900px) { .flag-grid, .grid-3 { grid-template-columns: 1fr; } }
    """
    return f"""
    <div class="container" style="padding-bottom:64px;">
      <header class="ds-nav">
        <strong style="font-family:var(--font-display);">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Hire Me</button>
      </header>
      <section class="ds-hero">
        <div class="ds-avatar-chip">
          {img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}
          <span>{html.escape(p['role'])} · {html.escape(p['cityShort'])}</span>
        </div>
        <h1>Hi, I'm {html.escape(p['firstName'])} — building products that scale.</h1>
        <p style="color:var(--muted);max-width:580px;margin:0 auto 24px;">{html.escape(p['tagline'])} {html.escape(p['bio'])}</p>
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;"><a href="#flagship" class="btn-primary">Featured Work</a><button class="btn-ghost" data-copy-email="{html.escape(p['email'])}">{html.escape(p['email'])}</button></div>
      </section>
      <section id="flagship" style="margin-top:8px;">
        <article class="spot-card flag-grid" {project_attrs(flag)}>
          <div>{render_project_visual(flag, p)}</div>
          <div style="padding:34px;">
            <span style="color:var(--accent);font-size:0.78rem;font-weight:700;text-transform:uppercase;">Flagship Case Study · {html.escape(flag['year'])}</span>
            <h2 style="font-size:2rem;margin:10px 0;">{html.escape(flag['title'])}</h2>
            <p style="color:var(--muted);margin-bottom:18px;">{html.escape(flag['summary'])}</p>
            <strong style="color:var(--accent);font-size:1.1rem;">Impact: {html.escape(flag['metric'])}</strong>
          </div>
        </article>
        <div class="grid-3">{rest_cards}</div>
      </section>
      <footer style="margin-top:56px;padding-top:24px;border-top:1px solid var(--border);display:flex;justify-content:space-between;color:var(--muted);font-size:0.86rem;">
        <span>{html.escape(p['name'])}</span><span>{html.escape(p['availability'])}</span>
      </footer>
    </div>""", css


# 8. ARCHITECTURAL MONOGRAPH (Warm Paper, Drop-Cap Bio, Magazine 2-Page Spreads)
def render_architectural_monograph(p: dict) -> str:
    spreads = ""
    for i, pr in enumerate(p["projects"]):
        rev = "flip" if i % 2 == 1 else ""
        p_src, p_fb = get_project_photo(pr, p)
        spreads += f'''<article class="mg-spread {rev}" {project_attrs(pr)}>
          <div class="mg-img">{img_tag(p_src, p_fb, pr['title'])}</div>
          <div class="mg-spec">
            <span class="mg-roman">PLATE 0{i+1}</span>
            <h3>{html.escape(pr['title'])}</h3>
            <p>{html.escape(pr['summary'])}</p>
            <dl class="mg-dl">
              <div><dt>Discipline</dt><dd>{html.escape(pr['category'])}</dd></div>
              <div><dt>Year</dt><dd>{html.escape(pr['year'])}</dd></div>
              <div><dt>Outcome</dt><dd style="color:var(--accent);font-weight:700;">{html.escape(pr['metric'])}</dd></div>
            </dl>
          </div>
        </article>'''
    css = base_css(p) + """
    .mg-nav { display: flex; justify-content: space-between; align-items: center; padding: 28px 0; border-bottom: 1px solid var(--border); font-size: 0.86rem; }
    .mg-hero { padding: 56px 0; border-bottom: 1px solid var(--border); display: grid; grid-template-columns: 1.3fr 0.7fr; gap: 48px; align-items: end; }
    .mg-hero h1 { font-size: clamp(2.6rem, 5vw, 4.3rem); line-height: 1.02; }
    .mg-drop::first-letter { float: left; font-family: var(--font-display); font-size: 3.4rem; line-height: 0.85; padding-right: 10px; color: var(--accent); font-weight: 700; }
    .mg-spread { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 40px; padding: 48px 0; border-bottom: 1px solid var(--border); align-items: center; cursor: pointer; }
    .mg-spread.flip .mg-img { order: 2; }
    .mg-img { border-radius: 6px; overflow: hidden; aspect-ratio: 4 / 3; border: 1px solid var(--border); }
    .mg-img img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.6s; }
    .mg-spread:hover .mg-img img { transform: scale(1.03); }
    .mg-roman { font-size: 0.76rem; letter-spacing: 0.16em; color: var(--accent); font-weight: 700; }
    .mg-spec h3 { font-size: 2rem; margin: 8px 0 12px; }
    .mg-spec p { color: var(--muted); margin-bottom: 24px; }
    .mg-dl { border-top: 1px solid var(--border); }
    .mg-dl div { display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid var(--border); font-size: 0.88rem; }
    .mg-dl dt { color: var(--muted); }
    @media (max-width: 860px) { .mg-hero, .mg-spread { grid-template-columns: 1fr; } .mg-spread.flip .mg-img { order: 0; } }
    """
    return f"""
    <div class="container">
      <header class="mg-nav">
        <strong style="font-family:var(--font-display);font-size:1.1rem;">{html.escape(p['name'])} Monograph</strong>
        <span>{html.escape(p['city'])}</span>
        <button class="btn-ghost" data-copy-email="{html.escape(p['email'])}">Inquire</button>
      </header>
      <section class="mg-hero">
        <div>
          <span class="mg-roman">EDITION #{p['code']} · {html.escape(p['role']).upper()}</span>
          <h1 style="margin-top:12px;">{html.escape(p['tagline'])}</h1>
        </div>
        <div>
          {img_tag(p['portrait'], p['portraitFallback'], p['name'], style="width:120px;height:140px;object-fit:cover;border-radius:6px;margin-bottom:16px;", lazy=False)}
          <p class="mg-drop" style="color:var(--muted);font-size:0.95rem;">{html.escape(p['bio'])}</p>
        </div>
      </section>
      <section>{spreads}</section>
      <footer style="padding:40px 0;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;color:var(--muted);font-size:0.88rem;">
        <span>{html.escape(p['name'])} — {html.escape(p['email'])}</span>
        <span>{html.escape(p['availability'])}</span>
      </footer>
    </div>""", css


# 9. CURVED EXECUTIVE (Dark Upper Arch + Floating Metrics + Interactive Service Tabs)
def render_curved_executive(p: dict) -> str:
    tabs = "".join(
        f'<button class="ex-tab {"active" if i==0 else ""}" data-svc-tab data-num="{s["num"]}" data-title="{html.escape(s["title"])}" data-desc="{html.escape(s["desc"])}"><span>{s["num"]}</span>{html.escape(s["title"])}</button>'
        for i, s in enumerate(p["services"])
    )
    cards = "".join(f'''<article class="ex-card" {project_attrs(pr)}>
      {render_project_visual(pr, p)}
      <div style="padding:20px 22px;"><span style="color:var(--accent);font-size:0.78rem;font-weight:700;">{html.escape(pr['category'])} · {html.escape(pr['metric'])}</span><h3 style="margin:6px 0;font-size:1.3rem;">{html.escape(pr['title'])}</h3><p style="color:var(--muted);font-size:0.9rem;">{html.escape(pr['summary'])}</p></div>
    </article>''' for pr in p["projects"])
    css = base_css(p) + """
    .ex-top { background: #0f1219; color: #f8fafc; padding: 28px 0 92px; border-bottom-left-radius: 52px; border-bottom-right-radius: 52px; }
    .ex-hero { display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 36px; align-items: center; margin-top: 36px; }
    .ex-hero h1 { font-size: clamp(2.4rem, 4.8vw, 3.9rem); color: #fff; margin: 12px 0; }
    .ex-portrait { border-radius: 26px; overflow: hidden; border: 1px solid rgba(255,255,255,0.16); max-width: 300px; margin-left: auto; aspect-ratio: 4 / 5; }
    .ex-portrait img { width: 100%; height: 100%; object-fit: cover; }
    .ex-stats { margin: -44px auto 48px; background: var(--surface); border: 1px solid var(--border); border-radius: 22px; padding: 24px 32px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; box-shadow: 0 24px 50px rgba(15,23,42,0.10); }
    .ex-stats strong { font-size: 1.8rem; font-family: var(--font-display); color: var(--accent); display: block; }
    .ex-svc-wrap { display: grid; grid-template-columns: 0.9fr 1.1fr; gap: 28px; margin-bottom: 56px; align-items: stretch; }
    .ex-tabs { display: flex; flex-direction: column; gap: 10px; }
    .ex-tab { text-align: left; padding: 16px 20px; border-radius: 14px; border: 1px solid var(--border); background: var(--surface); color: var(--text); font-family: var(--font-display); font-weight: 600; font-size: 1rem; cursor: pointer; display: flex; gap: 12px; }
    .ex-tab span { color: var(--accent); }
    .ex-tab.active { border-color: var(--accent); background: color-mix(in srgb, var(--accent) 8%, var(--surface)); }
    .ex-detail { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 32px; display: flex; flex-direction: column; justify-content: center; }
    .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; }
    .ex-card { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; cursor: pointer; }
    @media (max-width: 860px) { .ex-hero, .ex-stats, .ex-svc-wrap, .grid-2 { grid-template-columns: 1fr; } .ex-portrait { margin: 0; } }
    """
    return f"""
    <section class="ex-top">
      <div class="container">
        <nav style="display:flex;justify-content:space-between;align-items:center;">
          <strong style="font-family:var(--font-display);">{html.escape(p['name'])}</strong>
          <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Book Consultation</button>
        </nav>
        <div class="ex-hero">
          <div>
            <span style="color:var(--accent);font-weight:700;font-size:0.84rem;text-transform:uppercase;">{html.escape(p['role'])}</span>
            <h1>Hello, I'm {html.escape(p['name'])}.</h1>
            <p style="color:#cbd5e1;max-width:520px;margin-bottom:24px;">{html.escape(p['tagline'])} {html.escape(p['bio'])}</p>
            <a href="#work" class="btn-primary">View Portfolio</a>
          </div>
          <div class="ex-portrait">{img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}</div>
        </div>
      </div>
    </section>
    <main class="container" style="padding-bottom:64px;">
      <section class="ex-stats">
        {"".join(f'<div><strong>{html.escape(st["value"])}</strong><span style="color:var(--muted);font-size:0.84rem;">{html.escape(st["label"])}</span></div>' for st in p['stats'])}
      </section>
      <section class="ex-svc-wrap">
        <div class="ex-tabs">{tabs}</div>
        <div id="svcDetailBox" class="ex-detail">
          <span style="color:var(--accent);font-weight:700;font-size:0.85rem;">DISCIPLINE {p['services'][0]['num']}</span>
          <h3 style="font-size:1.8rem;margin:10px 0 12px;">{html.escape(p['services'][0]['title'])}</h3>
          <p style="color:var(--muted);font-size:1.02rem;line-height:1.7;">{html.escape(p['services'][0]['desc'])}</p>
        </div>
      </section>
      <section id="work"><h2 style="font-size:2rem;margin-bottom:22px;">Case Studies</h2><div class="grid-2">{cards}</div></section>
    </main>""", css


# 10. POSTER AGENCY (Monumental Stacked Color-Block Poster + Asymmetric Filterable Gallery)
def render_poster_agency(p: dict) -> str:
    cats = sorted({pr["category"] for pr in p["projects"]})
    filter_btns = '<button class="pa-f active" data-filter-btn="all">All</button>' + "".join(
        f'<button class="pa-f" data-filter-btn="{html.escape(c)}">{html.escape(c)}</button>' for c in cats
    )
    cards = "".join(f'''<article class="pa-card" {project_attrs(pr)}>
      {render_project_visual(pr, p)}
      <div style="padding:20px 22px;"><div style="display:flex;justify-content:space-between;font-size:0.78rem;color:var(--accent);font-weight:700;"><span>{html.escape(pr['category'])}</span><span>{html.escape(pr['metric'])}</span></div><h3 style="font-size:1.35rem;margin:6px 0;">{html.escape(pr['title'])}</h3><p style="color:var(--muted);font-size:0.9rem;">{html.escape(pr['summary'])}</p></div>
    </article>''' for pr in p["projects"])
    css = base_css(p) + """
    .pa-band { background: var(--accent); padding: 34px 0 56px; color: #fff; }
    .pa-sheet { background: var(--surface); color: var(--text); border-radius: 26px; padding: 38px; box-shadow: 0 30px 70px rgba(0,0,0,0.22); }
    .pa-poster-hero { padding: 34px 0 12px; display: flex; flex-direction: column; gap: 18px; }
    .pa-poster-hero h1 { font-size: clamp(2.8rem, 6.2vw, 5.2rem); line-height: 0.96; letter-spacing: -0.03em; }
    .pa-meta-bar { display: grid; grid-template-columns: 96px 1fr auto; gap: 20px; align-items: center; padding-top: 20px; border-top: 1px solid var(--border); }
    .pa-meta-bar img { width: 96px; height: 96px; border-radius: 18px; object-fit: cover; }
    .pa-f { padding: 8px 16px; border-radius: 999px; border: 1px solid var(--border); background: var(--surface); color: var(--text); font-weight: 600; cursor: pointer; }
    .pa-f.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .pa-asym { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
    .pa-asym > :first-child { grid-column: span 3; display: grid; grid-template-columns: 1.1fr 0.9fr; align-items: center; }
    .pa-card { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; cursor: pointer; }
    .pa-form { background: var(--surface); border: 1px solid var(--border); border-radius: 24px; padding: 32px; margin-top: 52px; display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }
    .pa-form input, .pa-form textarea { width: 100%; padding: 12px 14px; border-radius: 10px; border: 1px solid var(--border); background: var(--bg); color: var(--text); font-family: inherit; margin-bottom: 12px; }
    @media (max-width: 860px) { .pa-meta-bar, .pa-asym, .pa-asym > :first-child, .pa-form { grid-template-columns: 1fr; } .pa-asym > :first-child { grid-column: span 1; } .pa-sheet { padding: 24px; } }
    """
    return f"""
    <section class="pa-band">
      <div class="container">
        <div class="pa-sheet">
          <nav style="display:flex;justify-content:space-between;align-items:center;padding-bottom:18px;border-bottom:1px solid var(--border);">
            <strong style="font-family:var(--font-display);font-size:1.2rem;">{html.escape(p['name'])}®</strong>
            <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Work Together</button>
          </nav>
          <div class="pa-poster-hero">
            <span style="font-weight:700;color:var(--accent);font-size:0.85rem;text-transform:uppercase;letter-spacing:0.08em;">{html.escape(p['role'])} · {html.escape(p['city'])}</span>
            <h1>{html.escape(p['tagline'])}</h1>
            <div class="pa-meta-bar">
              {img_tag(p['portrait'], p['portraitFallback'], p['name'], lazy=False)}
              <p style="color:var(--muted);margin:0;">{html.escape(p['bio'])}</p>
              <a href="#posterWork" class="btn-primary">Explore Archive ↓</a>
            </div>
          </div>
        </div>
      </div>
    </section>
    <main id="posterWork" class="container" style="padding:52px 0;">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:14px;margin-bottom:22px;">
        <h2 style="font-size:2rem;">Selected Case Studies</h2>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">{filter_btns}</div>
      </div>
      <div class="pa-asym">{cards}</div>
      <section class="pa-form">
        <div>
          <h2 style="font-size:2rem;margin-bottom:10px;">Start a Project</h2>
          <p style="color:var(--muted);margin-bottom:18px;">{html.escape(p['availability'])} · {html.escape(p['email'])}</p>
          <p style="font-style:italic;color:var(--muted);">“{html.escape(p['testimonials'][0]['quote'])}” — {html.escape(p['testimonials'][0]['author'])}</p>
        </div>
        <form id="contactForm">
          <input type="text" placeholder="Your Name" required>
          <input type="email" placeholder="Your Email" required>
          <textarea rows="3" placeholder="Project scope & timeline..." required></textarea>
          <button type="submit" class="btn-primary">Send Brief</button>
          <p id="formStatus" style="margin-top:8px;color:var(--accent);font-weight:600;opacity:0;"></p>
        </form>
      </section>
    </main>""", css


RENDERERS = {
    "bento-engineer": render_bento_engineer,
    "awwwards-editorial": render_awwwards_editorial,
    "swiss-brutalist": render_swiss_brutalist,
    "minimal-terminal": render_minimal_terminal,
    "split-sticky": render_split_sticky,
    "gradient-saas": render_gradient_saas,
    "dark-spotlight": render_dark_spotlight,
    "architectural-monograph": render_architectural_monograph,
    "curved-executive": render_curved_executive,
    "poster-agency": render_poster_agency,
}


def build_html_document(p: dict) -> str:
    mg_cls = f"mg-style-{p['index'] % 5} tpl-var-{((p['index'] - 1) // 10) % 5}"
    if p["layoutId"] in NICHE_301_RENDERERS:
        body_html, css = NICHE_301_RENDERERS[p["layoutId"]](p)
        extra_js = NICHE_301_JS
        body_cls = f' class="anim-{p.get("animation", "hud-skew")} {mg_cls}"'
    elif p["layoutId"] in EXTENDED_RENDERERS:
        body_html, css = EXTENDED_RENDERERS[p["layoutId"]](p)
        extra_js = EXTENDED_JS
        body_cls = f' class="anim-{p.get("animation", "reveal-up")} {mg_cls}"'
    else:
        body_html, css = RENDERERS[p["layoutId"]](p)
        extra_js = ""
        body_cls = f' class="{mg_cls}"'
    marquee_html = build_kinetic_marquee(p)
    title = f"{p['name']} — {p['role']} (#{p['code']})"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="{p['fonts']['url']}" rel="stylesheet" />
  <script defer src="https://cdn.vercel-insights.com/v1/script.js"></script>
  <style>{css}{MOTION_GRAPHICS_CSS}</style>
</head>
<body{body_cls}>
  {MOTION_GRAPHICS_HTML}
  {body_html}
  {marquee_html}
  {common_modal_html()}
  {SHARED_JS}
  {extra_js}
  {MOTION_GRAPHICS_JS}
</body>
</html>
"""


def main():
    base_dir = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    data_path = os.path.join(base_dir, "data", "portfolios.json")
    templates_dir = os.path.join(base_dir, "templates")
    os.makedirs(templates_dir, exist_ok=True)

    with open(data_path, "r", encoding="utf-8") as f:
        portfolios = json.load(f)

    for p in portfolios:
        with open(os.path.join(templates_dir, p["filename"]), "w", encoding="utf-8") as f:
            f.write(build_html_document(p))

    print(f"Rebuilt {len(portfolios)} pro templates -> {templates_dir}")


if __name__ == "__main__":
    main()
