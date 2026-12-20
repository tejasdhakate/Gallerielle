import html

SCENE_POOL = [
    ("assets/project-fintech-phone.jpg", "assets/project-fintech-phone.jpg"),
    ("https://images.unsplash.com/photo-1556740738-b6a63e27c4df?auto=format&fit=crop&w=1000&q=80", "assets/project-fintech-phone.jpg"),
    ("assets/project-saas-laptop.jpg", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?auto=format&fit=crop&w=1000&q=80", "assets/project-saas-laptop.jpg"),
    ("assets/project-brand-brochure.jpg", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1572044162444-ad60f128bdea?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
    ("assets/editorial-terracotta-arch.jpg", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1591192536912-24ebd86c82d3?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("assets/editorial-brutalist-mono.jpg", "assets/editorial-brutalist-mono.jpg"),
    ("https://images.unsplash.com/photo-1633547136812-6c4baeebbeda?auto=format&fit=crop&w=1000&q=80", "assets/abstract-obsidian-3d.jpg"),
    ("assets/work-desk-dark.jpg", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1482062364825-616fd23b8fc1?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("assets/abstract-obsidian-3d.jpg", "assets/abstract-obsidian-3d.jpg"),
    ("https://images.unsplash.com/photo-1551434678-e076c223a692?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("assets/abstract-glass-pastel.jpg", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1604999565976-8913ad2ddb7c?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("assets/abstract-emerald-chrome.jpg", "assets/abstract-emerald-chrome.jpg"),
    ("https://images.unsplash.com/photo-1540206351-d6465b3ac5c1?auto=format&fit=crop&w=1000&q=80", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1622890806166-111d7f6c7c97?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1590523277543-a94d2e4eb00b?auto=format&fit=crop&w=1000&q=80", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1575424909138-46b05e5919ec?auto=format&fit=crop&w=1000&q=80", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1522071820081-009f0129c71c?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
]


def resolve_src(path: str, prefix: str = "../") -> str:
    if path.startswith("http"):
        return path
    return prefix + path


def img_tag(src: str, fallback: str, alt: str = "", cls: str = "", style: str = "", lazy: bool = True, prefix: str = "../") -> str:
    r_src = resolve_src(src, prefix)
    r_fb = resolve_src(fallback, prefix)
    attrs = [f'src="{html.escape(r_src)}"', f'alt="{html.escape(alt)}"']
    if r_src != r_fb:
        attrs.append(f'onerror="this.onerror=null;this.src=\'{html.escape(r_fb)}\'"')
    if cls:
        attrs.append(f'class="{cls}"')
    if style:
        attrs.append(f'style="{style}"')
    if lazy:
        attrs.append('loading="lazy"')
    return "<img " + " ".join(attrs) + " />"


def get_project_photo(proj: dict, p: dict) -> tuple:
    if proj.get("image"):
        return proj["image"], proj.get("imageFallback", "assets/project-saas-laptop.jpg")
    # Fallback pool only when no per-project unique image is assigned
    idx = (proj["visualSeed"] + p["index"] * 5) % len(SCENE_POOL)
    return SCENE_POOL[idx]


def render_project_visual(proj: dict, p: dict) -> str:
    title = html.escape(proj["title"])
    cat = html.escape(proj["category"])
    metric = html.escape(proj["metric"])
    year = html.escape(proj["year"])
    seed = proj["visualSeed"]
    src, fb = get_project_photo(proj, p)

    mode = (seed + p["index"]) % 5

    # Modes 0, 3, 4: High-res photography / 3D studio renders (distinct per project)
    if mode in (0, 3):
        return f'''<div class="vis-photo-wrap">
  {img_tag(src, fb, title, cls="vis-photo")}
  <span class="vis-corner">{metric}</span>
</div>'''

    if mode == 4:
        return f'''<div class="vis-split-photo">
  {img_tag(src, fb, title)}
  <div class="vis-split-badge">
    <small>{cat} / {year}</small>
    <strong>{metric}</strong>
  </div>
</div>'''

    # Mode 1: Developer Terminal / TypeScript Pipeline UI or SaaS Analytics Dashboard
    if mode == 1:
        if any(k in p["role"] for k in ("Engineer", "Developer", "Architect", "Technologist")):
            slug = proj["title"].lower().replace(" ", "-")
            return f'''<div class="vis-ui vis-terminal">
  <div class="vis-bar"><span></span><span></span><span></span><em>{html.escape(slug)}.ts</em></div>
  <pre class="vis-code"><code><span class="c-kw">import</span> {{ EdgeMesh }} <span class="c-kw">from</span> <span class="c-str">'@core/runtime'</span>;

<span class="c-kw">export const</span> <span class="c-fn">release</span> = <span class="c-kw">await</span> EdgeMesh.<span class="c-fn">ship</span>({{
  service: <span class="c-str">'{title}'</span>,
  region: <span class="c-str">'{html.escape(p["cityShort"].lower())}'</span>,
  impact: <span class="c-str">'{metric}'</span>
}});</code></pre>
  <div class="vis-telemetry"><span>TESTS PASSING · 0.4ms COLD</span><strong>{metric}</strong></div>
</div>'''
        bars = [42, 68, 54, 88, 66, 98, 82]
        bar_html = "".join(f'<i style="height:{b}%;"></i>' for b in bars)
        return f'''<div class="vis-ui vis-dash">
  <div class="vis-dash-top">
    <div><small>{cat} · {year}</small><strong>{title}</strong></div>
    <span class="vis-kpi">{metric}</span>
  </div>
  <div class="vis-chart">{bar_html}</div>
  <div class="vis-dash-foot">
    <span>Production Telemetry</span>
    <span>99.98% Uptime</span>
  </div>
</div>'''

    # Mode 2: Fintech / Product Card UI
    return f'''<div class="vis-ui vis-fintech">
  <div class="vis-ft-card">
    <div style="display:flex;justify-content:space-between;font-size:0.7rem;opacity:0.8;"><span>{cat}</span><span>{year}</span></div>
    <div style="font-size:1.35rem;font-weight:700;margin:12px 0 4px;">{title}</div>
    <div style="font-size:0.85rem;color:var(--accent2, #fbbf24);font-weight:700;">{metric}</div>
  </div>
  <div class="vis-ft-rows">
    <div><span>Architecture</span><strong>Verified</strong></div>
    <div><span>Release Status</span><strong>Production</strong></div>
  </div>
</div>'''


SHARED_VISUAL_CSS = """
.vis-photo-wrap, .vis-split-photo {
  position: relative; width: 100%; aspect-ratio: 16 / 10; overflow: hidden; background: #111;
}
.vis-photo, .vis-split-photo img {
  width: 100%; height: 100%; object-fit: cover; display: block;
  transition: transform 0.65s cubic-bezier(0.22, 1, 0.36, 1);
}
.vis-corner {
  position: absolute; top: 14px; right: 14px;
  background: rgba(10, 10, 12, 0.78); color: #fff; backdrop-filter: blur(8px);
  padding: 5px 11px; border-radius: 999px; font-size: 0.74rem; font-weight: 600;
  border: 1px solid rgba(255,255,255,0.16);
}
.vis-split-badge {
  position: absolute; bottom: 14px; left: 14px; right: 14px;
  background: rgba(12, 12, 16, 0.82); color: #fff; backdrop-filter: blur(12px);
  padding: 10px 14px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.14);
  display: flex; justify-content: space-between; align-items: center;
}
.vis-split-badge small { opacity: 0.75; font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.06em; }
.vis-split-badge strong { font-size: 0.84rem; color: var(--accent2, #fbbf24); }
.vis-ui {
  width: 100%; aspect-ratio: 16 / 10; padding: 18px 20px;
  display: flex; flex-direction: column; justify-content: space-between;
  font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
}
.vis-terminal { background: #0a0c10; color: #e2e8f0; }
.vis-bar { display: flex; align-items: center; gap: 6px; font-size: 0.72rem; color: #94a3b8; }
.vis-bar span { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
.vis-bar span:nth-child(1) { background: #ef4444; }
.vis-bar span:nth-child(2) { background: #f59e0b; }
.vis-bar span:nth-child(3) { background: #10b981; }
.vis-bar em { margin-left: 8px; font-style: normal; opacity: 0.85; }
.vis-code { font-size: 0.75rem; line-height: 1.55; overflow: hidden; white-space: pre-wrap; color: #cbd5e1; margin: 8px 0; }
.c-kw { color: #c084fc; } .c-fn { color: #38bdf8; } .c-str { color: #34d399; }
.vis-telemetry {
  display: flex; justify-content: space-between; align-items: center;
  padding-top: 10px; border-top: 1px solid rgba(255,255,255,0.08); font-size: 0.72rem; color: #94a3b8;
}
.vis-telemetry strong { color: #34d399; }
.vis-dash {
  background: linear-gradient(145deg, color-mix(in srgb, var(--accent) 13%, var(--surface2)), var(--surface));
  color: var(--text);
}
.vis-dash-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
.vis-dash-top small { display: block; font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); }
.vis-dash-top strong { font-size: 1rem; font-family: var(--font-display); }
.vis-kpi { font-size: 0.75rem; font-weight: 700; padding: 4px 10px; border-radius: 999px; background: var(--accent); color: #fff; }
.vis-chart { display: flex; align-items: flex-end; gap: 8px; height: 96px; padding: 12px 0 4px; }
.vis-chart i { flex: 1; border-radius: 6px 6px 2px 2px; background: color-mix(in srgb, var(--accent) 42%, transparent); display: block; }
.vis-chart i:nth-child(6) { background: var(--accent); }
.vis-dash-foot { display: flex; justify-content: space-between; font-size: 0.72rem; color: var(--muted); border-top: 1px solid var(--border); padding-top: 8px; }
.vis-fintech { background: var(--surface2); color: var(--text); font-family: var(--font-body); }
.vis-ft-card {
  background: linear-gradient(135deg, #111827, #1f2937); color: #fff;
  padding: 16px 18px; border-radius: 14px; box-shadow: 0 10px 24px rgba(0,0,0,0.18);
}
.vis-ft-rows { display: flex; justify-content: space-between; font-size: 0.74rem; padding-top: 8px; }
.vis-ft-rows span { display: block; color: var(--muted); }
"""
