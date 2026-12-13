import json
import os
import random
from extended_data import build_200_extended
from extended_data_301_500 import build_200_more_301_500

RNG = random.Random(20261213)

FIRST_NAMES = [
    ("William", "m"), ("Jawad", "m"), ("Rafayel", "m"), ("Jane", "f"), ("Michle", "m"),
    ("Robert", "m"), ("James", "m"), ("Maya", "f"), ("Mateo", "m"), ("Aisha", "f"),
    ("Lukas", "m"), ("Kenji", "m"), ("Sofia", "f"), ("Tariq", "m"), ("Priya", "f"),
    ("Liam", "m"), ("Elena", "f"), ("Noah", "m"), ("Zara", "f"), ("Omar", "m"),
    ("Chloe", "f"), ("Daniel", "m"), ("Nadia", "f"), ("Vikram", "m"), ("Hannah", "f"),
    ("Lucas", "m"), ("Amara", "f"), ("Felix", "m"), ("Mei", "f"), ("Sebastian", "m"),
    ("Layla", "f"), ("Ethan", "m"), ("Yuki", "f"), ("Clara", "f"), ("Arjun", "m"),
    ("Nina", "f"), ("Julian", "m"), ("Sana", "f"), ("Theo", "m"), ("Isabel", "f"),
    ("Rohan", "m"), ("Freya", "f"), ("Kofi", "m"), ("Daria", "f"), ("Milo", "m"),
    ("Ananya", "f"), ("Oscar", "m"), ("Leila", "f"), ("Caleb", "m"), ("Hana", "f"),
    ("Darius", "m"), ("Sienna", "f"), ("Kiran", "m"), ("Eva", "f"), ("Rafael", "m"),
    ("Tessa", "f"), ("Samir", "m"), ("Mina", "f"), ("Gabriel", "m"), ("Rina", "f"),
    ("Ibrahim", "m"), ("Avery", "f"), ("Nikolai", "m"), ("Klara", "f"), ("Dev", "m"),
    ("Camille", "f"), ("Jonas", "m"), ("Zainab", "f"), ("Victor", "m"), ("Nora", "f"),
    ("Aditya", "m"), ("Iris", "f"), ("Hugo", "m"), ("Fatima", "f"), ("Leon", "m"),
    ("Mei-Ling", "f"), ("Gideon", "m"), ("Yara", "f"), ("Tobias", "m"), ("Noor", "f"),
    ("Siddharth", "m"), ("Audrey", "f"), ("Roman", "m"), ("Salma", "f"), ("Jasper", "m"),
    ("Keiko", "f"), ("Matteo", "m"), ("Ines", "f"), ("Declan", "m"), ("Alina", "f"),
    ("Karan", "m"), ("Helena", "f"), ("Bram", "m"), ("Soraya", "f"), ("Elias", "m"),
    ("Linnea", "f"), ("Farhan", "m"), ("Beatrice", "f"), ("Soren", "m"), ("Valentina", "f")
]

LAST_NAMES = [
    "Hayes", "Ahmed", "Hasan", "Williamson", "Collins", "Smith", "Ross", "Lin", "Silva", "Patel",
    "Weber", "Sato", "Rossi", "Al-Mansoor", "Nair", "O'Connor", "Novak", "Mercer", "Khoury", "Farooq",
    "Laurent", "Park", "Bensaid", "Mehta", "Lindqvist", "Moreau", "Okafor", "Richter", "Tanaka", "Vargas",
    "Haddad", "Brooks", "Takahashi", "Dupont", "Rao", "Kowalski", "Vance", "Malik", "Fischer", "Mendoza",
    "Kapoor", "Solberg", "Mensah", "Petrova", "Grant", "Desai", "Eriksson", "Aziz", "Sterling", "Cho",
    "Volkov", "Bennett", "Verma", "Sorensen", "Costa", "Alvarez", "Qureshi", "Kwon", "Navarro", "Morita",
    "Siddiqui", "Monroe", "Morozov", "Bauer", "Sharma", "Lefevre", "Berg", "Raza", "Castellano", "Holm",
    "Joshi", "Sinclair", "Delgado", "Nasser", "Keller", "Wong", "Ashford", "Mansour", "Krause", "Darwish",
    "Bhatia", "Vasseur", "Orlov", "Zaki", "Fletcher", "Watanabe", "Conti", "Pereira", "Gallagher", "Popescu",
    "Khanna", "Lindholm", "De Vries", "Tehrani", "Strand", "Bergstrom", "Iqbal", "Marchetti", "Dahl", "Cruz"
]

