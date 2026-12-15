import os
from urllib.parse import quote


CONTACT_EMAIL = "tejasdhakate62@gmail.com"
INSTAGRAM_URL = "https://www.instagram.com/root.tejas/"
PINTEREST_URL = "https://pin.it/7wGmfhyP8"
GITHUB_URL = "https://github.com/tejasdhakate/Gallerielle"
ISSUES_URL = "https://github.com/tejasdhakate/Gallerielle/issues"

X_SHARE_URL = (
    "https://x.com/intent/tweet?"
    "text=Explore%20curated%20website%20templates%20on%20Gallerielle&"
    "url=https%3A%2F%2Fgallerielle.vercel.app%2F"
)
FB_SHARE_URL = (
    "https://www.facebook.com/sharer/sharer.php?"
    "u=https%3A%2F%2Fgallerielle.vercel.app%2F"
)


def cat_link(cat: str) -> str:
    return f"../index.html?cat={quote(cat)}#galleryGrid"


def layout_link(layout_id: str) -> str:
    return f"../index.html?layout={quote(layout_id)}#galleryGrid"


def search_link(q: str) -> str:
    return f"../index.html?q={quote(q)}#galleryGrid"


def render_page(
    slug: str,
    page_title: str,
    eyebrow: str,
    heading: str,
    lead: str,
    body_html: str,
) -> str:
    top_nav = [
        ("for-designers", "For designers"),
        ("hire-talent", "Hire talent"),
        ("inspiration", "Inspiration"),
        ("advertising", "Advertising"),
        ("blog", "Blog"),
        ("about", "About"),
        ("support", "Support"),
    ]
    nav_links_html = "\n        ".join(
        f'<a href="{s}.html" class="{"active" if s == slug else ""}">{label}</a>'
        for s, label in top_nav
    )
    footer_bottom_left = [
        ("terms", "Terms"),
        ("privacy", "Privacy"),
        ("cookies", "Cookies"),
    ]
    footer_bottom_right = [
        ("jobs", "Jobs"),
        ("tags", "Tags"),
        ("places", "Places"),
        ("resources", "Resources"),
    ]
    left_links = "\n        ".join(
        f'<a href="{s}.html" class="{"active" if s == slug else ""}">{label}</a>'
        for s, label in footer_bottom_left
    )
    right_links = "\n        ".join(
        f'<a href="{s}.html" class="{"active" if s == slug else ""}">{label}</a>'
        for s, label in footer_bottom_right
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{page_title} — Gallerielle</title>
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
      --font-fancy: 'Fraunces', Georgia, serif;
      --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }}
    body.dark {{
      --bg: #0f0f13;
      --surface: #18181f;
      --surface2: #22222c;
      --text: #f5f5f7;
      --muted: #a1a1b0;
      --border: #2c2c38;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      font-family: var(--font-sans);
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      transition: background 0.25s, color 0.25s;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }}
    .navbar {{
      position: sticky; top: 0; z-index: 40;
      background: color-mix(in srgb, var(--bg) 92%, transparent);
      backdrop-filter: blur(16px);
      border-bottom: 1px solid var(--border);
    }}
    .navbar-inner {{
      max-width: 1180px; margin: 0 auto; padding: 14px 28px;
      display: flex; align-items: center; justify-content: space-between; gap: 16px;
    }}
    .brand {{
      display: flex; align-items: baseline; text-decoration: none; color: inherit;
    }}
    .brand-title {{
      font-family: var(--font-fancy); font-size: 1.75rem; font-weight: 700;
      letter-spacing: -0.03em; line-height: 1;
    }}
    .brand-title em {{ font-style: italic; font-weight: 500; color: var(--accent); }}
    .nav-right {{ display: flex; align-items: center; gap: 10px; }}
    .pill-btn {{
      display: inline-flex; align-items: center; gap: 6px;
      background: var(--surface2); color: var(--text); border: 1px solid var(--border);
      padding: 8px 15px; border-radius: 999px; font-family: var(--font-sans);
      font-size: 0.82rem; font-weight: 600; cursor: pointer; text-decoration: none;
      transition: border-color 0.15s, color 0.15s, background 0.15s;
    }}
    .pill-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
    .pill-btn.primary {{
      background: var(--accent); color: #fff; border-color: var(--accent);
    }}
    .pill-btn.primary:hover {{ opacity: 0.92; color: #fff; }}

    main {{
      flex: 1; max-width: 1180px; width: 100%; margin: 0 auto; padding: 48px 28px 64px;
    }}
    .hero-eyebrow {{
      font-family: var(--font-mono); font-size: 0.75rem; font-weight: 600;
      text-transform: uppercase; letter-spacing: 0.08em; color: var(--accent);
      margin-bottom: 10px;
    }}
    h1 {{
      font-family: var(--font-fancy); font-size: clamp(2rem, 4vw, 3rem);
      font-weight: 700; letter-spacing: -0.03em; line-height: 1.08; max-width: 780px;
    }}
    .lead {{
      margin-top: 14px; font-size: 1.02rem; color: var(--muted); max-width: 720px;
    }}
    .section-body {{ margin-top: 34px; display: flex; flex-direction: column; gap: 22px; }}
    .grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }}
    @media (max-width: 860px) {{ .grid-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
    @media (max-width: 640px) {{
      .grid-2, .grid-3 {{ grid-template-columns: 1fr; }}
      .navbar-inner, main {{ padding-inline: 18px; }}
    }}
    .card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 18px;
      padding: 22px 24px; display: flex; flex-direction: column; gap: 10px;
    }}
    .card h2 {{
      font-family: var(--font-fancy); font-size: 1.25rem; font-weight: 700;
      letter-spacing: -0.02em; color: var(--text);
    }}
    .card h3 {{ font-size: 1rem; font-weight: 700; color: var(--text); }}
    .card p, .card li {{ font-size: 0.9rem; color: var(--muted); }}
    .card ul {{ padding-left: 18px; display: flex; flex-direction: column; gap: 6px; }}
    .card code {{
      font-family: var(--font-mono); font-size: 0.82rem; background: var(--surface2);
      padding: 2px 6px; border-radius: 6px; color: var(--text);
    }}
    .contact-banner {{
      background: var(--surface2); border: 1px solid var(--border); border-radius: 18px;
      padding: 22px 24px; display: flex; align-items: center; justify-content: space-between;
      gap: 18px; flex-wrap: wrap;
    }}
    .email-display {{
      font-family: var(--font-mono); font-size: 1.05rem; font-weight: 600;
      color: var(--text); user-select: all; margin-top: 2px;
    }}
    .actions {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 6px; }}
    .article-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 18px;
      padding: 26px 28px; display: flex; flex-direction: column; gap: 10px;
    }}
    .article-tag {{
      font-family: var(--font-mono); font-size: 0.72rem; font-weight: 600;
      text-transform: uppercase; letter-spacing: 0.06em; color: var(--accent);
    }}

    .site-footer {{
      max-width: 1180px; width: 100%; margin: 0 auto; padding: 38px 28px 36px;
      border-top: 1px solid var(--border);
      display: flex; flex-direction: column; gap: 28px;
    }}
    .footer-top {{
      display: flex; align-items: center; justify-content: space-between; gap: 20px; flex-wrap: wrap;
    }}
    .footer-brand {{
      font-family: var(--font-fancy); font-style: italic; font-weight: 700;
      font-size: 1.55rem; letter-spacing: -0.03em; color: var(--text); text-decoration: none;
    }}
    .footer-links {{
      display: flex; align-items: center; gap: 22px; flex-wrap: wrap;
      font-size: 0.88rem; font-weight: 600; color: var(--text);
    }}
    .footer-links a {{ text-decoration: none; color: inherit; transition: color 0.15s; }}
    .footer-links a:hover, .footer-links a.active {{ color: var(--accent); }}
    .footer-social {{ display: flex; align-items: center; gap: 16px; color: var(--text); }}
    .footer-social a {{ color: inherit; display: inline-flex; transition: opacity 0.15s; }}
    .footer-social a:hover {{ opacity: 0.65; }}
    .footer-bottom {{
      display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;
      font-size: 0.83rem; color: var(--muted);
    }}
    .footer-bottom-group {{ display: flex; align-items: center; gap: 18px; flex-wrap: wrap; }}
    .footer-bottom a {{ color: inherit; text-decoration: none; transition: color 0.15s; }}
    .footer-bottom a:hover, .footer-bottom a.active {{ color: var(--text); font-weight: 600; }}
    @media (max-width: 640px) {{ .site-footer {{ padding: 32px 18px; }} .footer-links {{ gap: 14px; }} }}
  </style>
