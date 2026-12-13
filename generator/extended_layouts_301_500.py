import html
from extended_layouts import _base_ext_css, _item_attrs
from ui_mockups import img_tag

NICHE_301_CSS = """
  @keyframes shimmerSweep { 0% { background-position: -200% 0; } 100% { background-position: 200% 0; } }
  @keyframes spinVinyl { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
  .anim-glass-shimmer .shimmer-badge {
    background: linear-gradient(110deg, var(--surface2) 30%, color-mix(in srgb, var(--accent) 28%, var(--surface2)) 50%, var(--surface2) 70%);
    background-size: 200% 100%; animation: shimmerSweep 3.5s linear infinite;
  }
  .anim-hud-skew .hud-card { transition: transform 0.25s ease, border-color 0.25s ease; }
  .anim-hud-skew .hud-card:hover { transform: skewX(-1.5deg) translateY(-4px); border-color: var(--accent); }
  .vinyl-disc {
    width: 76px; height: 76px; border-radius: 50%;
    background: radial-gradient(circle, var(--accent) 0 18%, #111 19% 22%, #222 23% 45%, #111 46% 100%);
    border: 2px solid var(--border); flex-shrink: 0;
  }
  .music-card:hover .vinyl-disc { animation: spinVinyl 2.8s linear infinite; }
  .p-modal-visual img { width: 100%; max-height: 360px; object-fit: cover; display: block; }
"""

NICHE_301_JS = """
<script>
(function() {
  // FinTech APY Yield Slider
  const apySlider = document.getElementById('apySlider');
  const apyDeposit = document.getElementById('apyDeposit');
  const apyReturn = document.getElementById('apyReturn');
  if (apySlider && apyDeposit && apyReturn) {
    const updApy = () => {
      const val = parseInt(apySlider.value, 10);
      apyDeposit.textContent = '$' + val.toLocaleString();
      apyReturn.textContent = '+$' + Math.round(val * 0.054).toLocaleString() + ' / yr';
    };
    apySlider.addEventListener('input', updApy);
    updApy();
  }

  // Real Estate Mortgage Estimator
  const mortSlider = document.getElementById('mortSlider');
  const mortPrice = document.getElementById('mortPrice');
  const mortMonthly = document.getElementById('mortMonthly');
  if (mortSlider && mortPrice && mortMonthly) {
    const updMort = () => {
      const m = parseFloat(mortSlider.value);
      mortPrice.textContent = '$' + m.toFixed(1) + 'M';
      const monthly = Math.round(m * 1000000 * 0.8 * 0.0052);
      mortMonthly.textContent = '$' + monthly.toLocaleString() + ' / mo';
    };
    mortSlider.addEventListener('input', updMort);
    updMort();
  }

  // AI Agent Streaming Prompt Simulator
  const aiOut = document.getElementById('aiStreamOut');
  let streamTimer = null;
  document.querySelectorAll('[data-ai-prompt]').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-ai-prompt]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      if (!aiOut) return;
      clearInterval(streamTimer);
      const full = btn.dataset.aiResp;
      let i = 0;
      aiOut.textContent = '';
      streamTimer = setInterval(() => {
        i += 3;
        aiOut.textContent = full.slice(0, i);
        if (i >= full.length) clearInterval(streamTimer);
      }, 18);
    });
  });

  // MedTech Time Slot Picker & Climate Donation Tier Picker
  document.querySelectorAll('[data-pick-btn]').forEach(btn => {
    btn.addEventListener('click', () => {
      const grp = btn.dataset.pickGroup || 'default';
      document.querySelectorAll('[data-pick-group="' + grp + '"]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const status = document.getElementById('pickStatus_' + grp);
      if (status) status.textContent = 'Selected: ' + btn.textContent + ' — Ready to confirm.';
    });
  });

  // DevTools API Inspector Switcher
  const apiOut = document.getElementById('apiJsonOut');
  document.querySelectorAll('[data-api-ep]').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-api-ep]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      if (apiOut) apiOut.textContent = btn.dataset.apiBody;
    });
  });

  // Generic Tab Switcher (Courses / Culinary / Music Stages)
  document.querySelectorAll('[data-niche-tab]').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-niche-tab]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const box = document.getElementById('nicheTabPanel');
      if (box) {
        box.innerHTML = '<strong style="color:var(--accent);font-size:0.8rem;">' + btn.dataset.kicker + '</strong><h3 style="font-size:1.5rem;margin:6px 0;">' + btn.dataset.title + '</h3><p style="color:var(--muted);">' + btn.dataset.desc + '</p>';
      }
    });
  });
})();
</script>
"""