CITIES = [
    "New York, USA", "San Francisco, USA", "London, UK", "Berlin, Germany", "Tokyo, Japan",
    "Toronto, Canada", "Amsterdam, Netherlands", "Singapore", "Stockholm, Sweden", "Paris, France",
    "Zurich, Switzerland", "Austin, USA", "Barcelona, Spain", "Seoul, South Korea", "Melbourne, Australia",
    "Dubai, UAE", "Dhaka, Bangladesh", "Bengaluru, India", "Lisbon, Portugal", "Copenhagen, Denmark",
    "Milan, Italy", "Dublin, Ireland", "Warsaw, Poland", "Buenos Aires, Argentina", "Chicago, USA"
]

ROLES = [
    ("Principal Product Designer", "Design Systems & Core UX"),
    ("Staff Frontend Engineer", "TypeScript, React & Edge Runtime"),
    ("Creative Technologist", "WebGL, Shaders & Interactive Motion"),
    ("Brand & Identity Director", "Visual Systems & Editorial Direction"),
    ("Full-Stack Architect", "Distributed Systems & Product UI"),
    ("Senior UI/UX Designer", "Fintech, Mobile & SaaS Flows"),
    ("Design Engineer", "Micro-interactions & Component Kits"),
    ("Art Director", "Editorial, Typography & Campaigns"),
    ("AI Product Designer", "Agentic Interfaces & Multimodal UX"),
    ("SaaS Growth Designer", "Conversion Architecture & Dashboards"),
    ("Architectural Visualist", "Spatial Design & Digital Monographs"),
    ("Digital Studio Founder", "Websites, Apps & Brand Worlds"),
    ("Mobile Product Lead", "iOS, Android & Consumer Fintech"),
    ("Frontend Systems Lead", "Accessibility, Performance & Design Ops"),
    ("Brand Strategist", "Positioning, Packaging & Launch Kits"),
    ("E-Commerce Architect", "Headless Storefronts & Luxury Retail"),
    ("Creative Developer", "GSAP Choreography & Narrative Web"),
    ("Visual Systems Lead", "Enterprise UX & Multi-brand Tokens"),
    ("3D & Spatial Designer", "Product Visualization & Interactive 3D"),
    ("Editorial Designer", "Monographs, Print & Digital Publications"),
]

TAGLINES = [
    "Designing resilient digital products and high-velocity interfaces for ambitious teams.",
    "Engineering calm, sub-50ms web experiences where typography meets systems thinking.",
    "Shaping category-defining SaaS platforms, mobile fintech apps, and design languages.",
    "Independent creative direction for architecture, culture, and modern software companies.",
    "Turning complex enterprise workflows into intuitive, measurable product experiences.",
    "Bridging design systems and production TypeScript from zero-to-one through Series C.",
    "Where Swiss grid discipline intersects with expressive digital storytelling.",
    "Partnering with technical founders to ship flagship interfaces twice as fast.",
    "Obsessed with tactile micro-interactions, crisp type hierarchy, and conversion metrics.",
    "Building calm financial software, developer consoles, and editorial web flagships.",
    "Translating brand ambition into sharp digital products and timeless print systems.",
    "Architecting human-centered software ecosystems for AI, healthcare, and climate tech.",
    "Minimalist aesthetics backed by rigorous user research and production engineering.",
    "Curating high-craft digital monographs, spatial showcases, and studio portfolios.",
    "Crafting intuitive consumer tools that millions of people open every single day.",
    "Precision frontend architecture paired with editorial art direction.",
    "Helping modern startups elevate their product surface, story, and revenue.",
    "Systematic visual craft built for speed, clarity, and enduring brand equity.",
    "From interactive Figma prototypes to 100-Lighthouse production deployments.",
    "Designing software that feels inevitable, physical, and unmistakably intentional."
]

