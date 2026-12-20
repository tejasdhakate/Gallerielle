import html
from ui_mockups import img_tag

EXTENDED_CSS = """
  /* 6 Distinct Animation Engines */
  @keyframes animReveal { from { opacity: 0; transform: translateY(22px); } to { opacity: 1; transform: translateY(0); } }
  @keyframes animAurora { 0%,100% { transform: translate(0,0) scale(1); } 50% { transform: translate(3%, -4%) scale(1.06); } }
  @keyframes animBlink { 0%,49% { opacity: 1; } 50%,100% { opacity: 0; } }
  @keyframes animEq { 0%,100% { height: 22%; } 50% { height: 95%; } }
  @keyframes animMarquee { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }
  .anim-reveal-up .anim-item { opacity: 0; transform: translateY(20px); transition: opacity 0.55s ease, transform 0.55s cubic-bezier(0.22,1,0.36,1); }
  .anim-reveal-up .anim-item.in-view { opacity: 1; transform: translateY(0); }
  .anim-tilt-3d .tilt-card { transition: transform 0.18s ease, box-shadow 0.25s ease; transform-style: preserve-3d; }
  .anim-aurora-pulse .aurora-glow { animation: animAurora 9s ease-in-out infinite; }
  .anim-type-cursor .cursor-blink { display: inline-block; width: 10px; height: 0.9em; background: var(--accent); margin-left: 4px; vertical-align: -2px; animation: animBlink 1s infinite; }
  .eq-bars { display: inline-flex; align-items: flex-end; gap: 3px; height: 20px; }
  .eq-bars i { width: 3px; background: var(--accent); border-radius: 2px; height: 35%; }
  .eq-bars.playing i { animation: animEq 0.75s ease-in-out infinite; }
  .eq-bars.playing i:nth-child(2) { animation-delay: 0.15s; }
  .eq-bars.playing i:nth-child(3) { animation-delay: 0.3s; }
  .eq-bars.playing i:nth-child(4) { animation-delay: 0.45s; }
  /* Cart Drawer for Shopping Websites */
  .cart-drawer {
    position: fixed; top: 0; right: 0; bottom: 0; width: min(390px, 92vw);
    background: var(--surface); color: var(--text); border-left: 1px solid var(--border);
    box-shadow: -24px 0 60px rgba(0,0,0,0.28); z-index: 950;
    transform: translateX(102%); transition: transform 0.28s cubic-bezier(0.22,1,0.36,1);
    display: flex; flex-direction: column; padding: 24px;
  }
  .cart-drawer.open { transform: translateX(0); }
  .cart-items { flex: 1; overflow-y: auto; margin: 16px 0; display: flex; flex-direction: column; gap: 12px; }
  .cart-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 12px; border: 1px solid var(--border); border-radius: 12px; background: var(--bg); }
"""

EXTENDED_JS = """
<script>
(function() {
  // Scroll-reveal observer
  const io = new IntersectionObserver((entries) => {
    entries.forEach(en => { if (en.isIntersecting) en.target.classList.add('in-view'); });
  }, { threshold: 0.12 });
  document.querySelectorAll('.anim-item').forEach(el => io.observe(el));

  // 3D Card Tilt
  document.querySelectorAll('.tilt-card').forEach(card => {
    card.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      const x = ((e.clientX - r.left) / r.width - 0.5) * 8;
      const y = ((e.clientY - r.top) / r.height - 0.5) * -8;
      card.style.transform = `perspective(900px) rotateX(${y}deg) rotateY(${x}deg) translateY(-4px)`;
    });
    card.addEventListener('mouseleave', () => { card.style.transform = ''; });
  });

  // Animated Counters
  document.querySelectorAll('[data-count-target]').forEach(el => {
    const raw = el.dataset.countTarget;
    const num = parseFloat(raw.replace(/[^0-9.]/g, ''));
    if (!num || isNaN(num)) return;
    const suffix = raw.replace(/[0-9.]/g, '');
    let step = 0;
    const timer = setInterval(() => {
      step++;
      const cur = (num * step) / 24;
      el.textContent = (Number.isInteger(num) ? Math.round(cur) : cur.toFixed(1)) + suffix;
      if (step >= 24) { el.textContent = raw; clearInterval(timer); }
    }, 28);
  });

  // Ad Campaign Before/After Toggle
  document.querySelectorAll('[data-roas-btn]').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-roas-btn]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const mode = btn.dataset.roasBtn;
      const box = document.getElementById('roasPanel');
      if (!box) return;
      box.innerHTML = mode === 'after'
        ? '<div><strong>3.9x</strong><span>Blended ROAS</span></div><div><strong>-41%</strong><span>Cost / Acquisition</span></div><div><strong>4.8%</strong><span>Landing CVR</span></div>'
        : '<div><strong>1.4x</strong><span>Blended ROAS</span></div><div><strong>$68.00</strong><span>Cost / Acquisition</span></div><div><strong>1.3%</strong><span>Landing CVR</span></div>';
    });
  });

  // Product Launch Spec Switcher & Hospitality Tabs
  document.querySelectorAll('[data-spec-tab]').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('[data-spec-tab]').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      const target = document.getElementById('specPanel');
      if (target) {
        target.innerHTML = '<span style="color:var(--accent);font-weight:700;font-size:0.8rem;">' + tab.dataset.kicker + '</span><h3 style="font-size:1.75rem;margin:8px 0 10px;">' + tab.dataset.title + '</h3><p style="color:var(--muted);">' + tab.dataset.desc + '</p>';
      }
    });
  });

  // Developer Interactive Terminal Tabs
  document.querySelectorAll('[data-term-cmd]').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-term-cmd]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const out = document.getElementById('termOutput');
      if (out) out.textContent = btn.dataset.termOut;
    });
  });

  // SaaS Pricing Toggle
  const saasTog = document.getElementById('saasPlanToggle');
  if (saasTog) {
    saasTog.addEventListener('click', () => {
      const annual = saasTog.dataset.billing !== 'annual';
      saasTog.dataset.billing = annual ? 'annual' : 'monthly';
      saasTog.textContent = annual ? 'Annual Billing (Save 20%)' : 'Monthly Billing';
      document.querySelectorAll('[data-price-m]').forEach(el => {
        el.textContent = annual ? el.dataset.priceA : el.dataset.priceM;
      });
    });
  }

  // Creator Audio / Reel Equalizer Player
  const playBtn = document.getElementById('reelPlayBtn');
  const eq = document.getElementById('eqBars');
  if (playBtn && eq) {
    playBtn.addEventListener('click', () => {
      const on = eq.classList.toggle('playing');
      playBtn.textContent = on ? '❚❚ Pause Preview' : '▶ Play Reel';
    });
  }

  // Shopping Cart & Variant Swatches
  const cart = [];
  const drawer = document.getElementById('cartDrawer');
  const openCartBtn = document.getElementById('openCartBtn');
  const closeCartBtn = document.getElementById('closeCartBtn');
  const cartItemsEl = document.getElementById('cartItems');
  const cartTotalEl = document.getElementById('cartTotal');

  function renderCart() {
    if (openCartBtn) {
      const count = cart.reduce((s, i) => s + i.qty, 0);
      openCartBtn.textContent = '🛒 Bag (' + count + ')';
    }
    if (!cartItemsEl) return;
    if (cart.length === 0) {
      cartItemsEl.innerHTML = '<p style="color:var(--muted);font-size:0.9rem;">Your shopping bag is empty.</p>';
      if (cartTotalEl) cartTotalEl.textContent = '$0';
      return;
    }
    let total = 0;
    cartItemsEl.innerHTML = cart.map((item, i) => {
      total += item.price * item.qty;
      return '<div class="cart-row"><div><strong style="font-size:0.9rem;">' + item.title + '</strong><div style="font-size:0.78rem;color:var(--muted);">' + item.variant + ' · $' + item.price + '</div></div><div style="display:flex;align-items:center;gap:6px;"><button class="btn-ghost" style="padding:3px 9px;" onclick="window._cartQty(' + i + ',-1)">-</button><span>' + item.qty + '</span><button class="btn-ghost" style="padding:3px 9px;" onclick="window._cartQty(' + i + ',1)">+</button></div></div>';
    }).join('');
    if (cartTotalEl) cartTotalEl.textContent = '$' + total.toLocaleString();
  }

  window._cartQty = function(i, delta) {
    cart[i].qty += delta;
    if (cart[i].qty <= 0) cart.splice(i, 1);
    renderCart();
  };

  document.querySelectorAll('[data-swatch]').forEach(sw => {
    sw.addEventListener('click', e => {
      e.stopPropagation();
      const wrap = sw.closest('.shop-card');
      if (!wrap) return;
      wrap.querySelectorAll('[data-swatch]').forEach(s => s.classList.remove('active'));
      sw.classList.add('active');
      wrap.dataset.selectedVariant = sw.dataset.swatch;
    });
  });

  document.querySelectorAll('[data-add-cart]').forEach(btn => {
    btn.addEventListener('click', e => {
      e.stopPropagation();
      const card = btn.closest('.shop-card');
      const title = btn.dataset.addCart;
      const price = parseFloat((btn.dataset.price || '120').replace(/[^0-9.]/g, '')) || 120;
      const variant = (card && card.dataset.selectedVariant) || 'Standard';
      const existing = cart.find(x => x.title === title && x.variant === variant);
      if (existing) existing.qty += 1;
      else cart.push({ title, price, variant, qty: 1 });
      renderCart();
      if (drawer) drawer.classList.add('open');
    });
  });

  if (openCartBtn && drawer) openCartBtn.addEventListener('click', () => drawer.classList.add('open'));
  if (closeCartBtn && drawer) closeCartBtn.addEventListener('click', () => drawer.classList.remove('open'));
  const checkoutBtn = document.getElementById('checkoutBtn');
  if (checkoutBtn) {
    checkoutBtn.addEventListener('click', () => {
      if (cart.length === 0) return;
      cart.length = 0;
      renderCart();
      const msg = document.getElementById('checkoutMsg');
      if (msg) msg.textContent = 'Order demo confirmed — thank you for shopping!';
    });
  }
})();
</script>
"""