</head>
<body>
  <header class="navbar">
    <div class="navbar-inner">
      <a href="../index.html" class="brand" aria-label="Gallerielle Home">
        <span class="brand-title">Galler<em>ielle</em></span>
      </a>
      <div class="nav-right">
        <a href="../index.html" class="pill-btn">← Back to Gallery</a>
        <button id="themeToggle" class="pill-btn" type="button">🌙 Dark</button>
      </div>
    </div>
  </header>

  <main>
    <div class="hero-eyebrow">{eyebrow}</div>
    <h1>{heading}</h1>
    <p class="lead">{lead}</p>
    <div class="section-body">
      {body_html}
    </div>
  </main>

  <footer class="site-footer">
    <div class="footer-top">
      <a href="../index.html" class="footer-brand">Galler<em style="color:var(--accent);">ielle</em></a>
      <nav class="footer-links" aria-label="Footer navigation">
        {nav_links_html}
      </nav>
      <div class="footer-social" aria-label="Social links">
        <a href="{X_SHARE_URL}" target="_blank" rel="noopener noreferrer" aria-label="Share on X"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg></a>
        <a href="{FB_SHARE_URL}" target="_blank" rel="noopener noreferrer" aria-label="Share on Facebook"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M22 12c0-5.523-4.477-10-10-10S2 6.477 2 12c0 4.991 3.657 9.128 8.438 9.878v-6.987h-2.54V12h2.54V9.797c0-2.506 1.492-3.89 3.777-3.89 1.094 0 2.238.195 2.238.195v2.46h-1.26c-1.243 0-1.63.771-1.63 1.562V12h2.773l-.443 2.89h-2.33v6.988C18.343 21.128 22 16.991 22 12z"/></svg></a>
        <a href="{INSTAGRAM_URL}" target="_blank" rel="noopener noreferrer" aria-label="Instagram @root.tejas"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
        <a href="{PINTEREST_URL}" target="_blank" rel="noopener noreferrer" aria-label="Pinterest"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.477 2 2 6.477 2 12c0 4.237 2.636 7.855 6.356 9.312-.088-.791-.167-2.005.035-2.868.181-.78 1.172-4.97 1.172-4.97s-.299-.6-.299-1.486c0-1.39.806-2.428 1.81-2.428.852 0 1.264.64 1.264 1.408 0 .858-.546 2.14-.828 3.33-.236.995.5 1.807 1.48 1.807 1.778 0 3.144-1.874 3.144-4.58 0-2.393-1.72-4.068-4.176-4.068-2.845 0-4.516 2.135-4.516 4.34 0 .859.331 1.781.745 2.281a.3.3 0 0 1 .069.288l-.278 1.133c-.044.183-.145.223-.335.134-1.249-.581-2.03-2.407-2.03-3.874 0-3.154 2.292-6.052 6.608-6.052 3.469 0 6.165 2.473 6.165 5.776 0 3.447-2.173 6.22-5.19 6.22-1.013 0-1.965-.525-2.291-1.148l-.623 2.378c-.226.869-.835 1.958-1.244 2.621.937.29 1.931.446 2.962.446 5.523 0 10-4.477 10-10S17.523 2 12 2z"/></svg></a>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-bottom-group">
        <span>© 2026 Gallerielle</span>
        {left_links}
      </div>
      <div class="footer-bottom-group">
        {right_links}
      </div>
    </div>
  </footer>

  <script>
    const themeBtn = document.getElementById('themeToggle');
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
    window.copyEmailAddress = async function(btn) {{
      const email = '{CONTACT_EMAIL}';
      try {{
        await navigator.clipboard.writeText(email);
      }} catch (_) {{
        const ta = document.createElement('textarea');
        ta.value = email;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }}
      if (btn) {{
        const orig = btn.textContent;
        btn.textContent = '✓ Copied';
        setTimeout(() => {{ btn.textContent = orig; }}, 1800);
      }}
    }};
  </script>