BIO_OPENERS = [
    "Over the past {years} years, I have partnered with founders, CTOs, and creative studios across {city_short} to ship {projects}+ production products.",
    "Based in {city_short}, my practice unites {specialty} with pragmatic engineering—helping teams launch flagship experiences in weeks.",
    "With {years} years specializing in {specialty}, I focus on removing cognitive friction so core product value lands immediately.",
    "Working at the intersection of {specialty} and systematic architecture, trusted by seed-stage startups and global product organizations.",
    "After leading product and design initiatives in {city_short}, I now collaborate directly with select teams on high-impact launches."
]

SERVICE_POOL = [
    ("Product UI/UX Architecture", "End-to-end user journeys, information architecture, and high-fidelity product interfaces."),
    ("Design Systems & Tokens", "Multi-brand Figma libraries, semantic tokens, and accessible React component primitives."),
    ("Full-Stack Engineering", "Production TypeScript, Next.js App Router, edge APIs, and 100-Lighthouse optimization."),
    ("Brand Identity & Guidelines", "Wordmarks, typographic scales, art direction, and comprehensive digital brand books."),
    ("Framer & Webflow Builds", "Responsive flagship marketing sites with fluid motion and clean CMS architecture."),
    ("Mobile Product Design", "Native iOS and Android flows engineered for fintech, health, and consumer utility."),
    ("SaaS Onboarding & CRO", "Activation funnel audits, dashboard simplification, and conversion-focused landing systems."),
    ("Motion & Interactive Web", "60fps micro-interactions, GSAP choreography, and tactile WebGL/canvas accents."),
    ("AI Copilot Interfaces", "Streaming response patterns, canvas editors, prompt workflows, and confidence controls."),
    ("UX & Code Audits", "Deep heuristic and performance tear-downs with prioritized shipping roadmaps."),
    ("Editorial & Print Systems", "Digital monographs, lookbooks, architectural brochures, and exhibition catalogs."),
    ("Zero-to-One Launch Kits", "Interactive prototypes, investor decks, launch films, and production MVP builds.")
]

PROJECT_PREFIXES = [
    "Kinetix", "Veloce", "Lumina", "Solstice", "Nordic", "Monolith", "Aether", "Pulse", "Canvas", "Meridian",
    "Obsidian", "Atelier", "Prism", "Horizon", "Vertex", "Cinder", "Halcyon", "Kroma", "Strata", "Zephyr",
    "Orbit", "Sable", "Forma", "Vesper", "Nimbus", "Terra", "Cortex", "Lyric", "Quarry", "Marrow",
    "Helios", "Boreal", "Cadence", "Fjord", "Onyx", "Verve", "Tactile", "Signal", "Harbor", "Echo",
    "Cobalt", "Saffron", "Atlas", "Pollen", "Rift", "Lattice", "Pebble", "Summit", "Grove", "Beacon"
]

