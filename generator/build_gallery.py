import json
import os

from build_pages import build_section_pages


def main():
    base_dir = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    data_path = os.path.join(base_dir, "data", "portfolios.json")
    out_path = os.path.join(base_dir, "index.html")

    with open(data_path, "r", encoding="utf-8") as f:
        portfolios = json.load(f)

    # Interleave across all 30 layoutId architectures so every page displays distinct designs
    layout_buckets = {}
    for p in portfolios:
        layout_buckets.setdefault(p["layoutId"], []).append(p)
    layout_order = list(layout_buckets.keys())
    interleaved = []
    max_bucket_len = max(len(v) for v in layout_buckets.values())
    for step in range(max_bucket_len):
        for lid in layout_order:
            bucket = layout_buckets[lid]
            if step < len(bucket):
                interleaved.append(bucket[step])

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
        for p in interleaved
    ]

    manifest_json = json.dumps(manifest, ensure_ascii=False)

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate" />
  <meta http-equiv="Pragma" content="no-cache" />
  <title>Gallerielle — Curated Website Templates</title>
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

    /* Dribbble-style Sticky Topbar + Mega Menus + Mobile Drawer */
    .navbar {{
      position: sticky; top: 0; z-index: 60;
      background: color-mix(in srgb, var(--bg) 95%, transparent);
      backdrop-filter: blur(14px);
      border-bottom: 1px solid var(--border);
    }}
    .navbar-inner {{
      max-width: 1520px; margin: 0 auto; padding: 14px 32px;
      display: flex; align-items: center; justify-content: space-between; gap: 18px;
    }}
    .nav-left-group {{ display: flex; align-items: center; gap: 14px; flex: 1; min-width: 0; }}
    .mobile-menu-btn {{
      display: none; width: 38px; height: 38px; border-radius: 10px;
      border: 1px solid var(--border); background: var(--surface2); color: var(--text);
      align-items: center; justify-content: center; cursor: pointer; font-size: 1.15rem; flex-shrink: 0;
    }}
    .brand {{
      display: inline-flex; align-items: baseline; text-decoration: none; color: var(--text); flex-shrink: 0;
    }}
    .brand-title {{
      font-family: var(--font-fancy);
      font-size: 1.75rem;
      font-weight: 700;
      letter-spacing: -0.03em;
      line-height: 1;
    }}
    .brand-title em {{ font-style: italic; font-weight: 500; color: var(--accent); }}

    /* Dribbble Pill Search Bar with Scope Dropdown + Circular Pink Button */
    .search-wrap {{
      position: relative;
      flex: 1; min-width: 250px; max-width: 450px;
      display: flex; align-items: center; gap: 6px;
      background: var(--surface2); border: 1.5px solid transparent; border-radius: 999px;
      padding: 5px 6px 5px 18px; transition: border-color 0.2s, background 0.2s, box-shadow 0.2s;
    }}
    .search-wrap:focus-within {{
      background: var(--bg);
      border-color: rgba(234, 76, 137, 0.45);
      box-shadow: 0 0 0 4px rgba(234, 76, 137, 0.10);
    }}
    .search-wrap input {{
      border: none; background: transparent; outline: none; width: 100%; min-width: 0;
      font-family: var(--font-sans); font-size: 0.87rem; color: var(--text);
    }}
    .search-wrap input::placeholder {{ color: var(--muted); }}
    .scope-wrap {{ position: relative; flex-shrink: 0; border-left: 1px solid var(--border); padding-left: 6px; margin-left: 2px; }}
    .scope-btn {{
      border: none; background: transparent; color: var(--text); font-family: var(--font-sans);
      font-size: 0.82rem; font-weight: 600; padding: 6px 10px; border-radius: 999px;
      cursor: pointer; display: inline-flex; align-items: center; gap: 4px;
    }}
    .scope-btn:hover {{ background: color-mix(in srgb, var(--text) 7%, transparent); }}
    .scope-menu {{
      position: absolute; top: calc(100% + 10px); right: 0; min-width: 150px;
      background: var(--bg); border: 1px solid var(--border); border-radius: 14px;
      box-shadow: var(--card-shadow-hover); padding: 6px; display: none; z-index: 80;
    }}
    .scope-wrap.open .scope-menu {{ display: block; }}
    .scope-opt {{
      width: 100%; text-align: left; border: none; background: transparent; color: var(--text);
      font-family: var(--font-sans); font-size: 0.83rem; font-weight: 600; padding: 8px 12px;
      border-radius: 9px; cursor: pointer; display: block;
    }}
    .scope-opt:hover, .scope-opt.active {{ background: var(--surface2); color: var(--accent); }}
    .search-submit {{
      width: 36px; height: 36px; border-radius: 50%; border: none;
      background: var(--accent); color: #fff; display: grid; place-items: center;
      cursor: pointer; flex-shrink: 0; transition: transform 0.15s ease, opacity 0.15s ease;
    }}
    .search-submit:hover {{ opacity: 0.92; transform: scale(1.03); }}

    /* 4 Dribbble Top Nav Dropdowns */
    .nav-menus {{ display: flex; align-items: center; gap: 4px; flex-shrink: 0; }}
    .nav-dd {{ position: relative; }}
    .nav-dd-btn {{
      border: none; background: transparent; color: var(--text); font-family: var(--font-sans);
      font-size: 0.88rem; font-weight: 600; padding: 9px 12px; border-radius: 999px;
      cursor: pointer; display: inline-flex; align-items: center; gap: 4px; white-space: nowrap;
      transition: color 0.15s ease;
    }}
    .nav-dd-btn:hover, .nav-dd.open .nav-dd-btn {{ color: var(--accent); }}
    .nav-panel {{
      position: absolute; top: calc(100% + 10px); left: 0; min-width: 280px;
      background: var(--bg); border: 1px solid var(--border); border-radius: 18px;
      box-shadow: 0 22px 54px rgba(13, 12, 34, 0.16); padding: 14px; display: none; z-index: 80;
    }}
    .nav-panel.wide {{ min-width: 390px; }}
    .nav-dd.open .nav-panel {{ display: block; }}
    .nav-item {{
      display: flex; flex-direction: column; gap: 2px; padding: 9px 12px; border-radius: 11px;
      text-decoration: none; color: var(--text); transition: background 0.14s ease;
    }}
    .nav-item:hover {{ background: var(--surface2); }}
    .nav-item strong {{ font-size: 0.86rem; font-weight: 700; display: flex; align-items: center; gap: 6px; }}
    .nav-item span {{ font-size: 0.77rem; color: var(--muted); }}
    .nav-divider {{ height: 1px; background: var(--border); margin: 8px 6px; }}
    .nav-social-row {{
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      padding: 8px 12px 4px; font-size: 0.78rem; color: var(--muted); font-weight: 600;
    }}
    .nav-social-icons {{ display: flex; align-items: center; gap: 11px; }}
    .nav-social-icons a {{ color: var(--text); display: inline-flex; transition: color 0.15s; }}
    .nav-social-icons a:hover {{ color: var(--accent); }}

    .nav-right {{ display: flex; align-items: center; gap: 10px; flex-shrink: 0; }}
    .theme-btn {{
      display: inline-flex; align-items: center; gap: 6px;
      background: transparent; color: var(--text); border: 1px solid transparent;
      padding: 8px 13px; border-radius: 999px; font-size: 0.84rem; font-weight: 600;
      cursor: pointer; transition: background 0.15s, border-color 0.15s; white-space: nowrap;
    }}
    .theme-btn:hover {{ background: var(--surface2); border-color: var(--border); }}
    .cta-dark-btn {{
      display: inline-flex; align-items: center; gap: 6px;
      background: var(--text); color: var(--bg); border: 1px solid var(--text);
      padding: 10px 20px; border-radius: 999px; font-family: var(--font-sans);
      font-size: 0.85rem; font-weight: 700; cursor: pointer; text-decoration: none;
      white-space: nowrap; transition: opacity 0.15s ease, transform 0.15s ease;
    }}
    .cta-dark-btn:hover {{ opacity: 0.88; transform: translateY(-1px); }}
    .mobile-drawer {{
      display: none; border-top: 1px solid var(--border); background: var(--bg);
      padding: 16px 24px 20px; flex-direction: column; gap: 8px;
    }}
    .mobile-drawer.open {{ display: flex; }}
    .mobile-drawer a {{
      padding: 8px 4px; font-size: 0.92rem; font-weight: 600; color: var(--text); text-decoration: none;
      border-bottom: 1px solid var(--border);
    }}
    @media (max-width: 1260px) {{
      .nav-menus {{ display: none; }}
      .mobile-menu-btn {{ display: inline-flex; }}
    }}
    @media (max-width: 960px) {{
      .navbar-inner {{ padding: 12px 20px; gap: 10px; flex-wrap: wrap; }}
      .nav-left-group {{ display: contents; }}
      .mobile-menu-btn {{ order: 1; }}
      .brand {{ order: 1; margin-right: auto; }}
      .nav-right {{ order: 1; }}
      .search-wrap {{ order: 2; flex: 1 0 100%; min-width: 0; max-width: 100%; margin-top: 2px; }}
    }}
    @media (max-width: 440px) {{
      .navbar-inner {{ padding: 10px 14px; gap: 6px; }}
      .mobile-menu-btn {{ width: 34px; height: 34px; font-size: 1rem; }}
      .brand-title {{ font-size: 1.32rem; }}
      .nav-right {{ gap: 6px; }}
      .theme-btn {{ padding: 6px 9px; font-size: 0.76rem; }}
      .cta-dark-btn {{ padding: 7px 11px; font-size: 0.76rem; }}
      .scope-btn {{ padding: 5px 8px; font-size: 0.78rem; }}
    }}

    /* Dribbble Soft-Pink Announcement Pill Banner */
    .promo-wrap {{ max-width: 1520px; margin: 16px auto 0; padding: 0 32px; }}
    .promo-banner {{
      display: flex; align-items: center; justify-content: center; gap: 12px; flex-wrap: wrap;
      position: relative; background: #fdf4f8; color: var(--text);
      border: 1px solid rgba(234, 76, 137, 0.14); border-radius: 999px;
      padding: 10px 48px 10px 24px; font-size: 0.86rem; font-weight: 500; text-align: center;
    }}
    body.dark .promo-banner {{
      background: rgba(234, 76, 137, 0.11); border-color: rgba(234, 76, 137, 0.24);
    }}
    .promo-cta {{
      display: inline-flex; align-items: center; gap: 5px;
      background: var(--bg); color: var(--text); border: 1px solid var(--border);
      padding: 6px 14px; border-radius: 999px; font-size: 0.78rem; font-weight: 700;
      text-decoration: none; transition: border-color 0.15s;
    }}
    .promo-cta:hover {{ border-color: var(--accent); color: var(--accent); }}
    .promo-close {{
      position: absolute; right: 16px; top: 50%; transform: translateY(-50%);
      border: none; background: transparent; color: var(--muted); font-size: 1rem;
      cursor: pointer; padding: 4px 6px; line-height: 1;
    }}
    .promo-close:hover {{ color: var(--text); }}

    /* Centered Dribbble Tag Header */
    .subhead {{
      max-width: 780px; margin: 28px auto 6px; padding: 0 24px;
      text-align: center; display: flex; flex-direction: column; align-items: center; gap: 10px;
    }}
    .subhead h1 {{
      font-family: var(--font-fancy);
      font-size: clamp(2rem, 3.3vw, 2.7rem);
      font-weight: 700; letter-spacing: -0.03em; line-height: 1.08;
    }}
    .subhead h1 em {{ font-style: italic; font-weight: 500; color: var(--accent); }}
    .subhead p {{ color: var(--muted); font-size: 0.94rem; line-height: 1.55; max-width: 640px; }}
    .subhead p a {{ color: var(--text); font-weight: 600; text-decoration: underline; text-underline-offset: 3px; }}
    .subhead p a:hover {{ color: var(--accent); }}
    @media (max-width: 560px) {{ .promo-wrap {{ padding: 0 18px; }} .promo-banner {{ border-radius: 16px; }} }}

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
      scrollbar-width: none; -ms-overflow-style: none; padding: 2px 24px 2px 12px; flex: 1;
      -webkit-mask-image: linear-gradient(to right, transparent 0, #000 14px, #000 calc(100% - 26px), transparent 100%);
      mask-image: linear-gradient(to right, transparent 0, #000 14px, #000 calc(100% - 26px), transparent 100%);
    }}
    .filter-pills::-webkit-scrollbar {{ display: none; }}
    .scroll-arrow {{
      width: 32px; height: 32px; border-radius: 50%; border: 1px solid var(--border);
      background: var(--bg); color: var(--text); display: grid; place-items: center;
      cursor: pointer; flex-shrink: 0; font-size: 0.95rem; transition: border-color 0.15s, background 0.15s;
    }}
    .scroll-arrow:hover {{ border-color: var(--text); background: var(--surface2); }}
    .chip {{
      height: 36px; display: inline-flex; align-items: center;
      border: 1px solid transparent; background: transparent; color: var(--text);
      padding: 0 14px; border-radius: 999px; font-size: 0.84rem; font-weight: 600;
      cursor: pointer; white-space: nowrap; flex-shrink: 0; transition: background 0.15s, color 0.15s;
    }}
    .chip:hover {{ background: var(--surface2); }}
    .chip.active {{ background: var(--surface2); color: var(--text); border-color: var(--border); }}
    .toolbar-right {{ display: flex; align-items: center; gap: 10px; flex-shrink: 0; }}
    .view-toggle {{
      height: 36px; display: inline-flex; align-items: center; background: var(--surface2); border: 1px solid var(--border);
      border-radius: 10px; padding: 3px; gap: 3px;
    }}
    .vt-btn {{
      height: 28px; display: inline-flex; align-items: center;
      border: none; background: transparent; color: var(--muted); font-family: var(--font-sans);
      font-size: 0.78rem; font-weight: 600; padding: 0 11px; border-radius: 7px; cursor: pointer;
    }}
    .vt-btn.active {{ background: var(--bg); color: var(--text); box-shadow: 0 1px 4px rgba(0,0,0,0.08); }}
    .select-wrap {{
      position: relative; display: inline-flex; align-items: center; gap: 8px; height: 36px;
      background: var(--bg); color: var(--text); border: 1px solid var(--border); border-radius: 10px;
      padding: 0 12px 0 14px; cursor: pointer; transition: border-color 0.15s;
    }}
    .select-wrap:focus-within {{ border-color: var(--accent); }}
    .select-display {{
      font-family: var(--font-sans); font-size: 0.83rem; font-weight: 600; color: var(--text);
      white-space: nowrap; pointer-events: none;
    }}
    .arch-select {{
      position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0;
      cursor: pointer; border: none; background: var(--bg); color: var(--text);
    }}
    .arch-select option {{ background: var(--bg); color: var(--text); }}
    .select-chevron {{
      pointer-events: none; color: var(--muted); flex-shrink: 0;
    }}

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
      display: flex; gap: 22px; overflow-x: auto;
      padding: 4px 18px 10px 4px;
      scrollbar-width: none; -ms-overflow-style: none;
      -webkit-mask-image: linear-gradient(to right, transparent 0, #000 12px, #000 calc(100% - 28px), transparent 100%);
      mask-image: linear-gradient(to right, transparent 0, #000 12px, #000 calc(100% - 28px), transparent 100%);
    }}
    .strip-track::-webkit-scrollbar {{ display: none; }}
    .strip-track .shot-card {{ flex: 0 0 315px; }}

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
    @media (max-width: 880px) {{ .grid:not(.horizontal-line) {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} .toolbar {{ flex-wrap: wrap; }} .h-filter-wrap {{ flex: 1 0 100%; width: 100%; }} .toolbar-right {{ width: 100%; justify-content: space-between; }} .pro-badge {{ display: none; }} }}
    @media (max-width: 560px) {{ .grid:not(.horizontal-line) {{ grid-template-columns: 1fr; padding: 0 18px; }} .navbar-inner, .subhead, .toolbar, .strip-section, .pager-wrap, .brief-strip {{ padding-inline: 18px; }} .strip-track {{ -webkit-mask-image: none; mask-image: none; padding: 4px 2px 10px; }} }}

    .shot-card {{ display: flex; flex-direction: column; gap: 9px; }}
    .shot-frame {{
      position: relative; aspect-ratio: 4 / 3; border-radius: 12px; overflow: hidden;
      background: var(--surface2); border: 1px solid var(--border);
      cursor: pointer; box-shadow: var(--card-shadow);
      transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.24s ease;
    }}
    body.dark .shot-frame {{ border-color: rgba(255, 255, 255, 0.14); }}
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
      background: linear-gradient(to top, rgba(13, 12, 34, 0.86) 0%, rgba(13, 12, 34, 0.14) 55%, transparent 100%);
      opacity: 0; transition: opacity 0.2s ease;
      display: flex; align-items: flex-end; justify-content: space-between; gap: 10px; padding: 16px; color: #fff;
    }}
    .shot-frame:hover .shot-overlay {{ opacity: 1; }}
    .shot-ov-title {{ font-weight: 700; font-size: 0.9rem; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
    .shot-ov-sub {{ font-size: 0.74rem; opacity: 0.82; }}
    .ov-icon-row {{ display: flex; align-items: center; gap: 8px; flex-shrink: 0; }}
    .ov-circle-btn {{
      width: 36px; height: 36px; border-radius: 50%; border: none;
      background: #ffffff; color: #0d0c22; display: grid; place-items: center;
      cursor: pointer; text-decoration: none; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.22);
      transition: transform 0.15s ease, background 0.15s ease, color 0.15s ease;
    }}
    .ov-circle-btn:hover {{ background: var(--accent); color: #ffffff; transform: translateY(-1px); }}
    .ov-circle-btn.liked {{ color: var(--accent); }}
    .mini-btn {{
      background: #ffffff; color: #0d0c22; border: none; border-radius: 999px;
      padding: 6px 11px; font-size: 0.74rem; font-weight: 700; cursor: pointer;
      text-decoration: none; white-space: nowrap; flex-shrink: 0;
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
      padding: 2px 5px; border-radius: 4px; background: #9e9ea7; color: #fff; flex-shrink: 0;
    }}
    .pro-badge.pro-plus {{ background: #0d0c22; color: #fff; }}
    body.dark .pro-badge {{ background: #27272a; color: #d4d4d8; }}
    body.dark .pro-badge.pro-plus {{ background: #fafafa; color: #09090b; }}
    .meta-right {{ display: flex; align-items: center; gap: 7px; flex-shrink: 0; font-size: 0.74rem; color: var(--muted); font-weight: 600; }}
    .stat-metric {{
      display: inline-flex; align-items: center; gap: 3px; color: var(--muted); font-size: 0.73rem; font-weight: 600;
    }}
    .like-icon-btn {{
      border: none; background: transparent; color: var(--muted); cursor: pointer;
      display: inline-flex; align-items: center; gap: 3px; padding: 2px 3px; border-radius: 6px;
      font-family: var(--font-sans); font-size: 0.73rem; font-weight: 600; transition: color 0.15s;
    }}
    .like-icon-btn:hover, .like-icon-btn.liked {{ color: var(--accent); }}
    .like-icon-btn.liked svg {{ fill: var(--accent); stroke: var(--accent); }}
    .code-mono {{ font-family: var(--font-mono); font-size: 0.72rem; }}
    .zip-btn {{
      display: inline-flex; align-items: center; gap: 3px;
      border: 1px solid var(--border); background: var(--surface2); color: var(--text);
      padding: 3px 8px; border-radius: 999px; font-family: var(--font-sans);
      font-size: 0.7rem; font-weight: 700; cursor: pointer;
      transition: background 0.15s, color 0.15s, border-color 0.15s;
    }}
    .zip-btn:hover {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
    .zip-btn:disabled {{ opacity: 0.6; cursor: wait; }}

    /* Pagination */
    .pager-wrap {{
      max-width: 1520px; margin: 12px auto 34px; padding: 24px 32px 0;
      border-top: 1px solid var(--border);
      display: flex; justify-content: center; align-items: center; gap: 16px; flex-wrap: wrap;
    }}
    .pager-btns {{ display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }}
    .pg-btn {{
      min-width: 38px; height: 38px; padding: 0 13px; border-radius: 10px;
      border: 1px solid var(--border); background: var(--bg); color: var(--text);
      font-family: var(--font-sans); font-size: 0.84rem; font-weight: 600;
      cursor: pointer; transition: all 0.15s ease;
    }}
    .pg-btn:hover:not(:disabled) {{ border-color: var(--text); }}
    .pg-btn.active {{ background: var(--text); color: var(--bg); border-color: var(--text); }}
    .pg-btn:disabled {{ opacity: 0.5; cursor: not-allowed; }}

    /* Inline Studio Brief Callout (Never covers cards or footer) */
    .brief-strip {{
      max-width: 1520px; margin: 0 auto 20px; padding: 0 32px;
    }}
    .brief-strip-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 18px;
      padding: 18px 24px; display: flex; align-items: center; justify-content: space-between;
      gap: 16px; flex-wrap: wrap;
    }}
    .brief-strip-copy {{ display: flex; align-items: center; gap: 12px; font-size: 0.9rem; color: var(--muted); }}
    .brief-strip-copy strong {{ color: var(--text); }}

    /* Dribbble Stacked-Card Category Marquee Strip (Uniform 4:3 above footer) */
    .cat-marquee-wrap {{
      width: 100%; overflow: hidden; margin: 10px 0 4px; padding: 12px 0 6px;
      -webkit-mask-image: linear-gradient(to right, transparent 0, #000 28px, #000 calc(100% - 28px), transparent 100%);
      mask-image: linear-gradient(to right, transparent 0, #000 28px, #000 calc(100% - 28px), transparent 100%);
    }}
    .cat-marquee-track {{
      display: flex; align-items: flex-start; gap: 26px; overflow-x: auto; padding: 14px 32px 6px;
      scrollbar-width: none; -ms-overflow-style: none;
    }}
    .cat-marquee-track::-webkit-scrollbar {{ display: none; }}
    .cat-stack-card {{
      flex: 0 0 212px; text-decoration: none; color: var(--text);
      display: flex; flex-direction: column; gap: 11px; cursor: pointer;
    }}
    .cat-stack-box {{
      position: relative; width: 212px; height: 159px; flex-shrink: 0; transition: transform 0.2s ease;
    }}
    .cat-stack-card:hover .cat-stack-box {{ transform: translateY(-4px); }}
    .cat-stack-l2, .cat-stack-l1 {{
      position: absolute; inset: 0; border-radius: 10px; border: 2px solid var(--bg);
      pointer-events: none;
    }}
    .cat-stack-l2 {{ transform: translate(8px, -10px); opacity: 0.78; z-index: 1; }}
    .cat-stack-l1 {{ transform: translate(4px, -5px); opacity: 0.94; z-index: 2; }}
    .cat-stack-img {{
      position: relative; z-index: 3; width: 212px; height: 159px; object-fit: cover;
      border-radius: 10px; border: 2px solid var(--bg); box-shadow: var(--card-shadow); display: block;
    }}
    .cat-stack-label {{ font-size: 0.88rem; font-weight: 600; color: var(--text); padding-left: 2px; }}

    .back-top-btn {{
      position: fixed; right: 20px; bottom: 16px; z-index: 44;
      width: 40px; height: 40px; border-radius: 50%; border: 1px solid var(--border);
      background: var(--bg); color: var(--text); box-shadow: var(--card-shadow);
      display: grid; place-items: center; cursor: pointer; font-size: 1rem; font-weight: 700;
      opacity: 0; pointer-events: none; transition: opacity 0.2s ease, transform 0.2s ease;
    }}
    .back-top-btn.visible {{ opacity: 1; pointer-events: auto; }}
    .back-top-btn:hover {{ border-color: var(--accent); color: var(--accent); transform: translateY(-2px); }}

    /* Symmetric Dribbble-style Footer */
    .site-footer {{
      max-width: 1520px; margin: 12px auto 0; padding: 36px 32px 68px;
      display: flex; flex-direction: column; gap: 34px;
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
    @media (max-width: 560px) {{ .site-footer {{ padding: 36px 18px 80px; gap: 28px; }} .footer-links {{ gap: 16px; }} }}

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
    #subheadTop, #categoryFilters, #featuredStrip, #galleryGrid {{ scroll-margin-top: 88px; }}

    .nav-login-btn {{
      border: none; background: transparent; color: var(--text); font-family: var(--font-sans);
      font-size: 0.85rem; font-weight: 600; padding: 8px 12px; border-radius: 999px;
      cursor: pointer; white-space: nowrap; transition: color 0.15s;
    }}
    .nav-login-btn:hover {{ color: var(--accent); }}
    .user-pill {{
      display: inline-flex; align-items: center; gap: 7px;
      background: var(--surface2); color: var(--text); border: 1px solid var(--border);
      padding: 6px 8px 6px 12px; border-radius: 999px; font-size: 0.82rem; font-weight: 600;
      white-space: nowrap;
    }}
    .user-avatar-dot {{
      width: 22px; height: 22px; border-radius: 50%; background: var(--accent); color: #fff;
      display: grid; place-items: center; font-size: 0.72rem; font-weight: 700; flex-shrink: 0;
    }}
    .logout-chip {{
      border: none; background: var(--bg); color: var(--muted); border-radius: 999px;
      padding: 4px 10px; font-family: var(--font-sans); font-size: 0.74rem; font-weight: 700;
      cursor: pointer; border: 1px solid var(--border); transition: color 0.15s, border-color 0.15s;
    }}
    .logout-chip:hover {{ color: var(--accent); border-color: var(--accent); }}
    @media (max-width: 440px) {{ .nav-login-btn {{ display: none; }} }}

    /* Free Account Gate Modal for Downloads */
    .auth-modal {{
      position: fixed; inset: 0; background: rgba(13, 12, 34, 0.74); backdrop-filter: blur(8px);
      display: none; align-items: center; justify-content: center; z-index: 130; padding: 18px;
    }}
    .auth-modal.open {{ display: flex; }}
    .auth-dialog {{
      width: 100%; max-width: 430px; background: var(--bg); color: var(--text);
      border: 1px solid var(--border); border-radius: 22px; padding: 26px 26px 24px;
      box-shadow: 0 28px 70px rgba(0, 0, 0, 0.28);
    }}
    .auth-top {{ display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; }}
    .auth-title {{ font-family: var(--font-fancy); font-size: 1.55rem; font-weight: 700; letter-spacing: -0.02em; line-height: 1.15; }}
    .auth-sub {{ margin-top: 6px; font-size: 0.86rem; color: var(--muted); line-height: 1.45; }}
    .auth-notice {{
      margin-top: 12px; padding: 10px 12px; border-radius: 12px; font-size: 0.81rem; font-weight: 600;
      background: #fdf4f8; color: #9d174d; border: 1px solid rgba(234, 76, 137, 0.22);
    }}
    body.dark .auth-notice {{ background: rgba(234, 76, 137, 0.14); color: #fbcfe8; }}
    .auth-tabs {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin: 16px 0 14px;
      background: var(--surface2); padding: 4px; border-radius: 12px; border: 1px solid var(--border);
    }}
    .auth-tab {{
      border: none; background: transparent; color: var(--muted); padding: 8px 10px;
      border-radius: 9px; font-family: var(--font-sans); font-size: 0.84rem; font-weight: 700; cursor: pointer;
    }}
    .auth-tab.active {{ background: var(--bg); color: var(--text); box-shadow: 0 1px 4px rgba(0,0,0,0.08); }}
    .auth-form {{ display: flex; flex-direction: column; gap: 12px; }}
    .auth-field label {{
      display: block; font-size: 0.76rem; font-weight: 700; color: var(--text);
      margin-bottom: 5px; text-transform: uppercase; letter-spacing: 0.04em;
    }}
    .auth-field input {{
      width: 100%; background: var(--surface2); color: var(--text); border: 1px solid var(--border);
      border-radius: 11px; padding: 10px 13px; font-family: var(--font-sans); font-size: 0.88rem; outline: none;
    }}
    .auth-field input:focus {{ background: var(--bg); border-color: var(--accent); }}
    .auth-err {{
      display: none; padding: 9px 12px; border-radius: 10px; font-size: 0.81rem; font-weight: 600;
      background: #fef2f2; color: #b91c1c; border: 1px solid #fecaca;
    }}
    .auth-err.show {{ display: block; }}
    body.dark .auth-err {{ background: rgba(239, 68, 68, 0.14); color: #fca5a5; border-color: rgba(239, 68, 68, 0.3); }}
    .auth-submit {{
      margin-top: 4px; width: 100%; border: none; background: var(--accent); color: #fff;
      padding: 11px 16px; border-radius: 999px; font-family: var(--font-sans);
      font-size: 0.9rem; font-weight: 700; cursor: pointer; transition: opacity 0.15s;
    }}
    .auth-submit:hover {{ opacity: 0.92; }}
    .auth-submit:disabled {{ opacity: 0.6; cursor: wait; }}
    .auth-google-btn {{
      width: 100%; display: flex; align-items: center; justify-content: center; gap: 10px;
      background: var(--bg); color: var(--text); border: 1px solid var(--border);
      padding: 10px 14px; border-radius: 999px; font-family: var(--font-sans);
      font-size: 0.86rem; font-weight: 700; cursor: pointer; margin-top: 14px;
      transition: background 0.15s, border-color 0.15s;
    }}
    .auth-google-btn:hover {{ background: var(--surface2); border-color: var(--text); }}
    .google-g-img {{
      width: 18px; height: 18px; display: block; object-fit: contain; flex-shrink: 0;
    }}
    .auth-divider {{
      display: flex; align-items: center; gap: 10px; margin: 14px 0 4px;
      font-size: 0.74rem; color: var(--muted); font-weight: 600; text-transform: uppercase;
    }}
    .auth-divider::before, .auth-divider::after {{
      content: ''; flex: 1; height: 1px; background: var(--border);
    }}
    .auth-ok {{
      display: none; padding: 9px 12px; border-radius: 10px; font-size: 0.81rem; font-weight: 600;
      background: #ecfdf5; color: #065f46; border: 1px solid #a7f3d0;
    }}
    .auth-ok.show {{ display: block; }}
    body.dark .auth-ok {{ background: rgba(16, 185, 129, 0.14); color: #6ee7b7; border-color: rgba(16, 185, 129, 0.3); }}
    .auth-forgot {{
      border: none; background: transparent; color: var(--muted); font-size: 0.78rem; font-weight: 600;
      cursor: pointer; align-self: flex-end; text-decoration: underline; text-underline-offset: 2px;
    }}
    .auth-forgot:hover {{ color: var(--accent); }}
    .auth-verify-box {{ display: none; flex-direction: column; gap: 12px; margin-top: 14px; }}
    .auth-verify-box.show {{ display: flex; }}
    .auth-verify-card {{
      background: var(--surface2); border: 1px solid var(--border); border-radius: 14px;
      padding: 14px 16px; font-size: 0.86rem; color: var(--muted); line-height: 1.5;
    }}
    .auth-verify-card strong {{ color: var(--text); }}
    .auth-secondary-btn {{
      width: 100%; border: 1px solid var(--border); background: var(--surface2); color: var(--text);
      padding: 10px 14px; border-radius: 999px; font-family: var(--font-sans);
      font-size: 0.84rem; font-weight: 700; cursor: pointer; transition: border-color 0.15s;
    }}
    .auth-secondary-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
  </style>
</head>
<body>
  <header class="navbar">
    <div class="navbar-inner">
      <div class="nav-left-group">
        <button id="mobileNavBtn" class="mobile-menu-btn" type="button" aria-label="Toggle navigation menu">☰</button>
        <a href="#" class="brand">
          <span class="brand-title">Galler<em>ielle</em></span>
        </a>
        <div class="search-wrap">
          <input id="searchInput" type="search" placeholder="What are you looking for?" />
          <div class="scope-wrap" id="scopeWrap">
            <button id="scopeBtn" class="scope-btn" type="button"><span id="scopeLabel">Templates</span> ▾</button>
            <div class="scope-menu" role="menu">
              <button type="button" class="scope-opt active" data-scope="all">Templates</button>
              <button type="button" class="scope-opt" data-scope="creators">Creators</button>
              <button type="button" class="scope-opt" data-scope="styles">Architectures</button>
            </div>
          </div>
          <button id="searchSubmitBtn" class="search-submit" type="button" aria-label="Search">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          </button>
        </div>
        <nav class="nav-menus" aria-label="Main navigation">
          <div class="nav-dd">
            <button type="button" class="nav-dd-btn">Explore ▾</button>
            <div class="nav-panel">
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('all', event)"><strong>Discover All</strong><span>Browse the full curated showcase</span></a>
              <a href="#featuredStrip" class="nav-item" onclick="scrollToFeatured(event)"><strong>Featured Strip</strong><span>Auto-scrolling architectural highlights</span></a>
              <div class="nav-divider"></div>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('UI/UX &amp; Product', event)"><strong>Product Design</strong></a>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('SaaS &amp; Startup', event)"><strong>Web &amp; SaaS</strong></a>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('Branding &amp; Agency', event)"><strong>Branding &amp; Agency</strong></a>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('Development', event)"><strong>Developer Profiles</strong></a>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('Shopping &amp; Store', event)"><strong>Shopping &amp; Store</strong></a>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('Business &amp; Ads', event)"><strong>Business &amp; Ads</strong></a>
            </div>
          </div>
          <div class="nav-dd">
            <button type="button" class="nav-dd-btn">Hire Talent ▾</button>
            <div class="nav-panel wide">
              <a href="pages/hire-talent.html" class="nav-item"><strong>Start a Project Brief</strong><span>Get recommendations and custom web builds</span></a>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('Development', event)"><strong>Browse Developers</strong><span>Explore standalone engineering portfolios</span></a>
              <a href="#galleryGrid" class="nav-item" onclick="navFilterCat('Branding &amp; Agency', event)"><strong>Explore Studio Systems</strong><span>Agency &amp; visual identity showcases</span></a>
              <div class="nav-divider"></div>
              <a href="mailto:indiantechstudio.official@gmail.com?subject=Hire%20Inquiry%20-%20Gallerielle" class="nav-item"><strong>Send Direct Email →</strong><span>indiantechstudio.official@gmail.com</span></a>
            </div>
          </div>
          <div class="nav-dd">
            <button type="button" class="nav-dd-btn">Get Templates ▾</button>
            <div class="nav-panel">
              <a href="pages/for-designers.html" class="nav-item"><strong>For Designers</strong><span>Visual craft, typography &amp; design stories</span></a>
              <a href="pages/advertising.html" class="nav-item"><strong>Advertising &amp; Storefronts</strong><span>High-converting launch &amp; ad templates</span></a>
              <a href="pages/tags.html" class="nav-item"><strong>Tags Directory</strong><span>Browse by industry &amp; style</span></a>
              <a href="pages/resources.html" class="nav-item"><strong>Creative Resources</strong><span>Publishing guides &amp; brand checklists</span></a>
            </div>
          </div>
          <div class="nav-dd">
            <button type="button" class="nav-dd-btn">Community ▾</button>
            <div class="nav-panel">
              <a href="pages/blog.html" class="nav-item"><strong>Blog</strong><span>Editorial guides, layout craft &amp; stories</span></a>
              <a href="pages/about.html" class="nav-item"><strong>About Gallerielle</strong><span>Story, craft &amp; studio philosophy</span></a>
              <a href="pages/support.html" class="nav-item"><strong>Help &amp; Support</strong><span>Direct email support &amp; answers</span></a>
              <div class="nav-divider"></div>
              <div class="nav-social-row">
                <span>Follow Us</span>
                <div class="nav-social-icons">
                  <a href="https://www.instagram.com/root.tejas/" target="_blank" rel="noopener noreferrer" aria-label="Instagram @root.tejas"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
                  <a href="https://pin.it/7wGmfhyP8" target="_blank" rel="noopener noreferrer" aria-label="Pinterest"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.477 2 2 6.477 2 12c0 4.237 2.636 7.855 6.356 9.312-.088-.791-.167-2.005.035-2.868.181-.78 1.172-4.97 1.172-4.97s-.299-.6-.299-1.486c0-1.39.806-2.428 1.81-2.428.852 0 1.264.64 1.264 1.408 0 .858-.546 2.14-.828 3.33-.236.995.5 1.807 1.48 1.807 1.778 0 3.144-1.874 3.144-4.58 0-2.393-1.72-4.068-4.176-4.068-2.845 0-4.516 2.135-4.516 4.34 0 .859.331 1.781.745 2.281a.3.3 0 0 1 .069.288l-.278 1.133c-.044.183-.145.223-.335.134-1.249-.581-2.03-2.407-2.03-3.874 0-3.154 2.292-6.052 6.608-6.052 3.469 0 6.165 2.473 6.165 5.776 0 3.447-2.173 6.22-5.19 6.22-1.013 0-1.965-.525-2.291-1.148l-.623 2.378c-.226.869-.835 1.958-1.244 2.621.937.29 1.931.446 2.962.446 5.523 0 10-4.477 10-10S17.523 2 12 2z"/></svg></a>
                </div>
              </div>
            </div>
          </div>
        </nav>
      </div>
      <div class="nav-right">
        <button id="themeToggle" class="theme-btn" type="button">🌙 Dark</button>
        <div id="authNavSlot" style="display:flex;align-items:center;gap:6px;">
          <button type="button" class="nav-login-btn" onclick="openAuthModal('login')">Log in</button>
          <button type="button" class="cta-dark-btn" onclick="openAuthModal('signup')">Sign up</button>
        </div>
      </div>
    </div>
    <div id="mobileNavDrawer" class="mobile-drawer" aria-label="Mobile menu">
      <a href="#auth" onclick="openAuthModal('signup', event)">Create Account / Log in</a>
      <a href="pages/for-designers.html">For designers</a>
      <a href="pages/hire-talent.html">Hire talent</a>
      <a href="pages/inspiration.html">Inspiration</a>
      <a href="pages/advertising.html">Advertising</a>
      <a href="pages/blog.html">Blog</a>
      <a href="pages/about.html">About</a>
      <a href="pages/support.html">Support</a>
    </div>
  </header>

  <div id="promoWrap" class="promo-wrap">
    <div class="promo-banner">
      <span>🏷️</span>
      <span>Every template preview is completely free — create a free account to unlock instant template downloads.</span>
      <a href="pages/inspiration.html" class="promo-cta">Explore Styles</a>
      <button id="dismissPromo" class="promo-close" type="button" aria-label="Dismiss announcement">✕</button>
    </div>
  </div>

  <section id="subheadTop" class="subhead">
    <h1>Portfolio &amp; Website <em>Templates</em></h1>
    <p>Inspirational designs, developer profiles, startup launches, and storefront systems ready to personalize and launch. Want another view? Browse our <a href="pages/tags.html">style tags</a>.</p>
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
        <button class="vt-btn" id="viewLineBtn" type="button">Row</button>
      </div>
      <div class="select-wrap">
        <span id="layoutLabel" class="select-display">All Styles</span>
        <svg class="select-chevron" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
        <select id="layoutSelect" class="arch-select" aria-label="Filter by layout style">
          <option value="all">All Styles</option>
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
    </div>
  </section>

  <section class="strip-section" aria-label="Featured templates">
    <div class="strip-head">
      <h2>Featured</h2>
      <div style="display:flex;gap:6px;">
        <button class="scroll-arrow" type="button" onclick="scrollEl('featuredStrip', -680)" aria-label="Scroll featured left">‹</button>
        <button class="scroll-arrow" type="button" onclick="scrollEl('featuredStrip', 680)" aria-label="Scroll featured right">›</button>
      </div>
    </div>
    <div id="featuredStrip" class="strip-track"></div>
  </section>

  <main id="galleryGrid" class="grid"></main>

  <nav id="paginationBar" class="pager-wrap" aria-label="Template pages">
    <div id="pagerBtns" class="pager-btns"></div>
  </nav>

  <section class="brief-strip" aria-label="Custom website project brief">
    <div class="brief-strip-card">
      <div class="brief-strip-copy">
        <span style="font-size:1.15rem;">📝</span>
        <div><strong>Need a custom portfolio or brand site?</strong> Pick any visual style above and send a tailored project brief in seconds.</div>
      </div>
      <a href="pages/hire-talent.html" class="cta-dark-btn">Start a Project Brief →</a>
    </div>
  </section>

  <section class="cat-marquee-wrap" aria-label="Browse categories">
    <div id="catMarqueeTrack" class="cat-marquee-track"></div>
  </section>

  <button id="backTopBtn" type="button" class="back-top-btn" aria-label="Back to top">↑</button>

  <footer class="site-footer">
    <div class="footer-top">
      <a href="#" class="footer-brand">Galler<em style="color:var(--accent);">ielle</em></a>
      <nav class="footer-links" aria-label="Footer navigation">
        <a href="pages/for-designers.html">For designers</a>
        <a href="pages/hire-talent.html">Hire talent</a>
        <a href="pages/inspiration.html">Inspiration</a>
        <a href="pages/advertising.html">Advertising</a>
        <a href="pages/blog.html">Blog</a>
        <a href="pages/about.html">About</a>
        <a href="pages/support.html">Support</a>
      </nav>
      <div class="footer-social" aria-label="Social links">
        <a href="https://www.instagram.com/root.tejas/" target="_blank" rel="noopener noreferrer" aria-label="Instagram @root.tejas"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
        <a href="https://pin.it/7wGmfhyP8" target="_blank" rel="noopener noreferrer" aria-label="Pinterest"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.477 2 2 6.477 2 12c0 4.237 2.636 7.855 6.356 9.312-.088-.791-.167-2.005.035-2.868.181-.78 1.172-4.97 1.172-4.97s-.299-.6-.299-1.486c0-1.39.806-2.428 1.81-2.428.852 0 1.264.64 1.264 1.408 0 .858-.546 2.14-.828 3.33-.236.995.5 1.807 1.48 1.807 1.778 0 3.144-1.874 3.144-4.58 0-2.393-1.72-4.068-4.176-4.068-2.845 0-4.516 2.135-4.516 4.34 0 .859.331 1.781.745 2.281a.3.3 0 0 1 .069.288l-.278 1.133c-.044.183-.145.223-.335.134-1.249-.581-2.03-2.407-2.03-3.874 0-3.154 2.292-6.052 6.608-6.052 3.469 0 6.165 2.473 6.165 5.776 0 3.447-2.173 6.22-5.19 6.22-1.013 0-1.965-.525-2.291-1.148l-.623 2.378c-.226.869-.835 1.958-1.244 2.621.937.29 1.931.446 2.962.446 5.523 0 10-4.477 10-10S17.523 2 12 2z"/></svg></a>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-bottom-group">
        <span>© 2026 Gallerielle</span>
        <a href="pages/terms.html">Terms</a>
        <a href="pages/privacy.html">Privacy</a>
      </div>
      <div class="footer-bottom-group">
        <a href="pages/jobs.html">Jobs</a>
        <a href="pages/tags.html">Tags</a>
        <a href="pages/places.html">Places</a>
        <a href="pages/resources.html">Resources</a>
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
        <button id="downloadZipModalBtn" type="button" class="v-btn primary">Download</button>
        <button id="closeViewer" class="v-btn">✕ Close</button>
      </div>
    </div>
    <div class="viewer-stage">
      <iframe id="viewerFrame" class="viewer-frame" title="Gallerielle Template Preview"></iframe>
    </div>
  </div>

  <div id="authModal" class="auth-modal" role="dialog" aria-modal="true" aria-labelledby="authModalTitle">
    <div class="auth-dialog">
      <div class="auth-top">
        <div>
          <h2 class="auth-title" id="authModalTitle">Create free account</h2>
          <p class="auth-sub" id="authSubtitle">Unlock instant template downloads across every design style.</p>
        </div>
        <button id="closeAuthModal" type="button" class="v-btn" aria-label="Close">✕</button>
      </div>
      <div id="authNotice" class="auth-notice" style="display:none;"></div>

      <div id="authVerifyBox" class="auth-verify-box">
        <div class="auth-verify-card">
          We sent a verification link to <strong id="verifyEmailText"></strong>. Open your inbox (or spam folder), click the Firebase link, and then press confirm below.
        </div>
        <div id="verifyErr" class="auth-err"></div>
        <div id="verifyOk" class="auth-ok"></div>
        <button id="checkVerifiedBtn" type="button" class="auth-submit">I’ve Verified — Continue</button>
        <button id="resendVerifyBtn" type="button" class="auth-secondary-btn">Resend Verification Email</button>
        <button type="button" class="auth-forgot" style="align-self:center;" onclick="logoutUser()">Use a different account</button>
      </div>

      <div id="authFormsWrap">
        <button id="googleAuthBtn" type="button" class="auth-google-btn">
          <img src="assets/google-g.png" alt="" width="18" height="18" class="google-g-img" />
          <span>Continue with Google</span>
        </button>
        <div class="auth-divider">or</div>
        <div class="auth-tabs" role="tablist">
          <button type="button" id="authTabSignup" class="auth-tab active" onclick="switchAuthMode('signup')">Create Account</button>
          <button type="button" id="authTabLogin" class="auth-tab" onclick="switchAuthMode('login')">Log in</button>
        </div>
        <form id="authForm" class="auth-form">
          <div class="auth-field" id="authNameWrap">
            <label for="authName">Full Name</label>
            <input id="authName" type="text" autocomplete="name" placeholder="Your name" />
          </div>
          <div class="auth-field">
            <label for="authEmail">Email Address</label>
            <input id="authEmail" type="email" autocomplete="email" required placeholder="you@example.com" />
          </div>
          <div class="auth-field">
            <label for="authPassword">Password</label>
            <input id="authPassword" type="password" autocomplete="current-password" required minlength="6" placeholder="Minimum 6 characters" />
          </div>
          <button type="button" id="forgotPassBtn" class="auth-forgot" style="display:none;">Forgot password?</button>
          <div id="authErr" class="auth-err"></div>
          <div id="authOk" class="auth-ok"></div>
          <button id="authSubmitBtn" type="submit" class="auth-submit">Create Free Account</button>
        </form>
      </div>
    </div>
  </div>

  <script>
    const PORTFOLIOS = {manifest_json};
    const PAGE_SIZE = 20;
    let activeCat = 'all', activeLayout = 'all', searchTerm = '', searchScope = 'all';
    let filtered = [...PORTFOLIOS], currentIdx = 0, currentPage = 1;

    let currentUser = null;
    let authMode = 'signup';
    let pendingDownload = null;
    const authModal = document.getElementById('authModal');
    const authNavSlot = document.getElementById('authNavSlot');
    const authErr = document.getElementById('authErr');
    const authOk = document.getElementById('authOk');
    const authNotice = document.getElementById('authNotice');
    const authSubmitBtn = document.getElementById('authSubmitBtn');
    const authNameInput = document.getElementById('authName');
    const authEmailInput = document.getElementById('authEmail');
    const authPassInput = document.getElementById('authPassword');
    const authFormsWrap = document.getElementById('authFormsWrap');
    const authVerifyBox = document.getElementById('authVerifyBox');
    const verifyErr = document.getElementById('verifyErr');
    const verifyOk = document.getElementById('verifyOk');
    const forgotPassBtn = document.getElementById('forgotPassBtn');

    function renderAuthNav() {{
      if (currentUser && currentUser.email) {{
        const display = currentUser.name || currentUser.email.split('@')[0];
        const first = display.split(' ')[0];
        const initial = display.trim().charAt(0).toUpperCase() || 'U';
        const badgeHtml = currentUser.emailVerified
          ? `<span>${{first}}</span>`
          : `<button type="button" class="logout-chip" style="color:var(--accent);border-color:var(--accent);" onclick="openAuthModal('verify')">Verify email</button>`;
        authNavSlot.innerHTML = `
          <div class="user-pill" title="${{currentUser.email}}">
            <span class="user-avatar-dot">${{initial}}</span>
            ${{badgeHtml}}
            <button type="button" class="logout-chip" onclick="logoutUser()">Sign out</button>
          </div>
        `;
      }} else {{
        authNavSlot.innerHTML = `
          <button type="button" class="nav-login-btn" onclick="openAuthModal('login')">Log in</button>
          <button type="button" class="cta-dark-btn" onclick="openAuthModal('signup')">Sign up</button>
        `;
      }}
    }}

    window.switchAuthMode = function(mode) {{
      authMode = mode;
      const isVerify = mode === 'verify';
      const isSignup = mode === 'signup';
      authFormsWrap.style.display = isVerify ? 'none' : 'block';
      authVerifyBox.classList.toggle('show', isVerify);
      verifyErr.classList.remove('show');
      verifyOk.classList.remove('show');
      authErr.classList.remove('show');
      authOk.classList.remove('show');
      if (isVerify) {{
        document.getElementById('authModalTitle').textContent = 'Verify your email';
        document.getElementById('authSubtitle').textContent = 'One quick click in your inbox unlocks downloads permanently.';
        document.getElementById('verifyEmailText').textContent = (currentUser && currentUser.email) || authEmailInput.value.trim();
        return;
      }}
      document.getElementById('authTabSignup').classList.toggle('active', isSignup);
      document.getElementById('authTabLogin').classList.toggle('active', !isSignup);
      document.getElementById('authNameWrap').style.display = isSignup ? '' : 'none';
      authNameInput.required = isSignup;
      forgotPassBtn.style.display = isSignup ? 'none' : 'inline-block';
      document.getElementById('authModalTitle').textContent = isSignup ? 'Create free account' : 'Welcome back';
      document.getElementById('authSubtitle').textContent = isSignup
        ? 'Verify your email once to unlock instant template downloads.'
        : 'Sign in to continue downloading template packages.';
      authSubmitBtn.textContent = isSignup ? 'Create Free Account' : 'Log in';
    }};

    window.openAuthModal = function(mode, e, noticeText) {{
      if (e) e.preventDefault();
      if (mobileDrawer) mobileDrawer.classList.remove('open');
      const targetMode = mode || (currentUser && !currentUser.emailVerified ? 'verify' : 'signup');
      switchAuthMode(targetMode);
      if (noticeText) {{
        authNotice.textContent = noticeText;
        authNotice.style.display = 'block';
      }} else {{
        authNotice.style.display = 'none';
      }}
      authModal.classList.add('open');
      document.body.style.overflow = 'hidden';
      if (targetMode !== 'verify') {{
        setTimeout(() => {{
          (targetMode === 'signup' ? authNameInput : authEmailInput).focus();
        }}, 80);
      }}
    }};

    window.closeAuthModal = function() {{
      authModal.classList.remove('open');
      if (!modal.classList.contains('open')) document.body.style.overflow = '';
    }};

    window.onFirebaseUserChanged = function(fbUser) {{
      if (fbUser) {{
        currentUser = {{
          uid: fbUser.uid,
          name: fbUser.displayName || (fbUser.email ? fbUser.email.split('@')[0] : 'Member'),
          email: fbUser.email || '',
          emailVerified: !!fbUser.emailVerified,
        }};
      }} else {{
        currentUser = null;
      }}
      renderAuthNav();
      if (currentUser && currentUser.emailVerified && pendingDownload && authModal.classList.contains('open')) {{
        const queued = pendingDownload;
        pendingDownload = null;
        closeAuthModal();
        window.downloadTemplateZip(queued.idx, queued.btnEl);
      }}
    }};

    window.logoutUser = async function() {{
      if (window.FB_AUTH_API) {{
        try {{ await window.FB_AUTH_API.logout(); }} catch (_) {{}}
      }}
      currentUser = null;
      pendingDownload = null;
      closeAuthModal();
      renderAuthNav();
    }};

    document.getElementById('closeAuthModal').addEventListener('click', () => {{
      pendingDownload = null;
      closeAuthModal();
    }});
    authModal.addEventListener('click', e => {{
      if (e.target === authModal) {{
        pendingDownload = null;
        closeAuthModal();
      }}
    }});

    document.getElementById('authForm').addEventListener('submit', async e => {{
      e.preventDefault();
      authErr.classList.remove('show');
      authOk.classList.remove('show');
      if (!window.FB_AUTH_API) {{
        authErr.textContent = 'Verification service is still loading. Please try again in a second.';
        authErr.classList.add('show');
        return;
      }}
      authSubmitBtn.disabled = true;
      authSubmitBtn.textContent = authMode === 'signup' ? 'Creating account…' : 'Signing in…';
      try {{
        let user;
        if (authMode === 'signup') {{
          user = await window.FB_AUTH_API.signup(
            authNameInput.value.trim(),
            authEmailInput.value.trim(),
            authPassInput.value
          );
        }} else {{
          user = await window.FB_AUTH_API.login(
            authEmailInput.value.trim(),
            authPassInput.value
          );
        }}
        window.onFirebaseUserChanged(user);
        if (!user.emailVerified) {{
          switchAuthMode('verify');
        }} else {{
          const queued = pendingDownload;
          pendingDownload = null;
          closeAuthModal();
          if (queued) window.downloadTemplateZip(queued.idx, queued.btnEl);
        }}
      }} catch (err) {{
        authErr.textContent = err.message || 'Authentication failed.';
        authErr.classList.add('show');
      }} finally {{
        authSubmitBtn.disabled = false;
        authSubmitBtn.textContent = authMode === 'signup' ? 'Create Free Account' : 'Log in';
      }}
    }});

    document.getElementById('googleAuthBtn').addEventListener('click', async () => {{
      authErr.classList.remove('show');
      authOk.classList.remove('show');
      if (!window.FB_AUTH_API) return;
      try {{
        const user = await window.FB_AUTH_API.googleLogin();
        window.onFirebaseUserChanged(user);
        const queued = pendingDownload;
        pendingDownload = null;
        closeAuthModal();
        if (queued) window.downloadTemplateZip(queued.idx, queued.btnEl);
      }} catch (err) {{
        authErr.textContent = err.message || 'Google sign-in failed.';
        authErr.classList.add('show');
      }}
    }});

    document.getElementById('checkVerifiedBtn').addEventListener('click', async () => {{
      verifyErr.classList.remove('show');
      verifyOk.classList.remove('show');
      if (!window.FB_AUTH_API) return;
      const btn = document.getElementById('checkVerifiedBtn');
      btn.disabled = true;
      btn.textContent = 'Checking…';
      try {{
        const user = await window.FB_AUTH_API.checkVerified();
        window.onFirebaseUserChanged(user);
        if (user && user.emailVerified) {{
          const queued = pendingDownload;
          pendingDownload = null;
          closeAuthModal();
          if (queued) window.downloadTemplateZip(queued.idx, queued.btnEl);
        }} else {{
          verifyErr.textContent = 'Email is not verified yet. Please click the verification link in your email inbox (check Spam too).';
          verifyErr.classList.add('show');
        }}
      }} catch (err) {{
        verifyErr.textContent = err.message || 'Could not check verification status.';
        verifyErr.classList.add('show');
      }} finally {{
        btn.disabled = false;
        btn.textContent = 'I’ve Verified — Continue';
      }}
    }});

    document.getElementById('resendVerifyBtn').addEventListener('click', async () => {{
      verifyErr.classList.remove('show');
      verifyOk.classList.remove('show');
      if (!window.FB_AUTH_API) return;
      const btn = document.getElementById('resendVerifyBtn');
      btn.disabled = true;
      try {{
        await window.FB_AUTH_API.resendVerify();
        verifyOk.textContent = '✓ Fresh verification email sent! Check your inbox.';
        verifyOk.classList.add('show');
      }} catch (err) {{
        verifyErr.textContent = err.message || 'Could not resend email.';
        verifyErr.classList.add('show');
      }} finally {{
        setTimeout(() => {{ btn.disabled = false; }}, 3000);
      }}
    }});

    forgotPassBtn.addEventListener('click', async () => {{
      authErr.classList.remove('show');
      authOk.classList.remove('show');
      const email = authEmailInput.value.trim();
      if (!email) {{
        authErr.textContent = 'Enter your email address above first, then click Forgot password.';
        authErr.classList.add('show');
        return;
      }}
      if (!window.FB_AUTH_API) return;
      try {{
        await window.FB_AUTH_API.resetPassword(email);
        authOk.textContent = '✓ Password reset email sent to ' + email;
        authOk.classList.add('show');
      }} catch (err) {{
        authErr.textContent = err.message || 'Could not send reset email.';
        authErr.classList.add('show');
      }}
    }});

    const STATS_MAP = {{}};
    let statsConnected = false;
    const likedSet = new Set();
    const viewedSessionSet = new Set();
    try {{
      JSON.parse(localStorage.getItem('gallerielle-liked-ids') || '[]').forEach(c => likedSet.add(String(c)));
    }} catch (_) {{}}
    try {{
      JSON.parse(sessionStorage.getItem('gallerielle-viewed-ids') || '[]').forEach(c => viewedSessionSet.add(String(c)));
    }} catch (_) {{}}
    try {{
      const cached = JSON.parse(localStorage.getItem('gallerielle-local-stats') || '{{}}');
      Object.assign(STATS_MAP, cached);
    }} catch (_) {{}}

    function fmtStat(n) {{
      const v = Math.max(0, Number(n) || 0);
      if (v >= 1000) return (v / 1000).toFixed(1).replace(/\\.0$/, '') + 'k';
      return String(v);
    }}

    function getStats(code) {{
      return STATS_MAP[code] || {{ likes: 0, views: 0, downloads: 0 }};
    }}

    function refreshStatNodes(onlyCode) {{
      const sel = onlyCode ? `[data-stat-code="${{onlyCode}}"]` : '[data-stat-code]';
      document.querySelectorAll(sel).forEach(el => {{
        const c = el.dataset.statCode;
        const m = el.dataset.statMetric;
        el.textContent = fmtStat(getStats(c)[m]);
      }});
    }}

    async function hydrateStats() {{
      if (location.protocol === 'file:') return;
      try {{
        const res = await fetch('/api/stats', {{ cache: 'no-store' }});
        if (!res.ok) return;
        const data = await res.json();
        if (data && data.connected) {{
          statsConnected = true;
          Object.keys(STATS_MAP).forEach(k => delete STATS_MAP[k]);
          Object.assign(STATS_MAP, data.stats || {{}});
          refreshStatNodes();
        }}
      }} catch (_) {{}}
    }}

    async function trackStatEvent(code, eventName) {{
      const cur = STATS_MAP[code] ? {{ ...STATS_MAP[code] }} : {{ likes: 0, views: 0, downloads: 0 }};
      if (eventName === 'view') cur.views += 1;
      else if (eventName === 'download') cur.downloads += 1;
      else if (eventName === 'like') cur.likes += 1;
      else if (eventName === 'unlike') cur.likes = Math.max(0, cur.likes - 1);
      STATS_MAP[code] = cur;
      refreshStatNodes(code);
      if (!statsConnected) {{
        try {{ localStorage.setItem('gallerielle-local-stats', JSON.stringify(STATS_MAP)); }} catch (_) {{}}
      }}
      if (location.protocol === 'file:') return;
      try {{
        const res = await fetch('/api/stats', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          keepalive: true,
          body: JSON.stringify({{ id: code, event: eventName }}),
        }});
        if (res.ok) {{
          const data = await res.json();
          if (data && data.connected && data.metric) {{
            statsConnected = true;
            if (!STATS_MAP[code]) STATS_MAP[code] = {{ likes: 0, views: 0, downloads: 0 }};
            STATS_MAP[code][data.metric] = Number(data.value) || 0;
            refreshStatNodes(code);
          }}
        }}
      }} catch (_) {{}}
    }}

    window.recordView = function(code) {{
      if (viewedSessionSet.has(code)) return;
      viewedSessionSet.add(code);
      try {{ sessionStorage.setItem('gallerielle-viewed-ids', JSON.stringify([...viewedSessionSet])); }} catch (_) {{}}
      trackStatEvent(code, 'view');
    }};

    window.navFilterCat = function(cat, e) {{
      if (e) e.preventDefault();
      document.querySelectorAll('.nav-dd.open').forEach(d => d.classList.remove('open'));
      filterByCat(cat);
      const target = document.getElementById('galleryGrid');
      if (target) target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }};

    window.scrollToFeatured = function(e) {{
      if (e) e.preventDefault();
      document.querySelectorAll('.nav-dd.open').forEach(d => d.classList.remove('open'));
      const strip = document.getElementById('featuredStrip');
      if (strip) strip.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
    }};

    window.toggleLikeShot = function(code, btn, e) {{
      if (e) e.stopPropagation();
      const willLike = !likedSet.has(code);
      if (willLike) likedSet.add(code);
      else likedSet.delete(code);
      try {{ localStorage.setItem('gallerielle-liked-ids', JSON.stringify([...likedSet])); }} catch (_) {{}}
      document.querySelectorAll(`[data-like-code="${{code}}"]`).forEach(el => {{
        el.classList.toggle('liked', willLike);
      }});
      trackStatEvent(code, willLike ? 'like' : 'unlike');
    }};

    const grid = document.getElementById('galleryGrid');
    const featuredStrip = document.getElementById('featuredStrip');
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
      if (location.protocol !== 'file:' && (!currentUser || !currentUser.emailVerified)) {{
        pendingDownload = {{ idx, btnEl }};
        if (currentUser && !currentUser.emailVerified) {{
          openAuthModal('verify', null, `Please verify your email address (${{currentUser.email}}) before downloading`);
        }} else {{
          openAuthModal('signup', null, 'Free previews are open to everyone. Create a verified account to download');
        }}
        return;
      }}
      const origHTML = btnEl ? btnEl.innerHTML : '';
      const isCardZipBtn = btnEl && btnEl.classList.contains('zip-btn');
      if (btnEl) {{
        btnEl.disabled = true;
        btnEl.textContent = isCardZipBtn ? '…' : 'Preparing…';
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
          btnEl.textContent = isCardZipBtn ? '✓' : '✓ Saved';
          setTimeout(() => {{
            if (isCardZipBtn) {{
              btnEl.innerHTML = `↓ <span data-stat-code="${{p.code}}" data-stat-metric="downloads">${{fmtStat(getStats(p.code).downloads)}}</span>`;
            }} else {{
              btnEl.innerHTML = origHTML;
            }}
            btnEl.disabled = false;
          }}, 1800);
        }}
        trackStatEvent(p.code, 'download');
      }} catch (err) {{
        if (btnEl) {{
          btnEl.innerHTML = origHTML;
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
      activeLayout = 'all';
      layoutSelect.value = 'all';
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

    try {{
      if (localStorage.getItem('gallerielle-theme') === 'dark') {{
        document.body.classList.add('dark');
        themeBtn.textContent = '☀️ Light';
      }}
    }} catch (_) {{}}

    themeBtn.addEventListener('click', () => {{
      const isDark = document.body.classList.toggle('dark');
      themeBtn.textContent = isDark ? '☀️ Light' : '🌙 Dark';
      try {{ localStorage.setItem('gallerielle-theme', isDark ? 'dark' : 'light'); }} catch (_) {{}}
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
    }}, {{ rootMargin: '1100px 0px' }});

    const stripObserver = new IntersectionObserver((entries) => {{
      entries.forEach(entry => {{
        const ifr = entry.target.querySelector('.shot-iframe');
        if (!ifr) return;
        if (entry.isIntersecting && !ifr.getAttribute('src')) {{
          ifr.onload = () => ifr.classList.add('loaded');
          ifr.src = ifr.dataset.src;
        }}
      }});
    }}, {{ root: featuredStrip, rootMargin: '0px 420px' }});

    function renderCard(p) {{
      const pal = p.palette;
      const isLiked = likedSet.has(p.code);
      const isProPlus = p.tone === 'dark';
      const st = getStats(p.code);
      return `
        <article class="shot-card">
          <div class="shot-frame" onclick="openPreview(${{p.index}})" style="background:${{pal.bg}};">
            <div class="shot-bg-fallback" style="background:linear-gradient(155deg, ${{pal.bg}}, ${{pal.surface2}});color:${{pal.text}};">
              <span style="font-size:0.7rem;font-weight:700;letter-spacing:0.05em;text-transform:uppercase;opacity:0.75;">${{p.layoutName}}</span>
              <div style="font-family:var(--font-fancy);font-size:1.35rem;font-weight:700;line-height:1.15;">${{p.name}}</div>
              <span style="font-size:0.75rem;opacity:0.7;">${{p.role}}</span>
            </div>
            <iframe class="shot-iframe" data-src="templates/${{p.filename}}" scrolling="no" tabindex="-1" title="${{p.name}} preview"></iframe>
            <div class="shot-overlay">
              <div style="min-width:0;">
                <div class="shot-ov-title">${{p.name}} — ${{p.role}}</div>
                <div class="shot-ov-sub">${{p.layoutName}} · ${{p.city}}</div>
              </div>
              <div class="ov-icon-row" onclick="event.stopPropagation()">
                <button class="ov-circle-btn" type="button" onclick="openPreview(${{p.index}})" title="Preview" aria-label="Preview template">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
                </button>
                <button class="ov-circle-btn" type="button" onclick="downloadTemplateZip(${{p.index}}, this)" title="Download" aria-label="Download template">
                  <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                </button>
                <a class="ov-circle-btn" href="templates/${{p.filename}}" target="_blank" onclick="recordView('${{p.code}}')" title="Open full page" aria-label="Open full page">
                  <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
                </a>
              </div>
            </div>
          </div>
          <div class="shot-meta">
            <div class="author-left">
              <img class="av-img" src="${{p.portrait}}" onerror="this.onerror=null;this.src='${{p.portraitFallback}}'" alt="${{p.name}}" loading="lazy" />
              <span class="author-name">${{p.name}}</span>
              <span class="pro-badge ${{isProPlus ? 'pro-plus' : ''}}" title="${{p.layoutName}}">${{isProPlus ? 'PRO+' : 'PRO'}}</span>
            </div>
            <div class="meta-right">
              <button class="like-icon-btn ${{isLiked ? 'liked' : ''}}" data-like-code="${{p.code}}" type="button" onclick="toggleLikeShot('${{p.code}}', this, event)" title="Like template" aria-label="Like template">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
                <span data-stat-code="${{p.code}}" data-stat-metric="likes">${{fmtStat(st.likes)}}</span>
              </button>
              <span class="stat-metric" title="Views">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
                <span data-stat-code="${{p.code}}" data-stat-metric="views">${{fmtStat(st.views)}}</span>
              </span>
              <button class="zip-btn" type="button" onclick="downloadTemplateZip(${{p.index}}, this)" title="Download ${{p.name}}">↓ <span data-stat-code="${{p.code}}" data-stat-metric="downloads">${{fmtStat(st.downloads)}}</span></button>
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
        grid.innerHTML = '<div style="grid-column:1/-1;padding:64px 20px;text-align:center;color:var(--muted);border:1px dashed var(--border);border-radius:14px;">No templates match your filter.</div>';
      }} else {{
        grid.innerHTML = slice.map(renderCard).join('');
        scaleIframes();
        grid.querySelectorAll('.shot-frame').forEach((el, idx) => {{
          if (idx < 8) {{
            const ifr = el.querySelector('.shot-iframe');
            if (ifr && !ifr.getAttribute('src')) {{
              ifr.onload = () => ifr.classList.add('loaded');
              ifr.src = ifr.dataset.src;
            }}
          }} else {{
            observer.observe(el);
          }}
        }});
      }}

      renderPagination(total, totalPages);
    }}

    function renderPagination(total, totalPages) {{
      if (total === 0) {{
        pagerBtns.innerHTML = '';
        return;
      }}
      let btns = `<button class="pg-btn" onclick="goPage(${{currentPage - 1}})" ${{currentPage === 1 ? 'disabled' : ''}}>← Prev</button>`;
      const winStart = Math.max(1, Math.min(currentPage - 2, totalPages - 4));
      const winEnd = Math.min(totalPages, winStart + 4);
      for (let i = winStart; i <= winEnd; i++) {{
        btns += `<button class="pg-btn ${{i === currentPage ? 'active' : ''}}" onclick="goPage(${{i}})">${{i}}</button>`;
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
        if (searchScope === 'creators') {{
          return [p.name, p.role, p.city].join(' ').toLowerCase().includes(q);
        }}
        if (searchScope === 'styles') {{
          return [p.layoutName, p.category, p.specialty].join(' ').toLowerCase().includes(q);
        }}
        return [p.name, p.role, p.specialty, p.city, p.layoutName, p.category, ...p.skills, ...p.projects].join(' ').toLowerCase().includes(q);
      }});
      currentPage = 1;
      renderPage();
    }}

    window.addEventListener('resize', scaleIframes);

    let viewerList = filtered;
    window.openPreview = function(idx) {{
      const pos = filtered.findIndex(x => x.index === idx);
      if (pos >= 0) {{
        viewerList = filtered;
        currentIdx = pos;
      }} else {{
        viewerList = PORTFOLIOS;
        currentIdx = Math.max(0, PORTFOLIOS.findIndex(x => x.index === idx));
      }}
      loadCurrent();
      modal.classList.add('open');
      document.body.style.overflow = 'hidden';
    }};

    function loadCurrent() {{
      const p = viewerList[currentIdx] || PORTFOLIOS[0];
      const url = 'templates/' + p.filename;
      frame.src = url;
      viewerTitle.textContent = `${{p.name}} — ${{p.role}} (${{p.layoutName}})`;
      openDirect.href = url;
      openDirect.onclick = () => recordView(p.code);
      downloadZipModalBtn.onclick = () => downloadTemplateZip(p.index, downloadZipModalBtn);
      recordView(p.code);
    }}

    document.getElementById('prevBtn').addEventListener('click', () => {{ currentIdx = (currentIdx - 1 + viewerList.length) % viewerList.length; loadCurrent(); }});
    document.getElementById('nextBtn').addEventListener('click', () => {{ currentIdx = (currentIdx + 1) % viewerList.length; loadCurrent(); }});
    document.getElementById('closeViewer').addEventListener('click', () => {{ modal.classList.remove('open'); frame.src = 'about:blank'; document.body.style.overflow = ''; }});
    document.addEventListener('keydown', e => {{
      if (e.key === 'Escape' && authModal.classList.contains('open')) {{ pendingDownload = null; closeAuthModal(); return; }}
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
          activeLayout = 'all';
          layoutSelect.value = 'all';
        }}
        syncLayoutLabel();
        applyFilters();
      }});
    }});
    function syncLayoutLabel() {{
      const lbl = document.getElementById('layoutLabel');
      const opt = layoutSelect.options[layoutSelect.selectedIndex];
      if (lbl && opt) lbl.textContent = opt.text;
    }}
    layoutSelect.addEventListener('change', e => {{
      activeLayout = e.target.value;
      syncLayoutLabel();
      applyFilters();
    }});
    document.getElementById('searchInput').addEventListener('input', e => {{ searchTerm = e.target.value; applyFilters(); }});
    document.getElementById('searchSubmitBtn').addEventListener('click', () => {{
      applyFilters();
      document.getElementById('galleryGrid').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }});

    // Top Nav Dropdowns, Search Scope & Mobile Drawer
    const scopeWrap = document.getElementById('scopeWrap');
    const scopeLabel = document.getElementById('scopeLabel');
    document.getElementById('scopeBtn').addEventListener('click', e => {{
      e.stopPropagation();
      scopeWrap.classList.toggle('open');
      document.querySelectorAll('.nav-dd.open').forEach(d => d.classList.remove('open'));
    }});
    document.querySelectorAll('.scope-opt').forEach(opt => {{
      opt.addEventListener('click', () => {{
        document.querySelectorAll('.scope-opt').forEach(o => o.classList.remove('active'));
        opt.classList.add('active');
        searchScope = opt.dataset.scope;
        scopeLabel.textContent = opt.textContent;
        scopeWrap.classList.remove('open');
        applyFilters();
      }});
    }});

    document.querySelectorAll('.nav-dd-btn').forEach(btn => {{
      btn.addEventListener('click', e => {{
        e.stopPropagation();
        const parent = btn.parentElement;
        const wasOpen = parent.classList.contains('open');
        document.querySelectorAll('.nav-dd.open').forEach(d => d.classList.remove('open'));
        scopeWrap.classList.remove('open');
        if (!wasOpen) parent.classList.add('open');
      }});
    }});
    document.addEventListener('click', () => {{
      document.querySelectorAll('.nav-dd.open').forEach(d => d.classList.remove('open'));
      scopeWrap.classList.remove('open');
    }});

    const mobileDrawer = document.getElementById('mobileNavDrawer');
    document.getElementById('mobileNavBtn').addEventListener('click', () => {{
      mobileDrawer.classList.toggle('open');
    }});

    document.getElementById('dismissPromo').addEventListener('click', () => {{
      document.getElementById('promoWrap').style.display = 'none';
    }});

    // Render Dribbble-style Bottom Stacked-Card Category Marquee Strip
    const CAT_STACKS = [
      ['UI/UX & Product', 'Product Design', 'assets/project-brand-brochure.jpg', '#fce4ec', '#ede7f6'],
      ['Development', 'Developer Profile', 'assets/work-desk-dark.jpg', '#e3efff', '#e8eaf6'],
      ['SaaS & Startup', 'SaaS & Web', 'assets/project-saas-laptop.jpg', '#e8f5e9', '#e0f2f1'],
      ['FinTech & AI', 'FinTech & AI', 'assets/project-fintech-phone.jpg', '#ede7f6', '#e3f2fd'],
      ['Real Estate', 'Architecture & Realty', 'assets/editorial-terracotta-arch.jpg', '#fff3e0', '#fce4ec'],
      ['Branding & Agency', 'Branding & Studio', 'assets/editorial-brutalist-mono.jpg', '#f3e5f5', '#e8eaf6'],
      ['Shopping & Store', 'Commerce Stores', 'assets/abstract-glass-pastel.jpg', '#e0f7fa', '#fce4ec'],
      ['Business & Ads', 'Business & Ads', 'assets/abstract-emerald-chrome.jpg', '#e8f5e9', '#fff8e1']
    ];
    const catMarqueeTrack = document.getElementById('catMarqueeTrack');
    catMarqueeTrack.innerHTML = [...CAT_STACKS, ...CAT_STACKS].map(([cat, label, img, c1, c2]) => `
      <a href="#galleryGrid" class="cat-stack-card" onclick="navFilterCat('${{cat.replace(/&/g, '&amp;')}}', event)">
        <div class="cat-stack-box">
          <div class="cat-stack-l2" style="background:${{c2}};"></div>
          <div class="cat-stack-l1" style="background:${{c1}};"></div>
          <img class="cat-stack-img" src="${{img}}" alt="${{label}}" loading="lazy" />
        </div>
        <span class="cat-stack-label">${{label}}</span>
      </a>
    `).join('');

    let marqueeHover = false;
    catMarqueeTrack.addEventListener('mouseenter', () => {{ marqueeHover = true; }});
    catMarqueeTrack.addEventListener('mouseleave', () => {{ marqueeHover = false; }});

    // Back-to-Top on Scroll
    const backTopBtn = document.getElementById('backTopBtn');
    backTopBtn.addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));
    function updateScrollUI() {{
      const y = window.scrollY || window.pageYOffset;
      backTopBtn.classList.toggle('visible', y > 460 && !modal.classList.contains('open'));
    }}
    window.addEventListener('scroll', updateScrollUI, {{ passive: true }});

    // Render Featured 12 strictly distinct Architectures horizontal scroll line (duplicated for seamless leftward loop)
    const featuredLayouts = [
      'bento-engineer', 'ai-agent-studio', 'commerce-flagship', 'fintech-vault',
      'awwwards-editorial', 'gaming-esports', 'hospitality-editorial', 'saas-bento-aurora',
      'culinary-bistro', 'kinetic-studio', 'realestate-luxury', 'music-festival'
    ];
    const featuredList = featuredLayouts
      .map(lid => PORTFOLIOS.find(p => p.layoutId === lid))
      .filter(Boolean);
    featuredStrip.innerHTML = [...featuredList, ...featuredList].map(renderCard).join('');
    scaleIframes();
    featuredStrip.querySelectorAll('.shot-frame').forEach(el => stripObserver.observe(el));

    // Apply incoming filter query params when returning from section pages
    const urlParams = new URLSearchParams(window.location.search);
    const initCat = urlParams.get('cat');
    const initLayout = urlParams.get('layout');
    const initQuery = urlParams.get('q');
    if (initLayout) {{
      activeLayout = initLayout;
      layoutSelect.value = initLayout;
      const lChip = document.querySelector(`#categoryFilters .chip[data-layout-chip="${{initLayout}}"]`);
      if (lChip) {{
        activeCat = 'all';
        document.querySelectorAll('#categoryFilters .chip').forEach(b => b.classList.remove('active'));
        lChip.classList.add('active');
      }}
    }} else if (initCat) {{
      activeCat = initCat;
      document.querySelectorAll('#categoryFilters .chip').forEach(b => {{
        b.classList.toggle('active', b.dataset.cat === initCat);
      }});
    }}
    if (initQuery) {{
      searchTerm = initQuery;
      const searchBox = document.getElementById('searchInput');
      if (searchBox) searchBox.value = initQuery;
    }}
    applyFilters();
    syncLayoutLabel();
    hydrateStats();

    // Smooth slow leftward (<-) auto-scroll ONLY on the featured horizontal strip
    let stripHoverPaused = false;
    let manualPauseUntil = 0;
    let lastTs = 0;
    let carryX = 0;
    let marqueeCarryX = 0;
    const SPEED_PX_PER_SEC = 34;

    const origScrollEl = window.scrollEl;
    window.scrollEl = function(id, delta) {{
      if (id === 'featuredStrip') manualPauseUntil = performance.now() + 1800;
      origScrollEl(id, delta);
    }};

    featuredStrip.addEventListener('mouseenter', () => {{ stripHoverPaused = true; }});
    featuredStrip.addEventListener('mouseleave', () => {{ stripHoverPaused = false; }});
    featuredStrip.addEventListener('wheel', () => {{ manualPauseUntil = performance.now() + 2400; }}, {{ passive: true }});
    featuredStrip.addEventListener('touchstart', () => {{ manualPauseUntil = performance.now() + 2800; }}, {{ passive: true }});

    function autoTick(ts) {{
      if (!lastTs) lastTs = ts;
      const dt = Math.min(0.05, (ts - lastTs) / 1000);
      lastTs = ts;

      const modalOpen = modal.classList.contains('open');
      if (!modalOpen) {{
        if (!stripHoverPaused && ts >= manualPauseUntil) {{
          const half = featuredStrip.scrollWidth / 2;
          if (half > featuredStrip.clientWidth) {{
            carryX += SPEED_PX_PER_SEC * dt;
            if (carryX >= 1) {{
              const dx = Math.floor(carryX);
              carryX -= dx;
              featuredStrip.scrollLeft += dx;
              if (featuredStrip.scrollLeft >= half) {{
                featuredStrip.scrollLeft -= half;
              }}
            }}
          }}
        }}
        if (!marqueeHover) {{
          const mHalf = catMarqueeTrack.scrollWidth / 2;
          if (mHalf > catMarqueeTrack.clientWidth) {{
            marqueeCarryX += 26 * dt;
            if (marqueeCarryX >= 1) {{
              const mdx = Math.floor(marqueeCarryX);
              marqueeCarryX -= mdx;
              catMarqueeTrack.scrollLeft += mdx;
              if (catMarqueeTrack.scrollLeft >= mHalf) catMarqueeTrack.scrollLeft -= mHalf;
            }}
          }}
        }}
      }}
      requestAnimationFrame(autoTick);
    }}
    requestAnimationFrame(autoTick);
  </script>

  <script type="module">
    import {{ initializeApp }} from "https://www.gstatic.com/firebasejs/13.5.1/firebase-app.js";
    import {{ getAnalytics }} from "https://www.gstatic.com/firebasejs/13.5.1/firebase-analytics.js";
    import {{
      getAuth,
      onAuthStateChanged,
      createUserWithEmailAndPassword,
      signInWithEmailAndPassword,
      updateProfile,
      sendEmailVerification,
      sendPasswordResetEmail,
      signInWithPopup,
      GoogleAuthProvider,
      signOut,
      reload
    }} from "https://www.gstatic.com/firebasejs/13.5.1/firebase-auth.js";

    let auth = null;
    let googleProvider = null;

    const fbInitPromise = (async () => {{
      const res = await fetch('/api/firebase-config', {{ cache: 'no-store' }});
      if (!res.ok) {{
        throw new Error('Authentication service is not configured yet.');
      }}
      const firebaseConfig = await res.json();
      if (!firebaseConfig || !firebaseConfig.apiKey) {{
        throw new Error('Firebase configuration is missing.');
      }}
      const app = initializeApp(firebaseConfig);
      try {{ getAnalytics(app); }} catch (_) {{}}
      auth = getAuth(app);
      googleProvider = new GoogleAuthProvider();
        return auth;
    }})();

    fbInitPromise.catch((err) => {{
      console.warn('Firebase init skipped:', err && err.message ? err.message : err);
    }});

    async function ensureFirebase() {{
      return await fbInitPromise;
    }}

    function friendlyFbError(err) {{
      const code = (err && err.code) || '';
      const map = {{
        'auth/email-already-in-use': 'An account already exists with this email. Please log in instead.',
        'auth/invalid-email': 'Please enter a valid email address.',
        'auth/weak-password': 'Password must be at least 6 characters.',
        'auth/invalid-credential': 'Incorrect email or password.',
        'auth/wrong-password': 'Incorrect password.',
        'auth/user-not-found': 'No account found with that email.',
        'auth/too-many-requests': 'Too many attempts. Please wait a moment and try again.',
        'auth/popup-closed-by-user': 'Google sign-in popup was closed.',
        'auth/unauthorized-domain': 'This domain must be added in Firebase Console → Authentication → Authorized domains.',
        'auth/operation-not-allowed': 'This sign-in method is not enabled yet in Firebase Console.',
      }};
      return new Error(map[code] || (err && err.message) || 'Authentication failed.');
    }}

    window.FB_AUTH_API = {{
      async signup(name, email, password) {{
        await ensureFirebase();
        try {{
          const cred = await createUserWithEmailAndPassword(auth, email, password);
          if (name) await updateProfile(cred.user, {{ displayName: name }});
          await sendEmailVerification(cred.user);
          return cred.user;
        }} catch (err) {{
          throw friendlyFbError(err);
        }}
      }},
      async login(email, password) {{
        await ensureFirebase();
        try {{
          const cred = await signInWithEmailAndPassword(auth, email, password);
          if (!cred.user.emailVerified) {{
            try {{ await sendEmailVerification(cred.user); }} catch (_) {{}}
          }}
          return cred.user;
        }} catch (err) {{
          throw friendlyFbError(err);
        }}
      }},
      async googleLogin() {{
        await ensureFirebase();
        try {{
          const cred = await signInWithPopup(auth, googleProvider);
          return cred.user;
        }} catch (err) {{
          throw friendlyFbError(err);
        }}
      }},
      async checkVerified() {{
        await ensureFirebase();
        if (!auth.currentUser) return null;
        await reload(auth.currentUser);
        return auth.currentUser;
      }},
      async resendVerify() {{
        await ensureFirebase();
        if (!auth.currentUser) throw new Error('No signed-in user.');
        try {{
          await sendEmailVerification(auth.currentUser);
        }} catch (err) {{
          throw friendlyFbError(err);
        }}
      }},
      async resetPassword(email) {{
        await ensureFirebase();
        try {{
          await sendPasswordResetEmail(auth, email);
        }} catch (err) {{
          throw friendlyFbError(err);
        }}
      }},
      async logout() {{
        await ensureFirebase();
        await signOut(auth);
      }}
    }};

    onAuthStateChanged(auth, (user) => {{
      if (window.onFirebaseUserChanged) window.onFirebaseUserChanged(user);
    }});
  </script>
</body>
</html>
"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_doc)
    section_files = build_section_pages(base_dir, portfolios)
    print(f"Rebuilt Dribbble-style Gallerielle gallery -> {out_path} (+ {len(section_files)} section pages)")


if __name__ == "__main__":
    main()
