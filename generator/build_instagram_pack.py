import base64
import csv
import functools
import html
import http.server
import json
import os
import shutil
import socket
import socketserver
import subprocess
import tempfile
import threading
import time
import urllib.request
import zipfile

from capture_previews import CHROME_PATH, QuietHandler, SimpleWS, free_port

CAROUSEL_DEFS = [
    {
        "slug": "01-fintech-ai",
        "title": "FinTech & AI Website Templates",
        "subtitle": "Modern dark vaults, yield calculators & AI agent studios",
        "accent": "#0ea5e9",
        "bg": "linear-gradient(155deg, #06131c 0%, #0b2232 55%, #071018 100%)",
        "match_layouts": ["fintech-vault", "ai-agent-studio"],
        "hashtags": "#fintechdesign #aiwebsite #uidesign #webdesign #saasui #webtemplates",
    },
    {
        "slug": "02-online-stores",
        "title": "E-Commerce & Store Templates",
        "subtitle": "Product swatches, interactive bag drawers & boutique shops",
        "accent": "#f97316",
        "bg": "linear-gradient(155deg, #16100c 0%, #2a1810 55%, #0e0b0a 100%)",
        "match_layouts": ["commerce-flagship", "commerce-editorial"],
        "hashtags": "#ecommercewebsite #shopifydesign #onlinestore #uiux #webdesign #shopui",
    },
    {
        "slug": "03-developer-profiles",
        "title": "Developer Portfolio Templates",
        "subtitle": "Interactive shells, Bento OS grids & systems benchmarks",
        "accent": "#22c55e",
        "bg": "linear-gradient(155deg, #07120c 0%, #0d2417 55%, #060b08 100%)",
        "match_layouts": ["dev-terminal-os", "dev-system-arch", "bento-engineer", "minimal-terminal"],
        "hashtags": "#developerportfolio #webdeveloper #softwareengineer #coding #frontend #portfoliodesign",
    },
    {
        "slug": "04-business-ads",
        "title": "Business Ads & Landing Pages",
        "subtitle": "ROAS campaign funnels & high-converting product launches",
        "accent": "#f43f5e",
        "bg": "linear-gradient(155deg, #18080e 0%, #2d0f1a 55%, #0d0709 100%)",
        "match_layouts": ["ad-campaign-hero", "brand-launch-ads"],
        "hashtags": "#landingpage #marketingagency #businesswebsite #conversiondesign #webdesign #digitalmarketing",
    },
    {
        "slug": "05-luxury-real-estate",
        "title": "Luxury Real Estate Websites",
        "subtitle": "Architectural residences, property galleries & mortgage tools",
        "accent": "#eab308",
        "bg": "linear-gradient(155deg, #141109 0%, #282110 55%, #0d0b07 100%)",
        "match_layouts": ["realestate-luxury", "architectural-monograph"],
        "hashtags": "#realestatewebsite #luxuryrealestate #architecture #webdesign #propertydesign #uiux",
    },
    {
        "slug": "06-saas-startups",
        "title": "SaaS & DevTools Templates",
        "subtitle": "Aurora gradients, pricing toggles & API consoles",
        "accent": "#8b5cf6",
        "bg": "linear-gradient(155deg, #0d091a 0%, #1c1236 55%, #080610 100%)",
        "match_layouts": ["saas-bento-aurora", "gradient-saas", "devtools-console"],
        "hashtags": "#saasdesign #startupwebsite #productdesign #devtools #uiux #webdesign",
    },
    {
        "slug": "07-creative-studios",
        "title": "Creative Agency & Brand Sites",
        "subtitle": "Awwwards editorial, Swiss grids & kinetic motion studios",
        "accent": "#ec4899",
        "bg": "linear-gradient(155deg, #170812 0%, #2c1024 55%, #0b070a 100%)",
        "match_layouts": ["awwwards-editorial", "swiss-brutalist", "kinetic-studio", "poster-agency"],
        "hashtags": "#brandingagency #creativestudio #editorialdesign #awwwards #webdesign #typography",
    },
    {
        "slug": "08-gaming-music",
        "title": "Gaming, Esports & Music Sites",
        "subtitle": "Neon HUD brackets, spinning vinyl cards & stage lineups",
        "accent": "#d946ef",
        "bg": "linear-gradient(155deg, #130719 0%, #290d36 55%, #09050c 100%)",
        "match_layouts": ["gaming-esports", "music-festival", "creator-media-hub"],
        "hashtags": "#esportsdesign #musicwebsite #gamingui #webdesign #darkui #creativetech",
    },
    {
        "slug": "09-culinary-hospitality",
        "title": "Culinary & Hospitality Websites",
        "subtitle": "Tasting course menus, boutique stays & reservation flows",
        "accent": "#d97706",
        "bg": "linear-gradient(155deg, #16100a 0%, #2b1d11 55%, #0c0907 100%)",
        "match_layouts": ["culinary-bistro", "hospitality-editorial"],
        "hashtags": "#restaurantwebsite #hospitalitydesign #foodbrand #webdesign #editorialweb #uiux",
    },
    {
        "slug": "10-health-edtech-climate",
        "title": "MedTech, EdTech & Climate Sites",
        "subtitle": "Clinic booking slots, cohort syllabi & carbon impact",
        "accent": "#10b981",
        "bg": "linear-gradient(155deg, #071410 0%, #0e2820 55%, #060d0b 100%)",
        "match_layouts": ["medtech-clinic", "edtech-academy", "climate-impact"],
        "hashtags": "#healthtech #edtech #climatetech #webdesign #cleanui #websitetemplates",
    },
]