</body>
</html>
"""


def build_section_pages(base_dir: str, portfolios: list) -> list:
    pages_dir = os.path.join(base_dir, "pages")
    os.makedirs(pages_dir, exist_ok=True)

    cities = sorted({p["city"] for p in portfolios if p.get("city")})
    categories = [
        "FinTech & AI",
        "Real Estate",
        "Health & Edu",
        "Gaming & Music",
        "Culinary & Impact",
        "Business & Ads",
        "Shopping & Store",
        "Development",
        "UI/UX & Product",
        "Branding & Agency",
        "SaaS & Startup",
        "Visual & 3D",
    ]
    architectures = sorted(
        {(p["layoutId"], p["layoutName"]) for p in portfolios},
        key=lambda item: item[1],
    )

    pages = [
        (
            "for-designers",
            "For Designers",
            "For Designers",
            "Design Systems Ready to Inspect & Ship",
            "Explore standalone portfolio and agency templates crafted for UI/UX designers, art directors, and visual studios.",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Responsive Breakpoint Previews</h2>
                <p>Inspect Desktop (1280px), Tablet (820px), and Mobile (400px) layouts directly in the gallery modal before downloading any file.</p>
              </div>
              <div class="card">
                <h2>Clean Editable Tokens</h2>
                <p>Each downloaded <code>.zip</code> ships with clean CSS custom properties for background, surface, accent, display serif, and body fonts.</p>
              </div>
              <div class="card">
                <h2>Art-Directed Photography</h2>
                <p>Every template packages its referenced hero and portrait media inside a local <code>assets/</code> folder so nothing breaks offline.</p>
              </div>
              <div class="card">
                <h2>Zero Build Step Required</h2>
                <p>Open <code>index.html</code> in any browser or push straight to static hosting without package managers or bundlers.</p>
              </div>
            </div>
            <div class="card">
              <h3>Jump Into Designer Tracks</h3>
              <div class="actions">
                <a class="pill-btn primary" href="{cat_link('UI/UX & Product')}">UI/UX &amp; Product →</a>
                <a class="pill-btn" href="{cat_link('Branding & Agency')}">Branding &amp; Agency</a>
                <a class="pill-btn" href="{cat_link('Visual & 3D')}">Visual &amp; Other</a>
                <a class="pill-btn" href="{layout_link('awwwards-editorial')}">Editorial Showcase</a>
              </div>
            </div>
            """,
        ),
        (
            "hire-talent",
            "Hire Talent",
            "Hire Talent",
            "Custom Portfolio & Frontend Engineering",
            "Need a tailored portfolio website, SaaS launch page, or interactive showcase built specifically for your brand or team?",
            f"""
            <div class="contact-banner">
              <div>
                <div style="font-size:0.78rem;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:0.05em;">Direct Project Inquiry Email</div>
                <div class="email-display">{CONTACT_EMAIL}</div>
              </div>
              <div class="actions" style="margin-top:0;">
                <button type="button" class="pill-btn" onclick="copyEmailAddress(this)">Copy Email</button>
                <a class="pill-btn primary" href="mailto:{CONTACT_EMAIL}?subject=Hire%20Inquiry%20-%20Custom%20Website%20on%20Gallerielle">Send Inquiry ↗</a>
              </div>
            </div>
            <div class="grid-3">
              <div class="card">
                <h3>Custom Personal Portfolios</h3>
                <p>Bespoke case-study layouts, project filtering, resume highlights, and custom color systems tailored to your discipline.</p>
              </div>
              <div class="card">
                <h3>Startup &amp; Product Landing Pages</h3>
                <p>Conversion-structured hero pages, Bento feature grids, responsive pricing blocks, and fast static deployments.</p>
              </div>
              <div class="card">
                <h3>Direct Collaboration</h3>
                <p>Maintained by <strong>Tejas Dhakate</strong>. Share your preferred Gallerielle template style and goals via email or Instagram DM.</p>
              </div>
            </div>
            <div class="card">
              <h3>Browse Builder &amp; Engineering Showcases</h3>
              <div class="actions">
                <a class="pill-btn primary" href="{cat_link('Development')}">Developer Profiles →</a>
                <a class="pill-btn" href="{cat_link('FinTech & AI')}">FinTech &amp; AI</a>
                <a class="pill-btn" href="{cat_link('SaaS & Startup')}">SaaS &amp; Startup</a>
              </div>
            </div>
            """,
        ),
        (
            "inspiration",
            "Inspiration",
            "Inspiration",
            "Visual Architectures & Layout Styles",
            "Compare layout philosophies across editorial monographs, Swiss brutalist grids, developer terminals, and luxury product showcases.",
            f"""
            <div class="actions">
              <a class="pill-btn primary" href="../index.html#featuredStrip">Jump to Live Horizontal Showcase →</a>
              <a class="pill-btn" href="../index.html#galleryGrid">Browse All Templates</a>
            </div>
            <div class="grid-3">
              <div class="card">
                <h3>Editorial &amp; Monograph</h3>
                <p>High-contrast serif headlines, asymmetric whitespace, and magazine pacing for creative directors and studios.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('architectural-monograph')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Developer Terminal OS</h3>
                <p>Monospace status bars, system architecture diagrams, and dark-mode consoles engineered for technical builders.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('dev-terminal-os')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>SaaS Bento Aurora</h3>
                <p>Soft ambient gradients, modular bento metrics, and crisp product mockups for software teams.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('saas-bento-aurora')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Luxury Real Estate</h3>
                <p>Property storytelling with gallery grids, neighborhood highlights, and private viewing inquiry layouts.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('realestate-luxury')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Esports &amp; Gaming HUD</h3>
                <p>Bold neon-accented UI cards, tournament stats, and high-energy typography built for gaming brands.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('gaming-esports')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Swiss Brutalist</h3>
                <p>Strict hairline rules, oversized grotesk numbers, and disciplined grid discipline with zero clutter.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('swiss-brutalist')}">Explore Style →</a></div>
              </div>
            </div>
            """,
        ),
        (
            "advertising",
            "Advertising",
            "Advertising & Commerce",
            "Business Ads, Launch Campaigns & Storefronts",
            "Dedicated promotional templates structured around crisp value propositions, visual proof, and direct purchase calls to action.",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Campaign &amp; Ad Hero Layouts</h2>
                <p>Focused above-the-fold offers paired with ROAS metric badges, social proof bands, and clear primary action buttons.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('Business & Ads')}">Business &amp; Ads →</a>
                  <a class="pill-btn" href="{layout_link('ad-campaign-hero')}">Ad Campaign</a>
                  <a class="pill-btn" href="{layout_link('brand-launch-ads')}">Brand Launch Ads</a>
                </div>
              </div>
              <div class="card">
                <h2>Shopping &amp; Flagship Stores</h2>
                <p>Clean product collections, editorial lookbooks, pricing cards, and storefront grids ready for brand merchandise or digital goods.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('Shopping & Store')}">Shopping &amp; Store →</a>
                  <a class="pill-btn" href="{layout_link('commerce-flagship')}">Commerce Flagship</a>
                  <a class="pill-btn" href="{layout_link('commerce-editorial')}">Commerce Editorial</a>
                </div>
              </div>
            </div>
            <div class="contact-banner">
              <div>
                <div style="font-size:0.78rem;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:0.05em;">Featured Placements &amp; Brand Sponsorships</div>
                <div class="email-display">{CONTACT_EMAIL}</div>
              </div>
              <div class="actions" style="margin-top:0;">
                <a class="pill-btn primary" href="mailto:{CONTACT_EMAIL}?subject=Advertising%20%26%20Sponsorship%20-%20Gallerielle">Discuss Advertising ↗</a>
              </div>
            </div>
            """,
        ),
        (
            "blog",
            "Blog",
            "Gallerielle Journal",
            "Practical Playbooks & Release Notes",
            "Field guides on deploying static website bundles, choosing the right layout system, and refining visual typography.",
            f"""
            <article class="article-card">
              <div class="article-tag">Deployment Guide</div>
              <h2>How to Publish Any Downloaded .zip Live in Under a Minute</h2>
              <p>Click <code>↓ .zip</code> on any template card to bundle <code>index.html</code>, its local <code>assets/</code> photos, and a <code>README.txt</code> guide. Extract the folder and drag it directly onto <strong>Netlify Drop</strong>, upload it to a GitHub repository connected to <strong>Vercel</strong>, or enable <strong>GitHub Pages</strong> — zero terminal build tools required.</p>
            </article>
            <article class="article-card">
              <div class="article-tag">Architecture Guide</div>
              <h2>Picking the Right Structure for Your Discipline</h2>
              <p>Engineers and system architects benefit from dense metadata and monospace blocks in <em>Dev Terminal OS</em> and <em>DevTools API</em>; founders and growth teams convert visitors faster with KPI bands in <em>SaaS Bento Aurora</em> and <em>Ad Campaign</em>; creative studios shine with full-bleed photography in <em>Editorial Monograph</em>.</p>
            </article>
            <article class="article-card">
              <div class="article-tag">Visual Craft</div>
              <h2>Balancing Light &amp; Dark Modes Without Losing Hierarchy</h2>
              <p>Every Gallerielle page keeps surface elevation steps subtle rather than harsh pure black or pure white. Pairing <em>Fraunces</em> display italics with <em>Plus Jakarta Sans</em> keeps body copy crisp across desktop monitors and mobile screens alike.</p>
            </article>
            """,
        ),
        (
            "about",
            "About",
            "About Gallerielle",
            "Curated Standalone Web Templates",
            "Gallerielle is an independent web design gallery crafted by Tejas Dhakate so designers, founders, and developers can preview and ship clean websites immediately.",
            f"""
            <div class="grid-3">
              <div class="card">
                <h3>Self-Contained Code</h3>
                <p>Every showcase is pure HTML, CSS, and vanilla JavaScript with zero third-party framework overhead or lock-in.</p>
              </div>
              <div class="card">
                <h3>In-Browser ZIP Packaging</h3>
                <p>Downloads are generated directly in your browser using a custom CRC32 PKZIP builder that rewrites asset paths cleanly.</p>
              </div>
              <div class="card">
                <h3>Curated Aesthetics</h3>
                <p>Designed around Dribbble-inspired presentation cards, horizontal live marquee inspiration, and instant responsive testing.</p>
              </div>
            </div>
            <div class="card">
              <h2>Maintainer &amp; Source Code</h2>
              <p>Created and maintained by <strong>Tejas Dhakate</strong>. Hosted on Vercel and tracked on GitHub.</p>
              <div class="actions">
                <a class="pill-btn primary" href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer">View GitHub Repository ↗</a>
                <a class="pill-btn" href="https://gallerielle.vercel.app/" target="_blank" rel="noopener noreferrer">Live Showcase ↗</a>
              </div>
            </div>
            """,
        ),
        (
            "support",
            "Support",
            "Support & Contact",
            "We Are Here to Help",
            "Reach out directly for support, broken preview reports, template customization questions, or download assistance.",
            f"""
            <div class="contact-banner">
              <div>
                <div style="font-size:0.78rem;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:0.05em;">Official Support Email ID</div>
                <div class="email-display">{CONTACT_EMAIL}</div>
              </div>
              <div class="actions" style="margin-top:0;">
                <button type="button" class="pill-btn" onclick="copyEmailAddress(this)">Copy Email</button>
                <a class="pill-btn primary" href="mailto:{CONTACT_EMAIL}?subject=Gallerielle%20Support%20Request">Email Support ↗</a>
              </div>
            </div>
            <div class="grid-2">
              <div class="card">
                <h3>Other Direct Channels</h3>
                <ul>
                  <li><strong>GitHub Issues:</strong> <a href="{ISSUES_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--accent);font-weight:600;">Report a bug or request a fix ↗</a></li>
                  <li><strong>Instagram:</strong> <a href="{INSTAGRAM_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--accent);font-weight:600;">@root.tejas ↗</a></li>
                  <li><strong>Pinterest:</strong> <a href="{PINTEREST_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--accent);font-weight:600;">Gallerielle Inspiration Board ↗</a></li>
                </ul>
              </div>
              <div class="card">
                <h3>Quick Troubleshooting</h3>
                <ul>
                  <li><strong>ZIP Download over file://</strong> — Always use <code>gallerielle.vercel.app</code> or a local HTTP server (<code>python -m http.server</code>) so browser security lets images bundle into the <code>.zip</code>.</li>
                  <li><strong>Inside Each .zip</strong> — You get <code>index.html</code>, localized <code>assets/</code> files, and <code>README.txt</code>.</li>
                  <li><strong>Reporting an Issue</strong> — Email <code>{CONTACT_EMAIL}</code> with the template name and a screenshot for a fast fix.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        (
            "terms",
            "Terms of Use",
            "Legal",
            "Terms of Use",
            "Simple, transparent usage guidelines for templates previewed and downloaded from Gallerielle.",
            """
            <div class="grid-2">
              <div class="card">
                <h3>Permitted Use</h3>
                <p>You are free to download, customize, edit text/colors/images, and deploy templates for personal portfolios, client projects, and commercial launches.</p>
              </div>
              <div class="card">
                <h3>Restrictions</h3>
                <p>Please do not bundle, mirror, or resell unmodified Gallerielle templates as a competing template directory or stock archive.</p>
              </div>
            </div>
            """,
        ),
        (
            "privacy",
            "Privacy Policy",
            "Legal",
            "Privacy Notice",
            "Gallerielle is built to respect your privacy with zero account registration and local in-browser ZIP packaging.",
            f"""
            <div class="grid-2">
              <div class="card">
                <h3>No Accounts or Tracking Forms</h3>
                <p>Browsing templates, filtering architectures, and generating <code>.zip</code> archives happen completely inside your browser without logins or databases.</p>
              </div>
              <div class="card">
                <h3>Web Analytics &amp; Email</h3>
                <p>Aggregate traffic metrics run via Vercel Web Analytics. Emails sent to <code>{CONTACT_EMAIL}</code> are used strictly to answer your request.</p>
              </div>
            </div>
            """,
        ),
        (
            "cookies",
            "Cookies & Storage",
            "Preferences",
            "Cookies & Local Storage",
            "Gallerielle uses minimal browser storage solely to remember your Light or Dark theme preference.",
            """
            <div class="card">
              <h3>Stored Browser Preference</h3>
              <p>Key: <code>gallerielle-theme</code> (values: <code>light</code> or <code>dark</code>). Zero third-party advertising cookies are set by Gallerielle.</p>
              <div class="actions">
                <button type="button" class="pill-btn primary" onclick="localStorage.removeItem('gallerielle-theme');document.body.classList.remove('dark');document.getElementById('themeToggle').textContent='🌙 Dark';this.textContent='✓ Theme Preference Cleared';">Clear Theme Preference</button>
              </div>
            </div>
            """,
        ),
        (
            "jobs",
            "Jobs & Roles",
            "Roles & Tracks",
            "Templates Organized by Career Track",
            "Jump directly into curated templates tailored to engineering, product design, studio leadership, and creative roles.",
            f"""
            <div class="grid-2">
              <div class="card">
                <h3>Software &amp; Systems Engineers</h3>
                <p>Highlight APIs, open-source tooling, benchmark telemetry, and engineering architecture.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('Development')}">Developer Profiles →</a>
                  <a class="pill-btn" href="{layout_link('devtools-console')}">DevTools API</a>
                  <a class="pill-btn" href="{layout_link('dev-system-arch')}">System Architecture</a>
                </div>
              </div>
              <div class="card">
                <h3>Product Designers &amp; Creative Leads</h3>
                <p>Present UX case studies, visual identity systems, and flagship digital campaigns.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('UI/UX & Product')}">UI/UX &amp; Product →</a>
                  <a class="pill-btn" href="{cat_link('Branding & Agency')}">Branding &amp; Agency</a>
                </div>
              </div>
            </div>
            """,
        ),
        (
            "tags",
            "Tags Directory",
            "Directory",
            "Browse by Industry & Architecture Tag",
            "Select any category or layout architecture tag below to filter the live gallery immediately.",
            f"""
            <div class="card">
              <h3>Categories</h3>
              <div class="actions">
                {"".join(f'<a class="pill-btn" href="{cat_link(c)}">{c.replace("&", "&amp;")}</a>' for c in categories)}
              </div>
            </div>
            <div class="card">
              <h3>Architectures</h3>
              <div class="actions">
                {"".join(f'<a class="pill-btn" href="{layout_link(lid)}">{lname}</a>' for lid, lname in architectures)}
              </div>
            </div>
            """,
        ),
        (
            "places",
            "Places",
            "Global Directory",
            "Studios & Cities Featured in Gallerielle",
            "Click any city below to filter the gallery by creator profiles and studios based there.",
            f"""
            <div class="card">
              <h3>Filter Gallery by City</h3>
              <div class="actions">
                {"".join(f'<a class="pill-btn" href="{search_link(city)}">{city}</a>' for city in cities)}
              </div>
            </div>
            """,
        ),
        (
            "resources",
            "Resources",
            "Developer Resources",
            "Hosting, Typography & Technical Stack",
            "Everything powering Gallerielle templates and the fastest ways to take your downloaded bundle online.",
            f"""
            <div class="grid-3">
              <div class="card">
                <h3>Vercel / Netlify Drop</h3>
                <p>Unzip your download and publish static HTML folders globally with free SSL in seconds.</p>
              </div>
              <div class="card">
                <h3>Typography Stack</h3>
                <p>Built on Google Fonts: <code>Fraunces</code>, <code>Plus Jakarta Sans</code>, and <code>JetBrains Mono</code>.</p>
              </div>
              <div class="card">
                <h3>Open Source Code</h3>
                <p>Explore the generator scripts and templates directly on GitHub.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer">GitHub Repo ↗</a>
                </div>
              </div>
            </div>
            """,
        ),
    ]

    written = []
    for slug, page_title, eyebrow, heading, lead, body_html in pages:
        out_file = os.path.join(pages_dir, f"{slug}.html")
        content = render_page(slug, page_title, eyebrow, heading, lead, body_html)
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(content)
        written.append(out_file)
    return written
