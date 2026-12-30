# Gallerielle — Curated Website & Portfolio Templates

A showcase platform featuring **30 unique portfolio & web architecture templates** plus **3 flagship multi-industry showcase templates**, served cleanly from `index.html` with zero duplicate layouts.

## What's Inside
- **Portfolio & Web Architecture Templates (`templates/portfolio-001.html` – `portfolio-030.html`):**
  - 30 distinct architectural layouts (one unique design per architecture, indexed in [`data/portfolios.json`](data/portfolios.json)).
  - 180 globally unique photography assets across portraits, hero banners, and project cards.
- **Premium Flagship Templates (`templates/premium/`):**
  - `ovra-lamp.html` — Matte ceramic pendant lamp flagship with snap-scroll staging.
  - `kara-studio.html` — Architectural luxury fashion atelier with interactive bag drawer.
  - `aarogya-hospital.html` — Serene multispeciality healthcare template.
  - Indexed in [`assets/premium/catalog.json`](assets/premium/catalog.json).
- **Gallery (`index.html`):**
  - Live `Desktop / Tablet / Mobile` preview modal, search, category & layout filters, stats (`api/stats.js`), and verified-user downloads.
  - Light/Dark theme synced across `index.html` and `pages/*.html`.

## Run Locally
```bash
python -m http.server 8080
```

## Regenerating & Verifying Templates
```bash
python generator/build_templates.py
python generator/verify.py
```
