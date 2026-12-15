import html
import os
from urllib.parse import quote


CONTACT_EMAIL = "tejasdhakate62@gmail.com"
INSTAGRAM_URL = "https://www.instagram.com/root.tejas/"
PINTEREST_URL = "https://pin.it/7wGmfhyP8"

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
    extra_js: str = "",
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
    header_mini_nav = "\n        ".join(
        f'<a href="{s}.html" class="hdr-link {"active" if s == slug else ""}">{label}</a>'
        for s, label in [
            ("for-designers", "For Designers"),
            ("hire-talent", "Hire Talent"),
            ("blog", "Blog"),
            ("support", "Support"),
        ]
    )
    footer_bottom_left = [
        ("terms", "Terms"),
        ("privacy", "Privacy"),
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
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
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
      line-height: 1.65;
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
    .nav-left {{ display: flex; align-items: center; gap: 24px; min-width: 0; }}
    .brand {{
      display: flex; align-items: baseline; text-decoration: none; color: inherit; flex-shrink: 0;
    }}
    .brand-title {{
      font-family: var(--font-fancy); font-size: 1.75rem; font-weight: 700;
      letter-spacing: -0.03em; line-height: 1;
    }}
    .brand-title em {{ font-style: italic; font-weight: 500; color: var(--accent); }}
    .hdr-links {{ display: flex; align-items: center; gap: 16px; }}
    .hdr-link {{
      text-decoration: none; font-size: 0.86rem; font-weight: 600; color: var(--muted);
      transition: color 0.15s; white-space: nowrap;
    }}
    .hdr-link:hover, .hdr-link.active {{ color: var(--text); }}
    @media (max-width: 820px) {{ .hdr-links {{ display: none; }} }}

    .nav-right {{ display: flex; align-items: center; gap: 10px; flex-shrink: 0; }}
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
    .pill-btn.active {{
      background: var(--text); color: var(--bg); border-color: var(--text);
    }}

    main {{
      flex: 1; max-width: 1180px; width: 100%; margin: 0 auto; padding: 44px 28px 68px;
    }}
    .hero-eyebrow {{
      font-size: 0.76rem; font-weight: 700;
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
    .section-body {{ margin-top: 34px; display: flex; flex-direction: column; gap: 24px; }}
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

    .step-num {{
      font-size: 0.74rem; font-weight: 700;
      color: var(--accent); letter-spacing: 0.06em; text-transform: uppercase;
    }}
    .contact-banner {{
      background: var(--surface2); border: 1px solid var(--border); border-radius: 18px;
      padding: 22px 24px; display: flex; align-items: center; justify-content: space-between;
      gap: 18px; flex-wrap: wrap;
    }}
    .email-display {{
      font-size: 1.06rem; font-weight: 700;
      color: var(--text); user-select: all; margin-top: 2px;
    }}
    .actions {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 6px; }}

    .builder-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 20px;
      padding: 26px 28px; display: flex; flex-direction: column; gap: 16px;
    }}
    .field-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
    @media (max-width: 640px) {{ .field-grid {{ grid-template-columns: 1fr; }} .builder-card {{ padding: 20px 18px; }} }}
    .field-label {{
      display: block; font-size: 0.78rem; font-weight: 700; color: var(--text);
      margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.04em;
    }}
    .field-input, .field-select, .field-textarea {{
      width: 100%; background: var(--bg); color: var(--text);
      border: 1px solid var(--border); border-radius: 12px; padding: 10px 14px;
      font-family: var(--font-sans); font-size: 0.88rem; outline: none;
      transition: border-color 0.15s;
    }}
    .field-input:focus, .field-select:focus, .field-textarea:focus {{ border-color: var(--accent); }}
    .field-textarea {{ min-height: 92px; resize: vertical; line-height: 1.5; }}
    .brief-preview {{
      background: var(--surface2); border: 1px solid var(--border); border-radius: 12px;
      padding: 14px 16px; font-size: 0.86rem;
      color: var(--text); white-space: pre-wrap; line-height: 1.6;
    }}

    /* Editorial Story / Blog Feed */
    .story-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }}
    @media (max-width: 780px) {{ .story-grid {{ grid-template-columns: 1fr; }} }}
    .story-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 20px;
      overflow: hidden; display: flex; flex-direction: column;
      transition: transform 0.2s ease, border-color 0.2s ease;
    }}
    .story-card:hover {{ transform: translateY(-2px); border-color: color-mix(in srgb, var(--accent) 45%, var(--border)); }}
    .story-cover {{
      width: 100%; height: 210px; object-fit: cover; display: block;
    }}
    .story-content {{ padding: 22px 24px 24px; display: flex; flex-direction: column; gap: 10px; flex: 1; }}
    .story-meta {{
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--accent);
    }}
    .story-read {{ color: var(--muted); font-weight: 600; }}
    .story-card h2 {{
      font-family: var(--font-fancy); font-size: 1.32rem; font-weight: 700;
      letter-spacing: -0.02em; line-height: 1.2; color: var(--text);
    }}
    .story-card p {{ font-size: 0.9rem; color: var(--muted); line-height: 1.6; }}

    .faq-list {{ display: flex; flex-direction: column; gap: 10px; }}
    .faq-item {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
      padding: 15px 18px; transition: border-color 0.15s;
    }}
    .faq-item[open] {{ border-color: color-mix(in srgb, var(--accent) 45%, var(--border)); }}
    .faq-item summary {{
      cursor: pointer; font-weight: 700; font-size: 0.94rem; color: var(--text);
      list-style: none; display: flex; align-items: center; justify-content: space-between; gap: 12px;
    }}
    .faq-item summary::after {{ content: '+'; font-size: 1.15rem; color: var(--muted); }}
    .faq-item[open] summary::after {{ content: '−'; color: var(--accent); }}
    .faq-item p, .faq-item .faq-body {{
      margin-top: 10px; font-size: 0.9rem; color: var(--muted); line-height: 1.6;
    }}
    .article-tag {{
      font-size: 0.72rem; font-weight: 700;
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
      <div class="nav-left">
        <a href="../index.html" class="brand" aria-label="Gallerielle Home">
          <span class="brand-title">Galler<em>ielle</em></span>
        </a>
        <nav class="hdr-links" aria-label="Section quick links">
          {header_mini_nav}
        </nav>
      </div>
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
    window.copyTextValue = async function(text, btn, doneLabel) {{
      try {{
        await navigator.clipboard.writeText(text);
      }} catch (_) {{
        const ta = document.createElement('textarea');
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }}
      if (btn) {{
        const orig = btn.textContent;
        btn.textContent = doneLabel || '✓ Copied';
        setTimeout(() => {{ btn.textContent = orig; }}, 1800);
      }}
    }};
    {extra_js}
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
    arch_options_html = "\n                ".join(
        f'<option value="{html.escape(lname)}">{html.escape(lname)}</option>'
        for _, lname in architectures
    )

    story_filter_js = """
      document.querySelectorAll('[data-story-filter]').forEach(btn => {
        btn.addEventListener('click', () => {
          document.querySelectorAll('[data-story-filter]').forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          const tag = btn.dataset.storyFilter;
          document.querySelectorAll('[data-story-item]').forEach(item => {
            item.style.display = (tag === 'all' || item.dataset.storyItem === tag) ? '' : 'none';
          });
        });
      });
    """

    hire_js = f"""
      const briefType = document.getElementById('briefType');
      const briefStyle = document.getElementById('briefStyle');
      const briefTimeline = document.getElementById('briefTimeline');
      const briefNotes = document.getElementById('briefNotes');
      const briefPreview = document.getElementById('briefPreview');
      const briefMailto = document.getElementById('briefMailtoBtn');
      const briefCopy = document.getElementById('briefCopyBtn');

      function updateBrief() {{
        const summary = [
          'Gallerielle Custom Website Brief',
          '--------------------------------',
          'Project Type: ' + briefType.value,
          'Reference Style: ' + briefStyle.value,
          'Target Timeline: ' + briefTimeline.value,
          'Notes: ' + (briefNotes.value.trim() || 'Share your brand colors, content, or domain goals here.')
        ].join('\\n');
        briefPreview.textContent = summary;
        const subject = encodeURIComponent('Project Brief: ' + briefType.value + ' (' + briefStyle.value + ')');
        const body = encodeURIComponent(summary);
        briefMailto.href = 'mailto:{CONTACT_EMAIL}?subject=' + subject + '&body=' + body;
      }}
      [briefType, briefStyle, briefTimeline, briefNotes].forEach(el => el.addEventListener('input', updateBrief));
      briefCopy.addEventListener('click', () => window.copyTextValue(briefPreview.textContent, briefCopy, '✓ Brief Copied'));
      updateBrief();
    """

    blog_js = """
      document.querySelectorAll('[data-blog-filter]').forEach(btn => {
        btn.addEventListener('click', () => {
          document.querySelectorAll('[data-blog-filter]').forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          const tag = btn.dataset.blogFilter;
          document.querySelectorAll('[data-blog-item]').forEach(item => {
            item.style.display = (tag === 'all' || item.dataset.blogItem === tag) ? '' : 'none';
          });
        });
      });
    """

    support_js = f"""
      const supTopic = document.getElementById('supTopic');
      const supTemplate = document.getElementById('supTemplate');
      const supMsg = document.getElementById('supMsg');
      const supMailto = document.getElementById('supMailtoBtn');
      const supCopy = document.getElementById('supCopyBtn');
      const faqSearch = document.getElementById('faqSearch');

      function buildSupportText() {{
        return [
          'Topic: ' + supTopic.value,
          'Template / Page: ' + (supTemplate.value.trim() || 'General'),
          '',
          supMsg.value.trim() || 'Please describe what you need help with.'
        ].join('\\n');
      }}
      function updateSupportLinks() {{
        const sub = encodeURIComponent('Gallerielle Support — ' + supTopic.value);
        const body = encodeURIComponent(buildSupportText());
        supMailto.href = 'mailto:{CONTACT_EMAIL}?subject=' + sub + '&body=' + body;
      }}
      [supTopic, supTemplate, supMsg].forEach(el => el.addEventListener('input', updateSupportLinks));
      supCopy.addEventListener('click', () => window.copyTextValue(buildSupportText(), supCopy, '✓ Message Copied'));
      updateSupportLinks();

      if (faqSearch) {{
        faqSearch.addEventListener('input', () => {{
          const q = faqSearch.value.trim().toLowerCase();
          document.querySelectorAll('#supportFaqList .faq-item').forEach(item => {{
            item.style.display = item.textContent.toLowerCase().includes(q) ? '' : 'none';
          }});
        }});
      }}
    """

    pages = [
        (
            "for-designers",
            "For Designers — Design Journal",
            "For Designers · Design Stories",
            "Editorial Stories on Visual Craft & Portfolio Direction",
            "Thoughtful essays and visual playbooks curated for designers, art directors, and creative studios shaping standout websites.",
            f"""
            <div class="actions" style="margin-top:0;">
              <button type="button" class="pill-btn active" data-story-filter="all">All Stories</button>
              <button type="button" class="pill-btn" data-story-filter="direction">Visual Direction</button>
              <button type="button" class="pill-btn" data-story-filter="typography">Typography</button>
              <button type="button" class="pill-btn" data-story-filter="cases">Case Studies</button>
              <button type="button" class="pill-btn" data-story-filter="pitch">Client Pitching</button>
            </div>

            <div class="story-grid">
              <article class="story-card" data-story-item="direction">
                <img class="story-cover" src="../assets/editorial-terracotta-arch.jpg" alt="Architectural visual direction" loading="lazy" />
                <div class="story-content">
                  <div class="story-meta"><span>Visual Direction</span><span class="story-read">3 min read</span></div>
                  <h2>Leading with Atmosphere Before Navigation</h2>
                  <p>Strong portfolio sites set their mood within the first screen. Pairing expressive photography with calm negative space invites visitors to explore deeper instead of rushing past busy toolbars.</p>
                  <div class="actions">
                    <a class="pill-btn" href="{cat_link('Branding & Agency')}">Explore Studio Layouts →</a>
                  </div>
                </div>
              </article>

              <article class="story-card" data-story-item="typography">
                <img class="story-cover" src="../assets/project-brand-brochure.jpg" alt="Editorial typography showcase" loading="lazy" />
                <div class="story-content">
                  <div class="story-meta"><span>Typography</span><span class="story-read">4 min read</span></div>
                  <h2>Why Expressive Serifs Still Anchor Modern Portfolios</h2>
                  <p>Mixing italic editorial headlines with crisp geometric body text gives digital work the tactile warmth of print magazines while staying clear across laptop and mobile screens.</p>
                  <div class="actions">
                    <a class="pill-btn" href="{cat_link('UI/UX & Product')}">Browse Product Design →</a>
                  </div>
                </div>
              </article>

              <article class="story-card" data-story-item="cases">
                <img class="story-cover" src="../assets/project-saas-laptop.jpg" alt="Product case study presentation" loading="lazy" />
                <div class="story-content">
                  <div class="story-meta"><span>Case Studies</span><span class="story-read">5 min read</span></div>
                  <h2>Framing Work Around Outcomes Instead of Lists</h2>
                  <p>Clients remember measurable clarity—how a redesign lifted conversion or streamlined onboarding—more than long feature inventories. Present one crisp hero frame, key results, and responsive views.</p>
                  <div class="actions">
                    <a class="pill-btn" href="{layout_link('awwwards-editorial')}">See Editorial Showcases →</a>
                  </div>
                </div>
              </article>

              <article class="story-card" data-story-item="pitch">
                <img class="story-cover" src="../assets/abstract-glass-pastel.jpg" alt="Brand identity moodboard" loading="lazy" />
                <div class="story-content">
                  <div class="story-meta"><span>Client Pitching</span><span class="story-read">3 min read</span></div>
                  <h2>Turning Curated Foundations into Bespoke Brands</h2>
                  <p>Great design teams rarely start from blank white rectangles. Using a proven layout rhythm lets you focus energy on custom photography, authentic storytelling, and distinct brand palettes.</p>
                  <div class="actions">
                    <a class="pill-btn" href="{cat_link('Visual & 3D')}">Browse Visual &amp; Other →</a>
                  </div>
                </div>
              </article>
            </div>
            """,
            story_filter_js,
        ),
        (
            "hire-talent",
            "Hire Talent",
            "Custom Web Studio",
            "Commission a Tailored Portfolio or Launch Site",
            "Pick a visual direction from Gallerielle and build a focused project brief for custom design, branding, or launch-ready website creation with Tejas Dhakate.",
            f"""
            <div class="grid-3">
              <div class="card">
                <div class="step-num">Step 01</div>
                <h3>Choose a Direction</h3>
                <p>Pick any Gallerielle style as your starting point—editorial studio, clean builder profile, startup showcase, or flagship store.</p>
              </div>
              <div class="card">
                <div class="step-num">Step 02</div>
                <h3>Tailor Copy &amp; Identity</h3>
                <p>Send your brief below with your brand colors, domain goals, and sections you need customized.</p>
              </div>
              <div class="card">
                <div class="step-num">Step 03</div>
                <h3>Launch-Ready Delivery</h3>
                <p>Receive a complete, responsive bespoke website tailored to your identity and ready to publish on your domain.</p>
              </div>
            </div>

            <div class="builder-card">
              <div>
                <h2 style="font-family:var(--font-fancy);font-size:1.45rem;">Start a Project Brief</h2>
                <p style="font-size:0.88rem;color:var(--muted);">Configure your requirements below to generate a clean email brief for <strong>{CONTACT_EMAIL}</strong>.</p>
              </div>
              <div class="field-grid">
                <div>
                  <label class="field-label" for="briefType">Project Type</label>
                  <select id="briefType" class="field-select">
                    <option value="Personal Portfolio Website">Personal Portfolio Website</option>
                    <option value="Developer &amp; Builder Profile">Developer &amp; Builder Profile</option>
                    <option value="SaaS Product Launch Page">SaaS Product Launch Page</option>
                    <option value="Business Ad / Campaign Landing Page">Business Ad / Campaign Landing Page</option>
                    <option value="Boutique E-Commerce Storefront">Boutique E-Commerce Storefront</option>
                  </select>
                </div>
                <div>
                  <label class="field-label" for="briefStyle">Reference Style</label>
                  <select id="briefStyle" class="field-select">
                    <option value="Let's decide together">Let's decide together</option>
                    {arch_options_html}
                  </select>
                </div>
                <div>
                  <label class="field-label" for="briefTimeline">Target Timeline</label>
                  <select id="briefTimeline" class="field-select">
                    <option value="Express (3–5 days)">Express (3–5 days)</option>
                    <option value="Standard (1–2 weeks)">Standard (1–2 weeks)</option>
                    <option value="Flexible">Flexible</option>
                  </select>
                </div>
                <div>
                  <label class="field-label" for="briefNotes">Project Goals &amp; Notes</label>
                  <input id="briefNotes" class="field-input" type="text" placeholder="e.g., Light minimal theme, 4 featured projects, custom domain..." />
                </div>
              </div>
              <div id="briefPreview" class="brief-preview"></div>
              <div class="actions" style="margin-top:0;">
                <a id="briefMailtoBtn" class="pill-btn primary" href="mailto:{CONTACT_EMAIL}">Send Brief via Email ↗</a>
                <button id="briefCopyBtn" type="button" class="pill-btn">Copy Brief</button>
                <a class="pill-btn" href="{INSTAGRAM_URL}" target="_blank" rel="noopener noreferrer">DM @root.tejas ↗</a>
              </div>
            </div>

            <div class="card">
              <h3>Explore Live Showcases</h3>
              <div class="actions">
                <a class="pill-btn primary" href="{cat_link('Development')}">Developer Profiles →</a>
                <a class="pill-btn" href="{cat_link('FinTech & AI')}">FinTech &amp; AI</a>
                <a class="pill-btn" href="{cat_link('SaaS & Startup')}">SaaS &amp; Startup</a>
              </div>
            </div>
            """,
            hire_js,
        ),
        (
            "inspiration",
            "Inspiration",
            "Inspiration",
            "Visual Styles & Creative Directions",
            "Compare visual approaches across editorial monographs, Swiss grid layouts, bold storefronts, and luxury showcases before diving into the gallery.",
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
                <h3>Modern Builder Console</h3>
                <p>Focused dark surfaces, crisp typography hierarchy, and compact project highlights built for technical specialists.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('dev-terminal-os')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Startup Bento Aurora</h3>
                <p>Soft ambient gradients, modular feature cards, and crisp product frames for modern software teams.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('saas-bento-aurora')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Luxury Real Estate</h3>
                <p>Property storytelling with gallery grids, neighborhood highlights, and private viewing inquiry sections.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('realestate-luxury')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Esports &amp; Gaming</h3>
                <p>Bold high-energy accent cards, tournament highlights, and dynamic visuals crafted for gaming brands.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('gaming-esports')}">Explore Style →</a></div>
              </div>
              <div class="card">
                <h3>Swiss Brutalist</h3>
                <p>Clean geometric balance, bold headline scale, and disciplined grid clarity with zero clutter.</p>
                <div class="actions"><a class="pill-btn" href="{layout_link('swiss-brutalist')}">Explore Style →</a></div>
              </div>
            </div>
            """,
            "",
        ),
        (
            "advertising",
            "Advertising",
            "Advertising & Commerce",
            "High-Converting Ad Campaigns & Brand Storefronts",
            "Purpose-built launch pages and commercial storefront layouts designed around clear offers, social proof, and fast purchase paths.",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Campaign &amp; Ad Hero Layouts</h2>
                <p>Structured with high-contrast offer hooks, performance highlights, visual product spotlights, and crisp call-to-action flows.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('Business & Ads')}">Business &amp; Ads →</a>
                  <a class="pill-btn" href="{layout_link('ad-campaign-hero')}">Ad Campaign</a>
                  <a class="pill-btn" href="{layout_link('brand-launch-ads')}">Brand Launch Ads</a>
                </div>
              </div>
              <div class="card">
                <h2>Shopping &amp; Flagship Stores</h2>
                <p>Lookbook merchandising, clean pricing tiers, and editorial product showcases tailored for independent brands and digital creators.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('Shopping & Store')}">Shopping &amp; Store →</a>
                  <a class="pill-btn" href="{layout_link('commerce-flagship')}">Commerce Flagship</a>
                  <a class="pill-btn" href="{layout_link('commerce-editorial')}">Commerce Editorial</a>
                </div>
              </div>
            </div>
            <div class="contact-banner">
              <div>
                <div style="font-size:0.78rem;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:0.05em;">Collaborations &amp; Custom Campaign Builds</div>
                <div class="email-display">{CONTACT_EMAIL}</div>
              </div>
              <div class="actions" style="margin-top:0;">
                <button type="button" class="pill-btn" onclick="copyTextValue('{CONTACT_EMAIL}', this, '✓ Copied')">Copy Email</button>
                <a class="pill-btn primary" href="mailto:{CONTACT_EMAIL}?subject=Advertising%20%26%20Campaign%20Collaboration%20-%20Gallerielle">Get in Touch ↗</a>
              </div>
            </div>
            <div class="faq-list">
              <details class="faq-item">
                <summary>Can I use Gallerielle ad &amp; storefront templates for commercial client launches?</summary>
                <p>Yes—all templates may be edited, branded, and launched for personal businesses, client campaigns, and commercial stores.</p>
              </details>
              <details class="faq-item">
                <summary>Can I request a custom landing page variation tailored to my product?</summary>
                <p>Yes. Email <a href="mailto:{CONTACT_EMAIL}" style="color:var(--accent);font-weight:600;">{CONTACT_EMAIL}</a> or build a quick scope via <a href="hire-talent.html" style="color:var(--accent);font-weight:600;">Hire Talent</a>.</p>
              </details>
            </div>
            """,
            "",
        ),
        (
            "blog",
            "Blog",
            "Gallerielle Journal",
            "Stories, Guides & Creative Notes",
            "Practical insights on choosing the right layout style, crafting compelling showcases, and launching your personal brand online.",
            f"""
            <div class="actions" style="margin-top:0;">
              <button type="button" class="pill-btn active" data-blog-filter="all">All Guides</button>
              <button type="button" class="pill-btn" data-blog-filter="launch">Launching</button>
              <button type="button" class="pill-btn" data-blog-filter="style">Layout Choice</button>
              <button type="button" class="pill-btn" data-blog-filter="craft">Color &amp; Mood</button>
            </div>
            <div class="faq-list">
              <details class="faq-item" data-blog-item="launch" open>
                <summary><span><span class="article-tag">Launching</span> — From Template Download to Live Personal Website</span></summary>
                <div class="faq-body">
                  <p>1. Preview any template across desktop, tablet, and mobile views to confirm the pacing fits your work.</p>
                  <p>2. Click the download button to save the complete package with matched imagery ready to personalize.</p>
                  <p>3. Swap in your portrait, project stories, and contact details, then publish directly to your custom domain.</p>
                </div>
              </details>
              <details class="faq-item" data-blog-item="style">
                <summary><span><span class="article-tag">Layout Choice</span> — Matching Website Structure to Your Discipline</span></summary>
                <div class="faq-body">
                  <p>Technical builders and consultants often convert best with clean, high-clarity profiles where featured metrics and core capabilities appear right away.</p>
                  <p>Creative directors and boutiques benefit from magazine pacing in our editorial collections, while growing startups communicate product value fastest with modular card layouts.</p>
                </div>
              </details>
              <details class="faq-item" data-blog-item="craft">
                <summary><span><span class="article-tag">Color &amp; Mood</span> — Balancing Light &amp; Dark Themes Without Losing Contrast</span></summary>
                <div class="faq-body">
                  <p>Subtle surface warmth pairs naturally with expressive display typography, keeping visual photography vibrant while headlines stay effortless to scan on every screen size.</p>
                </div>
              </details>
            </div>
            """,
            blog_js,
        ),
        (
            "about",
            "About",
            "About Gallerielle",
            "Curated Web Design Gallery & Creative Studio",
            "Gallerielle is curated and built by Tejas Dhakate so designers, founders, and creators can discover inspiring website layouts and download ready starter packages immediately.",
            f"""
            <div class="grid-3">
              <div class="card">
                <h3>Refined Craft</h3>
                <p>Every showcase balances expressive display typography, curated photography, and clean visual storytelling.</p>
              </div>
              <div class="card">
                <h3>Zero Friction Preview</h3>
                <p>Test responsive frames across desktop, tablet, and mobile directly in the gallery before downloading.</p>
              </div>
              <div class="card">
                <h3>Continuous Curation</h3>
                <p>Built with rich style diversity spanning personal portfolios, luxury real estate, digital stores, and editorial studios.</p>
              </div>
            </div>
            <div class="card">
              <h2>Curated by Tejas Dhakate</h2>
              <p>Designed to help creative professionals and modern brands launch memorable digital presences quickly without unnecessary complexity.</p>
              <div class="actions">
                <a class="pill-btn primary" href="hire-talent.html">Start Custom Project →</a>
                <a class="pill-btn" href="for-designers.html">Design Stories</a>
                <a class="pill-btn" href="support.html">Support &amp; Contact</a>
              </div>
            </div>
            """,
            "",
        ),
        (
            "support",
            "Support",
            "Support & Contact",
            "Direct Support & Help Center",
            "Have a question about customizing a template, reporting an issue, or requesting help? Reach out directly or browse common answers below.",
            f"""
            <div class="contact-banner">
              <div>
                <div style="font-size:0.78rem;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:0.05em;">Official Support Email ID</div>
                <div class="email-display">{CONTACT_EMAIL}</div>
              </div>
              <div class="actions" style="margin-top:0;">
                <button type="button" class="pill-btn" onclick="copyTextValue('{CONTACT_EMAIL}', this, '✓ Email Copied')">Copy Email</button>
                <a class="pill-btn primary" href="mailto:{CONTACT_EMAIL}?subject=Gallerielle%20Support%20Request">Email Support ↗</a>
              </div>
            </div>

            <div class="grid-2">
              <div class="builder-card">
                <h3>Send a Support Message</h3>
                <div>
                  <label class="field-label" for="supTopic">Topic</label>
                  <select id="supTopic" class="field-select">
                    <option value="Template Question">Template Question</option>
                    <option value="Custom Modification Help">Custom Modification Help</option>
                    <option value="Report Visual Issue">Report Visual Issue</option>
                    <option value="General Feedback">General Feedback</option>
                  </select>
                </div>
                <div>
                  <label class="field-label" for="supTemplate">Template Name or Section (optional)</label>
                  <input id="supTemplate" class="field-input" type="text" placeholder="e.g., Aurelia Studio / Executive Split" />
                </div>
                <div>
                  <label class="field-label" for="supMsg">Message</label>
                  <textarea id="supMsg" class="field-textarea" placeholder="Tell us how we can help..."></textarea>
                </div>
                <div class="actions" style="margin-top:0;">
                  <a id="supMailtoBtn" class="pill-btn primary" href="mailto:{CONTACT_EMAIL}">Open in Email App ↗</a>
                  <button id="supCopyBtn" type="button" class="pill-btn">Copy Message</button>
                </div>
              </div>

              <div style="display:flex;flex-direction:column;gap:14px;">
                <div class="card">
                  <h3>Other Direct Channels</h3>
                  <ul>
                    <li><strong>Email:</strong> <a href="mailto:{CONTACT_EMAIL}" style="color:var(--accent);font-weight:600;">{CONTACT_EMAIL}</a></li>
                    <li><strong>Instagram:</strong> <a href="{INSTAGRAM_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--accent);font-weight:600;">@root.tejas ↗</a></li>
                    <li><strong>Pinterest:</strong> <a href="{PINTEREST_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--accent);font-weight:600;">Gallerielle Inspiration Board ↗</a></li>
                  </ul>
                </div>
                <div class="card">
                  <h3>Frequently Asked</h3>
                  <input id="faqSearch" class="field-input" type="search" placeholder="Search support answers..." />
                  <div id="supportFaqList" class="faq-list" style="margin-top:6px;">
                    <details class="faq-item">
                      <summary>How can I customize text, colors, and photos after downloading?</summary>
                      <p>Each downloaded template package includes clean layout files and bundled photography ready for you to swap in your brand name, portrait, project stories, and colors before publishing.</p>
                    </details>
                    <details class="faq-item">
                      <summary>Can I use these templates for personal or commercial client work?</summary>
                      <p>Yes—templates are free to customize and publish for personal portfolios, studio sites, and commercial client launches.</p>
                    </details>
                    <details class="faq-item">
                      <summary>How do I preview Tablet and Mobile layouts?</summary>
                      <p>Click <strong>Preview</strong> on any template card in the main gallery and use the <strong>Desktop</strong>, <strong>Tablet</strong>, or <strong>Mobile</strong> buttons in the top bar.</p>
                    </details>
                  </div>
                </div>
              </div>
            </div>
            """,
            support_js,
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
                <p>You are free to download, customize, edit text, colors, and imagery, and publish templates for personal portfolios, client websites, and commercial launches.</p>
              </div>
              <div class="card">
                <h3>Restrictions</h3>
                <p>Please do not bundle, mirror, or resell unmodified Gallerielle templates as a competing template directory or stock archive.</p>
              </div>
            </div>
            """,
            "",
        ),
        (
            "privacy",
            "Privacy & Cookie Policy",
            "Legal",
            "Privacy & Cookie Notice",
            "Standard privacy and cookie guidelines explaining how Gallerielle handles site functionality, analytics, and direct inquiries.",
            f"""
            <div class="grid-2">
              <div class="card">
                <h3>Privacy &amp; Direct Inquiries</h3>
                <p>Gallerielle requires no account sign-up and collects no personal profile data when browsing or downloading templates. Information shared when emailing <strong>{CONTACT_EMAIL}</strong> is used solely to respond to your message.</p>
              </div>
              <div class="card">
                <h3>Cookie Information</h3>
                <p>Gallerielle uses only essential functional cookies for smooth site navigation and display preferences, along with aggregate traffic metrics to monitor overall site performance. No third-party advertising cookies or cross-site tracking profiles are used.</p>
              </div>
            </div>
            """,
            "",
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
                <h3>Engineers &amp; Builders</h3>
                <p>Highlight notable projects, core expertise, and clean personal branding with clarity.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('Development')}">Developer Profiles →</a>
                  <a class="pill-btn" href="{layout_link('devtools-console')}">DevTools Console</a>
                  <a class="pill-btn" href="{layout_link('dev-system-arch')}">Systems Engineer</a>
                </div>
              </div>
              <div class="card">
                <h3>Product Designers &amp; Creative Leads</h3>
                <p>Present visual case studies, brand identity systems, and flagship digital campaigns.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="{cat_link('UI/UX & Product')}">UI/UX &amp; Product →</a>
                  <a class="pill-btn" href="{cat_link('Branding & Agency')}">Branding &amp; Agency</a>
                </div>
              </div>
            </div>
            """,
            "",
        ),
        (
            "tags",
            "Tags Directory",
            "Directory",
            "Browse by Industry & Style Tag",
            "Select any category or visual style tag below to filter the live gallery immediately.",
            f"""
            <div class="card">
              <h3>Categories</h3>
              <div class="actions">
                {"".join(f'<a class="pill-btn" href="{cat_link(c)}">{c.replace("&", "&amp;")}</a>' for c in categories)}
              </div>
            </div>
            <div class="card">
              <h3>Visual Styles</h3>
              <div class="actions">
                {"".join(f'<a class="pill-btn" href="{layout_link(lid)}">{lname}</a>' for lid, lname in architectures)}
              </div>
            </div>
            """,
            "",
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
            "",
        ),
        (
            "resources",
            "Resources",
            "Creative Resources",
            "Brand Guides, Typography & Launch Checklists",
            "Essential checklists and creative guidance to help personalize your template and take it live cleanly.",
            f"""
            <div class="grid-3">
              <div class="card">
                <h3>Pre-Launch Checklist</h3>
                <p>Update your headline, swap in high-contrast portrait photography, test desktop and mobile previews, and verify your contact links.</p>
              </div>
              <div class="card">
                <h3>Curated Typography</h3>
                <p>Built around refined editorial display and clean sans-serif pairings designed for clarity and personality.</p>
              </div>
              <div class="card">
                <h3>Need Bespoke Branding?</h3>
                <p>Collaborate directly on custom visual direction, tailored sections, and complete site launches.</p>
                <div class="actions">
                  <a class="pill-btn primary" href="hire-talent.html">Start Project Brief →</a>
                </div>
              </div>
            </div>
            """,
            "",
        ),
    ]

    written = []
    for slug, page_title, eyebrow, heading, lead, body_html, extra_js in pages:
        out_file = os.path.join(pages_dir, f"{slug}.html")
        content = render_page(slug, page_title, eyebrow, heading, lead, body_html, extra_js)
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(content)
        written.append(out_file)
    return written
