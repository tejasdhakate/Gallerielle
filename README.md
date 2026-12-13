# Gallerielle — 100 Portfolio Templates

A curated collection of **100 standalone developer & designer portfolio websites** across **10 distinct architectural systems**, complete with a Dribbble-style showcase browser (`index.html`).

## Highlights
- **100 Unique Personas:** Distinct names, roles, cities, bios, metrics, services, testimonials, and 400 unique case studies in [`data/portfolios.json`](data/portfolios.json).
- **10 Architectural Layouts (10 templates each):**
  - `Bento OS` (`bento-engineer`)
  - `Awwwards Editorial` (`awwwards-editorial`)
  - `Swiss Grid` (`swiss-brutalist`)
  - `Minimal Terminal` (`minimal-terminal`)
  - `Sticky Split` (`split-sticky`)
  - `Gradient SaaS` (`gradient-saas`)
  - `Dark Spotlight` (`dark-spotlight`)
  - `Monograph` (`architectural-monograph`)
  - `Executive Split` (`curved-executive`)
  - `Poster Agency` (`poster-agency`)
- **Gallerielle Gallery (`index.html`):**
  - Dribbble-style 4-column showcase with Light/Dark mode toggle
  - Live scaled `1280×960` template previews + Desktop / Tablet / Mobile modal viewer
  - Horizontal scrollable filter bar & Featured 10 Architectures strip (`Grid` / `Horizontal Line` toggle)
  - Separate per-template `.zip` download buttons (bundles `index.html` + `assets/` ready to deploy)
  - 20 templates per page across 5 pages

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
