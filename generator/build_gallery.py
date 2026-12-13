import json
import os


def main():
    base_dir = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    data_path = os.path.join(base_dir, "data", "portfolios.json")
    out_path = os.path.join(base_dir, "index.html")

    with open(data_path, "r", encoding="utf-8") as f:
        portfolios = json.load(f)

    manifest = [
        {
            "index": p["index"],
            "code": p["code"],
            "filename": p["filename"],
            "name": p["name"],
            "initials": p["initials"],
            "portrait": p["portrait"],
            "portraitFallback": p["portraitFallback"],
            "heroImage": p["heroImage"],
            "heroFallback": p["heroFallback"],
            "role": p["role"],
            "specialty": p["specialty"],
            "category": p["category"],
            "city": p["city"],
            "tagline": p["tagline"],
            "layoutId": p["layoutId"],
            "layoutName": p["layoutName"],
            "tone": p["tone"],
            "palette": p["palette"],
            "skills": p["skills"],
            "projects": [pr["title"] for pr in p["projects"]],
            "stats": p["stats"][:2],
            "email": p["email"],
        }
        for p in portfolios
    ]

    manifest_json = json.dumps(manifest, ensure_ascii=False)

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Gallerielle — 500 Portfolio &amp; Web Templates</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,700&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <script defer src="https://cdn.vercel-insights.com/v1/script.js"></script>
  <style>
    :root {{
      --bg: #ffffff;
      --surface: #f8f7f4;
      --surface2: #f3f3f6;
      --text: #0d0c22;
      --muted: #6e6d7a;
      --border: #e7e7e9;
      --accent: #ea4c89;
      --accent2: #f97316;
      --card-shadow: 0 4px 18px rgba(13, 12, 34, 0.06);
      --card-shadow-hover: 0 18px 38px rgba(13, 12, 34, 0.13);
      --font-fancy: 'Fraunces', Georgia, serif;
      --font-sans: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }}
    body.dark {{
      --bg: #09090b;
      --surface: #121216;
      --surface2: #1b1b22;
      --text: #fafafa;
      --muted: #a1a1aa;
      --border: rgba(255, 255, 255, 0.10);
      --card-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
      --card-shadow-hover: 0 20px 44px rgba(0, 0, 0, 0.55);
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      font-family: var(--font-sans);
      background: var(--bg);
      color: var(--text);
      line-height: 1.45;
      -webkit-font-smoothing: antialiased;
      transition: background 0.2s ease, color 0.2s ease;
    }}

    /* Dribbble-style Sticky Topbar */
    .navbar {{
      position: sticky; top: 0; z-index: 50;
      background: color-mix(in srgb, var(--bg) 92%, transparent);
      backdrop-filter: blur(14px);
      border-bottom: 1px solid var(--border);
    }}
    .navbar-inner {{
      max-width: 1520px; margin: 0 auto; padding: 14px 32px;
      display: flex; align-items: center; justify-content: space-between; gap: 20px; flex-wrap: wrap;
    }}
    .brand {{
      display: flex; align-items: center; gap: 11px; text-decoration: none; color: var(--text);
    }}
    .brand-mark {{
      width: 36px; height: 36px; border-radius: 10px;
      background: linear-gradient(135deg, #ea4c89, #f97316);
      display: grid; place-items: center;
      font-family: var(--font-fancy); font-style: italic; font-weight: 700; font-size: 1.08rem; color: #fff;
      box-shadow: 0 6px 18px rgba(234, 76, 137, 0.25);
    }}
    .brand-title {{
      font-family: var(--font-fancy);
      font-size: 1.7rem;
      font-weight: 700;
      letter-spacing: -0.03em;
      line-height: 1;
    }}
    .brand-title em {{
      font-style: italic;
      font-weight: 500;
      color: var(--accent);
    }}
    .search-wrap {{
      flex: 1; min-width: 240px; max-width: 520px;
      display: flex; align-items: center; gap: 10px;
      background: var(--surface2); border: 1.5px solid transparent; border-radius: 999px;
      padding: 10px 18px; transition: border-color 0.2s, background 0.2s, box-shadow 0.2s;
    }}
    .search-wrap:focus-within {{
      background: var(--bg);
      border-color: rgba(234, 76, 137, 0.45);
      box-shadow: 0 0 0 4px rgba(234, 76, 137, 0.10);
    }}
    .search-wrap input {{
      border: none; background: transparent; outline: none; width: 100%;
      font-family: var(--font-sans); font-size: 0.88rem; color: var(--text);
    }}
    .search-wrap input::placeholder {{ color: var(--muted); }}
    .nav-right {{ display: flex; align-items: center; gap: 10px; }}
    .theme-btn {{
      display: inline-flex; align-items: center; gap: 6px;
      background: var(--surface2); color: var(--text); border: 1px solid var(--border);
      padding: 8px 14px; border-radius: 999px; font-size: 0.8rem; font-weight: 600;
      cursor: pointer; transition: border-color 0.15s;
    }}
    .theme-btn:hover {{ border-color: var(--accent); }}

    /* Compact Dribbble Tag Sub-Header (keeps 8-12 shots visible above the fold) */
    .subhead {{
      max-width: 1520px; margin: 22px auto 0; padding: 0 32px;
      display: flex; justify-content: space-between; align-items: flex-end; gap: 18px; flex-wrap: wrap;
    }}
    .subhead h1 {{
      font-family: var(--font-fancy);
      font-size: clamp(1.7rem, 2.8vw, 2.35rem);
      font-weight: 700; letter-spacing: -0.03em; line-height: 1.05;
    }}
    .subhead h1 em {{ font-style: italic; font-weight: 500; color: var(--accent); }}
    .subhead p {{ color: var(--muted); font-size: 0.9rem; margin-top: 4px; }}
    .sub-count {{
      font-family: var(--font-mono); font-size: 0.78rem; color: var(--muted);
      background: var(--surface2); padding: 6px 12px; border-radius: 999px; border: 1px solid var(--border);
    }}

    /* Dribbble-style Horizontal Scroll Filter Line */
    .toolbar {{
      max-width: 1520px; margin: 18px auto 0; padding: 0 32px;
      display: flex; justify-content: space-between; align-items: center; gap: 14px;
    }}
    .h-filter-wrap {{
      position: relative; flex: 1; min-width: 0; display: flex; align-items: center; gap: 8px;
    }}
    .filter-pills {{
      display: flex; gap: 6px; align-items: center; overflow-x: auto; scroll-behavior: smooth;
      scrollbar-width: none; -ms-overflow-style: none; padding: 2px 4px; flex: 1;
    }}
    .filter-pills::-webkit-scrollbar {{ display: none; }}
    .scroll-arrow {{
      width: 32px; height: 32px; border-radius: 50%; border: 1px solid var(--border);
      background: var(--bg); color: var(--text); display: grid; place-items: center;
      cursor: pointer; flex-shrink: 0; font-size: 0.95rem; transition: border-color 0.15s, background 0.15s;
    }}
    .scroll-arrow:hover {{ border-color: var(--text); background: var(--surface2); }}
    .chip {{
      border: 1px solid transparent; background: transparent; color: var(--text);
      padding: 7px 14px; border-radius: 999px; font-size: 0.84rem; font-weight: 600;
      cursor: pointer; white-space: nowrap; flex-shrink: 0; transition: background 0.15s, color 0.15s;
    }}
    .chip:hover {{ background: var(--surface2); }}
    .chip.active {{ background: var(--surface2); color: var(--text); border-color: var(--border); }}
    .toolbar-right {{ display: flex; align-items: center; gap: 10px; flex-shrink: 0; }}
    .view-toggle {{
      display: inline-flex; background: var(--surface2); border: 1px solid var(--border);
      border-radius: 10px; padding: 3px; gap: 3px;
    }}
    .vt-btn {{
      border: none; background: transparent; color: var(--muted); font-family: var(--font-sans);
      font-size: 0.78rem; font-weight: 600; padding: 5px 10px; border-radius: 7px; cursor: pointer;
    }}
    .vt-btn.active {{ background: var(--bg); color: var(--text); box-shadow: 0 1px 4px rgba(0,0,0,0.08); }}
    .arch-select {{
      appearance: none; -webkit-appearance: none;
      background: var(--bg); color: var(--text);
      border: 1px solid var(--border); border-radius: 10px;
      padding: 8px 34px 8px 14px; font-family: var(--font-sans); font-size: 0.84rem; font-weight: 600;
      cursor: pointer; outline: none;
      background-image: linear-gradient(45deg, transparent 50%, var(--muted) 50%), linear-gradient(135deg, var(--muted) 50%, transparent 50%);
      background-position: calc(100% - 16px) 50%, calc(100% - 11px) 50%;
      background-size: 5px 5px, 5px 5px;
      background-repeat: no-repeat;
    }}
    .arch-select:focus {{ border-color: var(--accent); }}

    /* Horizontal Scroll Template Line (Featured Row) */
    .strip-section {{
      max-width: 1520px; margin: 22px auto 6px; padding: 0 32px;
    }}
    .strip-head {{
      display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;
    }}
    .strip-head h2 {{
      font-family: var(--font-fancy); font-size: 1.15rem; font-weight: 700; letter-spacing: -0.02em;
    }}
    .strip-track {{
      display: flex; gap: 22px; overflow-x: auto; scroll-behavior: smooth;
      scroll-snap-type: x mandatory; padding: 4px 2px 14px;
      scrollbar-width: thin; scrollbar-color: var(--border) transparent;
    }}
    .strip-track::-webkit-scrollbar {{ height: 6px; }}
    .strip-track::-webkit-scrollbar-thumb {{ background: var(--border); border-radius: 999px; }}
    .strip-track .shot-card {{ flex: 0 0 315px; scroll-snap-align: start; }}

    /* 4-Column Dribbble Shot Grid + Horizontal Line Mode */
    .grid {{
      max-width: 1520px; margin: 20px auto 34px; padding: 0 32px;
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px 26px;
    }}
    .grid.horizontal-line {{
      display: flex; overflow-x: auto; scroll-behavior: smooth; scroll-snap-type: x mandatory;
      gap: 24px; padding-bottom: 16px;
      scrollbar-width: thin; scrollbar-color: var(--border) transparent;
    }}
    .grid.horizontal-line .shot-card {{ flex: 0 0 335px; scroll-snap-align: start; }}
    @media (max-width: 1240px) {{ .grid:not(.horizontal-line) {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }} }}
    @media (max-width: 880px) {{ .grid:not(.horizontal-line) {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} .toolbar {{ flex-wrap: wrap; }} }}
    @media (max-width: 560px) {{ .grid:not(.horizontal-line) {{ grid-template-columns: 1fr; padding: 0 18px; }} .navbar-inner, .subhead, .toolbar, .strip-section, .pager-wrap {{ padding-inline: 18px; }} }}

    .shot-card {{ display: flex; flex-direction: column; gap: 9px; }}
    .shot-frame {{
      position: relative; aspect-ratio: 4 / 3; border-radius: 12px; overflow: hidden;
      background: var(--surface2); border: 1px solid var(--border);
      cursor: pointer; box-shadow: var(--card-shadow);
      transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.24s ease;
    }}
    .shot-frame:hover {{ transform: translateY(-4px); box-shadow: var(--card-shadow-hover); }}
    .shot-bg-fallback {{
      position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: space-between; padding: 16px;
    }}
    .shot-iframe {{
      position: absolute; top: 0; left: 0; width: 1280px; height: 960px; border: none;
      transform-origin: top left; pointer-events: none; opacity: 0; transition: opacity 0.3s ease;
    }}
    .shot-iframe.loaded {{ opacity: 1; }}
    .shot-overlay {{
      position: absolute; inset: 0; z-index: 5;
      background: linear-gradient(to top, rgba(13, 12, 34, 0.88) 0%, rgba(13, 12, 34, 0.14) 50%, transparent 100%);
      opacity: 0; transition: opacity 0.2s ease;
      display: flex; align-items: flex-end; justify-content: space-between; padding: 14px; color: #fff;
    }}
    .shot-frame:hover .shot-overlay {{ opacity: 1; }}
    .mini-btn {{
      background: #ffffff; color: #0d0c22; border: none; border-radius: 999px;
      padding: 6px 12px; font-size: 0.75rem; font-weight: 700; cursor: pointer; text-decoration: none;
    }}
    .mini-btn.accent {{ background: var(--accent); color: #ffffff; }}

    /* Exact Dribbble Single-Row Card Footer */
    .shot-meta {{
      display: flex; justify-content: space-between; align-items: center; gap: 8px; padding: 0 2px;
    }}
    .author-left {{ display: flex; align-items: center; gap: 8px; min-width: 0; }}
    .av-img {{ width: 24px; height: 24px; border-radius: 50%; object-fit: cover; flex-shrink: 0; border: 1px solid var(--border); }}
    .author-name {{ font-size: 0.86rem; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
    .pro-badge {{
      font-size: 0.62rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em;
      padding: 2px 5px; border-radius: 4px; background: #ccc; color: #fff; flex-shrink: 0;
    }}
    body:not(.dark) .pro-badge {{ background: #9e9ea7; }}
    body.dark .pro-badge {{ background: #27272a; color: #d4d4d8; }}
    .meta-right {{ display: flex; align-items: center; gap: 7px; flex-shrink: 0; font-size: 0.76rem; color: var(--muted); font-weight: 600; }}
    .code-mono {{ font-family: var(--font-mono); font-size: 0.72rem; }}
    .zip-btn {{
      display: inline-flex; align-items: center; gap: 4px;
      border: 1px solid var(--border); background: var(--surface2); color: var(--text);
      padding: 3px 9px; border-radius: 999px; font-family: var(--font-sans);
      font-size: 0.71rem; font-weight: 700; cursor: pointer;
      transition: background 0.15s, color 0.15s, border-color 0.15s;
    }}
    .zip-btn:hover {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
    .zip-btn:disabled {{ opacity: 0.6; cursor: wait; }}

    /* Pagination */
    .pager-wrap {{
      max-width: 1520px; margin: 12px auto 64px; padding: 20px 32px 0;
      border-top: 1px solid var(--border);
      display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;
    }}
    .pager-info {{ font-family: var(--font-mono); font-size: 0.8rem; color: var(--muted); }}
    .pager-btns {{ display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }}
    .pg-btn {{
      min-width: 38px; height: 38px; padding: 0 13px; border-radius: 10px;
      border: 1px solid var(--border); background: var(--bg); color: var(--text);
      font-family: var(--font-sans); font-size: 0.84rem; font-weight: 600;
      cursor: pointer; transition: all 0.15s ease;
    }}
    .pg-btn:hover:not(:disabled) {{ border-color: var(--text); }}
    .pg-btn.active {{ background: var(--text); color: var(--bg); border-color: var(--text); }}
    .pg-btn:disabled {{ opacity: 0.35; cursor: not-allowed; }}

    /* Dribbble-style Footer */
    .site-footer {{
      max-width: 1520px; margin: 24px auto 0; padding: 48px 32px 42px;
      display: flex; flex-direction: column; gap: 42px;
    }}
    .footer-top {{
      display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap;
    }}
    .footer-brand {{
      font-family: var(--font-fancy); font-style: italic; font-weight: 700;
      font-size: 1.75rem; letter-spacing: -0.03em; color: var(--text); text-decoration: none;
    }}
    .footer-links {{
      display: flex; align-items: center; gap: 28px; flex-wrap: wrap;
      font-size: 0.9rem; font-weight: 600; color: var(--text);
    }}
    .footer-links a {{ text-decoration: none; color: inherit; transition: color 0.15s; }}
    .footer-links a:hover {{ color: var(--accent); }}
    .footer-social {{
      display: flex; align-items: center; gap: 16px; color: var(--text);
    }}
    .footer-social a {{ color: inherit; display: inline-flex; transition: opacity 0.15s; }}
    .footer-social a:hover {{ opacity: 0.65; }}
    .footer-bottom {{
      display: flex; justify-content: space-between; align-items: center; gap: 18px; flex-wrap: wrap;
      font-size: 0.84rem; color: var(--muted);
    }}
    .footer-bottom-group {{ display: flex; align-items: center; gap: 18px; flex-wrap: wrap; }}
    .footer-bottom a {{ color: inherit; text-decoration: none; transition: color 0.15s; }}
    .footer-bottom a:hover {{ color: var(--text); }}
    @media (max-width: 560px) {{ .site-footer {{ padding: 36px 18px 32px; gap: 28px; }} .footer-links {{ gap: 16px; }} }}

    /* Preview Modal */
    .viewer-modal {{
      position: fixed; inset: 0; background: rgba(13, 12, 34, 0.82); backdrop-filter: blur(10px);
      display: none; flex-direction: column; z-index: 100; padding: 14px;
    }}
    .viewer-modal.open {{ display: flex; }}
    .viewer-bar {{
      max-width: 1440px; width: 100%; margin: 0 auto 10px;
      background: var(--bg); color: var(--text); border: 1px solid var(--border);
      border-radius: 14px; padding: 10px 16px;
      display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap;
    }}
    .viewer-stage {{ flex: 1; display: flex; justify-content: center; overflow: hidden; }}
    .viewer-frame {{
      width: 100%; max-width: 1440px; height: 100%; border: 1px solid var(--border);
      border-radius: 14px; background: #fff; transition: max-width 0.25s ease;
    }}
    .viewer-frame.tablet {{ max-width: 820px; }}
    .viewer-frame.mobile {{ max-width: 400px; }}
    .v-btn {{
      border: 1px solid var(--border); background: var(--surface2); color: var(--text);
      padding: 7px 12px; border-radius: 9px; font-size: 0.8rem; font-weight: 600;
      cursor: pointer; text-decoration: none;
    }}
    .v-btn.active {{ background: var(--text); color: var(--bg); border-color: var(--text); }}
    .v-btn.primary {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
  </style>
</head>
<body>
  <header class="navbar">
    <div class="navbar-inner">
      <a href="#" class="brand">
        <span class="brand-mark">G</span>
        <span class="brand-title">Galler<em>ielle</em></span>
      </a>
      <div class="search-wrap">
        <span style="opacity:0.55;">🔍</span>
        <input id="searchInput" type="search" placeholder="Search 500 templates: fintech, AI, real estate, gaming, food, store, dev..." />
      </div>
      <div class="nav-right">
        <button id="autoScrollBtn" class="theme-btn" type="button" title="Toggle slow vertical auto-scroll">⏸ Auto-Scroll</button>
        <button id="themeToggle" class="theme-btn" type="button">🌙 Dark</button>
      </div>
    </div>
  </header>

  <section id="subheadTop" class="subhead">
    <div>
      <h1>Gallerielle <em>500</em> Templates</h1>
      <p>500 unique websites across 30 architectural systems: FinTech, AI, Real Estate, Shopping, Ads, Dev, Medical, Gaming, Culinary &amp; More</p>
    </div>
    <span id="resultCount" class="sub-count">Showing 1–20 of 500 · Page 1 / 25</span>
  </section>

  <section class="toolbar">
    <div class="h-filter-wrap">
      <button class="scroll-arrow" type="button" onclick="scrollEl('categoryFilters', -260)" aria-label="Scroll filters left">‹</button>
      <div class="filter-pills" id="categoryFilters">
        <button class="chip active" data-cat="all">Discover</button>
        <button class="chip" data-cat="FinTech & AI">FinTech &amp; AI</button>
        <button class="chip" data-cat="Real Estate">Real Estate</button>
        <button class="chip" data-cat="Health & Edu">Health &amp; Edu</button>
        <button class="chip" data-cat="Gaming & Music">Gaming &amp; Music</button>
        <button class="chip" data-cat="Culinary & Impact">Culinary &amp; Impact</button>
        <button class="chip" data-cat="Business & Ads">Business &amp; Ads</button>
        <button class="chip" data-cat="Shopping & Store">Shopping &amp; Store</button>
        <button class="chip" data-cat="Development">Developer Profile</button>
        <button class="chip" data-cat="UI/UX & Product">UI/UX &amp; Product</button>
        <button class="chip" data-cat="Branding & Agency">Branding &amp; Agency</button>
        <button class="chip" data-cat="SaaS & Startup">SaaS &amp; Startup</button>
        <button class="chip" data-cat="Visual & 3D">Visual &amp; Other</button>
        <button class="chip" data-layout-chip="fintech-vault">FinTech Vault</button>
        <button class="chip" data-layout-chip="ai-agent-studio">AI Copilot</button>
        <button class="chip" data-layout-chip="realestate-luxury">Luxury Realty</button>
        <button class="chip" data-layout-chip="gaming-esports">Esports HUD</button>
        <button class="chip" data-layout-chip="culinary-bistro">Culinary Bistro</button>
        <button class="chip" data-layout-chip="edtech-academy">EdTech</button>
        <button class="chip" data-layout-chip="medtech-clinic">MedTech</button>
        <button class="chip" data-layout-chip="devtools-console">DevTools API</button>
        <button class="chip" data-layout-chip="music-festival">Sound &amp; Label</button>
        <button class="chip" data-layout-chip="climate-impact">Climate</button>
        <button class="chip" data-layout-chip="ad-campaign-hero">Ad Campaign</button>
        <button class="chip" data-layout-chip="brand-launch-ads">Product Launch</button>
        <button class="chip" data-layout-chip="commerce-flagship">Commerce Store</button>
        <button class="chip" data-layout-chip="commerce-editorial">Boutique Shop</button>
        <button class="chip" data-layout-chip="dev-terminal-os">Dev Shell OS</button>
        <button class="chip" data-layout-chip="dev-system-arch">Systems Eng</button>
        <button class="chip" data-layout-chip="kinetic-studio">Kinetic Studio</button>
        <button class="chip" data-layout-chip="hospitality-editorial">Hospitality</button>
        <button class="chip" data-layout-chip="saas-bento-aurora">Aurora SaaS</button>
        <button class="chip" data-layout-chip="creator-media-hub">Creator Media</button>
        <button class="chip" data-layout-chip="bento-engineer">Bento OS</button>
        <button class="chip" data-layout-chip="awwwards-editorial">Awwwards</button>
        <button class="chip" data-layout-chip="swiss-brutalist">Swiss Grid</button>
        <button class="chip" data-layout-chip="minimal-terminal">Terminal</button>
        <button class="chip" data-layout-chip="split-sticky">Sticky Split</button>
        <button class="chip" data-layout-chip="gradient-saas">Gradient SaaS</button>
        <button class="chip" data-layout-chip="dark-spotlight">Spotlight</button>
        <button class="chip" data-layout-chip="architectural-monograph">Monograph</button>
        <button class="chip" data-layout-chip="curved-executive">Executive</button>
        <button class="chip" data-layout-chip="poster-agency">Poster Agency</button>
      </div>
      <button class="scroll-arrow" type="button" onclick="scrollEl('categoryFilters', 260)" aria-label="Scroll filters right">›</button>
    </div>
    <div class="toolbar-right">
      <div class="view-toggle" role="group" aria-label="Layout view mode">
        <button class="vt-btn active" id="viewGridBtn" type="button">Grid</button>
        <button class="vt-btn" id="viewLineBtn" type="button">Horizontal Line</button>
      </div>
      <select id="layoutSelect" class="arch-select" aria-label="Filter by layout architecture">
        <option value="all">All 30 Architectures</option>
        <option value="fintech-vault">FinTech Vault</option>
        <option value="ai-agent-studio">AI Copilot Lab</option>
        <option value="edtech-academy">EdTech Academy</option>
        <option value="medtech-clinic">MedTech Clinic</option>
        <option value="realestate-luxury">Luxury Realty</option>
        <option value="gaming-esports">Esports HUD</option>
        <option value="culinary-bistro">Culinary Bistro</option>
        <option value="devtools-console">DevTools API</option>
        <option value="music-festival">Sound &amp; Label</option>
        <option value="climate-impact">Climate Impact</option>
        <option value="ad-campaign-hero">Ad Campaign</option>
        <option value="brand-launch-ads">Product Launch Ad</option>
        <option value="commerce-flagship">Commerce Store</option>
        <option value="commerce-editorial">Boutique Shop</option>
        <option value="dev-terminal-os">Dev Shell OS</option>
        <option value="dev-system-arch">Systems Engineer</option>
        <option value="kinetic-studio">Kinetic Studio</option>
        <option value="hospitality-editorial">Hospitality &amp; Arch</option>
        <option value="saas-bento-aurora">Aurora SaaS</option>
        <option value="creator-media-hub">Creator Media</option>
        <option value="bento-engineer">Bento OS</option>
        <option value="awwwards-editorial">Awwwards Editorial</option>
        <option value="swiss-brutalist">Swiss Grid</option>
        <option value="minimal-terminal">Minimal Terminal</option>
        <option value="split-sticky">Sticky Split</option>
        <option value="gradient-saas">Gradient SaaS</option>
        <option value="dark-spotlight">Dark Spotlight</option>
        <option value="architectural-monograph">Monograph</option>
        <option value="curved-executive">Executive Split</option>
        <option value="poster-agency">Poster Agency</option>
      </select>
    </div>
  </section>

  <section class="strip-section" aria-label="Featured horizontal scroll line">
    <div class="strip-head">
      <h2>Featured 30 Architectures <span style="font-family:var(--font-sans);font-size:0.8rem;font-weight:500;color:var(--muted);">· Scroll horizontally →</span></h2>
      <div style="display:flex;gap:6px;">
        <button class="scroll-arrow" type="button" onclick="scrollEl('featuredStrip', -680)" aria-label="Scroll featured left">‹</button>
        <button class="scroll-arrow" type="button" onclick="scrollEl('featuredStrip', 680)" aria-label="Scroll featured right">›</button>
      </div>
    </div>
    <div id="featuredStrip" class="strip-track"></div>
  </section>

  <main id="galleryGrid" class="grid"></main>

  <nav id="paginationBar" class="pager-wrap" aria-label="Template pages">
    <span id="pagerInfo" class="pager-info"></span>
    <div id="pagerBtns" class="pager-btns"></div>
  </nav>

  <footer class="site-footer">
    <div class="footer-top">
      <a href="#" class="footer-brand">Galler<em style="color:var(--accent);">ielle</em></a>
      <nav class="footer-links" aria-label="Footer navigation">
        <a href="#categoryFilters" onclick="filterByCat('UI/UX &amp; Product')">For designers</a>
        <a href="#categoryFilters" onclick="filterByCat('Development')">Hire talent</a>
        <a href="#featuredStrip">Inspiration</a>
        <a href="#categoryFilters" onclick="filterByCat('Branding &amp; Agency')">Advertising</a>
        <a href="#categoryFilters" onclick="filterByCat('SaaS &amp; Startup')">Blog</a>
        <a href="#subheadTop">About</a>
        <a href="#galleryGrid">Support</a>
      </nav>
      <div class="footer-social" aria-label="Social links">
        <a href="#featuredStrip" aria-label="X"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg></a>
        <a href="#featuredStrip" aria-label="Facebook"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M22 12c0-5.523-4.477-10-10-10S2 6.477 2 12c0 4.991 3.657 9.128 8.438 9.878v-6.987h-2.54V12h2.54V9.797c0-2.506 1.492-3.89 3.777-3.89 1.094 0 2.238.195 2.238.195v2.46h-1.26c-1.243 0-1.63.771-1.63 1.562V12h2.773l-.443 2.89h-2.33v6.988C18.343 21.128 22 16.991 22 12z"/></svg></a>
        <a href="#featuredStrip" aria-label="Instagram"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
        <a href="#featuredStrip" aria-label="Pinterest"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.477 2 2 6.477 2 12c0 4.237 2.636 7.855 6.356 9.312-.088-.791-.167-2.005.035-2.868.181-.78 1.172-4.97 1.172-4.97s-.299-.6-.299-1.486c0-1.39.806-2.428 1.81-2.428.852 0 1.264.64 1.264 1.408 0 .858-.546 2.14-.828 3.33-.236.995.5 1.807 1.48 1.807 1.778 0 3.144-1.874 3.144-4.58 0-2.393-1.72-4.068-4.176-4.068-2.845 0-4.516 2.135-4.516 4.34 0 .859.331 1.781.745 2.281a.3.3 0 0 1 .069.288l-.278 1.133c-.044.183-.145.223-.335.134-1.249-.581-2.03-2.407-2.03-3.874 0-3.154 2.292-6.052 6.608-6.052 3.469 0 6.165 2.473 6.165 5.776 0 3.447-2.173 6.22-5.19 6.22-1.013 0-1.965-.525-2.291-1.148l-.623 2.378c-.226.869-.835 1.958-1.244 2.621.937.29 1.931.446 2.962.446 5.523 0 10-4.477 10-10S17.523 2 12 2z"/></svg></a>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-bottom-group">
        <span>© 2026 Gallerielle</span>
        <a href="#subheadTop">Terms</a>
        <a href="#subheadTop">Privacy</a>
        <a href="#subheadTop">Cookies</a>
      </div>
      <div class="footer-bottom-group">
        <a href="#categoryFilters" onclick="filterByCat('Development')">Jobs</a>
        <a href="#categoryFilters" onclick="filterByCat('all')">Tags</a>
        <a href="#galleryGrid">Places</a>
        <a href="#featuredStrip">Resources</a>
      </div>
    </div>
  </footer>

  <div id="viewerModal" class="viewer-modal" role="dialog" aria-modal="true">
    <div class="viewer-bar">
      <div style="display:flex;align-items:center;gap:8px;">
        <button id="prevBtn" class="v-btn">← Prev</button>
        <button id="nextBtn" class="v-btn">Next →</button>
        <strong id="viewerTitle" style="font-size:0.9rem;margin-left:6px;"></strong>
      </div>
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        <button class="v-btn active" data-size="desktop">Desktop</button>
        <button class="v-btn" data-size="tablet">Tablet</button>
        <button class="v-btn" data-size="mobile">Mobile</button>
        <a id="openDirectLink" href="#" target="_blank" class="v-btn">Open Full Page ↗</a>
        <button id="downloadZipModalBtn" type="button" class="v-btn primary">↓ Download .zip</button>
        <button id="closeViewer" class="v-btn">✕ Close</button>
      </div>
    </div>
    <div class="viewer-stage">
      <iframe id="viewerFrame" class="viewer-frame" title="Gallerielle Template Preview"></iframe>
    </div>
  </div>

  <script>
    const PORTFOLIOS = {manifest_json};
    const PAGE_SIZE = 20;
    let activeCat = 'all', activeLayout = 'all', searchTerm = '';
    let filtered = [...PORTFOLIOS], currentIdx = 0, currentPage = 1;

    const grid = document.getElementById('galleryGrid');
    const featuredStrip = document.getElementById('featuredStrip');
    const countEl = document.getElementById('resultCount');
    const pagerInfo = document.getElementById('pagerInfo');
    const pagerBtns = document.getElementById('pagerBtns');
    const modal = document.getElementById('viewerModal');
    const frame = document.getElementById('viewerFrame');
    const viewerTitle = document.getElementById('viewerTitle');
    const openDirect = document.getElementById('openDirectLink');
    const downloadZipModalBtn = document.getElementById('downloadZipModalBtn');
    const themeBtn = document.getElementById('themeToggle');
    const layoutSelect = document.getElementById('layoutSelect');

    // Pure-JS PKZIP (STORE + CRC32) builder — zero external dependencies
    const CRC_TABLE = (() => {{
      const t = new Uint32Array(256);
      for (let i = 0; i < 256; i++) {{
        let c = i;
        for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
        t[i] = c >>> 0;
      }}
      return t;
    }})();

    function crc32(bytes) {{
      let c = 0xFFFFFFFF;
      for (let i = 0; i < bytes.length; i++) c = CRC_TABLE[(c ^ bytes[i]) & 0xFF] ^ (c >>> 8);
      return (c ^ 0xFFFFFFFF) >>> 0;
    }}

    function buildZipBlob(entries) {{
      const enc = new TextEncoder();
      const localParts = [];
      const centralParts = [];
      let offset = 0;
      const now = new Date();
      const dosTime = ((now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1)) & 0xFFFF;
      const dosDate = ((((Math.max(1980, now.getFullYear()) - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate())) & 0xFFFF;

      for (const entry of entries) {{
        const nameBytes = enc.encode(entry.name);
        const data = entry.data;
        const crc = crc32(data);
        const size = data.length;

        const lh = new Uint8Array(30 + nameBytes.length);
        const lv = new DataView(lh.buffer);
        lv.setUint32(0, 0x04034B50, true);
        lv.setUint16(4, 20, true);
        lv.setUint16(6, 0x0800, true);
        lv.setUint16(8, 0, true);
        lv.setUint16(10, dosTime, true);
        lv.setUint16(12, dosDate, true);
        lv.setUint32(14, crc, true);
        lv.setUint32(18, size, true);
        lv.setUint32(22, size, true);
        lv.setUint16(26, nameBytes.length, true);
        lv.setUint16(28, 0, true);
        lh.set(nameBytes, 30);
        localParts.push(lh, data);

        const ch = new Uint8Array(46 + nameBytes.length);
        const cv = new DataView(ch.buffer);
        cv.setUint32(0, 0x02014B50, true);
        cv.setUint16(4, 20, true);
        cv.setUint16(6, 20, true);
        cv.setUint16(8, 0x0800, true);
        cv.setUint16(10, 0, true);
        cv.setUint16(12, dosTime, true);
        cv.setUint16(14, dosDate, true);
        cv.setUint32(16, crc, true);
        cv.setUint32(20, size, true);
        cv.setUint32(24, size, true);
        cv.setUint16(28, nameBytes.length, true);
        cv.setUint16(30, 0, true);
        cv.setUint16(32, 0, true);
        cv.setUint16(34, 0, true);
        cv.setUint16(36, 0, true);
        cv.setUint32(38, 0, true);
        cv.setUint32(42, offset, true);
        ch.set(nameBytes, 46);
        centralParts.push(ch);

        offset += lh.length + size;
      }}

      let cdSize = 0;
      for (const c of centralParts) cdSize += c.length;
      const eocd = new Uint8Array(22);
      const ev = new DataView(eocd.buffer);
      ev.setUint32(0, 0x06054B50, true);
      ev.setUint16(4, 0, true);
      ev.setUint16(6, 0, true);
      ev.setUint16(8, entries.length, true);
      ev.setUint16(10, entries.length, true);
      ev.setUint32(12, cdSize, true);
      ev.setUint32(16, offset, true);
      ev.setUint16(20, 0, true);

      return new Blob([...localParts, ...centralParts, eocd], {{ type: 'application/zip' }});
    }}

    window.downloadTemplateZip = async function(idx, btnEl) {{
      const p = PORTFOLIOS.find(item => item.index === idx);
      if (!p) return;
      const origText = btnEl ? btnEl.textContent : '';
      if (btnEl) {{
        btnEl.disabled = true;
        btnEl.textContent = 'Zipping…';
      }}
      try {{
        const res = await fetch('templates/' + p.filename);
        if (!res.ok) throw new Error('HTTP ' + res.status);
        let htmlText = await res.text();

        const assetSet = new Set();
        const re = /\\.\\.\\/assets\\/([^"'\\s)]+)/g;
        let m;
        while ((m = re.exec(htmlText)) !== null) assetSet.add(m[1]);
        htmlText = htmlText.replaceAll('../assets/', 'assets/');

        const enc = new TextEncoder();
        const entries = [
          {{ name: 'index.html', data: enc.encode(htmlText) }},
          {{ name: 'README.txt', data: enc.encode(`Gallerielle Template #${{p.code}}\\nName: ${{p.name}}\\nRole: ${{p.role}}\\nLayout: ${{p.layoutName}}\\n\\nOpen index.html in any browser or deploy this folder directly to Vercel / Netlify / GitHub Pages.\\n`) }}
        ];

        await Promise.all(Array.from(assetSet).map(async (file) => {{
          try {{
            const aRes = await fetch('assets/' + file);
            if (aRes.ok) {{
              const buf = await aRes.arrayBuffer();
              entries.push({{ name: 'assets/' + file, data: new Uint8Array(buf) }});
            }}
          }} catch (_) {{}}
        }}));

        const blob = buildZipBlob(entries);
        const slug = p.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
        const zipName = `gallerielle-${{p.code}}-${{slug}}.zip`;
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = zipName;
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(() => URL.revokeObjectURL(url), 4000);

        if (btnEl) {{
          btnEl.textContent = '✓ Saved';
          setTimeout(() => {{ btnEl.textContent = origText; btnEl.disabled = false; }}, 1800);
        }}
      }} catch (err) {{
        if (btnEl) {{
          btnEl.textContent = origText;
          btnEl.disabled = false;
        }}
        if (location.protocol === 'file:') {{
          alert('To bundle templates + images into a .zip, open via Vercel or a local server (python -m http.server). Opening standalone HTML instead.');
          window.open('templates/' + p.filename, '_blank');
        }} else {{
          alert('Could not create .zip bundle (' + err.message + ').');
        }}
      }}
    }};

    window.scrollEl = function(id, delta) {{
      const el = document.getElementById(id);
      if (el) el.scrollBy({{ left: delta, behavior: 'smooth' }});
    }};

    window.filterByCat = function(cat) {{
      const btn = Array.from(document.querySelectorAll('#categoryFilters .chip')).find(b => b.dataset.cat === cat);
      if (btn) btn.click();
    }};

    document.getElementById('viewGridBtn').addEventListener('click', () => {{
      grid.classList.remove('horizontal-line');
      document.getElementById('viewGridBtn').classList.add('active');
      document.getElementById('viewLineBtn').classList.remove('active');
      scaleIframes();
    }});
    document.getElementById('viewLineBtn').addEventListener('click', () => {{
      grid.classList.add('horizontal-line');
      document.getElementById('viewLineBtn').classList.add('active');
      document.getElementById('viewGridBtn').classList.remove('active');
      scaleIframes();
    }});

    themeBtn.addEventListener('click', () => {{
      const isDark = document.body.classList.toggle('dark');
      themeBtn.textContent = isDark ? '☀️ Light' : '🌙 Dark';
    }});

    function scaleIframes() {{
      document.querySelectorAll('.shot-frame').forEach(box => {{
        const ifr = box.querySelector('.shot-iframe');
        if (!ifr) return;
        const scale = box.clientWidth / 1280;
        ifr.style.transform = `scale(${{scale}})`;
      }});
    }}

    const observer = new IntersectionObserver((entries) => {{
      entries.forEach(entry => {{
        const ifr = entry.target.querySelector('.shot-iframe');
        if (!ifr) return;
        if (entry.isIntersecting && !ifr.getAttribute('src')) {{
          ifr.onload = () => ifr.classList.add('loaded');
          ifr.src = ifr.dataset.src;
        }}
      }});
    }}, {{ rootMargin: '400px 0px' }});

    function renderCard(p) {{
      const pal = p.palette;
      return `
        <article class="shot-card">
          <div class="shot-frame" onclick="openPreview(${{p.index}})" style="background:${{pal.bg}};">
            <div class="shot-bg-fallback" style="background:linear-gradient(160deg, ${{pal.bg}}, ${{pal.surface2}});color:${{pal.text}};">
              <span style="font-family:var(--font-mono);font-size:0.68rem;opacity:0.65;">#${{p.code}} · ${{p.layoutName}}</span>
              <div style="font-family:var(--font-fancy);font-size:1.3rem;font-weight:700;">${{p.name}}</div>
              <span style="font-size:0.74rem;opacity:0.7;">Loading live preview…</span>
            </div>
            <iframe class="shot-iframe" data-src="templates/${{p.filename}}" scrolling="no" tabindex="-1" title="${{p.name}} preview"></iframe>
            <div class="shot-overlay">
              <div>
                <div style="font-weight:700;font-size:0.86rem;">${{p.role}}</div>
                <div style="font-size:0.74rem;opacity:0.8;">${{p.city}}</div>
              </div>
              <div style="display:flex;gap:6px;" onclick="event.stopPropagation()">
                <button class="mini-btn accent" onclick="openPreview(${{p.index}})">Preview</button>
                <button class="mini-btn" onclick="downloadTemplateZip(${{p.index}}, this)">↓ .zip</button>
                <a class="mini-btn" href="templates/${{p.filename}}" target="_blank">Open ↗</a>
              </div>
            </div>
          </div>
          <div class="shot-meta">
            <div class="author-left">
              <img class="av-img" src="${{p.portrait}}" onerror="this.onerror=null;this.src='${{p.portraitFallback}}'" alt="${{p.name}}" loading="lazy" />
              <span class="author-name">${{p.name}}</span>
              <span class="pro-badge">${{p.layoutName}}</span>
            </div>
            <div class="meta-right">
              <span class="code-mono">#${{p.code}}</span>
              <button class="zip-btn" type="button" onclick="downloadTemplateZip(${{p.index}}, this)" title="Download ${{p.name}} template as .zip">↓ .zip</button>
            </div>
          </div>
        </article>
      `;
    }}

    function renderPage() {{
      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      if (currentPage < 1) currentPage = 1;

      const start = (currentPage - 1) * PAGE_SIZE;
      const end = Math.min(start + PAGE_SIZE, total);
      const slice = filtered.slice(start, end);

      if (total === 0) {{
        countEl.textContent = '0 templates';
        grid.innerHTML = '<div style="grid-column:1/-1;padding:64px 20px;text-align:center;color:var(--muted);border:1px dashed var(--border);border-radius:14px;">No templates match your filter. Try clearing search or choosing Discover.</div>';
      }} else {{
        countEl.textContent = `Showing ${{start + 1}}–${{end}} of ${{total}} · Page ${{currentPage}} / ${{totalPages}}`;
        grid.innerHTML = slice.map(renderCard).join('');
        scaleIframes();
        document.querySelectorAll('.shot-frame').forEach(el => observer.observe(el));
      }}

      renderPagination(total, totalPages, start, end);
    }}

    function renderPagination(total, totalPages, start, end) {{
      if (total === 0) {{
        pagerInfo.textContent = '';
        pagerBtns.innerHTML = '';
        return;
      }}
      pagerInfo.textContent = `Page ${{currentPage}} of ${{totalPages}} (${{start + 1}}–${{end}} of ${{total}})`;
      let btns = `<button class="pg-btn" onclick="goPage(${{currentPage - 1}})" ${{currentPage === 1 ? 'disabled' : ''}}>← Prev</button>`;
      const pages = [];
      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= currentPage - 2 && i <= currentPage + 2)) {{
          pages.push(i);
        }} else if (pages[pages.length - 1] !== '...') {{
          pages.push('...');
        }}
      }}
      for (const p of pages) {{
        if (p === '...') {{
          btns += `<span style="padding:0 6px;color:var(--muted);">…</span>`;
        }} else {{
          btns += `<button class="pg-btn ${{p === currentPage ? 'active' : ''}}" onclick="goPage(${{p}})">${{p}}</button>`;
        }}
      }}
      btns += `<button class="pg-btn" onclick="goPage(${{currentPage + 1}})" ${{currentPage === totalPages ? 'disabled' : ''}}>Next →</button>`;
      pagerBtns.innerHTML = btns;
    }}

    window.goPage = function(page) {{
      const totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
      currentPage = Math.max(1, Math.min(page, totalPages));
      renderPage();
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }};

    function applyFilters() {{
      const q = searchTerm.trim().toLowerCase();
      filtered = PORTFOLIOS.filter(p => {{
        if (activeCat !== 'all' && p.category !== activeCat) return false;
        if (activeLayout !== 'all' && p.layoutId !== activeLayout) return false;
        if (!q) return true;
        return [p.name, p.role, p.specialty, p.city, p.layoutName, p.code, ...p.skills, ...p.projects].join(' ').toLowerCase().includes(q);
      }});
      currentPage = 1;
      renderPage();
    }}

    window.addEventListener('resize', scaleIframes);

    window.openPreview = function(idx) {{
      currentIdx = Math.max(0, filtered.findIndex(x => x.index === idx));
      loadCurrent();
      modal.classList.add('open');
      document.body.style.overflow = 'hidden';
    }};

    function loadCurrent() {{
      const p = filtered[currentIdx] || PORTFOLIOS[0];
      const url = 'templates/' + p.filename;
      frame.src = url;
      viewerTitle.textContent = `#${{p.code}} — ${{p.name}} (${{p.role}} · ${{p.layoutName}})`;
      openDirect.href = url;
      downloadZipModalBtn.onclick = () => downloadTemplateZip(p.index, downloadZipModalBtn);
    }}

    document.getElementById('prevBtn').addEventListener('click', () => {{ currentIdx = (currentIdx - 1 + filtered.length) % filtered.length; loadCurrent(); }});
    document.getElementById('nextBtn').addEventListener('click', () => {{ currentIdx = (currentIdx + 1) % filtered.length; loadCurrent(); }});
    document.getElementById('closeViewer').addEventListener('click', () => {{ modal.classList.remove('open'); frame.src = 'about:blank'; document.body.style.overflow = ''; }});
    document.addEventListener('keydown', e => {{
      if (!modal.classList.contains('open')) return;
      if (e.key === 'Escape') document.getElementById('closeViewer').click();
      if (e.key === 'ArrowRight') document.getElementById('nextBtn').click();
      if (e.key === 'ArrowLeft') document.getElementById('prevBtn').click();
    }});
    document.querySelectorAll('[data-size]').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('[data-size]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        frame.className = 'viewer-frame ' + (btn.dataset.size === 'desktop' ? '' : btn.dataset.size);
      }});
    }});
    document.querySelectorAll('#categoryFilters .chip').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('#categoryFilters .chip').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        if (btn.dataset.layoutChip) {{
          activeCat = 'all';
          activeLayout = btn.dataset.layoutChip;
          layoutSelect.value = activeLayout;
        }} else {{
          activeCat = btn.dataset.cat;
          if (activeCat === 'all') {{
            activeLayout = 'all';
            layoutSelect.value = 'all';
          }}
        }}
        applyFilters();
      }});
    }});
    layoutSelect.addEventListener('change', e => {{
      activeLayout = e.target.value;
      applyFilters();
    }});
    document.getElementById('searchInput').addEventListener('input', e => {{ searchTerm = e.target.value; applyFilters(); }});

    // Render Featured 30 Architectures horizontal scroll line (300..310 + 100..110 + 000..010)
    const featuredList = [...PORTFOLIOS.slice(300, 310), ...PORTFOLIOS.slice(100, 110), ...PORTFOLIOS.slice(0, 10)];
    featuredStrip.innerHTML = featuredList.map(renderCard).join('');
    applyFilters();

    // Slow automatic vertical scroll (pauses on hover, modal open, search focus, or manual wheel/touch)
    const autoBtn = document.getElementById('autoScrollBtn');
    let autoEnabled = true;
    let hoverPaused = false;
    let manualPauseUntil = 0;
    let lastTs = 0;
    let carryY = 0;
    let bottomPauseUntil = 0;
    const SPEED_PX_PER_SEC = 28;

    function updateAutoBtn() {{
      autoBtn.textContent = autoEnabled ? '⏸ Auto-Scroll' : '▶ Auto-Scroll';
    }}
    autoBtn.addEventListener('click', () => {{
      autoEnabled = !autoEnabled;
      manualPauseUntil = 0;
      updateAutoBtn();
    }});

    [grid, featuredStrip].forEach(el => {{
      el.addEventListener('mouseenter', () => {{ hoverPaused = true; }});
      el.addEventListener('mouseleave', () => {{ hoverPaused = false; }});
    }});
    window.addEventListener('wheel', () => {{ manualPauseUntil = performance.now() + 2600; }}, {{ passive: true }});
    window.addEventListener('touchstart', () => {{ manualPauseUntil = performance.now() + 3000; }}, {{ passive: true }});

    function autoTick(ts) {{
      if (!lastTs) lastTs = ts;
      const dt = Math.min(0.05, (ts - lastTs) / 1000);
      lastTs = ts;

      const searching = document.activeElement === document.getElementById('searchInput');
      const modalOpen = modal.classList.contains('open');
      if (autoEnabled && !hoverPaused && !searching && !modalOpen && ts >= manualPauseUntil && ts >= bottomPauseUntil) {{
        const maxY = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
        if (maxY > 20) {{
          if (window.scrollY >= maxY - 2) {{
            bottomPauseUntil = ts + 1400;
            window.scrollTo({{ top: 0, behavior: 'instant' }});
          }} else {{
            carryY += SPEED_PX_PER_SEC * dt;
            if (carryY >= 1) {{
              const dy = Math.floor(carryY);
              carryY -= dy;
              window.scrollTo({{ top: Math.min(maxY, window.scrollY + dy), behavior: 'instant' }});
            }}
          }}
        }}
      }}
      requestAnimationFrame(autoTick);
    }}
    requestAnimationFrame(autoTick);
  </script>
</body>
</html>
"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print(f"Rebuilt Dribbble-style Gallerielle gallery -> {out_path}")


if __name__ == "__main__":
    main()