def slide_html(cdef: dict, p: dict, slide_num: int, total_slides: int, is_cover: bool) -> str:
    img_path = f"/previews/portfolio-{p['code']}.jpg"
    if is_cover:
        return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,700;1,600&family=Plus+Jakarta+Sans:wght@500;600;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:1080px; height:1350px; overflow:hidden; color:#fff;
    background:{cdef['bg']}; font-family:'Plus Jakarta Sans', sans-serif;
    display:flex; flex-direction:column; justify-content:space-between; padding:68px;
  }}
  .top {{ display:flex; justify-content:space-between; align-items:center; font-size:22px; font-weight:700; opacity:0.9; }}
  .pill {{ background:rgba(255,255,255,0.1); border:1px solid rgba(255,255,255,0.2); padding:10px 22px; border-radius:999px; color:{cdef['accent']}; }}
  h1 {{ font-family:'Fraunces', serif; font-size:84px; line-height:1.02; letter-spacing:-0.03em; margin:24px 0 18px; }}
  .sub {{ font-size:28px; color:rgba(255,255,255,0.78); max-width:860px; line-height:1.4; }}
  .frame {{
    width:100%; aspect-ratio:4/3; border-radius:26px; overflow:hidden;
    border:2px solid rgba(255,255,255,0.18); box-shadow:0 38px 90px rgba(0,0,0,0.55);
    margin:34px 0;
  }}
  .frame img {{ width:100%; height:100%; object-fit:cover; display:block; }}
  .foot {{ display:flex; justify-content:space-between; align-items:center; font-size:24px; font-weight:700; }}
  .cta {{ background:{cdef['accent']}; color:#fff; padding:14px 28px; border-radius:999px; }}
</style></head>
<body>
  <div class="top"><span>Gallerielle</span><span class="pill">Swipe →</span></div>
  <div>
    <h1>{html.escape(cdef['title'])}</h1>
    <p class="sub">{html.escape(cdef['subtitle'])}</p>
  </div>
  <div class="frame"><img src="{img_path}" /></div>
  <div class="foot"><span>{total_slides - 1} Featured Designs Inside</span><span class="cta">Link in bio</span></div>
</body></html>"""

    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,700;1,600&family=Plus+Jakarta+Sans:wght@500;600;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:1080px; height:1350px; overflow:hidden; color:#fff;
    background:{cdef['bg']}; font-family:'Plus Jakarta Sans', sans-serif;
    display:flex; flex-direction:column; justify-content:space-between; padding:64px;
  }}
  .top {{ display:flex; justify-content:space-between; align-items:center; font-size:22px; font-weight:700; }}
  .badge {{ background:rgba(255,255,255,0.1); border:1px solid rgba(255,255,255,0.18); padding:9px 20px; border-radius:999px; color:{cdef['accent']}; }}
  .title {{ font-family:'Fraunces', serif; font-size:58px; line-height:1.06; margin:24px 0 10px; }}
  .meta {{ font-size:24px; color:rgba(255,255,255,0.74); }}
  .frame {{
    width:100%; aspect-ratio:4/3; border-radius:26px; overflow:hidden;
    border:2px solid rgba(255,255,255,0.18); box-shadow:0 36px 84px rgba(0,0,0,0.55);
  }}
  .frame img {{ width:100%; height:100%; object-fit:cover; display:block; }}
  .foot {{ display:flex; justify-content:space-between; align-items:center; font-size:22px; color:rgba(255,255,255,0.75); font-weight:600; }}
</style></head>
<body>
  <div class="top"><span class="badge">{html.escape(p['layoutName'])}</span><span>0{slide_num} / {total_slides}</span></div>
  <div>
    <div class="title">{html.escape(p['name'])}</div>
    <div class="meta">{html.escape(p['role'])} · {html.escape(p['cityShort'])}</div>
  </div>
  <div class="frame"><img src="{img_path}" /></div>
  <div class="foot"><span>gallerielle.vercel.app</span><span>Download .zip — Link in bio</span></div>
</body></html>"""


def render_slides(slide_jobs: list, base_dir: str):
    http_port = free_port()
    handler = functools.partial(QuietHandler, directory=base_dir)
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", http_port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base_url = f"http://127.0.0.1:{http_port}"

    cdp_port = free_port()
    user_data = tempfile.mkdtemp(prefix="ig_pack_")
    proc = subprocess.Popen(
        [
            CHROME_PATH, "--headless=new", "--no-sandbox", "--disable-gpu",
            "--disable-dev-shm-usage", "--remote-allow-origins=*", "--no-first-run",
            "--no-default-browser-check", f"--remote-debugging-port={cdp_port}",
            f"--user-data-dir={user_data}", "--window-size=1080,1350", "about:blank",
        ],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    try:
        for _ in range(30):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{cdp_port}/json/version", timeout=1)
                break
            except Exception:
                time.sleep(0.2)

        num_workers = 5
        tab_urls = []
        for _ in range(num_workers):
            req = urllib.request.Request(f"http://127.0.0.1:{cdp_port}/json/new?about:blank", method="PUT")
            with urllib.request.urlopen(req, timeout=5) as r:
                tab_urls.append(json.loads(r.read().decode())["webSocketDebuggerUrl"])

        def run_worker(ws_url, jobs):
            ws = SimpleWS(ws_url)
            ws.call("Page.enable")
            ws.call("Emulation.setDeviceMetricsOverride", {
                "width": 1080, "height": 1350, "deviceScaleFactor": 1, "mobile": False
            })
            for html_rel, out_jpg in jobs:
                ws.call("Page.navigate", {"url": f"{base_url}/{html_rel}"})
                ws.wait_event("Page.loadEventFired", timeout=8.0)
                ws.call("Runtime.evaluate", {
                    "expression": "Promise.all([Promise.race([document.fonts.ready, new Promise(r=>setTimeout(r,600))]), ...Array.from(document.images).map(i=>i.complete?null:new Promise(r=>{i.onload=i.onerror=r;}))])",
                    "awaitPromise": True,
                })
                res = ws.call("Page.captureScreenshot", {"format": "jpeg", "quality": 88})
                with open(out_jpg, "wb") as f:
                    f.write(base64.b64decode(res["data"]))
            ws.close()

        chunks = [slide_jobs[i::num_workers] for i in range(num_workers)]
        threads = [threading.Thread(target=run_worker, args=(tab_urls[i], chunks[i])) for i in range(num_workers)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    finally:
        proc.terminate()
        httpd.shutdown()
        shutil.rmtree(user_data, ignore_errors=True)


def write_reel_exporter(pack_dir: str, portfolios: list):
    featured = []
    for cdef in CAROUSEL_DEFS:
        matches = [p for p in portfolios if p["layoutId"] in cdef["match_layouts"]]
        featured.extend(matches[:3])
    items_json = json.dumps([
        {"src": f"../previews/portfolio-{p['code']}.jpg", "name": p["name"], "role": p["role"], "style": p["layoutName"], "accent": p["palette"]["accent"]}
        for p in featured
    ])
    reel_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Gallerielle — Instagram Reel Exporter (1080x1920)</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #09090b; color: #fff; display: flex; flex-direction: column; align-items: center; gap: 16px; padding: 24px; }}
    canvas {{ width: 324px; height: 576px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.16); background: #111; }}
    .row {{ display: flex; gap: 10px; }}
    button {{ background: #ea4c89; color: #fff; border: none; padding: 10px 18px; border-radius: 999px; font-weight: 700; cursor: pointer; }}
    button.sec {{ background: #27272a; }}
  </style>
</head>
<body>
  <h2>Gallerielle — 1080×1920 Reel Preview &amp; Video Exporter</h2>
  <p style="color:#a1a1aa;font-size:0.9rem;">Serve this folder locally (<code>python -m http.server</code>) and click Record Reel Video to export a vertical <code>.webm</code> clip for Instagram Reels.</p>
  <canvas id="c" width="1080" height="1920"></canvas>
  <div class="row">
    <button id="playBtn">▶ Preview Reel</button>
    <button id="recBtn" class="sec">● Record &amp; Download Reel (.webm)</button>
  </div>
  <span id="status" style="color:#fbbf24;font-size:0.85rem;"></span>
  <script>
    const SLIDES = {items_json};
    const canvas = document.getElementById('c');
    const ctx = canvas.getContext('2d');
    const imgs = SLIDES.map(s => {{ const i = new Image(); i.src = s.src; return i; }});
    let idx = 0, timer = null;

    function drawSlide(k) {{
      const s = SLIDES[k];
      const img = imgs[k];
      const g = ctx.createLinearGradient(0, 0, 1080, 1920);
      g.addColorStop(0, '#09090b'); g.addColorStop(1, '#18181f');
      ctx.fillStyle = g; ctx.fillRect(0, 0, 1080, 1920);

      ctx.fillStyle = s.accent;
      ctx.font = '700 32px system-ui';
      ctx.fillText(s.style.toUpperCase(), 72, 210);

      ctx.fillStyle = '#ffffff';
      ctx.font = '800 66px Georgia, serif';
      ctx.fillText(s.name, 72, 295);

      ctx.fillStyle = '#a1a1aa';
      ctx.font = '500 34px system-ui';
      ctx.fillText(s.role, 72, 355);

      if (img.complete && img.naturalWidth > 0) {{
        ctx.save();
        ctx.beginPath();
        ctx.roundRect(64, 450, 952, 714, 28);
        ctx.clip();
        ctx.drawImage(img, 64, 450, 952, 714);
        ctx.restore();
      }}

      ctx.fillStyle = s.accent;
      ctx.beginPath(); ctx.roundRect(72, 1620, 380, 82, 999); ctx.fill();
      ctx.fillStyle = '#ffffff';
      ctx.font = '700 34px system-ui';
      ctx.fillText('Link in bio →', 132, 1673);

      ctx.fillStyle = '#a1a1aa';
      ctx.font = '600 28px system-ui';
      ctx.fillText('gallerielle.vercel.app', 72, 1775);
    }}

    function startPreview() {{
      clearInterval(timer);
      idx = 0; drawSlide(0);
      timer = setInterval(() => {{ idx = (idx + 1) % SLIDES.length; drawSlide(idx); }}, 650);
    }}
    document.getElementById('playBtn').onclick = startPreview;

    document.getElementById('recBtn').onclick = () => {{
      const stream = canvas.captureStream(30);
      const rec = new MediaRecorder(stream, {{ mimeType: 'video/webm' }});
      const chunks = [];
      rec.ondataavailable = e => chunks.push(e.data);
      rec.onstop = () => {{
        const blob = new Blob(chunks, {{ type: 'video/webm' }});
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = 'gallerielle-instagram-reel.webm';
        a.click();
        document.getElementById('status').textContent = 'Reel downloaded!';
      }};
      rec.start();
      document.getElementById('status').textContent = 'Recording 15s Reel...';
      let k = 0; drawSlide(0);
      const iv = setInterval(() => {{
        k++;
        if (k >= 20) {{ clearInterval(iv); rec.stop(); }}
        else drawSlide(k % SLIDES.length);
      }}, 700);
    }};
    imgs[0].onload = () => drawSlide(0);
  </script>
</body>
</html>"""
    with open(os.path.join(pack_dir, "reel-showcase.html"), "w", encoding="utf-8") as f:
        f.write(reel_html)


def main():
    base_dir = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    pack_dir = os.path.join(base_dir, "instagram-pack")
    tmp_html_dir = os.path.join(pack_dir, "_tmp_html")
    zip_path = os.path.join(base_dir, "gallerielle-instagram-pack.zip")

    if os.path.isdir(pack_dir):
        shutil.rmtree(pack_dir, ignore_errors=True)
    os.makedirs(tmp_html_dir, exist_ok=True)

    with open(os.path.join(base_dir, "data", "portfolios.json"), encoding="utf-8") as f:
        portfolios = json.load(f)

    # 1. Generate all 500 captions CSV (ending in "Link in bio")
    csv_path = os.path.join(pack_dir, "instagram-all-500-captions.csv")
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as cf:
        w = csv.writer(cf)
        w.writerow(["code", "preview_image", "title", "category", "layout_style", "caption"])
        for p in portfolios:
            cap = (
                f"{p['name']} — {p['role']} ({p['layoutName']})\n"
                f"{p['tagline']}\n\n"
                f"Download this ready-to-use website template (.zip) — Link in bio.\n\n"
                f"#webdesign #websitetemplate #uiux #portfoliodesign #frontend"
            )
            w.writerow([p["code"], f"portfolio-{p['code']}.jpg", p["name"], p["category"], p["layoutName"], cap])

    # 2. Build 10 themed 10-slide carousels (100 slides total at 1080x1350)
    slide_jobs = []
    for cdef in CAROUSEL_DEFS:
        c_dir = os.path.join(pack_dir, f"carousel-{cdef['slug']}")
        os.makedirs(c_dir, exist_ok=True)
        matches = [p for p in portfolios if p["layoutId"] in cdef["match_layouts"]][:10]

        cap_lines = [
            f"{cdef['title']} ({len(matches)} Ready-to-Use Designs)",
            "",
            cdef["subtitle"],
            "Swipe through to see every layout, then download any template as a ready-to-deploy .zip.",
            "",
            "Included in this swipe:",
        ]
        for s_i, p in enumerate(matches):
            slide_num = s_i + 1
            cap_lines.append(f"{slide_num}. {p['name']} ({p['layoutName']})")
            html_name = f"{cdef['slug']}-s{slide_num:02d}.html"
            with open(os.path.join(tmp_html_dir, html_name), "w", encoding="utf-8") as hf:
                hf.write(slide_html(cdef, p, slide_num, len(matches), is_cover=(s_i == 0)))
            out_jpg = os.path.join(c_dir, f"slide-{slide_num:02d}-{p['code']}.jpg")
            slide_jobs.append((f"instagram-pack/_tmp_html/{html_name}", out_jpg))

        cap_lines.extend(["", "Download all templates free — Link in bio.", "", cdef["hashtags"]])
        with open(os.path.join(c_dir, "caption.txt"), "w", encoding="utf-8") as tf:
            tf.write("\n".join(cap_lines))

    # 3. Write Reel exporter HTML
    write_reel_exporter(pack_dir, portfolios)

    # 4. Render all 100 1080x1350 slides via Chrome CDP
    t0 = time.time()
    render_slides(slide_jobs, base_dir)
    shutil.rmtree(tmp_html_dir, ignore_errors=True)
    print(f"Rendered {len(slide_jobs)} Instagram 1080x1350 carousel slides in {time.time() - t0:.1f}s")

    # 5. Package everything into gallerielle-instagram-pack.zip
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_STORED) as zf:
        for root, _, files in os.walk(pack_dir):
            for fn in sorted(files):
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, pack_dir).replace("\\", "/")
                zf.write(full, arcname=f"gallerielle-instagram-pack/{rel}")
    size_mb = os.path.getsize(zip_path) / (1024 * 1024)
    print(f"Created Instagram Pack ZIP: {zip_path} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    main()
