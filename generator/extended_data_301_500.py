import random

RNG_301 = random.Random(20261215)

PALETTES_301 = [
    {"name": "Deep Petrol", "bg": "#041418", "surface": "#0a2228", "surface2": "#10313a", "text": "#e6fcf5", "muted": "#8fb7c0", "accent": "#0ea5e9", "accent2": "#2dd4bf", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Plum Noir", "bg": "#110816", "surface": "#1c0e24", "surface2": "#281533", "text": "#fdf4ff", "muted": "#b89ec4", "accent": "#d946ef", "accent2": "#f43f5e", "border": "rgba(255,255,255,0.12)", "isDark": True},
    {"name": "Forest Moss", "bg": "#07110b", "surface": "#0e1d14", "surface2": "#162b1e", "text": "#ecfdf5", "muted": "#92b09e", "accent": "#22c55e", "accent2": "#a3e635", "border": "rgba(255,255,255,0.10)", "isDark": True},
    {"name": "Graphite Canary", "bg": "#0d0d0f", "surface": "#17171b", "surface2": "#222228", "text": "#fefce8", "muted": "#a1a1aa", "accent": "#eab308", "accent2": "#f97316", "border": "rgba(255,255,255,0.12)", "isDark": True},
    {"name": "Midnight Ruby", "bg": "#14070a", "surface": "#210c11", "surface2": "#301219", "text": "#fff1f2", "muted": "#c29aa3", "accent": "#ef4444", "accent2": "#fb7185", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Copper Slate", "bg": "#0c0f14", "surface": "#151a22", "surface2": "#1e2632", "text": "#fff7ed", "muted": "#94a3b8", "accent": "#f97316", "accent2": "#38bdf8", "border": "rgba(255,255,255,0.10)", "isDark": True},
    {"name": "Saffron Parchment", "bg": "#fdf8ed", "surface": "#ffffff", "surface2": "#f7ebd2", "text": "#23190b", "muted": "#6e5c42", "accent": "#b45309", "accent2": "#dc2626", "border": "rgba(35,25,11,0.12)", "isDark": False},
    {"name": "Cobalt Chalk", "bg": "#f4f7ff", "surface": "#ffffff", "surface2": "#e2eaff", "text": "#0d1633", "muted": "#4b5a82", "accent": "#1d4ed8", "accent2": "#06b6d4", "border": "rgba(13,22,51,0.11)", "isDark": False},
    {"name": "Jade Mist", "bg": "#f1fbf7", "surface": "#ffffff", "surface2": "#dcf4ea", "text": "#0b221a", "muted": "#48685c", "accent": "#059669", "accent2": "#0284c7", "border": "rgba(11,34,26,0.11)", "isDark": False},
    {"name": "Lavender Ink", "bg": "#faf7ff", "surface": "#ffffff", "surface2": "#efe7ff", "text": "#1a0e33", "muted": "#5c4d7a", "accent": "#7c3aed", "accent2": "#db2777", "border": "rgba(26,14,51,0.11)", "isDark": False},
    {"name": "Arctic Cyan", "bg": "#f0f9ff", "surface": "#ffffff", "surface2": "#e0f2fe", "text": "#082032", "muted": "#4b6a80", "accent": "#0369a1", "accent2": "#0d9488", "border": "rgba(8,32,50,0.11)", "isDark": False},
    {"name": "Sand Olive", "bg": "#f7f6f0", "surface": "#ffffff", "surface2": "#e8e7d8", "text": "#1d1f14", "muted": "#5d614a", "accent": "#65a30d", "accent2": "#ca8a04", "border": "rgba(29,31,20,0.12)", "isDark": False},
]

FONTS_301 = [
    {"display": "'DM Serif Display', serif", "body": "'Plus Jakarta Sans', sans-serif", "url": "https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap"},
    {"display": "'Oswald', sans-serif", "body": "'Inter', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Oswald:wght@500;600;700&display=swap"},
    {"display": "'Lora', serif", "body": "'DM Sans', sans-serif", "url": "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=JetBrains+Mono:wght@400;600&family=Lora:ital,wght@0,600;0,700;1,500&display=swap"},
    {"display": "'Rubik', sans-serif", "body": "'Manrope', sans-serif", "url": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Manrope:wght@400;500;600;700&family=Rubik:wght@600;700;800&display=swap"},
    {"display": "'Barlow Condensed', sans-serif", "body": "'Inter', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap"},
]

ANIMS_301 = ["hud-skew", "glass-shimmer", "vinyl-spin", "stream-fade", "bar-grow"]

LAYOUTS_301 = [
    {"id": "fintech-vault", "name": "FinTech Vault", "category": "FinTech & AI", "tone": "Dark"},
    {"id": "ai-agent-studio", "name": "AI Copilot Lab", "category": "FinTech & AI", "tone": "Dark"},
    {"id": "edtech-academy", "name": "EdTech Academy", "category": "Health & Edu", "tone": "Light"},
    {"id": "medtech-clinic", "name": "MedTech Clinic", "category": "Health & Edu", "tone": "Light"},
    {"id": "realestate-luxury", "name": "Luxury Realty", "category": "Real Estate", "tone": "Editorial"},
    {"id": "gaming-esports", "name": "Esports HUD", "category": "Gaming & Music", "tone": "Dark"},
    {"id": "culinary-bistro", "name": "Culinary Bistro", "category": "Culinary & Impact", "tone": "Light"},
    {"id": "devtools-console", "name": "DevTools API", "category": "Development", "tone": "Dark"},
    {"id": "music-festival", "name": "Sound & Label", "category": "Gaming & Music", "tone": "Dark"},
    {"id": "climate-impact", "name": "Climate Impact", "category": "Culinary & Impact", "tone": "Light"},
]

IMG_REAL_ESTATE = [
    ("https://images.unsplash.com/photo-1613490493576-7fde63acd811?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1000&q=80", "assets/editorial-brutalist-mono.jpg"),
    ("https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=1000&q=80", "assets/editorial-brutalist-mono.jpg"),
    ("https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1580587771525-78b9dba3b914?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
]

IMG_FOOD = [
    ("https://images.unsplash.com/photo-1540420773420-3366772f4999?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
]

IMG_GAMING_MUSIC = [
    ("https://images.unsplash.com/photo-1511512578047-dfb367046420?auto=format&fit=crop&w=1000&q=80", "assets/abstract-obsidian-3d.jpg"),
    ("https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1550745165-9bc0b252726f?auto=format&fit=crop&w=1000&q=80", "assets/abstract-emerald-chrome.jpg"),
    ("https://images.unsplash.com/photo-1514525253161-7a46d19cd819?auto=format&fit=crop&w=1000&q=80", "assets/abstract-obsidian-3d.jpg"),
    ("https://images.unsplash.com/photo-1470225620780-dba8ba36b745?auto=format&fit=crop&w=1000&q=80", "assets/abstract-obsidian-3d.jpg"),
]

IMG_EDU_MED = [
    ("https://images.unsplash.com/photo-1521587760476-6c12a4b040da?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1580582932707-520aed937b7b?auto=format&fit=crop&w=1000&q=80", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1541339907198-e08756dedf3f?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1758691461513-88a0aef72160?auto=format&fit=crop&w=1000&q=80", "assets/portrait-male-mono.jpg"),
    ("https://images.unsplash.com/photo-1721329567375-204a9a451f9b?auto=format&fit=crop&w=1000&q=80", "assets/abstract-glass-pastel.jpg"),
]

IMG_FIN_CLIMATE = [
    ("https://images.unsplash.com/photo-1640833906651-6bd1af7aeea3?auto=format&fit=crop&w=1000&q=80", "assets/project-fintech-phone.jpg"),
    ("https://images.unsplash.com/photo-1485470733090-0aae1788d5af?auto=format&fit=crop&w=1000&q=80", "assets/editorial-brutalist-mono.jpg"),
    ("https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1544197150-b99a580bb7a8?auto=format&fit=crop&w=1000&q=80", "assets/abstract-obsidian-3d.jpg"),
]

PORTRAITS_301 = [
    ("https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
    ("https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-studio.jpg"),
    ("https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-mono.jpg"),
    ("https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-light.jpg"),
    ("https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
    ("https://images.unsplash.com/photo-1438761681033-6461ffad8d80?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-light.jpg"),
]

WORDS_A = [
    "Veridian", "Aurelia", "Kestrel", "Tecton", "Zephyrus", "Halcyona", "Cindervale", "Oakhaven",
    "Solarium", "Borealis", "Monolith", "Vanguard", "Caldera", "Saffronia", "Labyrinth", "Palisade",
    "Marigold", "Crescendo", "Hyperion", "Evergreen", "Nocturne", "Terrace", "Catalyst", "Mirage",
    "Citadel", "Orchard", "Trellis", "Compass", "Cascade", "Bellwether", "Keystone", "Alabaster",
    "Paragon", "Alchemy", "Driftwood", "Prismora", "Zenithal", "Sunstone", "Copperfield", "Verdant"
]

WORDS_B = [
    "Vault", "Labs", "Estates", "Clinic", "Academy", "Esports", "Bistro", "Cloud", "Records", "Earth",
    "Capital", "Neural", "Properties", "Care", "School", "Arena", "Kitchen", "Stack", "Sound", "Carbon",
    "Pay", "Mind", "Group", "Health", "Cohort", "Pulse", "Table", "Metrics", "Audio", "Renew"
]

NICHE_ITEMS = {
    "fintech-vault": [
        ("Treasury Yield Vault", "Institutional DeFi", "5.4% APY", "Automated multi-sig treasury sweeps with real-time audit trails."),
        ("Instant FX Settlement", "Cross-Border", "0.2% Fee", "Sub-second USD/EUR/GBP settlement rails for global teams."),
        ("Metal Corporate Card", "Spend Control", "2.5% Cashback", "Programmable virtual cards with live Slack receipt approval."),
        ("Ledger Risk Monitor", "Security", "SOC2 Type II", "Continuous anomaly scoring across custodial and cold wallets."),
    ],
    "ai-agent-studio": [
        ("Autonomous Code Reviewer", "Dev Agent", "4.2x Speed", "Multi-file PR reasoning with deterministic test verification."),
        ("Support Triage Copilot", "CX Automation", "88% Deflect", "Citation-grounded ticket resolution across Zendesk and Linear."),
        ("Voice Sales Qualifier", "Realtime Audio", "320ms Latency", "Natural inbound qualification synced directly to CRM pipelines."),
        ("Document Graph RAG", "Enterprise AI", "99.1% Recall", "Hybrid vector + knowledge-graph retrieval over 10M+ PDFs."),
    ],
    "edtech-academy": [
        ("Systems Engineering Track", "12-Week Cohort", "94% Placement", "Live distributed systems labs in Rust, Go, and Raft consensus."),
        ("Product Design Intensive", "8-Week Studio", "4.9★ Alumni", "From user research and tokens to interactive Framer prototypes."),
        ("Applied LLM Engineering", "6-Week Sprint", "2,400 Grads", "Evaluation harnesses, tool-calling agents, and fine-tuning."),
        ("Frontend Architecture", "Self-Paced Pro", "64 Lessons", "Deep dive into accessibility, React internals, and 60fps UI."),
    ],
    "medtech-clinic": [
        ("Preventive Longevity Panel", "Diagnostics", "120+ Biomarkers", "Comprehensive metabolic, cardiac, and cellular health mapping."),
        ("24/7 Telehealth Triage", "Virtual Care", "< 8 Min Wait", "Board-certified physicians via encrypted HD video consultations."),
        ("Sports Recovery Lab", "Physiotherapy", "97% Recovery", "VO2 max testing, biomechanical gait capture, and custom rehab."),
        ("Digital Care Timeline", "Patient Portal", "HIPAA Ready", "Unified lab trends, prescriptions, and specialist referrals."),
    ],
    "realestate-luxury": [
        ("The Glass Pavilion", "Beverly Hills", "$8.4M", "6,200 sq ft cantilevered travertine residence with infinity pool."),
        ("Nordic Waterfront Villa", "Oslo Fjord", "$4.9M", "Private boat dock, cedar sauna pavilion, and panoramic glazing."),
        ("Tribeca Sky Penthouse", "Manhattan, NY", "$11.2M", "Wrap-around landscaped terrace with private elevator landing."),
        ("Mediterranean Stone Estate", "Mallorca, ES", "$6.1M", "Restored 18th-century finca amidst 14 acres of olive groves."),
    ],
    "gaming-esports": [
        ("Valorant Pro Roster", "Championship", "#1 Seed", "Undefeated split record with 78% map win rate across LAN."),
        ("Apex Telemetry HUD", "Overlay Tech", "240 FPS", "Zero-frame-drop tournament broadcast telemetry & minimap."),
        ("Carbon Pro Mouse", "Hardware", "42g Weight", "8000Hz wireless polling with optical switches and PTFE skates."),
        ("Creator Arena Series", "Live Event", "1.8M Peak", "48-team international invitational streamed in 4K60 HDR."),
    ],
    "culinary-bistro": [
        ("Wood-Fired Neapolitan", "Artisan Dough", "72h Ferment", "San Marzano DOP tomatoes, fior di latte, and charred blister crust."),
        ("Omakase Tasting Flight", "Seasonal Fish", "12 Courses", "Line-caught bluefin, aged akazu rice, and yuzu kosho glaze."),
        ("Truffle Cacio e Pepe", "Handmade Pasta", "Chef Special", "Bronze-die tonnarelli tossed tableside in aged Pecorino wheel."),
        ("Dry-Aged Wagyu Burger", "Grill House", "House Brioche", "45-day aged chuck blend, smoked cheddar, and black garlic aioli."),
    ],
    "devtools-console": [
        ("Edge Telemetry SDK", "Observability", "0.1ms Overhead", "OpenTelemetry-native distributed tracing for Node, Go, and Rust."),
        ("Instant Preview Branches", "CI / CD", "4s Spinup", "Ephemeral database + preview URLs on every GitHub pull request."),
        ("Schema-Safe GraphQL", "API Gateway", "99.999% SLA", "Federated edge caching with automatic breaking-change checks."),
        ("Zero-Trust Secrets Vault", "Security", "AES-256-GCM", "Ephemeral OIDC credentials injected directly at container boot."),
    ],
    "music-festival": [
        ("Midnight Analog LP", "Vinyl Release", "180g Pressing", "10-track warm modular synth and live percussion studio album."),
        ("Solstice Sound Stage", "Live Festival", "45,000 Guests", "3-night spatial sound dome featuring 28 international live acts."),
        ("Dolby Atmos Mastering", "Studio Mix", "24-bit/96kHz", "Immersive spatial audio stems engineered for streaming & cinema."),
        ("Modular Synth Sessions", "Live Stream", "340k Views", "Unedited hardware jam sessions recorded direct to analog tape."),
    ],
    "climate-impact": [
        ("Grid-Scale Solar Micro", "Clean Energy", "420 MW Installed", "Community solar arrays powering 110,000 rural households."),
        ("Kelp Carbon Sequestration", "Ocean Tech", "85k Tons CO2", "Automated offshore regenerative seaweed cultivation rigs."),
        ("Watershed Reforestation", "Biodiversity", "2.4M Trees", "Drone-seeded native canopy restoration tracked via satellite."),
        ("Circular Packaging Loop", "Zero Waste", "-92% Plastic", "Mycelium-molded industrial shipping liners replacing EPS foam."),
    ],
}

CITIES_301 = [
    "Miami, USA", "Singapore", "Boston, USA", "Geneva, CH", "Los Angeles, USA",
    "Seoul, KR", "Milan, IT", "San Diego, USA", "Berlin, DE", "Vancouver, CA",
    "Oslo, NO", "Chicago, USA", "Paris, FR", "Tokyo, JP", "Denver, USA"
]


def build_200_more_301_500(used_names: set, used_titles: set) -> list:
    records = []
    for k in range(200):
        idx = 300 + k  # 300..499 -> code 301..500
        layout = LAYOUTS_301[k % len(LAYOUTS_301)]
        cycle = k // len(LAYOUTS_301)

        if layout["id"] in ("fintech-vault", "ai-agent-studio", "gaming-esports", "devtools-console", "music-festival"):
            pool_p = [p for p in PALETTES_301 if p["isDark"]]
        elif layout["id"] in ("edtech-academy", "medtech-clinic", "culinary-bistro", "climate-impact"):
            pool_p = [p for p in PALETTES_301 if not p["isDark"]]
        else:
            pool_p = PALETTES_301
        palette = pool_p[(k + cycle) % len(pool_p)]

        fonts = FONTS_301[(k + cycle) % len(FONTS_301)]
        anim = ANIMS_301[(k + cycle) % len(ANIMS_301)]
        city = CITIES_301[(k * 3 + cycle) % len(CITIES_301)]
        city_short = city.split(",")[0]

        attempt = 0
        while True:
            wa = WORDS_A[(k + attempt * 5) % len(WORDS_A)]
            wb = WORDS_B[(k * 3 + cycle + attempt * 2) % len(WORDS_B)]
            full_name = f"{wa} {wb}"
            if full_name not in used_names:
                used_names.add(full_name)
                break
            attempt += 1

        portrait, portrait_fb = PORTRAITS_301[(k + cycle) % len(PORTRAITS_301)]

        if layout["id"] in ("realestate-luxury",):
            img_pool = IMG_REAL_ESTATE
            role = "Luxury Real Estate Advisory"
            specialty = "Architectural Estates & Penthouses"
            tagline = f"Curated architectural residences and private estates across {city_short}."
            availability = "Private Viewings Open"
            stats = [{"value": f"${120 + k * 2}M+", "label": "Volume Sold"}, {"value": "48", "label": "Active Estates"}, {"value": "14 Days", "label": "Avg Close"}, {"value": "99%", "label": "Client Trust"}]
        elif layout["id"] in ("culinary-bistro",):
            img_pool = IMG_FOOD
            role = "Contemporary Kitchen & Bistro"
            specialty = "Wood-Fired & Seasonal Tasting"
            tagline = f"Seasonal farm-to-table plates, natural wines, and wood-fired craft in {city_short}."
            availability = "Dinner Reservations Open"
            stats = [{"value": "4.9★", "label": "Dining Rating"}, {"value": "12", "label": "Tasting Courses"}, {"value": "100%", "label": "Local Farms"}, {"value": "2026", "label": "Guide Pick"}]
        elif layout["id"] in ("gaming-esports", "music-festival"):
            img_pool = IMG_GAMING_MUSIC
            role = "Pro Esports & Arena Org" if layout["id"] == "gaming-esports" else "Independent Record Label & Live Stage"
            specialty = "Competitive Gaming & Live Broadcast" if layout["id"] == "gaming-esports" else "Spatial Audio, Vinyl & Festivals"
            tagline = "High-voltage competitive arenas, live broadcasts, and next-gen interactive culture." if layout["id"] == "gaming-esports" else "Boundary-pushing electronic releases, spatial mastering, and global live stages."
            availability = "2027 Tour & Roster Live"
            stats = [{"value": f"{2 + (k % 8)}.4M", "label": "Global Fans"}, {"value": "240Hz", "label": "Broadcast"}, {"value": f"{18 + (k % 20)}", "label": "Artists / Pros"}, {"value": "#1", "label": "Regional Seed"}]
        elif layout["id"] in ("edtech-academy", "medtech-clinic"):
            img_pool = IMG_EDU_MED
            role = "Interactive Tech Academy" if layout["id"] == "edtech-academy" else "Modern Preventive Health Clinic"
            specialty = "Live Cohort Bootcamps & Labs" if layout["id"] == "edtech-academy" else "Diagnostics, Longevity & Virtual Care"
            tagline = "Master modern engineering and product design through live hands-on cohorts." if layout["id"] == "edtech-academy" else "Precision diagnostics and unhurried physician care built for modern life."
            availability = "Spring Cohort Enrolling" if layout["id"] == "edtech-academy" else "Same-Day Visits Available"
            stats = [{"value": "96%", "label": "Completion"}, {"value": "4.9★", "label": "Student Score"}, {"value": f"{12 + (k % 30)}k", "label": "Alumni"}, {"value": "Live", "label": "Mentorship"}] if layout["id"] == "edtech-academy" else [{"value": "< 8m", "label": "Care Wait"}, {"value": "120+", "label": "Biomarkers"}, {"value": "98%", "label": "Patient CSAT"}, {"value": "24/7", "label": "Access"}]
        else:
            img_pool = IMG_FIN_CLIMATE
            role_map = {
                "fintech-vault": ("Institutional Treasury & FinTech", "Multi-Currency Rails & Yield"),
                "ai-agent-studio": ("Autonomous AI Agent Platform", "Multimodal Copilots & RAG"),
                "devtools-console": ("Developer Cloud & API Telemetry", "Edge SDKs & Observability"),
                "climate-impact": ("Climate Tech & Carbon Registry", "Clean Grid & Ocean Restoration"),
            }
            role, specialty = role_map[layout["id"]]
            tagline = f"Next-generation {specialty.lower()} engineered for speed, transparency, and scale."
            availability = "v2.4 Production Live"
            stats = [{"value": "99.99%", "label": "SLA Uptime"}, {"value": f"{10 + (k % 80)}ms", "label": "Global Latency"}, {"value": f"${40 + k}M", "label": "Protected"}, {"value": "SOC2", "label": "Certified"}]

        hero_img, hero_fb = img_pool[(k + cycle) % len(img_pool)]
        bio = f"Headquartered in {city}, {full_name} delivers {specialty.lower()} trusted by ambitious teams and discerning customers worldwide."

        raw_items = NICHE_ITEMS[layout["id"]]
        projects = []
        for p_i, item in enumerate(raw_items):
            b_title, b_cat, b_metric, b_desc = item
            title = f"{b_title} — {wa}" if p_i % 2 == 0 else f"{wa} {b_title}"
            att = 0
            while title in used_titles:
                att += 1
                title = f"{wa} {b_title} #{att}"
            used_titles.add(title)
            p_img, p_fb = img_pool[(k + p_i + cycle) % len(img_pool)]
            projects.append({
                "id": f"proj-{idx+1:03d}-{p_i+1}",
                "title": title,
                "category": b_cat,
                "year": str(2025 + ((k + p_i) % 2)),
                "summary": b_desc,
                "metric": b_metric,
                "image": p_img,
                "imageFallback": p_fb,
                "visualSeed": (idx * 29 + p_i * 47) % 1000,
                "visualStyle": "niche"
            })

        services = [
            {"num": "01", "title": projects[0]["category"], "desc": projects[0]["summary"]},
            {"num": "02", "title": projects[1]["category"], "desc": projects[1]["summary"]},
            {"num": "03", "title": projects[2]["category"], "desc": projects[2]["summary"]},
            {"num": "04", "title": projects[3]["category"], "desc": projects[3]["summary"]},
        ]

        slug = full_name.lower().replace(" ", "-")
        records.append({
            "index": idx + 1,
            "code": f"{idx+1:03d}",
            "filename": f"portfolio-{idx+1:03d}.html",
            "name": full_name,
            "firstName": wa,
            "initials": f"{wa[0]}{wb[0]}".upper(),
            "portrait": portrait,
            "portraitFallback": portrait_fb,
            "heroImage": hero_img,
            "heroFallback": hero_fb,
            "role": role,
            "specialty": specialty,
            "category": layout["category"],
            "city": city,
            "cityShort": city_short,
            "tagline": tagline,
            "bio": bio,
            "availability": availability,
            "email": f"team@{slug}.io",
            "handle": f"@{slug}",
            "layoutId": layout["id"],
            "layoutName": layout["name"],
            "animation": anim,
            "tone": "Dark" if palette["isDark"] else layout["tone"],
            "palette": palette,
            "fonts": fonts,
            "stats": stats,
            "services": services,
            "projects": projects,
            "testimonials": [
                {"quote": f"{full_name} set a completely new benchmark in {specialty.lower()}.", "author": "Jordan Alvarez", "role": "Managing Partner"},
                {"quote": f"Fastest rollout and cleanest experience our team has ever used.", "author": "Elena Lindstrom", "role": "VP Operations"},
            ],
            "skills": [projects[0]["category"], projects[1]["category"], projects[2]["category"], projects[3]["category"], city_short, "Verified"],
            "clients": ["Mercury", "Anthropic", "Stripe", "Vercel", "Raycast"],
        })
    return records
