# Gallerielle — 500 Portfolio & Web Templates

A curated collection of **500 standalone websites** across **30 distinct architectural systems**, complete with a Dribbble-style showcase browser (`index.html`).

## Highlights
- **500 Unique Datasets:** Distinct brands/names, roles, cities, bios, metrics, services, testimonials, and 2,000 unique projects/products in [`data/portfolios.json`](data/portfolios.json).
- **30 Architectural Layouts:**
  - Classic (`001`–`100`): `Bento OS`, `Awwwards Editorial`, `Swiss Grid`, `Minimal Terminal`, `Sticky Split`, `Gradient SaaS`, `Dark Spotlight`, `Monograph`, `Executive Split`, `Poster Agency`
  - Extended (`101`–`300`): `Ad Campaign`, `Product Launch Ad`, `Dev Shell OS`, `Systems Engineer`, `Commerce Store`, `Boutique Shop`, `Kinetic Studio`, `Hospitality & Arch`, `Aurora SaaS`, `Creator Media`
  - Niche (`301`–`500`): `FinTech Vault`, `AI Copilot Lab`, `EdTech Academy`, `MedTech Clinic`, `Luxury Realty`, `Esports HUD`, `Culinary Bistro`, `DevTools API`, `Sound & Label`, `Climate Impact`
- **Gallerielle Gallery (`index.html`):**
  - Dribbble-style 4-column showcase with Light/Dark mode toggle
  - Live scaled `1280×960` template previews + Desktop / Tablet / Mobile modal viewer
  - Horizontal scrollable filter bar & Featured 30 Architectures strip (`Grid` / `Horizontal Line` toggle)
  - Separate per-template `.zip` download buttons (bundles `index.html` + `assets/` ready to deploy)
  - 20 templates per page across 25 pages

## Quick Start
Open `index.html` directly in any browser, or serve locally:

```bash
python -m http.server 8080
```

## Regenerating & Verifying
```bash
python generator/data_generator.py
python generator/build_templates.py
python generator/build_gallery.py
python generator/verify.py
```