def _base_ext_css(p: dict) -> str:
    pal = p["palette"]
    fonts = p["fonts"]
    return f"""
    :root {{
      --bg: {pal['bg']}; --surface: {pal['surface']}; --surface2: {pal['surface2']};
      --text: {pal['text']}; --muted: {pal['muted']}; --accent: {pal['accent']};
      --accent2: {pal['accent2']}; --border: {pal['border']};
      --font-display: {fonts['display']}; --font-body: {fonts['body']};
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{ background: var(--bg); color: var(--text); font-family: var(--font-body); line-height: 1.6; overflow-x: hidden; }}
    a {{ color: inherit; text-decoration: none; }}
    img {{ max-width: 100%; display: block; }}
    h1, h2, h3, h4 {{ font-family: var(--font-display); line-height: 1.08; letter-spacing: -0.02em; }}
    .container {{ width: min(1220px, 92vw); margin: 0 auto; }}
    .btn-primary {{ display: inline-flex; align-items: center; gap: 8px; background: var(--accent); color: #fff; padding: 12px 22px; border-radius: 999px; font-weight: 700; font-size: 0.9rem; border: none; cursor: pointer; transition: transform 0.2s, opacity 0.2s; }}
    .btn-primary:hover {{ transform: translateY(-2px); opacity: 0.92; }}
    .btn-ghost {{ display: inline-flex; align-items: center; gap: 8px; background: transparent; color: var(--text); padding: 10px 18px; border-radius: 999px; font-weight: 600; font-size: 0.88rem; border: 1px solid var(--border); cursor: pointer; }}
    .p-modal {{ position: fixed; inset: 0; background: rgba(0,0,0,0.76); backdrop-filter: blur(10px); display: none; align-items: center; justify-content: center; padding: 20px; z-index: 999; }}
    .p-modal.open {{ display: flex; }}
    .p-modal-box {{ width: min(720px, 95vw); background: var(--surface); color: var(--text); border: 1px solid var(--border); border-radius: 22px; overflow: hidden; position: relative; }}
    .p-modal-close {{ position: absolute; top: 14px; right: 14px; width: 38px; height: 38px; border-radius: 50%; border: 1px solid var(--border); background: var(--surface); color: var(--text); font-size: 1.4rem; cursor: pointer; z-index: 5; }}
    .p-modal-body {{ padding: 26px 28px; }}
    .p-modal-meta {{ display: flex; gap: 10px; margin-bottom: 10px; }}
    .p-badge {{ font-size: 0.76rem; padding: 4px 11px; border-radius: 999px; background: var(--surface2); color: var(--muted); font-weight: 600; }}
    .p-badge.accent {{ color: var(--accent); background: color-mix(in srgb, var(--accent) 16%, transparent); }}
    .p-modal-visual img {{ width: 100%; max-height: 360px; object-fit: cover; display: block; }}
    {EXTENDED_CSS}
    """


def _item_attrs(pr: dict) -> str:
    return f'data-project-card data-title="{html.escape(pr["title"])}" data-cat="{html.escape(pr["category"])}" data-year="{html.escape(pr["year"])}" data-metric="{html.escape(pr["metric"])}" data-summary="{html.escape(pr["summary"])}"'