PROJECT_DOMAINS = [
    ("Fintech Treasury", "Mobile & Web", "Re-architecting multi-currency treasury transfers and instant yield vaults.", "+42% activation"),
    ("AI Research Canvas", "SaaS Platform", "Unified spatial workspace for citation graphs, streaming synthesis, and docs.", "3.4x retention"),
    ("Architecture Monograph", "Editorial Web", "Interactive digital monograph and spatial archive for a Zurich practice.", "Awwwards SOTD"),
    ("Institutional Trading UI", "Web Terminal", "Sub-second order book analytics with keyboard-first dark-mode ergonomics.", "$180M volume"),
    ("Botanical Skincare", "Headless Commerce", "Editorial storefront with diagnostic ritual builder and zero-latency checkout.", "+64% AOV"),
    ("Cloud Observability", "Design System", "Multi-product token library and trace telemetry UI for 40+ engineering teams.", "50% faster UI"),
    ("Developer Platform", "Marketing + Docs", "High-converting product narrative with live API playground and pricing matrix.", "+38% signups"),
    ("Circadian Audio App", "iOS / Android", "Spatial soundscapes, biometric sleep insights, and Apple Watch companion.", "4.9★ rating"),
    ("Cultural Studio Identity", "Brand System", "Typography-first identity, kinetic posters, and modular case study engine.", "4x inbound"),
    ("Autonomous Fleet Ops", "Enterprise UX", "Live geospatial dispatch, exception triage, and automated customs workflows.", "-45% task time"),
    ("Browser Audio DAW", "Desktop WebApp", "Low-latency WebAudio synthesizer with modular patch routing and dark glass UI.", "120k creators"),
    ("Carbon Telemetry", "Data Visualization", "Satellite emissions dashboard with crisp geospatial layers and ESG exports.", "Series A closed"),
    ("Minimalist Furniture", "Digital Lookbook", "Swiss-grid digital catalog and spatial room preview for bespoke craft.", "+51% inquiries"),
    ("Clinical Care Portal", "Health Product", "Accessible patient intake, HD video consults, and longitudinal care timelines.", "98% CSAT"),
    ("Boutique Hospitality", "Web Experience", "Atmospheric editorial storytelling and friction-free 3-step suite booking.", "+72% direct"),
    ("Seed Launch OS", "Brand & Product", "Complete visual identity, interactive product tour, and investor portal.", "$4.2M raised")
]

CLIENT_COMPANIES = [
    "Linearity Labs", "Northstar Ventures", "Vanguard Studio", "Kinetix AI", "Oakhaven Capital",
    "Saffron Commerce", "Aether Cloud", "Atelier Nord", "Pulse Health", "Meridian Robotics",
    "Strata Financial", "Forma Collective", "Cobalt Systems", "Halcyon Media", "Boreal Energy",
    "Nimbus Pay", "Verge Architecture", "Helios Bio", "Cadence Audio", "Atlas Freight"
]

TESTIMONIAL_QUOTES = [
    "Rare combination of razor-sharp visual taste and deep engineering rigor. Shipped ahead of schedule and doubled activation.",
    "Transformed a fragmented SaaS console into a flagship product our enterprise buyers highlight on every sales call.",
    "Every typographic choice and interaction felt intentional. Our Series A launch felt unmistakably category-leading.",
    "Collaborating felt like adding a staff-level co-founder—fast iterations, clean PRs, and obsessive craft.",
    "Elevated our entire studio presence. Within three weeks of launch we closed two new annual retainers.",
    "Cleanest Figma-to-TypeScript handoff our engineering org has ever experienced. Zero visual drift in production."
]

LAYOUT_STYLES = [
    {"id": "bento-engineer", "name": "Bento OS", "tone": "Dark"},
    {"id": "awwwards-editorial", "name": "Awwwards Editorial", "tone": "Dark"},
    {"id": "swiss-brutalist", "name": "Swiss Grid", "tone": "Editorial"},
    {"id": "minimal-terminal", "name": "Minimal Terminal", "tone": "Light"},
    {"id": "split-sticky", "name": "Sticky Split", "tone": "Hybrid"},
    {"id": "gradient-saas", "name": "Gradient SaaS", "tone": "Colorful"},
    {"id": "dark-spotlight", "name": "Dark Spotlight", "tone": "Dark"},
    {"id": "architectural-monograph", "name": "Monograph", "tone": "Light"},
    {"id": "curved-executive", "name": "Executive Split", "tone": "Hybrid"},
    {"id": "poster-agency", "name": "Poster Agency", "tone": "Colorful"},
]

