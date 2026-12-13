import random

RNG_EXT = random.Random(20261214)

EXT_PALETTES = [
    {"name": "Cyber Lime", "bg": "#080a07", "surface": "#11160e", "surface2": "#1a2215", "text": "#f7fee7", "muted": "#9ca894", "accent": "#84cc16", "accent2": "#22d3ee", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Crimson Velvet", "bg": "#11070a", "surface": "#1b0d12", "surface2": "#27141b", "text": "#fff1f2", "muted": "#b89da4", "accent": "#f43f5e", "accent2": "#fb923c", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Ocean Abyss", "bg": "#040c14", "surface": "#0b1724", "surface2": "#122336", "text": "#ecfeff", "muted": "#8da9bc", "accent": "#06b6d4", "accent2": "#3b82f6", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Electric Violet", "bg": "#090614", "surface": "#120d26", "surface2": "#1b1438", "text": "#faf5ff", "muted": "#a398bf", "accent": "#a855f7", "accent2": "#ec4899", "border": "rgba(255,255,255,0.12)", "isDark": True},
    {"name": "Espresso Luxury", "bg": "#120d0a", "surface": "#1c1510", "surface2": "#281e17", "text": "#fef3c7", "muted": "#b4a395", "accent": "#d97706", "accent2": "#fbbf24", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Obsidian Mint", "bg": "#060b0a", "surface": "#0d1715", "surface2": "#142320", "text": "#f0fdf4", "muted": "#8fa89f", "accent": "#14b8a6", "accent2": "#4ade80", "border": "rgba(255,255,255,0.10)", "isDark": True},
    {"name": "Matcha Cream", "bg": "#f5f7f0", "surface": "#ffffff", "surface2": "#e6ecdc", "text": "#172011", "muted": "#586350", "accent": "#4d7c0f", "accent2": "#0f766e", "border": "rgba(23,32,17,0.12)", "isDark": False},
    {"name": "Nordic Ice", "bg": "#f2f6fb", "surface": "#ffffff", "surface2": "#e3edf8", "text": "#0b192c", "muted": "#4c6078", "accent": "#0284c7", "accent2": "#6366f1", "border": "rgba(11,25,44,0.11)", "isDark": False},
    {"name": "Coral Pop", "bg": "#fff7f5", "surface": "#ffffff", "surface2": "#ffe8e2", "text": "#231210", "muted": "#725550", "accent": "#e11d48", "accent2": "#f97316", "border": "rgba(35,18,16,0.11)", "isDark": False},
    {"name": "Champagne Stone", "bg": "#f7f4ef", "surface": "#ffffff", "surface2": "#ece5db", "text": "#1d1915", "muted": "#6a6157", "accent": "#9a3412", "accent2": "#ca8a04", "border": "rgba(29,25,21,0.12)", "isDark": False},
    {"name": "Cobalt Crisp", "bg": "#f4f6ff", "surface": "#ffffff", "surface2": "#e4e9ff", "text": "#111636", "muted": "#525a82", "accent": "#3b82f6", "accent2": "#7c3aed", "border": "rgba(17,22,54,0.11)", "isDark": False},
    {"name": "Rose Editorial", "bg": "#fcf5f8", "surface": "#ffffff", "surface2": "#f7e6ee", "text": "#26121b", "muted": "#705360", "accent": "#be185d", "accent2": "#ea580c", "border": "rgba(38,18,27,0.11)", "isDark": False},
]

EXT_FONTS = [
    {"display": "'Fraunces', serif", "body": "'Plus Jakarta Sans', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,600;0,700;1,500&family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap"},
    {"display": "'Bebas Neue', sans-serif", "body": "'Inter', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap"},
    {"display": "'Cormorant Garamond', serif", "body": "'DM Sans', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=DM+Sans:wght@400;500;700&family=JetBrains+Mono:wght@400;600&display=swap"},
    {"display": "'Unbounded', sans-serif", "body": "'Manrope', sans-serif", "url": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Manrope:wght@400;500;600;700&family=Unbounded:wght@600;700&display=swap"},
    {"display": "'Sora', sans-serif", "body": "'Inter', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Sora:wght@600;700;800&display=swap"},
    {"display": "'Archivo Black', sans-serif", "body": "'Space Grotesk', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Archivo+Black&family=JetBrains+Mono:wght@400;600&family=Space+Grotesk:wght@400;500;600;700&display=swap"},
]

ANIMATIONS = ["reveal-up", "tilt-3d", "marquee-kinetic", "aurora-pulse", "type-cursor", "counter-rollup"]

EXT_LAYOUTS = [
    {"id": "ad-campaign-hero", "name": "Ad Campaign", "category": "Business & Ads", "tone": "Dark"},
    {"id": "brand-launch-ads", "name": "Product Launch Ad", "category": "Business & Ads", "tone": "Dark"},
    {"id": "dev-terminal-os", "name": "Dev Shell OS", "category": "Development", "tone": "Dark"},
    {"id": "dev-system-arch", "name": "Systems Engineer", "category": "Development", "tone": "Light"},
    {"id": "commerce-flagship", "name": "Commerce Store", "category": "Shopping & Store", "tone": "Light"},
    {"id": "commerce-editorial", "name": "Boutique Shop", "category": "Shopping & Store", "tone": "Editorial"},
    {"id": "kinetic-studio", "name": "Kinetic Studio", "category": "Branding & Agency", "tone": "Colorful"},
    {"id": "hospitality-editorial", "name": "Hospitality & Arch", "category": "Visual & 3D", "tone": "Light"},
    {"id": "saas-bento-aurora", "name": "Aurora SaaS", "category": "SaaS & Startup", "tone": "Dark"},
    {"id": "creator-media-hub", "name": "Creator Media", "category": "Visual & 3D", "tone": "Dark"},
]

# Fresh verified HTTP-200 Unsplash imagery grouped by domain (plus local assets fallbacks)
IMAGES_SHOPPING = [
    ("https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=900&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=80", "assets/project-fintech-phone.jpg"),
    ("https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=900&q=80", "assets/abstract-obsidian-3d.jpg"),
    ("https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?auto=format&fit=crop&w=900&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1551028719-00167b16eac5?auto=format&fit=crop&w=900&q=80", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1572635196237-14b3f281503f?auto=format&fit=crop&w=900&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1548036328-c9fa89d128fa?auto=format&fit=crop&w=900&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1523293182086-7651a899d37f?auto=format&fit=crop&w=900&q=80", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1680543255843-4d9a84cd5d16?auto=format&fit=crop&w=900&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1747545806166-d1c5ee3d796a?auto=format&fit=crop&w=900&q=80", "assets/editorial-terracotta-arch.jpg"),
]

IMAGES_ADS = [
    ("https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1000&q=80", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1531403009284-440f080d1e12?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1556761175-5973dc0f32e7?auto=format&fit=crop&w=1000&q=80", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1522071820081-009f0129c71c?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1551434678-e076c223a692?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1556740738-b6a63e27c4df?auto=format&fit=crop&w=1000&q=80", "assets/project-fintech-phone.jpg"),
]

IMAGES_DEV = [
    ("https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1544197150-b99a580bb7a8?auto=format&fit=crop&w=1000&q=80", "assets/abstract-obsidian-3d.jpg"),
    ("https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=1000&q=80", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1482062364825-616fd23b8fc1?auto=format&fit=crop&w=1000&q=80", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?auto=format&fit=crop&w=1000&q=80", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1633547136812-6c4baeebbeda?auto=format&fit=crop&w=1000&q=80", "assets/abstract-emerald-chrome.jpg"),
]

IMAGES_OTHER = [
    ("https://images.unsplash.com/photo-1516035069371-29a1b244cc32?auto=format&fit=crop&w=1000&q=80", "assets/editorial-brutalist-mono.jpg"),
    ("https://images.unsplash.com/photo-1590602847861-f357a9332bbc?auto=format&fit=crop&w=1000&q=80", "assets/abstract-obsidian-3d.jpg"),
    ("https://images.unsplash.com/photo-1517838277536-f5f99be501cd?auto=format&fit=crop&w=1000&q=80", "assets/editorial-brutalist-mono.jpg"),
    ("https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1723173330015-3e8eb2bb3333?auto=format&fit=crop&w=1000&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1591192536912-24ebd86c82d3?auto=format&fit=crop&w=1000&q=80", "assets/editorial-brutalist-mono.jpg"),
    ("https://images.unsplash.com/photo-1604999565976-8913ad2ddb7c?auto=format&fit=crop&w=1000&q=80", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1572044162444-ad60f128bdea?auto=format&fit=crop&w=1000&q=80", "assets/project-brand-brochure.jpg"),
]

PORTRAITS_POOL = [
    ("https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
    ("https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-studio.jpg"),
    ("https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-mono.jpg"),
    ("https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-light.jpg"),
    ("https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
    ("https://images.unsplash.com/photo-1438761681033-6461ffad8d80?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-light.jpg"),
    ("https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-studio.jpg"),
    ("https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-mono.jpg"),
    ("https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
    ("https://images.unsplash.com/photo-1491528323818-fdd1faba62cc?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-mono.jpg"),
]

EXT_FIRST_NAMES = [
    "Aarav", "Bianca", "Cedric", "Delilah", "Emilio", "Faye", "Gavin", "Haruka", "Imran", "Jolie",
    "Kael", "Livia", "Malik", "Naomi", "Orion", "Paloma", "Quentin", "Rhea", "Stellan", "Talia",
    "Umar", "Vera", "Wesley", "Ximena", "Yusuf", "Zoe", "Alaric", "Bryn", "Cassian", "Dahlia",
    "Eamon", "Fiona", "Gael", "Heidi", "Idris", "Juno", "Kenzo", "Lana", "Maddox", "Nyx",
    "Otis", "Petra", "Quinn", "Rowan", "Soren-Kai", "Thalia", "Uriel", "Veda", "Wyatt", "Zora"
]

EXT_LAST_NAMES = [
    "Almeida", "Beaumont", "Chauhan", "Davenport", "Espinosa", "Ferrier", "Galloway", "Hashimoto", "Ibarra", "Jarvis",
    "Kulkarni", "Lindstrom", "Montague", "Ndiaye", "Olsen", "Pellegrini", "Quintero", "Rutherford", "Sandoval", "Takagi",
    "Uchida", "Valenti", "Whitaker", "Xiong", "Yilmaz", "Zimmerman", "Bouchard", "Carvalho", "DeLuca", "Erickson",
    "Fitzgerald", "Gomez", "Halvorsen", "Ishikawa", "Johansson", "Kovac", "Lombardi", "MacLeod", "Nakamura", "Okonkwo"
]

STORE_PREFIXES = [
    "Kanso", "Velo", "Soraia", "Nori", "Monocle", "Kuro", "Onda", "Loom", "Bramble", "Vespera",
    "Solis", "Tact", "Aural", "Maren", "Coda", "Sable", "Kova", "Zest", "Riva", "Fable",
    "Hearth", "Knit", "Brava", "Pura", "Mote", "Trove", "Lark", "Cask", "Dune", "Plume",
    "Verve", "Kith", "Eon", "Arbor", "Gilt", "Bespoke", "Silt", "Wren", "Luxe", "Cinder"
]

STORE_SUFFIXES = ["Goods", "Supply", "Objects", "Apparel", "Studio", "Roasters", "Atelier", "Audio", "Home", "Boutique"]

AD_AGENCY_PREFIXES = [
    "Vortex", "Amplify", "Spark", "Signal", "Reach", "Conversion", "Impact", "Velocity", "Beacon", "Prism",
    "Catalyst", "Surge", "Apex", "Nova", "Kinetic", "Pulse", "Northbound", "Pivot", "Momentum", "Launchpad",
    "Hyper", "Focus", "Crest", "Ascend", "Dynamo", "Elevate", "Vector", "Orbit", "Scale", "Shift",
    "Bright", "Bold", "Turbo", "Clear", "Direct", "Peak", "Prime", "Rapid", "Sharp", "True"
]

AD_AGENCY_SUFFIXES = ["Media", "Growth", "Creative", "Ads", "Campaigns", "Partners", "Digital", "Collective", "Lab", "Group"]

SHOP_PRODUCTS = [
    ("Urban Runner Sneaker", "Footwear", "$148", "Lightweight knit runner with sculpted EVA sole and reflective heel tab."),
    ("Chrono Field Watch", "Accessories", "$265", "Brushed 316L titanium case with sapphire crystal and 100m resistance."),
    ("Studio ANC Headphones", "Audio", "$320", "40mm planar drivers, spatial head tracking, and 45-hour USB-C battery."),
    ("Nordic Lounge Chair", "Furniture", "$590", "Steam-bent ash frame paired with bouclé wool upholstery."),
    ("Moto Leather Jacket", "Outerwear", "$420", "Full-grain vegetable-tanned leather with matte gunmetal hardware."),
    ("Acetate Sun Frames", "Eyewear", "$165", "Hand-finished Italian Mazzucchelli acetate with polarized CR-39 lenses."),
    ("Crossbody Utility Bag", "Carry", "$195", "Waterproof ballistic nylon sling with magnetic Fidlock quick-release."),
    ("Amber Cedar Perfume", "Fragrance", "$130", "Small-batch botanical extrait with notes of smoked cedar and bergamot."),
    ("Ceramic Pour-Over Set", "Home & Coffee", "$88", "Hand-thrown stoneware dripper and double-wall tasting carafe."),
    ("Botanical Serum Kit", "Skincare", "$112", "Cold-pressed squalane, niacinamide, and desert cactus hydration duo."),
]

AD_CAMPAIGNS = [
    ("Q4 Paid Social Funnel", "Meta & TikTok Ads", "3.8x ROAS", "Creative sprint across 24 UGC hooks and dynamic carousel retargeting."),
    ("Global Product Launch", "Omnichannel Ad", "+142% Leads", "Full-funnel launch film, interactive landing page, and search capture."),
    ("B2B Pipeline Engine", "LinkedIn & ABM", "-38% CAC", "Account-based ad creative and high-intent demo conversion flow."),
    ("Retail Holiday Blitz", "Shopping & Search", "$1.4M Rev", "Feed optimization, seasonal promo banners, and checkout CRO."),
    ("SaaS Trial Accelerator", "YouTube & Display", "2.9x CTR", "Motion ad bumpers paired with personalized onboarding landing pages."),
    ("Brand Awareness Takeover", "OOH & Digital", "18M Reach", "Bold typographic billboards, DOOH motion loops, and PR landing hub."),
]

DEV_REPOS = [
    ("edge-kv-engine", "Rust · Tokio", "14.2k ★", "Zero-copy distributed key-value store with Raft consensus and 0.3ms p99."),
    ("react-motion-grid", "TypeScript · React", "8.9k ★", "60fps layout-animation primitives with zero runtime CSS overhead."),
    ("llm-trace-cli", "Go · OpenTelemetry", "6.4k ★", "Terminal profiler for streaming token latency, cost, and tool calls."),
    ("shader-canvas-kit", "WebGL · GLSL", "5.1k ★", "Composable post-processing shaders and noise fields for interactive web."),
    ("pg-zero-downtime", "PostgreSQL · Python", "4.7k ★", "Automated lock-safe schema migrator for high-throughput Postgres clusters."),
    ("swift-biometric-pay", "Swift · iOS", "3.8k ★", "Drop-in Passkey and FaceID checkout SDK with strict Keychain isolation."),
]

OTHER_WORKS = [
    ("Kyoto Timber Pavilion", "Architecture", "ArchDaily Top 10", "Passive-solar cypress residence overlooking terraced bamboo gardens."),
    ("Analog Monochrome Series", "Photography", "Exhibition NYC", "Medium-format silver gelatin portraits shot across 6 coastal cities."),
    ("Founder Unfiltered Pod", "Media & Audio", "1.2M Plays", "Weekly 45-minute technical interviews with bootstrapped software founders."),
    ("Solstice Boutique Hotel", "Hospitality", "98% Occupancy", "24-suite desert sanctuary with mineral bathhouse and tasting kitchen."),
    ("Kinetic Strength Club", "Fitness Studio", "4,200 Members", "Biometric training studio combining strength telemetry and recovery labs."),
    ("Roast & Ritual Cafe", "Culinary Brand", "4.9★ Rated", "Single-origin Nordic espresso bar and micro-bakery storefront."),
]

CITIES_EXT = [
    "Austin, USA", "Seattle, USA", "Amsterdam, NL", "Copenhagen, DK", "Tokyo, JP",
    "London, UK", "Melbourne, AU", "Montreal, CA", "Zurich, CH", "Seoul, KR",
    "Lisbon, PT", "Madrid, ES", "Singapore", "Stockholm, SE", "Brooklyn, USA"
]


def build_200_extended(used_names: set, used_titles: set) -> list:
    records = []
    for k in range(200):
        idx = 100 + k  # 100..299 -> code 101..300
        layout = EXT_LAYOUTS[k % len(EXT_LAYOUTS)]
        cycle = k // len(EXT_LAYOUTS)  # 0..19
        palette = EXT_PALETTES[(k + cycle) % len(EXT_PALETTES)]
        if layout["id"] in ("ad-campaign-hero", "brand-launch-ads", "dev-terminal-os", "saas-bento-aurora", "creator-media-hub"):
            dark_only = [p for p in EXT_PALETTES if p["isDark"]]
            palette = dark_only[(k + cycle) % len(dark_only)]
        elif layout["id"] in ("commerce-flagship", "dev-system-arch", "hospitality-editorial"):
            light_only = [p for p in EXT_PALETTES if not p["isDark"]]
            palette = light_only[(k + cycle) % len(light_only)]

        fonts = EXT_FONTS[(k + cycle) % len(EXT_FONTS)]
        anim = ANIMATIONS[(k + cycle) % len(ANIMATIONS)]
        city = CITIES_EXT[(k * 3 + cycle) % len(CITIES_EXT)]
        city_short = city.split(",")[0]

        # Unique brand/person name per category
        attempt = 0
        while True:
            if layout["category"] == "Shopping & Store":
                p1 = STORE_PREFIXES[(k + attempt * 5) % len(STORE_PREFIXES)]
                p2 = STORE_SUFFIXES[(k * 3 + cycle + attempt) % len(STORE_SUFFIXES)]
                full_name = f"{p1} {p2}"
                first_name = p1
            elif layout["category"] == "Business & Ads":
                p1 = AD_AGENCY_PREFIXES[(k + attempt * 7) % len(AD_AGENCY_PREFIXES)]
                p2 = AD_AGENCY_SUFFIXES[(k * 3 + cycle + attempt) % len(AD_AGENCY_SUFFIXES)]
                full_name = f"{p1} {p2}"
                first_name = p1
            else:
                fn = EXT_FIRST_NAMES[(k + attempt) % len(EXT_FIRST_NAMES)]
                ln = EXT_LAST_NAMES[(k * 5 + cycle + attempt * 3) % len(EXT_LAST_NAMES)]
                full_name = f"{fn} {ln}"
                first_name = fn
            if full_name not in used_names:
                used_names.add(full_name)
                break
            attempt += 1

        portrait, portrait_fb = PORTRAITS_POOL[(k * 3 + cycle) % len(PORTRAITS_POOL)]

        # Domain-specific copy, image pools, and 4 unique items
        if layout["category"] == "Shopping & Store":
            role = "Curated E-Commerce Flagship" if layout["id"] == "commerce-flagship" else "Boutique Design Store"
            specialty = "Direct-to-Consumer & Tactile Goods"
            tagline = "Thoughtfully engineered everyday objects, small-batch apparel, and tactile essentials."
            bio = f"Shipped worldwide from our {city_short} studio with complimentary express delivery, 30-day returns, and lifetime repair care."
            img_pool = IMAGES_SHOPPING
            source_items = RNG_EXT.sample(SHOP_PRODUCTS, 4)
            availability = "New Season Drop Live"
            stats = [
                {"value": f"{24 + (k % 40)}k+", "label": "Orders Shipped"},
                {"value": "4.9★", "label": "Verified Rating"},
                {"value": "48h", "label": "Global Dispatch"},
                {"value": "100%", "label": "Sustainable Pack"},
            ]
            skills = ["Free Shipping", "30-Day Returns", "Organic Materials", "Apple Pay", "2-Yr Warranty", "Express Global"]
        elif layout["category"] == "Business & Ads":
            role = "Performance Ads & Growth Agency" if layout["id"] == "ad-campaign-hero" else "Commercial Product Launch"
            specialty = "Paid Media, Creative Sprints & CRO"
            tagline = "High-converting business ad campaigns engineered for measurable ROAS and rapid scale."
            bio = f"Our {city_short} growth team pairs thumb-stopping ad creative with high-velocity landing funnels to turn ad spend into predictable revenue."
            img_pool = IMAGES_ADS
            source_items = RNG_EXT.sample(AD_CAMPAIGNS, 4)
            availability = "Accepting Q1 Ad Retainers"
            stats = [
                {"value": f"{3 + (k % 4)}.{(k % 9)}x", "label": "Avg Client ROAS"},
                {"value": f"${12 + (k % 35)}M+", "label": "Ad Spend Managed"},
                {"value": "+140%", "label": "Landing Lift"},
                {"value": "48h", "label": "Creative Turnaround"},
            ]
            skills = ["Meta Ads", "Google Search", "TikTok Creative", "Landing CRO", "UGC Production", "A/B Testing"]
        elif layout["category"] == "Development":
            role = "Staff Systems & Cloud Engineer" if layout["id"] == "dev-system-arch" else "Full-Stack & Open Source Developer"
            specialty = "Rust, TypeScript, Distributed Systems & AI"
            tagline = "Building resilient low-latency infrastructure, developer tooling, and clean web software."
            bio = f"Principal software engineer in {city_short} focused on memory-safe backends, deterministic builds, and open-source developer experience."
            img_pool = IMAGES_DEV
            source_items = RNG_EXT.sample(DEV_REPOS, 4)
            availability = "Open for Staff / Advisory"
            stats = [
                {"value": f"{18 + (k % 25)}k+", "label": "GitHub Stars"},
                {"value": "0.4ms", "label": "Edge p99 Latency"},
                {"value": f"{4 + (k % 10)} Yrs", "label": "Systems Eng"},
                {"value": "99.99%", "label": "Prod Uptime"},
            ]
            skills = ["Rust", "TypeScript", "Go", "Kubernetes", "PostgreSQL", "WebAssembly"]
        else:
            role_opts = {
                "kinetic-studio": ("Kinetic Motion & Brand Studio", "3D Motion, Identity & Interactive Web"),
                "hospitality-editorial": ("Architecture & Hospitality Studio", "Spatial Design, Dining & Boutique Stays"),
                "saas-bento-aurora": ("AI & Cloud SaaS Platform", "Workflow Automation & Realtime Analytics"),
                "creator-media-hub": ("Director, Photographer & Podcast Host", "Editorial Film, Audio & Visual Stories"),
            }
            role, specialty = role_opts[layout["id"]]
            tagline = f"Crafting expressive {specialty.lower()} experiences from {city_short} to global audiences."
            bio = f"Independent studio and creative practice in {city_short} blending editorial storytelling, interactive motion, and modern digital architecture."
            img_pool = IMAGES_OTHER
            source_items = RNG_EXT.sample(OTHER_WORKS, 4)
            availability = "Booking 2027 Commissions"
            stats = [
                {"value": f"{35 + (k % 60)}+", "label": "Releases"},
                {"value": f"{5 + (k % 9)} Yrs", "label": "Practice"},
                {"value": "99%", "label": "Satisfaction"},
                {"value": f"{14 + (k % 30)}+", "label": "Global Partners"},
            ]
            skills = ["Art Direction", "Creative Dev", "Motion", "Editorial", "Strategy", "Production"]

        hero_img, hero_fb = img_pool[(k + cycle) % len(img_pool)]

        projects = []
        for p_i, item in enumerate(source_items):
            base_name, item_cat, item_metric, item_desc = item
            p_att = 0
            while True:
                if p_att == 0:
                    title = f"{base_name} · {first_name}" if (k + p_i) % 2 == 0 else f"{first_name} {base_name}"
                else:
                    title = f"{base_name} v{p_att + 1} ({first_name})"
                if title not in used_titles:
                    used_titles.add(title)
                    break
                p_att += 1
            p_img, p_fb = img_pool[(k + p_i * 2 + cycle) % len(img_pool)]
            projects.append({
                "id": f"proj-{idx+1:03d}-{p_i+1}",
                "title": title,
                "category": item_cat,
                "year": str(2024 + ((k + p_i) % 3)),
                "summary": item_desc,
                "metric": item_metric,
                "image": p_img,
                "imageFallback": p_fb,
                "visualSeed": (idx * 23 + p_i * 41) % 1000,
                "visualStyle": ["photo", "ui", "card", "split"][p_i % 4]
            })

        services = [
            {"num": "01", "title": f"{skills[0]} & {skills[1]}", "desc": f"End-to-end execution tailored for {specialty.lower()}."},
            {"num": "02", "title": f"{skills[2]} Strategy", "desc": "High-craft delivery engineered for speed, clarity, and conversion."},
            {"num": "03", "title": f"{skills[3]} Systems", "desc": "Scalable foundations built with modern tooling and zero bloat."},
            {"num": "04", "title": f"{skills[4]} Launch", "desc": "Dedicated sprint support from concept through production rollout."},
        ]

        slug = full_name.lower().replace(" ", "-").replace("'", "")
        email = f"hello@{slug}.co"
        handle = f"@{slug}"
        initials = "".join(w[0] for w in full_name.split()[:2]).upper()

        records.append({
            "index": idx + 1,
            "code": f"{idx+1:03d}",
            "filename": f"portfolio-{idx+1:03d}.html",
            "name": full_name,
            "firstName": first_name,
            "initials": initials,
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
            "email": email,
            "handle": handle,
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
                {"quote": f"Partnering with {full_name} transformed our conversion rate and product quality inside two weeks.", "author": f"{EXT_FIRST_NAMES[(k+7)%len(EXT_FIRST_NAMES)]} {EXT_LAST_NAMES[(k+3)%len(EXT_LAST_NAMES)]}", "role": "VP Growth"},
                {"quote": f"Unmatched attention to detail across architecture, visual craft, and speed.", "author": f"{EXT_FIRST_NAMES[(k+13)%len(EXT_FIRST_NAMES)]} {EXT_LAST_NAMES[(k+9)%len(EXT_LAST_NAMES)]}", "role": "Founder & CEO"},
            ],
            "skills": skills,
            "clients": ["Stripe", "Linear", "Vercel", "Raycast", "Figma"],
        })
    return records