# 11. AD CAMPAIGN HERO (Full-Width ROAS Comparison Stage + 1-Wide + 3-Col Campaign Breakdown)
def render_ad_campaign_hero(p: dict) -> str:
    cards = ""
    for pr in p["projects"]:
        cards += f'''<article class="ad-card tilt-card anim-item" {_item_attrs(pr)}>
          <div class="ad-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}<span>{html.escape(pr["metric"])}</span></div>
          <div class="ad-body"><small>{html.escape(pr["category"])}</small><h3>{html.escape(pr["title"])}</h3><p>{html.escape(pr["summary"])}</p></div>
        </article>'''
    css = _base_ext_css(p) + """
    .ad-nav { display: flex; justify-content: space-between; align-items: center; padding: 22px 0; border-bottom: 1px solid var(--border); }
    .ad-stage { padding: 48px 0 36px; display: flex; flex-direction: column; gap: 22px; }
    .ad-stage h1 { font-size: clamp(2.8rem, 5.8vw, 4.8rem); max-width: 920px; }
    .ad-roas-ribbon { display: grid; grid-template-columns: 0.9fr 1.1fr; gap: 24px; align-items: center; background: var(--surface); border: 1px solid var(--border); border-radius: 24px; padding: 22px; }
    .roas-tabs { display: flex; gap: 8px; margin-bottom: 16px; flex-wrap: wrap; }
    .roas-tab { padding: 7px 14px; border-radius: 999px; border: 1px solid var(--border); background: transparent; color: var(--muted); font-weight: 600; cursor: pointer; }
    .roas-tab.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .roas-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
    .roas-grid strong { display: block; font-size: 1.7rem; font-family: var(--font-display); color: var(--accent); }
    .roas-grid span { font-size: 0.78rem; color: var(--muted); }
    .ad-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin: 28px 0 56px; }
    .ad-grid > :first-child { grid-column: span 3; display: grid; grid-template-columns: 1.15fr 0.85fr; align-items: center; }
    .ad-card { background: var(--surface); border: 1px solid var(--border); border-radius: 22px; overflow: hidden; cursor: pointer; }
    .ad-img { position: relative; aspect-ratio: 16/10; overflow: hidden; height: 100%; }
    .ad-img img { width: 100%; height: 100%; object-fit: cover; }
    .ad-img span { position: absolute; top: 14px; right: 14px; background: var(--accent); color: #fff; padding: 5px 12px; border-radius: 999px; font-weight: 700; font-size: 0.78rem; }
    .ad-body { padding: 22px 24px; }
    .ad-body small { color: var(--accent); font-weight: 700; text-transform: uppercase; font-size: 0.74rem; }
    .ad-body h3 { font-size: 1.3rem; margin: 6px 0; }
    .ad-body p { color: var(--muted); font-size: 0.9rem; }
    @media (max-width: 860px) { .ad-roas-ribbon, .ad-grid, .ad-grid > :first-child { grid-template-columns: 1fr; } .ad-grid > :first-child { grid-column: span 1; } }
    """
    return f"""
    <div class="container">
      <header class="ad-nav">
        <strong style="font-family:var(--font-display);font-size:1.25rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Launch Ad Audit</button>
      </header>
      <section class="ad-stage">
        <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:16px;">
          <div>
            <span style="color:var(--accent);font-weight:700;font-size:0.84rem;text-transform:uppercase;">{html.escape(p['role'])} · {html.escape(p['cityShort'])}</span>
            <h1>Turn Ad Spend Into <span style="color:var(--accent);" data-count-target="{html.escape(p['stats'][0]['value'])}">{html.escape(p['stats'][0]['value'])}</span> ROAS.</h1>
          </div>
          <div style="display:flex;gap:12px;flex-wrap:wrap;"><a href="#campaigns" class="btn-primary">See Campaigns</a><button class="btn-ghost" data-copy-email="{html.escape(p['email'])}">{html.escape(p['email'])}</button></div>
        </div>
        <div class="ad-roas-ribbon">
          <div style="border-radius:16px;overflow:hidden;aspect-ratio:16/9;">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
          <div>
            <p style="color:var(--muted);margin-bottom:14px;">{html.escape(p['tagline'])} {html.escape(p['bio'])}</p>
            <div class="roas-tabs">
              <button class="roas-tab active" data-roas-btn="after">With {html.escape(p['firstName'])} Ads</button>
              <button class="roas-tab" data-roas-btn="before">Before Audit</button>
            </div>
            <div id="roasPanel" class="roas-grid">
              <div><strong>3.9x</strong><span>Blended ROAS</span></div><div><strong>-41%</strong><span>Cost / Acquisition</span></div><div><strong>4.8%</strong><span>Landing CVR</span></div>
            </div>
          </div>
        </div>
      </section>
      <section id="campaigns">
        <h2 style="font-size:2rem;">Featured Business Ad Campaigns</h2>
        <div class="ad-grid">{cards}</div>
      </section>
      <footer style="padding:28px 0 48px;border-top:1px solid var(--border);display:flex;justify-content:space-between;color:var(--muted);font-size:0.86rem;">
        <span>{html.escape(p['name'])} · {html.escape(p['city'])}</span><span>{html.escape(p['availability'])}</span>
      </footer>
    </div>""", css


