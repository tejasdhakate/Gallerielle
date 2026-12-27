# Gallerielle — 1,000 Curated Website Templates

A showcase platform with **500 original portfolio/web templates** and **500 new Premium multi-industry templates**, served from `index.html`.

## What's Inside
- **Original Templates (`templates/portfolio-001.html` – `500.html`):** 500 standalone sites across 30 architectural layouts (data in [`data/portfolios.json`](data/portfolios.json)).
- **Premium Templates (`templates/premium/premium-001.html` – `500.html`):** 500 standalone sites across **20 industries** (indexed in [`assets/premium/catalog.json`](assets/premium/catalog.json)) plus 7 named showcase pages (including `kara-studio.html`).
  - **6 Distinct Layouts & Font Pairings:** `Editorial` (`Fraunces` + `Plus Jakarta Sans`), `Dark Tech` (`Space Grotesk` + `JetBrains Mono`), `Brutalist` (`Syne` + `IBM Plex Mono`), `Minimal` (`Instrument Serif` + `Inter`), `Warm Craft` (`Playfair Display` + `DM Sans`), `Bold` (`Archivo Black` + `Manrope`).
  - **12 Color Palettes:** Distributed across industries.
  - **Images:** 24 unique local images (11 bespoke in `assets/premium/` + 13 in `assets/`), max 2× reuse (48 photographed Premium templates). Remaining templates use procedural artwork to avoid repetition.
- **Gallery (`index.html`):**
  - Default theme synced with `pages/*.html` (Light `#ffffff` / Dark `#0f0f13`, accent `#ea4c89`).
  - `Premium` section with category filter & pagination alongside the original `Featured` strip and 25-page grid.
  - Live `Desktop / Tablet / Mobile` preview modal, search, filters, likes, views, and downloads.
  - **Auth gate:** Login + email verification required for both original (`.zip`) and Premium (`.html`) downloads.

## Run Locally
```bash
python -m http.server 8080
```

## Regenerating Original Templates
```bash
python generator/data_generator.py
python generator/build_templates.py
python generator/build_gallery.py
python generator/verify.py
```