PALETTES = [
    {"name": "Amber Obsidian", "bg": "#09090b", "surface": "#121216", "surface2": "#1b1b22", "text": "#fafafa", "muted": "#a1a1aa", "accent": "#f97316", "accent2": "#fbbf24", "border": "rgba(255,255,255,0.10)", "isDark": True},
    {"name": "Emerald Carbon", "bg": "#060908", "surface": "#0e1513", "surface2": "#16211d", "text": "#f3f6f4", "muted": "#91a39b", "accent": "#10b981", "accent2": "#34d399", "border": "rgba(255,255,255,0.10)", "isDark": True},
    {"name": "Titanium Gold", "bg": "#0a0a09", "surface": "#141311", "surface2": "#1e1c19", "text": "#f7f5f0", "muted": "#a8a29e", "accent": "#eab308", "accent2": "#fde047", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Cobalt Night", "bg": "#070913", "surface": "#0f1224", "surface2": "#171c36", "text": "#f8fafc", "muted": "#94a3b8", "accent": "#6366f1", "accent2": "#38bdf8", "border": "rgba(255,255,255,0.11)", "isDark": True},
    {"name": "Swiss Paper", "bg": "#f6f5f0", "surface": "#ffffff", "surface2": "#ebe9e1", "text": "#111111", "muted": "#5c5c57", "accent": "#e11d48", "accent2": "#111111", "border": "rgba(17,17,17,0.14)", "isDark": False},
    {"name": "Warm Alabaster", "bg": "#faf7f2", "surface": "#ffffff", "surface2": "#f1ebe0", "text": "#1c1917", "muted": "#68625d", "accent": "#ea580c", "accent2": "#9a3412", "border": "rgba(28,25,23,0.11)", "isDark": False},
    {"name": "Linear Slate", "bg": "#f8fafc", "surface": "#ffffff", "surface2": "#eef2ff", "text": "#0f172a", "muted": "#475569", "accent": "#2563eb", "accent2": "#4f46e5", "border": "rgba(15,23,42,0.10)", "isDark": False},
    {"name": "Terracotta Monograph", "bg": "#f8f3ec", "surface": "#ffffff", "surface2": "#efe2d3", "text": "#1e1612", "muted": "#6b594f", "accent": "#b45309", "accent2": "#c2410c", "border": "rgba(30,22,18,0.12)", "isDark": False},
    {"name": "Iris Mist", "bg": "#f5f4ff", "surface": "#ffffff", "surface2": "#eae6ff", "text": "#14112b", "muted": "#595478", "accent": "#7c3aed", "accent2": "#ec4899", "border": "rgba(20,17,43,0.10)", "isDark": False},
    {"name": "Sage Archive", "bg": "#f3f6f2", "surface": "#ffffff", "surface2": "#e3ebe1", "text": "#131b15", "muted": "#526055", "accent": "#15803d", "accent2": "#0d9488", "border": "rgba(19,27,21,0.11)", "isDark": False},
]

FONT_PAIRINGS = [
    {"display": "'Space Grotesk', sans-serif", "body": "'Inter', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Space+Grotesk:wght@500;600;700&display=swap"},
    {"display": "'Syne', sans-serif", "body": "'Plus Jakarta Sans', sans-serif", "url": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap"},
    {"display": "'Playfair Display', serif", "body": "'DM Sans', sans-serif", "url": "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=JetBrains+Mono:wght@400;600&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap"},
    {"display": "'Instrument Serif', serif", "body": "'Inter', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap"},
    {"display": "'Outfit', sans-serif", "body": "'Outfit', sans-serif", "url": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Outfit:wght@400;500;600;700;800&display=swap"},
    {"display": "'Bricolage Grotesque', sans-serif", "body": "'Manrope', sans-serif", "url": "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=JetBrains+Mono:wght@400;600&family=Manrope:wght@400;500;600&display=swap"},
]

# Diverse curated portrait pool (verified Unsplash URLs + local studio portraits) paired with local fallbacks
MALE_PORTRAITS = [
    ("assets/portrait-male-dark.jpg", "assets/portrait-male-dark.jpg"),
    ("https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-mono.jpg"),
    ("https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
    ("assets/portrait-male-mono.jpg", "assets/portrait-male-mono.jpg"),
    ("https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
    ("https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-mono.jpg"),
    ("https://images.unsplash.com/photo-1491528323818-fdd1faba62cc?auto=format&fit=crop&w=700&q=80", "assets/portrait-male-dark.jpg"),
]

FEMALE_PORTRAITS = [
    ("assets/portrait-female-studio.jpg", "assets/portrait-female-studio.jpg"),
    ("https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-light.jpg"),
    ("assets/portrait-female-light.jpg", "assets/portrait-female-light.jpg"),
    ("https://images.unsplash.com/photo-1438761681033-6461ffad8d80?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-studio.jpg"),
    ("https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-light.jpg"),
    ("https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=700&q=80", "assets/portrait-female-studio.jpg"),
]

# Diverse hero/project scene pool (local studio shots + verified Unsplash scenes)
SCENE_POOL_DARK = [
    ("assets/abstract-obsidian-3d.jpg", "assets/abstract-obsidian-3d.jpg"),
    ("https://images.unsplash.com/photo-1633547136812-6c4baeebbeda?auto=format&fit=crop&w=1100&q=80", "assets/abstract-obsidian-3d.jpg"),
    ("assets/work-desk-dark.jpg", "assets/work-desk-dark.jpg"),
    ("https://images.unsplash.com/photo-1482062364825-616fd23b8fc1?auto=format&fit=crop&w=1100&q=80", "assets/work-desk-dark.jpg"),
    ("assets/abstract-emerald-chrome.jpg", "assets/abstract-emerald-chrome.jpg"),
    ("https://images.unsplash.com/photo-1551434678-e076c223a692?auto=format&fit=crop&w=1100&q=80", "assets/work-desk-dark.jpg"),
    ("assets/editorial-brutalist-mono.jpg", "assets/editorial-brutalist-mono.jpg"),
    ("assets/project-fintech-phone.jpg", "assets/project-fintech-phone.jpg"),
    ("https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?auto=format&fit=crop&w=1100&q=80", "assets/work-desk-dark.jpg"),
]

SCENE_POOL_LIGHT = [
    ("assets/project-saas-laptop.jpg", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1572044162444-ad60f128bdea?auto=format&fit=crop&w=1100&q=80", "assets/project-saas-laptop.jpg"),
    ("assets/editorial-terracotta-arch.jpg", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1591192536912-24ebd86c82d3?auto=format&fit=crop&w=1100&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("assets/project-brand-brochure.jpg", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1556740738-b6a63e27c4df?auto=format&fit=crop&w=1100&q=80", "assets/project-saas-laptop.jpg"),
    ("assets/abstract-glass-pastel.jpg", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1604999565976-8913ad2ddb7c?auto=format&fit=crop&w=1100&q=80", "assets/editorial-terracotta-arch.jpg"),
    ("https://images.unsplash.com/photo-1540206351-d6465b3ac5c1?auto=format&fit=crop&w=1100&q=80", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1622890806166-111d7f6c7c97?auto=format&fit=crop&w=1100&q=80", "assets/project-brand-brochure.jpg"),
    ("https://images.unsplash.com/photo-1590523277543-a94d2e4eb00b?auto=format&fit=crop&w=1100&q=80", "assets/abstract-glass-pastel.jpg"),
    ("https://images.unsplash.com/photo-1575424909138-46b05e5919ec?auto=format&fit=crop&w=1100&q=80", "assets/project-saas-laptop.jpg"),
    ("https://images.unsplash.com/photo-1522071820081-009f0129c71c?auto=format&fit=crop&w=1100&q=80", "assets/project-brand-brochure.jpg"),
]

CATEGORY_MAP = {
    "Principal Product Designer": "UI/UX & Product",
    "Senior UI/UX Designer": "UI/UX & Product",
    "Mobile Product Lead": "UI/UX & Product",
    "Visual Systems Lead": "UI/UX & Product",
    "Staff Frontend Engineer": "Development",
    "Creative Technologist": "Development",
    "Full-Stack Architect": "Development",
    "Design Engineer": "Development",
    "Frontend Systems Lead": "Development",
    "Creative Developer": "Development",
    "Brand & Identity Director": "Branding & Agency",
    "Art Director": "Branding & Agency",
    "Digital Studio Founder": "Branding & Agency",
    "Brand Strategist": "Branding & Agency",
    "AI Product Designer": "SaaS & Startup",
    "SaaS Growth Designer": "SaaS & Startup",
    "E-Commerce Architect": "SaaS & Startup",
    "Architectural Visualist": "Visual & 3D",
    "3D & Spatial Designer": "Visual & 3D",
    "Editorial Designer": "Visual & 3D",
}


def build_datasets():
    used_names = set()
    used_project_titles = set()
    portfolios = []

    dark_palettes = [p for p in PALETTES if p["isDark"]]
    light_palettes = [p for p in PALETTES if not p["isDark"]]

    for idx in range(100):
        fn, gender = FIRST_NAMES[idx % len(FIRST_NAMES)]
        attempt_n = 0
        while True:
            ln = LAST_NAMES[(idx * 7 + (idx // 10) * 3 + attempt_n) % len(LAST_NAMES)]
            full_name = f"{fn} {ln}"
            if full_name not in used_names:
                used_names.add(full_name)
                break
            attempt_n += 1

        layout = LAYOUT_STYLES[idx % len(LAYOUT_STYLES)]
        cycle = idx // len(LAYOUT_STYLES)

        if layout["id"] in ("bento-engineer", "awwwards-editorial", "dark-spotlight"):
            palette = dark_palettes[(idx + cycle) % len(dark_palettes)]
        elif layout["id"] in ("split-sticky", "poster-agency"):
            palette = PALETTES[(idx * 3 + cycle) % len(PALETTES)]
        else:
            palette = light_palettes[(idx + cycle) % len(light_palettes)]

        fonts = FONT_PAIRINGS[(idx + cycle) % len(FONT_PAIRINGS)]
        role, specialty = ROLES[(idx * 3 + cycle) % len(ROLES)]
        category = CATEGORY_MAP[role]
        city = CITIES[(idx * 5 + cycle) % len(CITIES)]
        city_short = city.split(",")[0]

        if gender == "m":
            portrait, portrait_fb = MALE_PORTRAITS[(idx + cycle * 2) % len(MALE_PORTRAITS)]
        else:
            portrait, portrait_fb = FEMALE_PORTRAITS[(idx + cycle * 2) % len(FEMALE_PORTRAITS)]

        if palette["isDark"]:
            hero_img, hero_fb = SCENE_POOL_DARK[(idx * 3 + cycle) % len(SCENE_POOL_DARK)]
        else:
            hero_img, hero_fb = SCENE_POOL_LIGHT[(idx * 3 + cycle) % len(SCENE_POOL_LIGHT)]

        years_exp = 3 + ((idx * 7 + cycle) % 12)
        projects_shipped = 18 + ((idx * 13 + cycle * 5) % 95)
        satisfaction = 96 + (idx % 5)
        clients_count = 12 + ((idx * 11) % 60)

        tagline = TAGLINES[(idx * 3 + cycle) % len(TAGLINES)]
        bio = BIO_OPENERS[idx % len(BIO_OPENERS)].format(
            years=years_exp, city_short=city_short, projects=projects_shipped, specialty=specialty.lower()
        )

        svc_indices = RNG.sample(range(len(SERVICE_POOL)), 4)
        services = [{"num": f"0{i+1}", "title": SERVICE_POOL[si][0], "desc": SERVICE_POOL[si][1]} for i, si in enumerate(svc_indices)]

        dom_indices = RNG.sample(range(len(PROJECT_DOMAINS)), 4)
        projects = []
        for p_i, di in enumerate(dom_indices):
            dom_name, dom_type, dom_desc, dom_metric = PROJECT_DOMAINS[di]
            attempt = 0
            while True:
                pref = PROJECT_PREFIXES[(idx * 4 + p_i + attempt * 7) % len(PROJECT_PREFIXES)]
                suffix = ["OS", "Studio", "Pro", "Flow", "Hub", "Cloud", "Labs", "App", "Grid", "Core"][(idx + p_i + attempt) % 10]
                title = f"{pref} {suffix}" if attempt > 0 else f"{pref} {dom_name.split()[0]}"
                if title not in used_project_titles:
                    used_project_titles.add(title)
                    break
                attempt += 1

            projects.append({
                "id": f"proj-{idx+1:03d}-{p_i+1}",
                "title": title,
                "category": dom_type,
                "year": str(2023 + ((idx + p_i) % 4)),
                "summary": dom_desc,
                "metric": dom_metric,
                "visualSeed": (idx * 17 + p_i * 31) % 1000,
                "visualStyle": ["mobile", "dashboard", "editorial", "brand"][p_i % 4]
            })

        t_indices = RNG.sample(range(len(TESTIMONIAL_QUOTES)), 2)
        c_indices = RNG.sample(range(len(CLIENT_COMPANIES)), 2)
        testimonials = []
        for ti in range(2):
            c_fn, _ = FIRST_NAMES[(idx * 5 + ti * 19 + 11) % len(FIRST_NAMES)]
            c_ln = LAST_NAMES[(idx * 9 + ti * 23 + 7) % len(LAST_NAMES)]
            c_role = ["VP of Product", "Founder & CEO", "Head of Design", "CTO", "Design Director"][(idx + ti) % 5]
            testimonials.append({
                "quote": TESTIMONIAL_QUOTES[t_indices[ti]],
                "author": f"{c_fn} {c_ln}",
                "role": f"{c_role}, {CLIENT_COMPANIES[c_indices[ti]]}"
            })

        slug = full_name.lower().replace(" ", ".").replace("'", "")
        email = f"hello@{slug}.design"
        handle = f"@{slug.replace('.', '')}"
        initials = "".join(part[0] for part in full_name.split()[:2]).upper()
        availability = [
            "Available for Q1 Commissions",
            "Open for Staff & Advisory",
            "Booking Select 2027 Sprints",
            "Available Immediately",
            "Taking 2 Retainer Partners"
        ][idx % 5]

        all_skills = [
            "Figma", "Design Systems", "TypeScript", "React", "Next.js", "Framer",
            "Webflow", "WebGL", "Prototyping", "Brand Identity", "Typography", "Motion",
            "User Research", "SaaS UX", "Mobile iOS", "Tailwind CSS", "Node.js", "Art Direction"
        ]
        skills = RNG.sample(all_skills, 6)
        clients = RNG.sample(CLIENT_COMPANIES, 5)

        portfolios.append({
            "index": idx + 1,
            "code": f"{idx+1:03d}",
            "filename": f"portfolio-{idx+1:03d}.html",
            "name": full_name,
            "firstName": fn,
            "initials": initials,
            "portrait": portrait,
            "portraitFallback": portrait_fb,
            "heroImage": hero_img,
            "heroFallback": hero_fb,
            "role": role,
            "specialty": specialty,
            "category": category,
            "city": city,
            "cityShort": city_short,
            "tagline": tagline,
            "bio": bio,
            "availability": availability,
            "email": email,
            "handle": handle,
            "layoutId": layout["id"],
            "layoutName": layout["name"],
            "tone": "Dark" if palette["isDark"] else layout["tone"],
            "palette": palette,
            "fonts": fonts,
            "stats": [
                {"value": f"{projects_shipped}+", "label": "Shipped Products"},
                {"value": f"{years_exp}+ Yrs", "label": "Experience"},
                {"value": f"{satisfaction}%", "label": "Client Retention"},
                {"value": f"{clients_count}+", "label": "Teams Advised"},
            ],
            "services": services,
            "projects": projects,
            "testimonials": testimonials,
            "skills": skills,
            "clients": clients,
        })

    return portfolios + build_200_extended(used_names, used_project_titles) + build_200_more_301_500(used_names, used_project_titles)


def main():
    base_dir = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    portfolios = build_datasets()
    out_path = os.path.join(data_dir, "portfolios.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(portfolios, f, indent=2, ensure_ascii=False)
    print(f"Generated {len(portfolios)} datasets with 35+ unique photos -> {out_path}")


if __name__ == "__main__":
    main()