# 12. BRAND LAUNCH ADS (Commercial Product Launch Advertisement)
def render_brand_launch_ads(p: dict) -> str:
    tabs = "".join(
        f'<button class="bl-tab {"active" if i==0 else ""}" data-spec-tab data-kicker="FEATURE 0{i+1}" data-title="{html.escape(s["title"])}" data-desc="{html.escape(s["desc"])}">0{i+1} {html.escape(s["title"])}</button>'
        for i, s in enumerate(p["services"])
    )
    cards = "".join(f'<article class="bl-card anim-item" {_item_attrs(pr)}><div class="bl-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:20px;"><span style="color:var(--accent);font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _base_ext_css(p) + """
    .bl-hero { text-align: center; padding: 64px 0 44px; position: relative; }
    .bl-glow { position: absolute; top: 20px; left: 50%; transform: translateX(-50%); width: 520px; height: 280px; background: radial-gradient(circle, color-mix(in srgb, var(--accent) 30%, transparent), transparent 68%); pointer-events: none; }
    .bl-hero h1 { font-size: clamp(2.8rem, 6vw, 5rem); max-width: 860px; margin: 14px auto; }
    .bl-stage { max-width: 960px; margin: 28px auto; border-radius: 26px; overflow: hidden; border: 1px solid var(--border); aspect-ratio: 16/8; }
    .bl-stage img { width: 100%; height: 100%; object-fit: cover; }
    .bl-spec-box { display: grid; grid-template-columns: 0.9fr 1.1fr; gap: 24px; background: var(--surface); border: 1px solid var(--border); border-radius: 24px; padding: 28px; margin: 40px 0; }
    .bl-tabs { display: flex; flex-direction: column; gap: 8px; }
    .bl-tab { text-align: left; padding: 13px 16px; border-radius: 12px; border: 1px solid var(--border); background: transparent; color: var(--text); font-weight: 600; cursor: pointer; }
    .bl-tab.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .bl-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin-bottom: 56px; }
    .bl-card { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; cursor: pointer; }
    .bl-img { aspect-ratio: 16/10; overflow: hidden; }
    .bl-img img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .bl-spec-box, .bl-grid { grid-template-columns: 1fr; } }
    """
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;">
        <strong style="font-family:var(--font-display);font-size:1.2rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Book Commercial</button>
      </nav>
      <section class="bl-hero">
        <div class="bl-glow aurora-glow"></div>
        <span style="color:var(--accent);font-weight:700;font-size:0.8rem;letter-spacing:0.12em;">{html.escape(p['availability']).upper()}</span>
        <h1>{html.escape(p['tagline'])}</h1>
        <p style="color:var(--muted);max-width:600px;margin:0 auto 24px;">{html.escape(p['bio'])}</p>
        <div class="bl-stage">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
      </section>
      <section class="bl-spec-box">
        <div class="bl-tabs">{tabs}</div>
        <div id="specPanel" style="display:flex;flex-direction:column;justify-content:center;padding:12px;">
          <span style="color:var(--accent);font-weight:700;font-size:0.8rem;">FEATURE 01</span>
          <h3 style="font-size:1.75rem;margin:8px 0 10px;">{html.escape(p['services'][0]['title'])}</h3>
          <p style="color:var(--muted);">{html.escape(p['services'][0]['desc'])}</p>
        </div>
      </section>
      <section class="bl-grid">{cards}</section>
    </div>""", css


# 13. DEV TERMINAL OS (IDE Dual-Pane Shell + Stacked Horizontal Repo Rows)
def render_dev_terminal_os(p: dict) -> str:
    repos = "".join(f'''<article class="repo-card tilt-card" {_item_attrs(pr)}>
      <div style="border-radius:10px;overflow:hidden;aspect-ratio:16/10;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div>
      <div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;"><strong style="font-family:'JetBrains Mono',monospace;color:var(--accent);">{html.escape(pr['title'])}</strong><span style="font-size:0.78rem;font-family:'JetBrains Mono',monospace;">{html.escape(pr['metric'])}</span></div>
        <p style="color:var(--muted);font-size:0.9rem;margin-bottom:10px;">{html.escape(pr['summary'])}</p>
        <span style="font-family:'JetBrains Mono',monospace;font-size:0.75rem;color:var(--muted);">{html.escape(pr['category'])} · {html.escape(pr['year'])}</span>
      </div>
    </article>''' for pr in p["projects"])
    who_out = f"{p['name']} — {p['role']} ({p['city']}) | {p['specialty']}"
    ls_out = "  ".join(pr["title"] for pr in p["projects"])
    stack_out = "{ " + ", ".join(f'"{s}": "prod"' for s in p["skills"][:4]) + " }"
    css = _base_ext_css(p) + """
    .ide-shell { display: grid; grid-template-columns: 280px 1fr; gap: 28px; padding: 28px 0 60px; align-items: start; }
    .ide-side { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 22px; position: sticky; top: 20px; }
    .ide-tree { margin: 18px 0; font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; color: var(--muted); display: flex; flex-direction: column; gap: 8px; }
    .ide-tree span { padding: 6px 10px; border-radius: 8px; background: var(--surface2); border: 1px solid var(--border); color: var(--text); }
    .term-win { background: #07090d; border: 1px solid var(--border); border-radius: 18px; overflow: hidden; font-family: 'JetBrains Mono', monospace; margin-bottom: 24px; }
    .term-bar { background: #10141d; padding: 10px 14px; display: flex; justify-content: space-between; align-items: center; font-size: 0.75rem; color: #94a3b8; }
    .term-tabs { display: flex; gap: 6px; padding: 10px 14px; border-bottom: 1px solid rgba(255,255,255,0.08); flex-wrap: wrap; }
    .term-tab { background: transparent; border: 1px solid rgba(255,255,255,0.14); color: #94a3b8; padding: 4px 10px; border-radius: 6px; font-family: inherit; font-size: 0.74rem; cursor: pointer; }
    .term-tab.active { background: var(--accent); color: #09090b; border-color: var(--accent); font-weight: 700; }
    .term-out { padding: 18px; font-size: 0.84rem; color: #e2e8f0; min-height: 76px; white-space: pre-wrap; }
    .repo-stack { display: flex; flex-direction: column; gap: 16px; }
    .repo-card { display: grid; grid-template-columns: 240px 1fr; gap: 20px; align-items: center; background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 16px; cursor: pointer; }
    .repo-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 900px) { .ide-shell { grid-template-columns: 1fr; } .ide-side { position: static; } .repo-card { grid-template-columns: 1fr; } }
    """
    return f"""
    <div class="container">
      <div class="ide-shell">
        <aside class="ide-side">
          <div style="display:flex;align-items:center;gap:12px;margin-bottom:14px;">
            {img_tag(p['portrait'], p['portraitFallback'], p['name'], style="width:52px;height:52px;border-radius:14px;object-fit:cover;", lazy=False)}
            <div><strong style="display:block;font-size:0.96rem;">{html.escape(p['name'])}</strong><span style="font-family:'JetBrains Mono',monospace;color:var(--accent);font-size:0.76rem;">{html.escape(p['handle'])}</span></div>
          </div>
          <p style="color:var(--muted);font-size:0.84rem;">{html.escape(p['role'])} · {html.escape(p['cityShort'])}</p>
          <div class="ide-tree">
            {"".join(f'<span>src/{html.escape(s.lower().replace(" ", "-"))}</span>' for s in p['skills'][:4])}
          </div>
          <button class="btn-primary" style="width:100%;justify-content:center;" data-copy-email="{html.escape(p['email'])}">SSH / Contact</button>
        </aside>
        <main>
          <h1 style="font-size:clamp(2.2rem,4.2vw,3.4rem);margin-bottom:12px;">{html.escape(p['tagline'])}<span class="cursor-blink"></span></h1>
          <p style="color:var(--muted);margin-bottom:20px;">{html.escape(p['bio'])}</p>
          <div class="term-win">
            <div class="term-bar"><span>zsh — ~/dev/{html.escape(p['firstName'].lower())}</span><span>v2026.1</span></div>
            <div class="term-tabs">
              <button class="term-tab active" data-term-cmd data-term-out="{html.escape(who_out)}">$ whoami</button>
              <button class="term-tab" data-term-cmd data-term-out="{html.escape(ls_out)}">$ ls repos</button>
              <button class="term-tab" data-term-cmd data-term-out="{html.escape(stack_out)}">$ cat stack.json</button>
            </div>
            <div id="termOutput" class="term-out">{html.escape(who_out)}</div>
          </div>
          <div class="repo-stack">{repos}</div>
        </main>
      </div>
    </div>""", css