def _css(p: dict, extra: str = "") -> str:
    return _base_ext_css(p) + NICHE_301_CSS + extra


# 21. FINTECH VAULT (Yield Slider + Metal Card + Transaction Feed)
def render_fintech_vault(p: dict) -> str:
    cards = "".join(f'<article class="fv-card" {_item_attrs(pr)}><div style="aspect-ratio:16/9;overflow:hidden;border-radius:12px;margin-bottom:14px;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><span style="color:var(--accent);font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></article>' for pr in p["projects"])
    css = _css(p, """
    .fv-hero { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 36px; align-items: center; padding: 48px 0; }
    .fv-hero h1 { font-size: clamp(2.4rem, 4.8vw, 4rem); margin: 12px 0; }
    .fv-calc { background: var(--surface); border: 1px solid var(--border); border-radius: 24px; padding: 28px; }
    .fv-metal { background: linear-gradient(135deg, var(--accent), #0f172a); color: #fff; border-radius: 18px; padding: 22px; margin-bottom: 20px; }
    .fv-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 24px 0 60px; }
    .fv-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 18px; cursor: pointer; }
    .fv-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .fv-hero, .fv-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.2rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Open Account</button>
      </nav>
      <section class="fv-hero">
        <div>
          <span class="p-badge accent shimmer-badge">{html.escape(p['role'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);margin-bottom:20px;">{html.escape(p['bio'])}</p>
        </div>
        <div class="fv-calc">
          <div class="fv-metal">
            <div style="display:flex;justify-content:space-between;font-size:0.76rem;opacity:0.85;"><span>TREASURY VAULT</span><span>5.4% APY</span></div>
            <div id="apyReturn" style="font-size:2rem;font-weight:800;margin:14px 0 4px;">+$5,400 / yr</div>
            <div style="font-size:0.82rem;opacity:0.9;">Deposit: <strong id="apyDeposit">$100,000</strong></div>
          </div>
          <label style="font-size:0.8rem;color:var(--muted);display:block;margin-bottom:6px;">Slide to simulate treasury balance:</label>
          <input id="apySlider" type="range" min="10000" max="500000" step="10000" value="100000" style="width:100%;accent-color:var(--accent);" />
        </div>
      </section>
      <section class="fv-grid">{cards}</section>
    </div>""", css


# 22. AI AGENT STUDIO (Interactive Streaming Prompt Playground)
def render_ai_agent_studio(p: dict) -> str:
    cards = "".join(f'<article class="ai-card" {_item_attrs(pr)}><div style="aspect-ratio:16/9;overflow:hidden;border-radius:12px;margin-bottom:12px;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><span style="color:var(--accent);font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></article>' for pr in p["projects"])
    p1 = f"Auditing 42 files... Fixed race condition in lock.rs, added 6 unit tests (0.3ms p99)."
    p2 = f"Triaged 128 support tickets: 112 auto-resolved with verified docs, 16 routed to L2."
    p3 = f"Indexed 4.2M chunks into hybrid vector graph. Retrieval recall: 99.1%."
    css = _css(p, """
    .ai-hero { padding: 48px 0 32px; text-align: center; }
    .ai-hero h1 { font-size: clamp(2.5rem, 5vw, 4.2rem); max-width: 820px; margin: 14px auto; }
    .ai-play { max-width: 820px; margin: 24px auto 44px; background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 22px; text-align: left; }
    .ai-btns { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }
    .ai-btn { padding: 6px 12px; border-radius: 999px; border: 1px solid var(--border); background: var(--bg); color: var(--muted); font-size: 0.78rem; font-weight: 600; cursor: pointer; }
    .ai-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .ai-out { font-family: 'JetBrains Mono', monospace; font-size: 0.84rem; background: #07090e; color: #e2e8f0; padding: 16px; border-radius: 12px; min-height: 70px; }
    .ai-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin-bottom: 56px; }
    .ai-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 18px; cursor: pointer; }
    .ai-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .ai-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;">
        <strong style="font-family:var(--font-display);">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Request API Key</button>
      </nav>
      <section class="ai-hero">
        <span class="p-badge accent">{html.escape(p['role'])}</span>
        <h1>{html.escape(p['tagline'])}</h1>
        <p style="color:var(--muted);max-width:600px;margin:0 auto;">{html.escape(p['bio'])}</p>
        <div class="ai-play">
          <div class="ai-btns">
            <button class="ai-btn active" data-ai-prompt data-ai-resp="{p1}">Run Code Agent</button>
            <button class="ai-btn" data-ai-prompt data-ai-resp="{p2}">Triage Inbox</button>
            <button class="ai-btn" data-ai-prompt data-ai-resp="{p3}">Query Vector Graph</button>
          </div>
          <div id="aiStreamOut" class="ai-out">{p1}</div>
        </div>
      </section>
      <section class="ai-grid">{cards}</section>
    </div>""", css


# 23. EDTECH ACADEMY (Syllabus Accordion + Track Tabs)
def render_edtech_academy(p: dict) -> str:
    syll = "".join(f'<details class="ed-acc" {"open" if i==0 else ""}><summary><span>Module 0{i+1}</span> {html.escape(pr["title"])} <em>{html.escape(pr["metric"])}</em></summary><p>{html.escape(pr["summary"])}</p></details>' for i, pr in enumerate(p["projects"]))
    cards = "".join(f'<article class="ed-card" {_item_attrs(pr)}><div style="aspect-ratio:16/10;overflow:hidden;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:18px;"><h3>{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _css(p, """
    .ed-hero { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 36px; align-items: center; padding: 48px 0; }
    .ed-hero h1 { font-size: clamp(2.4rem, 4.6vw, 3.8rem); margin: 12px 0; }
    .ed-acc { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 16px 20px; margin-bottom: 12px; }
    .ed-acc summary { font-weight: 700; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 10px; }
    .ed-acc summary span { color: var(--accent); font-size: 0.8rem; }
    .ed-acc summary em { font-style: normal; font-size: 0.78rem; color: var(--muted); }
    .ed-acc p { margin-top: 10px; color: var(--muted); font-size: 0.9rem; }
    .ed-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 32px 0 60px; }
    .ed-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .ed-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .ed-hero, .ed-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.25rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Apply to Cohort</button>
      </nav>
      <section class="ed-hero">
        <div>
          <span class="p-badge accent">{html.escape(p['availability'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);margin-bottom:20px;">{html.escape(p['bio'])}</p>
          <div style="display:flex;gap:18px;">{"".join(f'<div><strong style="color:var(--accent);font-size:1.4rem;display:block;">{html.escape(s["value"])}</strong><span style="font-size:0.78rem;color:var(--muted);">{html.escape(s["label"])}</span></div>' for s in p['stats'][:3])}</div>
        </div>
        <div style="border-radius:20px;overflow:hidden;aspect-ratio:4/3;">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
      </section>
      <section style="margin-bottom:36px;"><h2 style="margin-bottom:16px;">Cohort Curriculum</h2>{syll}</section>
      <section class="ed-grid">{cards}</section>
    </div>""", css


# 24. MEDTECH CLINIC (Appointment Time-Slot Picker + Care Panels)
def render_medtech_clinic(p: dict) -> str:
    slots = ["09:30 AM", "11:15 AM", "02:00 PM", "04:45 PM"]
    slot_btns = "".join(f'<button type="button" class="slot-btn {"active" if i==0 else ""}" data-pick-btn data-pick-group="med">{s}</button>' for i, s in enumerate(slots))
    cards = "".join(f'<article class="md-card" {_item_attrs(pr)}><div style="aspect-ratio:16/10;overflow:hidden;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:18px;"><span style="color:var(--accent);font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _css(p, """
    .md-hero { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 32px; align-items: center; padding: 48px 0; }
    .md-hero h1 { font-size: clamp(2.3rem, 4.5vw, 3.7rem); margin: 12px 0; }
    .md-book { background: var(--surface); border: 1px solid var(--border); border-radius: 22px; padding: 24px; }
    .slot-row { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; margin: 14px 0; }
    .slot-btn { padding: 10px; border-radius: 10px; border: 1px solid var(--border); background: var(--bg); color: var(--text); font-weight: 600; cursor: pointer; }
    .slot-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .md-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 28px 0 60px; }
    .md-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .md-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .md-hero, .md-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.2rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Patient Portal</button>
      </nav>
      <section class="md-hero">
        <div>
          <span class="p-badge accent">{html.escape(p['availability'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);margin-bottom:20px;">{html.escape(p['bio'])}</p>
        </div>
        <div class="md-book">
          <div style="border-radius:14px;overflow:hidden;aspect-ratio:16/9;margin-bottom:14px;">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
          <strong>Same-Day Visit Slots ({html.escape(p['cityShort'])})</strong>
          <div class="slot-row">{slot_btns}</div>
          <p id="pickStatus_med" style="font-size:0.82rem;color:var(--accent);font-weight:600;">Selected: 09:30 AM — Ready to confirm.</p>
        </div>
      </section>
      <section class="md-grid">{cards}</section>
    </div>""", css


# 25. REAL ESTATE LUXURY (Property Showcase + Interactive Mortgage Estimator)
def render_realestate_luxury(p: dict) -> str:
    cards = "".join(f'<article class="re-card" {_item_attrs(pr)}><div class="re-img">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}<span>{html.escape(pr["metric"])}</span></div><div style="padding:20px;"><small style="color:var(--accent);font-weight:700;">{html.escape(pr["category"])}</small><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _css(p, """
    .re-banner { position: relative; border-radius: 22px; overflow: hidden; aspect-ratio: 21/9; margin: 22px 0 34px; }
    .re-banner img { width: 100%; height: 100%; object-fit: cover; }
    .re-cap { position: absolute; inset: 0; background: linear-gradient(to top, rgba(0,0,0,0.78), transparent 60%); display: flex; flex-direction: column; justify-content: flex-end; padding: 34px; color: #fff; }
    .re-est { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 24px 28px; display: flex; justify-content: space-between; align-items: center; gap: 24px; flex-wrap: wrap; margin-bottom: 36px; }
    .re-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; margin-bottom: 60px; }
    .re-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .re-img { position: relative; aspect-ratio: 16/10; overflow: hidden; }
    .re-img img { width: 100%; height: 100%; object-fit: cover; }
    .re-img span { position: absolute; bottom: 12px; left: 12px; background: rgba(15,23,42,0.85); color: #fff; padding: 5px 12px; border-radius: 999px; font-weight: 700; font-size: 0.8rem; }
    @media (max-width: 860px) { .re-grid { grid-template-columns: 1fr; } .re-banner { aspect-ratio: 16/10; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;">
        <strong style="font-family:var(--font-display);font-size:1.3rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Schedule Viewing</button>
      </nav>
      <div class="re-banner">
        {img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}
        <div class="re-cap">
          <span style="font-size:0.8rem;letter-spacing:0.12em;text-transform:uppercase;">{html.escape(p['city'])}</span>
          <h1 style="font-size:clamp(2rem,4.4vw,3.6rem);margin-top:6px;">{html.escape(p['tagline'])}</h1>
        </div>
      </div>
      <section class="re-est">
        <div><span style="color:var(--muted);font-size:0.82rem;">Property Value: <strong id="mortPrice" style="color:var(--text);">$4.5M</strong></span><div id="mortMonthly" style="font-size:1.9rem;font-weight:800;color:var(--accent);">$18,720 / mo</div></div>
        <div style="flex:1;min-width:240px;max-width:420px;"><input id="mortSlider" type="range" min="1.5" max="15" step="0.5" value="4.5" style="width:100%;accent-color:var(--accent);" /></div>
      </section>
      <section class="re-grid">{cards}</section>
    </div>""", css


# 26. GAMING ESPORTS (Neon HUD Skew Cards + Roster Grid)
def render_gaming_esports(p: dict) -> str:
    cards = "".join(f'<article class="hud-card gm-card" {_item_attrs(pr)}><div style="aspect-ratio:16/10;overflow:hidden;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:20px;"><span style="color:var(--accent);font-family:JetBrains Mono,monospace;font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;text-transform:uppercase;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _css(p, """
    .gm-hero { padding: 48px 0 36px; display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 32px; align-items: center; }
    .gm-hero h1 { font-size: clamp(2.8rem, 5.5vw, 4.6rem); text-transform: uppercase; line-height: 0.96; margin: 12px 0; }
    .gm-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 28px 0 60px; }
    .gm-card { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; overflow: hidden; cursor: pointer; }
    .gm-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .gm-hero, .gm-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.4rem;text-transform:uppercase;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Sponsor / Join</button>
      </nav>
      <section class="gm-hero">
        <div>
          <span class="p-badge accent">{html.escape(p['availability'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);">{html.escape(p['bio'])}</p>
        </div>
        <div style="border-radius:16px;overflow:hidden;border:2px solid var(--accent);aspect-ratio:16/10;">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
      </section>
      <section class="gm-grid">{cards}</section>
    </div>""", css


# 27. CULINARY BISTRO (Course Tabs + Tasting Menu Cards)
def render_culinary_bistro(p: dict) -> str:
    tabs = "".join(f'<button class="cb-tab {"active" if i==0 else ""}" data-niche-tab data-kicker="COURSE 0{i+1}" data-title="{html.escape(pr["title"])}" data-desc="{html.escape(pr["summary"])}">{html.escape(pr["category"])}</button>' for i, pr in enumerate(p["projects"]))
    cards = "".join(f'<article class="cb-card" {_item_attrs(pr)}><div style="aspect-ratio:16/10;overflow:hidden;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:18px 20px;"><span style="color:var(--accent);font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _css(p, """
    .cb-hero { display: grid; grid-template-columns: 1fr 1fr; gap: 36px; align-items: center; padding: 48px 0; }
    .cb-hero h1 { font-size: clamp(2.4rem, 4.8vw, 3.9rem); margin: 12px 0; }
    .cb-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }
    .cb-tab { padding: 8px 14px; border-radius: 999px; border: 1px solid var(--border); background: var(--surface); color: var(--text); font-weight: 600; cursor: pointer; }
    .cb-tab.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .cb-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 32px 0 60px; }
    .cb-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .cb-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .cb-hero, .cb-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.3rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Book a Table</button>
      </nav>
      <section class="cb-hero">
        <div>
          <span class="p-badge accent">{html.escape(p['city'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <div class="cb-tabs">{tabs}</div>
          <div id="nicheTabPanel" style="background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:18px;">
            <strong style="color:var(--accent);font-size:0.8rem;">COURSE 01</strong>
            <h3 style="font-size:1.4rem;margin:6px 0;">{html.escape(p['projects'][0]['title'])}</h3>
            <p style="color:var(--muted);">{html.escape(p['projects'][0]['summary'])}</p>
          </div>
        </div>
        <div style="border-radius:20px;overflow:hidden;aspect-ratio:4/3;">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
      </section>
      <section class="cb-grid">{cards}</section>
    </div>""", css


# 28. DEVTOOLS CONSOLE (API Endpoint JSON Inspector + SLA Matrix)
def render_devtools_console(p: dict) -> str:
    ep1 = '{\n  "status": "ok",\n  "latency_p99": "0.4ms",\n  "region": "global-edge"\n}'
    ep2 = '{\n  "deployment": "ready",\n  "preview_url": "https://edge.app",\n  "build_ms": 420\n}'
    cards = "".join(f'<article class="dt-card" {_item_attrs(pr)}><div style="aspect-ratio:16/9;overflow:hidden;border-radius:10px;margin-bottom:12px;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><span style="color:var(--accent);font-family:JetBrains Mono,monospace;font-size:0.76rem;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></article>' for pr in p["projects"])
    css = _css(p, """
    .dt-hero { display: grid; grid-template-columns: 1.1fr 0.9fr; gap: 32px; align-items: center; padding: 48px 0; }
    .dt-hero h1 { font-size: clamp(2.4rem, 4.6vw, 3.8rem); margin: 12px 0; }
    .dt-api { background: #07090e; border: 1px solid var(--border); border-radius: 16px; padding: 18px; font-family: 'JetBrains Mono', monospace; }
    .dt-ep { background: transparent; border: 1px solid rgba(255,255,255,0.16); color: #94a3b8; padding: 5px 10px; border-radius: 6px; font-family: inherit; font-size: 0.74rem; cursor: pointer; }
    .dt-ep.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .dt-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 28px 0 60px; }
    .dt-card { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 18px; cursor: pointer; }
    .dt-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .dt-hero, .dt-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:JetBrains Mono,monospace;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Get API Docs</button>
      </nav>
      <section class="dt-hero">
        <div>
          <span class="p-badge accent">{html.escape(p['role'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);">{html.escape(p['bio'])}</p>
        </div>
        <div class="dt-api">
          <div style="display:flex;gap:8px;margin-bottom:12px;">
            <button class="dt-ep active" data-api-ep data-api-body="{html.escape(ep1)}">GET /v2/traces</button>
            <button class="dt-ep" data-api-ep data-api-body="{html.escape(ep2)}">POST /v2/deploy</button>
          </div>
          <pre id="apiJsonOut" style="font-size:0.8rem;color:#38bdf8;white-space:pre-wrap;">{html.escape(ep1)}</pre>
        </div>
      </section>
      <section class="dt-grid">{cards}</section>
    </div>""", css


# 29. MUSIC FESTIVAL (Spinning Vinyl Card + Stage Lineup)
def render_music_festival(p: dict) -> str:
    cards = "".join(f'<article class="music-card mf-card" {_item_attrs(pr)}><div style="display:flex;gap:16px;align-items:center;margin-bottom:14px;"><div class="vinyl-disc"></div><div><span style="color:var(--accent);font-size:0.74rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3>{html.escape(pr["title"])}</h3></div></div><p style="color:var(--muted);font-size:0.88rem;margin-bottom:12px;">{html.escape(pr["summary"])}</p><div style="aspect-ratio:16/9;overflow:hidden;border-radius:12px;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div></article>' for pr in p["projects"])
    css = _css(p, """
    .mf-hero { padding: 48px 0 36px; display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 32px; align-items: center; }
    .mf-hero h1 { font-size: clamp(2.6rem, 5.2vw, 4.4rem); margin: 12px 0; }
    .mf-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 28px 0 60px; }
    .mf-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 20px; cursor: pointer; }
    .mf-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .mf-hero, .mf-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.3rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Get Passes</button>
      </nav>
      <section class="mf-hero">
        <div>
          <span class="p-badge accent">{html.escape(p['availability'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);">{html.escape(p['bio'])}</p>
        </div>
        <div style="border-radius:20px;overflow:hidden;aspect-ratio:4/3;">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
      </section>
      <section class="mf-grid">{cards}</section>
    </div>""", css


# 30. CLIMATE IMPACT (Impact Progress Bars + Donation Tier Selector)
def render_climate_impact(p: dict) -> str:
    tiers = ["$25", "$75", "$250", "$1,000"]
    tier_btns = "".join(f'<button type="button" class="tier-btn {"active" if i==1 else ""}" data-pick-btn data-pick-group="clim">{t}</button>' for i, t in enumerate(tiers))
    cards = "".join(f'<article class="cl-card" {_item_attrs(pr)}><div style="aspect-ratio:16/10;overflow:hidden;">{img_tag(pr["image"], pr["imageFallback"], pr["title"])}</div><div style="padding:18px 20px;"><span style="color:var(--accent);font-size:0.76rem;font-weight:700;">{html.escape(pr["metric"])}</span><h3 style="margin:6px 0;">{html.escape(pr["title"])}</h3><p style="color:var(--muted);font-size:0.88rem;">{html.escape(pr["summary"])}</p></div></article>' for pr in p["projects"])
    css = _css(p, """
    .cl-hero { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 32px; align-items: center; padding: 48px 0; }
    .cl-hero h1 { font-size: clamp(2.4rem, 4.6vw, 3.8rem); margin: 12px 0; }
    .cl-box { background: var(--surface); border: 1px solid var(--border); border-radius: 22px; padding: 24px; }
    .tier-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin: 14px 0; }
    .tier-btn { padding: 10px 6px; border-radius: 10px; border: 1px solid var(--border); background: var(--bg); color: var(--text); font-weight: 700; cursor: pointer; }
    .tier-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .cl-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; margin: 28px 0 60px; }
    .cl-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; overflow: hidden; cursor: pointer; }
    .cl-card img { width: 100%; height: 100%; object-fit: cover; }
    @media (max-width: 860px) { .cl-hero, .cl-grid { grid-template-columns: 1fr; } }
    """)
    return f"""
    <div class="container">
      <nav style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);">
        <strong style="font-family:var(--font-display);font-size:1.25rem;">{html.escape(p['name'])}</strong>
        <button class="btn-primary" data-copy-email="{html.escape(p['email'])}">Partner With Us</button>
      </nav>
      <section class="cl-hero">
        <div>
          <span class="p-badge accent">{html.escape(p['role'])}</span>
          <h1>{html.escape(p['tagline'])}</h1>
          <p style="color:var(--muted);">{html.escape(p['bio'])}</p>
        </div>
        <div class="cl-box">
          <div style="border-radius:14px;overflow:hidden;aspect-ratio:16/9;margin-bottom:14px;">{img_tag(p['heroImage'], p['heroFallback'], p['name'], lazy=False)}</div>
          <strong>Fund Direct Carbon Offset</strong>
          <div class="tier-row">{tier_btns}</div>
          <p id="pickStatus_clim" style="font-size:0.82rem;color:var(--accent);font-weight:600;">Selected: $75 — Ready to confirm.</p>
        </div>
      </section>
      <section class="cl-grid">{cards}</section>
    </div>""", css


NICHE_301_RENDERERS = {
    "fintech-vault": render_fintech_vault,
    "ai-agent-studio": render_ai_agent_studio,
    "edtech-academy": render_edtech_academy,
    "medtech-clinic": render_medtech_clinic,
    "realestate-luxury": render_realestate_luxury,
    "gaming-esports": render_gaming_esports,
    "culinary-bistro": render_culinary_bistro,
    "devtools-console": render_devtools_console,
    "music-festival": render_music_festival,
    "climate-impact": render_climate_impact,
}