# 14. DEV SYSTEM ARCH (Top KPI Gauges + Centered Blueprint + 1+3 Asymmetric Matrix)
def render_dev_system_arch(p: dict) -> str:
    repos = "".join(f'''<article class="sa-card anim-item" {_item_attrs(pr)}>
      <div style="aspect-ratio:16/10;overflow:hidden;border-bottom:1px solid var(--border);">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div>
      <div style="padding:20px;"><div style="display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:0.76rem;color:var(--accent);"><span>{html.escape(pr['category'])}</span><strong>{html.escape(pr['metric'])}</strong></div><h3 style="margin:6px 0;">{html.escape(pr['title'])}</h3><p style="color:var(--muted);font-size:0.9rem;">{html.escape(pr['summary'])}</p></div>
    </article>''' for pr in p["projects"])
    css = _base_ext_css(p) + """
    body { background-image: radial-gradient(var(--border) 1px, transparent 1px); background-size: 24px 24px; }
    .sa-kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin: 26px 0; }
    .sa-kpi { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 14px 16px; font-family: 'JetBrains Mono', monospace; }
    .sa-kpi strong { display: block; font-size: 1.5rem; color: var(--accent); }
    .sa-center { text-align: center; padding: 26px 0 34px; max-width: 820px; margin: 0 auto; }
    .sa-center h1 { font-size: clamp(2.4rem, 4.8vw, 4rem); margin: 12px 0; }
    .sa-bench { max-width: 720px; margin: 20px auto 0; background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 20px 24px; text-align: left; }
    .bench-row { margin: 10px 0; }
    .bench-bar { height: 10px; border-radius: 999px; background: var(--surface2); overflow: hidden; margin-top: 5px; }
    .bench-bar i { display: block; height: 100%; background: var(--accent); border-radius: 999px; }
    .sa-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin: 28px 0 60px; }
    .sa-grid > :first-child { grid-column: span 3; display: grid; grid-template-columns: 1.2fr 0.8fr; align-items: center; }
    .sa-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .sa-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .sa-kpis { grid-template-columns: repeat(2, 1fr); } .sa-grid, .sa-grid > :first-child { grid-template-columns: 1fr; } .sa-grid > :first-child { grid-column: span 1; } }
    """
    kpis = "".join(f'<div class="sa-kpi"><strong>{html.escape(s["value"])}</strong><span style="font-size:0.74rem;color:var(--muted);">{html.escape(s["label"])}</span></div>' for s in p["stats"][:4])
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:'JetBrains Mono',monospace;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Contact Engineer</button>
      </nav>
      <div class="sa-kpis">{kpis}</div>
      <section class="sa-center">
        <span style="font-family:'JetBrains Mono',monospace;font-size:0.8rem;color:var(--accent);">{html.escape(p['role'])} · {html.escape(p['cityShort'])}</span>
        <h1>{html.escape(p['tagline'])}</h1>
        <p style="color:var(--muted);max-width:580px;margin:0 auto 18px;">{html.escape(p['bio'])}</p>
        <div class="sa-bench">
          <strong style="font-family:'JetBrains Mono',monospace;font-size:0.82rem;">RUNTIME BENCHMARK (p99)</strong>
          <div class="bench-row"><div style="display:flex;justify-content:space-between;font-size:0.8rem;"><span>{html.escape(p['firstName'])} Edge Rust</span><strong>0.4 ms</strong></div><div class="bench-bar"><i style="width:94%;"></i></div></div>
          <div class="bench-row"><div style="display:flex;justify-content:space-between;font-size:0.8rem;"><span>Legacy Cluster</span><span>14.2 ms</span></div><div class="bench-bar"><i style="width:28%;opacity:0.4;"></i></div></div>
        </div>
      </section>
      <section class="sa-grid">{repos}</section>
    </div>""", css


# 15. COMMERCE FLAGSHIP (Horizontal Storefront Panorama + 4-Column Product Shelf)
def render_commerce_flagship(p: dict) -> str:
    prods = ""
    for pr in p["projects"]:
        prods += f'''<article class="shop-card" data-selected-variant="Obsidian" {_item_attrs(pr)}>
          <div class="shop-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}<span>{html.escape(pr["metric"])}</span></div>
          <div class="shop-body">
            <h3>{html.escape(pr["title"])}</h3>
            <p>{html.escape(pr["summary"])}</p>
            <div class="swatches">
              <button type="button" class="sw active" data-swatch="Obsidian">Obsidian</button>
              <button type="button" class="sw" data-swatch="Sand">Sand</button>
              <button type="button" class="sw" data-swatch="Slate">Slate</button>
            </div>
            <button type="button" class="btn-primary" style="width:100%;justify-content:center;" data-add-cart="{html.escape(pr['title'])}" data-price="{html.escape(pr['metric'])}">Add to Bag</button>
          </div>
        </article>'''
    css = _base_ext_css(p) + """
    .promo-bar { background: var(--accent); color: #fff; text-align: center; padding: 8px 16px; font-size: 0.78rem; font-weight: 700; letter-spacing: 0.04em; }
    .shop-nav { display: flex; justify-content: space-between; align-items: center; padding: 18px 0; border-bottom: 1px solid var(--border); }
    .shop-panorama { position: relative; border-radius: 24px; overflow: hidden; aspect-ratio: 21/9; margin: 22px 0 36px; border: 1px solid var(--border); }
    .shop-panorama img { width: 100%; height: 100%; object-fit: cover; }
    .shop-pano-cap { position: absolute; inset: 0; background: linear-gradient(90deg, rgba(10,12,18,0.82) 0%, rgba(10,12,18,0.25) 60%, transparent 100%); display: flex; flex-direction: column; justify-content: center; padding: 36px; color: #fff; max-width: 680px; }
    .shop-pano-cap h1 { font-size: clamp(2rem, 4.2vw, 3.4rem); margin: 10px 0 14px; }
    .shop-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin-bottom: 56px; }
    .shop-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; display: flex; flex-direction: column; }
    .shop-img { position: relative; aspect-ratio: 4/3; overflow: hidden; }
    .shop-img img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.5s; }
    .shop-card:hover .shop-img img { transform: scale(1.04); }
    .shop-img span { position: absolute; top: 10px; left: 10px; background: rgba(15,23,42,0.85); color: #fff; padding: 4px 10px; border-radius: 999px; font-size: 0.74rem; font-weight: 700; }
    .shop-body { padding: 16px; display: flex; flex-direction: column; flex: 1; justify-content: space-between; }
    .shop-body h3 { font-size: 1.05rem; }
    .shop-body p { color: var(--muted); font-size: 0.82rem; margin: 6px 0 10px; }
    .swatches { display: flex; gap: 5px; margin-bottom: 12px; flex-wrap: wrap; }
    .sw { font-size: 0.7rem; padding: 3px 8px; border-radius: 999px; border: 1px solid var(--border); background: transparent; color: var(--text); cursor: pointer; }
    .sw.active { border-color: var(--accent); background: color-mix(in srgb, var(--accent) 14%, transparent); font-weight: 700; }
    @media (max-width: 1020px) { .shop-grid { grid-template-columns: repeat(2, 1fr); } .shop-panorama { aspect-ratio: 16/9; } }
    @media (max-width: 600px) { .shop-grid { grid-template-columns: 1fr; } .shop-panorama { aspect-ratio: 4/3; } }
    """
    return f"""
    <div class="promo-bar">COMPLIMENTARY EXPRESS SHIPPING WORLDWIDE · {html.escape(p['availability']).upper()}</div>
    <div class="container">
      <header class="shop-nav">
        <strong style="font-family:var(--font-display);font-size:1.3rem;">{html.escape(p['name'])}</strong>
        <button id="openCartBtn" type="button" class="btn-primary">🛒 Bag (0)</button>
      </header>
      <div class="shop-panorama">
        {img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}
        <div class="shop-pano-cap">
          <span class="p-badge accent" style="align-self:flex-start;">{html.escape(p['specialty'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <a href="#catalog" class="btn-primary" style="align-self:flex-start;">Shop New Arrivals</a>
        </div>
      </div>
      <section id="catalog">
        <h2 style="font-size:1.9rem;margin-bottom:20px;">Featured Collection</h2>
        <div class="shop-grid">{prods}</div>
      </section>
    </div>
    <aside id="cartDrawer" class="cart-drawer" aria-label="Shopping Bag">
      <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid var(--border);">
        <h3>Your Bag</h3>
        <button id="closeCartBtn" type="button" class="btn-ghost" style="padding:4px 10px;">✕</button>
      </div>
      <div id="cartItems" class="cart-items"><p style="color:var(--muted);font-size:0.9rem;">Your shopping bag is empty.</p></div>
      <div style="border-top:1px solid var(--border);padding-top:14px;">
        <div style="display:flex;justify-content:space-between;font-weight:700;margin-bottom:12px;"><span>Subtotal</span><span id="cartTotal">$0</span></div>
        <button id="checkoutBtn" type="button" class="btn-primary" style="width:100%;justify-content:center;">Checkout</button>
        <p id="checkoutMsg" style="margin-top:8px;font-size:0.82rem;color:var(--accent);font-weight:600;"></p>
      </div>
    </aside>""", css


# 16. COMMERCE EDITORIAL (Left Tall Lookbook + Right Manifesto + Offset 3-Col Gallery)
def render_commerce_editorial(p: dict) -> str:
    prods = "".join(f'''<article class="shop-card ce-item" data-selected-variant="Edition 01" {_item_attrs(pr)}>
      <div class="ce-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div>
      <div style="padding:14px 4px;display:flex;justify-content:space-between;align-items:center;gap:10px;">
        <div><h3 style="font-size:1.08rem;">{html.escape(pr["title"])}</h3><span style="color:var(--muted);font-size:0.82rem;">{html.escape(pr["metric"])}</span></div>
        <button type="button" class="btn-ghost" data-add-cart="{html.escape(pr['title'])}" data-price="{html.escape(pr['metric'])}">+ Bag</button>
      </div>
    </article>''' for pr in p["projects"])
    css = _base_ext_css(p) + """
    .ce-top { display: flex; justify-content: space-between; align-items: center; padding: 24px 0; border-bottom: 1px solid var(--border); }
    .ce-hero { padding: 42px 0; display: grid; grid-template-columns: 0.85fr 1.15fr; gap: 40px; align-items: center; }
    .ce-hero h1 { font-size: clamp(2.5rem, 5vw, 4.2rem); }
    .ce-banner { aspect-ratio: 4/5; border-radius: 12px; overflow: hidden; }
    .ce-banner img { width: 100%; height: 100%; object-fit: cover; }
    .ce-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 32px; margin: 28px 0 60px; }
    .ce-grid > :nth-child(even) { margin-top: 32px; }
    .ce-item { cursor: pointer; }
    .ce-img { aspect-ratio: 4/3; overflow: hidden; border-radius: 8px; border: 1px solid var(--border); }
    .ce-img img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.6s; }
    .ce-item:hover .ce-img img { transform: scale(1.04); }
    @media (max-width: 860px) { .ce-hero, .ce-grid { grid-template-columns: 1fr; } .ce-grid > :nth-child(even) { margin-top: 0; } }
    """
    return f"""
    <div class="container">
      <header class="ce-top">
        <strong style="font-family:var(--font-display);font-size:1.35rem;letter-spacing:0.06em;">{html.escape(p['name']).upper()}</strong>
        <button id="openCartBtn" type="button" class="btn-primary">🛒 Bag (0)</button>
      </header>
      <section class="ce-hero">
        <div class="ce-banner">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
        <div>
          <span style="color:var(--accent);font-size:0.78rem;letter-spacing:0.14em;font-weight:700;">LOOKBOOK · {html.escape(p['cityShort']).upper()}</span>
          <h1 style="margin:12px 0 18px;">{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);margin-bottom:22px;">{html.escape(p['bio'])}</p>
          <a href="#ceGrid" class="btn-ghost">Browse Editions ↓</a>
        </div>
      </section>
      <section id="ceGrid" class="ce-grid">{prods}</section>
    </div>
    <aside id="cartDrawer" class="cart-drawer">
      <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid var(--border);">
        <h3>Boutique Bag</h3><button id="closeCartBtn" type="button" class="btn-ghost" style="padding:4px 10px;">✕</button>
      </div>
      <div id="cartItems" class="cart-items"><p style="color:var(--muted);font-size:0.9rem;">Your shopping bag is empty.</p></div>
      <div style="border-top:1px solid var(--border);padding-top:14px;">
        <div style="display:flex;justify-content:space-between;font-weight:700;margin-bottom:12px;"><span>Subtotal</span><span id="cartTotal">$0</span></div>
        <button id="checkoutBtn" type="button" class="btn-primary" style="width:100%;justify-content:center;">Checkout</button>
        <p id="checkoutMsg" style="margin-top:8px;font-size:0.82rem;color:var(--accent);"></p>
      </div>
    </aside>""", css


# 17. KINETIC STUDIO (Full-Width Monumental Typography + Ticker + Single-Col Reel Stream)
def render_kinetic_studio(p: dict) -> str:
    cards = "".join(f'<article class="ks-card anim-item" {_item_attrs(pr)}><div class="ks-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:26px;"><span style="color:var(--accent);font-weight:700;font-size:0.78rem;">{html.escape(pr["category"])} · {html.escape(pr["metric"])}</span><h3 style="font-size:1.7rem;margin:8px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.95rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _base_ext_css(p) + """
    .ks-mq { overflow: hidden; border-block: 1px solid var(--border); padding: 12px 0; white-space: nowrap; font-family: var(--font-display); font-size: 1rem; text-transform: uppercase; }
    .ks-mq-track { display: inline-block; animation: animMarquee 18s linear infinite; }
    .ks-hero { padding: 56px 0 40px; }
    .ks-hero h1 { font-size: clamp(3rem, 6.8vw, 5.6rem); line-height: 0.96; letter-spacing: -0.03em; margin-bottom: 20px; }
    .ks-sub-row { display: flex; justify-content: space-between; align-items: center; gap: 24px; flex-wrap: wrap; }
    .ks-stream { display: flex; flex-direction: column; gap: 26px; margin: 40px 0 64px; }
    .ks-card { display: grid; grid-template-columns: 1.15fr 0.85fr; align-items: center; background: var(--surface); border: 1px solid var(--border); border-radius: 24px; overflow: hidden; cursor: pointer; }
    .ks-card:nth-child(even) .ks-img { order: 2; }
    .ks-img { aspect-ratio: 16/10; overflow: hidden; height: 100%; }
    .ks-img img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.6s; }
    .ks-card:hover .ks-img img { transform: scale(1.06); }
    @media (max-width: 860px) { .ks-card { grid-template-columns: 1fr; } .ks-card:nth-child(even) .ks-img { order: 0; } }
    """
    mq_txt = f" {html.escape(p['name'])} · {html.escape(p['specialty'])} · {html.escape(p['cityShort'])} · " * 6
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;">
        <strong style="font-family:var(--font-display);font-size:1.2rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Inquire</button>
      </nav>
      <section class="ks-hero">
        <h1>{html.escape(p['tagline'])}</h1>
        <div class="ks-sub-row">
          <p style="color:var(--muted);max-width:560px;margin:0;">{html.escape(p['bio'])}</p>
          <div style="display:flex;align-items:center;gap:12px;">
            {img_tag(p['portrait'], p['portraitFallback'], p['name'], style="width:54px;height:54px;border-radius:50%;object-fit:cover;", lazy=False)}
            <span style="font-size:0.86rem;"><strong>{html.escape(p['name'])}</strong><br><span style="color:var(--muted);">{html.escape(p['role'])}</span></span>
          </div>
        </div>
      </section>
    </div>
    <div class="ks-mq"><div class="ks-mq-track">{mq_txt}</div></div>
    <div class="container"><section class="ks-stream">{cards}</section></div>""", css


# 18. HOSPITALITY EDITORIAL (3-Column Arched Triptych + Tabbed Experience Showcase)
def render_hospitality_editorial(p: dict) -> str:
    tabs = "".join(f'<button class="he-tab {"active" if i==0 else ""}" data-spec-tab data-kicker="EXPERIENCE 0{i+1}" data-title="{html.escape(s["title"])}" data-desc="{html.escape(s["desc"])}">{html.escape(s["title"])}</button>' for i, s in enumerate(p["services"]))
    cards = "".join(f'<article class="he-card anim-item" {_item_attrs(pr)}><div class="he-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:18px 20px;"><span style="color:var(--accent);font-size:0.78rem;font-weight:700;">{html.escape(pr["category"])} · {html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.9rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _base_ext_css(p) + """
    .he-center { text-align: center; padding: 44px 0 24px; max-width: 780px; margin: 0 auto; }
    .he-center h1 { font-size: clamp(2.6rem, 5.2vw, 4.3rem); margin: 12px 0; }
    .he-triptych { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin: 24px 0 40px; }
    .he-arch { border-top-left-radius: 220px; border-top-right-radius: 220px; overflow: hidden; aspect-ratio: 3/4; border: 1px solid var(--border); }
    .he-arch img { width: 100%; height: 100%; object-fit: cover; }
    .he-tabs { display: flex; gap: 8px; flex-wrap: wrap; justify-content: center; margin-bottom: 18px; }
    .he-tab { padding: 8px 16px; border-radius: 999px; border: 1px solid var(--border); background: var(--surface); color: var(--text); font-weight: 600; cursor: pointer; }
    .he-tab.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .he-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; margin: 36px 0 60px; }
    .he-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .he-img { aspect-ratio: 16/10; overflow: hidden; }
    .he-img img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .he-triptych, .he-grid { grid-template-columns: 1fr; } }
    """
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:24px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.25rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Reserve / Inquire</button>
      </nav>
      <section class="he-center">
        <span style="color:var(--accent);font-weight:700;font-size:0.82rem;">{html.escape(p['city'])}</span>
        <h1>{html.escape(p['tagline'])}</h1>
        <p style="color:var(--muted);">{html.escape(p['bio'])}</p>
      </section>
      <section class="he-triptych">
        <div class="he-arch">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
        <div class="he-arch" style="margin-top:24px;">{img_tag(p['projects'][0]['image'], p['projects'][0]['imageFallback'], p['projects'][0]['title'], lazy=False)}</div>
        <div class="he-arch">{img_tag(p['projects'][1]['image'], p['projects'][1]['imageFallback'], p['projects'][1]['title'], lazy=False)}</div>
      </section>
      <section>
        <div class="he-tabs">{tabs}</div>
        <div id="specPanel" style="background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:24px;text-align:center;max-width:780px;margin:0 auto;">
          <span style="color:var(--accent);font-weight:700;font-size:0.8rem;">EXPERIENCE 01</span>
          <h3 style="font-size:1.45rem;margin:6px 0;">{html.escape(p['services'][0]['title'])}</h3>
          <p style="color:var(--muted);">{html.escape(p['services'][0]['desc'])}</p>
        </div>
      </section>
      <section class="he-grid">{cards}</section>
    </div>""", css


# 19. SAAS BENTO AURORA (Animated Aurora Mesh + Monthly/Annual Pricing)
def render_saas_bento_aurora(p: dict) -> str:
    cards = "".join(f'<article class="au-card tilt-card" {_item_attrs(pr)}><div style="aspect-ratio:16/10;overflow:hidden;border-radius:12px;margin-bottom:14px;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><span style="color:var(--accent);font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></article>' for pr in p["projects"])
    css = _base_ext_css(p) + """
    body { background: radial-gradient(circle at 20% 10%, color-mix(in srgb, var(--accent2) 22%, var(--bg)), transparent 45%), radial-gradient(circle at 80% 15%, color-mix(in srgb, var(--accent) 22%, var(--bg)), var(--bg)); }
    .au-hero { text-align: center; padding: 56px 0 36px; }
    .au-hero h1 { font-size: clamp(2.6rem, 5.2vw, 4.3rem); max-width: 820px; margin: 14px auto; }
    .au-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin-bottom: 48px; }
    .au-card { background: color-mix(in srgb, var(--surface) 84%, transparent); backdrop-filter: blur(14px); border: 1px solid var(--border); border-radius: 22px; padding: 20px; cursor: pointer; }
    .au-card img { width: 100%; height: 100%; object-fit: cover; }
    .au-pricing { background: var(--surface); border: 1px solid var(--border); border-radius: 26px; padding: 34px; margin-bottom: 56px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; align-items: center; }
    .tier { border: 1px solid var(--border); border-radius: 18px; padding: 22px; background: var(--bg); }
    @media (max-width: 860px) { .au-grid, .au-pricing { grid-template-columns: 1fr; } }
    """
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;">
        <strong style="font-family:var(--font-display);font-size:1.2rem;">{html.escape(p['name'])}</strong>
        <button id="saasPlanToggle" data-billing="monthly" class="btn-ghost" type="button">Monthly Billing</button>
      </nav>
      <section class="au-hero">
        <span class="p-badge accent">{html.escape(p['role'])}</span>
        <h1>{html.escape(p['tagline'])}</h1>
        <p style="color:var(--muted);max-width:600px;margin:0 auto 24px;">{html.escape(p['bio'])}</p>
      </section>
      <section class="au-grid">{cards}</section>
      <section class="au-pricing">
        <div><h2 style="font-size:1.9rem;">Simple SaaS Tiers</h2><p style="color:var(--muted);margin-top:8px;">Toggle billing above to preview instant pricing updates.</p></div>
        <div class="tier"><span>Starter</span><h3 data-price-m="$49/mo" data-price-a="$39/mo" style="font-size:2rem;margin:8px 0;color:var(--accent);">$49/mo</h3><p style="color:var(--muted);font-size:0.88rem;">Core workspace &amp; analytics</p></div>
        <div class="tier" style="border-color:var(--accent);"><span>Scale</span><h3 data-price-m="$149/mo" data-price-a="$119/mo" style="font-size:2rem;margin:8px 0;color:var(--accent);">$149/mo</h3><p style="color:var(--muted);font-size:0.88rem;">Unlimited seats &amp; SSO</p></div>
      </section>
    </div>""", css


# 20. CREATOR MEDIA HUB (Widescreen Cinema Reel Stage + 4-Col Vertical Reel Poster Strip)
def render_creator_media_hub(p: dict) -> str:
    cards = "".join(f'<article class="cm-card anim-item" {_item_attrs(pr)}><div class="cm-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:16px;"><span style="color:var(--accent);font-size:0.74rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="font-size:1.08rem;margin:5px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.82rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _base_ext_css(p) + """
    .cm-cinema { position: relative; border-radius: 24px; overflow: hidden; aspect-ratio: 21/9; margin: 22px 0 24px; border: 1px solid var(--border); }
    .cm-cinema img { width: 100%; height: 100%; object-fit: cover; }
    .cm-cinema-ov { position: absolute; inset: 0; background: linear-gradient(to top, rgba(9,9,11,0.88), transparent 65%); display: flex; flex-direction: column; justify-content: flex-end; padding: 34px; color: #fff; }
    .cm-cinema-ov h1 { font-size: clamp(2.1rem, 4.4vw, 3.6rem); max-width: 780px; }
    .cm-player { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 16px 20px; display: flex; justify-content: space-between; align-items: center; gap: 14px; margin-bottom: 30px; flex-wrap: wrap; }
    .cm-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin-bottom: 60px; }
    .cm-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .cm-img { aspect-ratio: 3/4; overflow: hidden; }
    .cm-img img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 960px) { .cm-grid { grid-template-columns: repeat(2, 1fr); } .cm-cinema { aspect-ratio: 16/9; } }
    @media (max-width: 560px) { .cm-grid { grid-template-columns: 1fr; } .cm-cinema { aspect-ratio: 4/3; } }
    """
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.2rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Book / License</button>
      </nav>
      <div class="cm-cinema">
        {img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}
        <div class="cm-cinema-ov">
          <span style="color:var(--accent);font-weight:700;font-size:0.82rem;margin-bottom:6px;">{html.escape(p['role'])} · {html.escape(p['cityShort'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
        </div>
      </div>
      <div class="cm-player">
        <div style="display:flex;align-items:center;gap:14px;">
          <button id="reelPlayBtn" type="button" class="btn-primary">▶ Play Reel</button>
          <div id="eqBars" class="eq-bars"><i></i><i></i><i></i><i></i></div>
          <span style="font-size:0.88rem;color:var(--muted);">2026 Showreel · {html.escape(p['name'])}</span>
        </div>
        <span class="p-badge accent">{html.escape(p['stats'][0]['value'])} {html.escape(p['stats'][0]['label'])}</span>
      </div>
      <section class="cm-grid">{cards}</section>
    </div>""", css


EXTENDED_RENDERERS = {
    "ad-campaign-hero": render_ad_campaign_hero,
    "brand-launch-ads": render_brand_launch_ads,
    "dev-terminal-os": render_dev_terminal_os,
    "dev-system-arch": render_dev_system_arch,
    "commerce-flagship": render_commerce_flagship,
    "commerce-editorial": render_commerce_editorial,
    "kinetic-studio": render_kinetic_studio,
    "hospitality-editorial": render_hospitality_editorial,
    "saas-bento-aurora": render_saas_bento_aurora,
    "creator-media-hub": render_creator_media_hub,
}
