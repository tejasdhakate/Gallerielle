"""Deduplicates Gallerielle down to strictly 30 unique architectural templates.

Keeps the strongest domain-matched template for each of the 30 distinct layoutId
architectures, assigns 30 studio-grade HTTP-verified portraits (no overlap with
project/hero imagery), renumbers cleanly 001..030, and deletes all 470 duplicate
HTML files in templates/.
"""

import json
import os

BASE_DIR = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
PORTFOLIOS_PATH = os.path.join(BASE_DIR, "data", "portfolios.json")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

# 1 best representative code per unique layoutId (30 total)
KEEP_CODES = [
    # 001-010: Classic architectures
    "001",  # bento-engineer (William Hayes)
    "002",  # awwwards-editorial (Jawad Lin)
    "003",  # swiss-brutalist (Rafayel Nair)
    "004",  # minimal-terminal (Jane Park)
    "005",  # split-sticky (Michle Tanaka)
    "006",  # gradient-saas (Robert Kowalski)
    "007",  # dark-spotlight (James Mensah)
    "008",  # architectural-monograph (Maya Cho)
    "009",  # curved-executive (Mateo Qureshi)
    "010",  # poster-agency (Aisha Bauer)
    # 101-110 -> 011-020: Extended architectures
    "101",  # ad-campaign-hero (Vortex Media)
    "102",  # brand-launch-ads (Amplify Ads)
    "103",  # dev-terminal-os (Cedric Kulkarni)
    "104",  # dev-system-arch (Delilah Pellegrini)
    "105",  # commerce-flagship (Monocle Objects)
    "106",  # commerce-editorial (Kuro Roasters)
    "107",  # kinetic-studio (Gavin Fitzgerald)
    "108",  # hospitality-editorial (Haruka Kovac)
    "109",  # saas-bento-aurora (Imran Almeida)
    "110",  # creator-media-hub (Jolie Ferrier)
    # 301-500 -> 021-030: Domain-matched Niche architectures
    "301",  # fintech-vault (Veridian Vault)
    "382",  # ai-agent-studio (Aurelia Neural)
    "383",  # edtech-academy (Kestrel School)
    "344",  # medtech-clinic (Tecton Care)
    "305",  # realestate-luxury (Zephyrus Properties)
    "306",  # gaming-esports (Halcyona Arena)
    "487",  # culinary-bistro (Trellis Bistro)
    "468",  # devtools-console (Oakhaven Cloud)
    "349",  # music-festival (Solarium Audio)
    "430",  # climate-impact (Borealis Earth)
]

MALE_PORTRAITS = [
    "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1491528323818-fdd1faba62cc?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1547357443-4559778de079?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1580860749687-6ec0b081eee1?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1510243755-8d08c88677ab?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1550424765-d7d2c6c399ba?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&w=700&q=80",
]

FEMALE_PORTRAITS = [
    "https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1597571557303-a7a16dfeb22d?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1560792422-0237de0e4d2e?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1544843784-26792fc045f7?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1519952589392-d2091362a099?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1584222604595-014be9ea02c2?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1546032188-77743214827f?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1552760647-0a848d97bff3?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1517365830460-955ce3ccd263?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=700&q=80",
    "https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=700&q=80",
]


def main():
    with open(PORTFOLIOS_PATH, encoding="utf-8") as f:
        data = json.load(f)

    by_code = {p["code"]: p for p in data}
    selected = []
    male_i = 0
    female_i = 0

    for new_idx, old_code in enumerate(KEEP_CODES, 1):
        p = dict(by_code[old_code])
        new_code = f"{new_idx:03d}"
        p["index"] = new_idx
        p["code"] = new_code
        p["filename"] = f"portfolio-{new_code}.html"

        is_fem = "female" in (p.get("portraitFallback") or "").lower()
        if is_fem:
            p["portrait"] = FEMALE_PORTRAITS[female_i]
            female_i += 1
        elif male_i < len(MALE_PORTRAITS):
            p["portrait"] = MALE_PORTRAITS[male_i]
            male_i += 1
        else:
            p["portrait"] = FEMALE_PORTRAITS[female_i]
            female_i += 1

        projs = []
        for pj_idx, pr in enumerate(p["projects"], 1):
            pr_copy = dict(pr)
            pr_copy["id"] = f"proj-{new_code}-{pj_idx}"
            projs.append(pr_copy)
        p["projects"] = projs
        selected.append(p)

    # Assert 30 unique layouts & 180 unique image URLs
    assert len(selected) == 30
    assert len({p["layoutId"] for p in selected}) == 30

    bases = []
    for p in selected:
        bases.append(p["portrait"].split("?")[0])
        bases.append(p["heroImage"].split("?")[0])
        for pr in p["projects"]:
            bases.append(pr["image"].split("?")[0])
    assert len(bases) == 180 and len(set(bases)) == 180, (
        f"Image collision found! unique={len(set(bases))}/180"
    )

    with open(PORTFOLIOS_PATH, "w", encoding="utf-8") as f:
        json.dump(selected, f, indent=2, ensure_ascii=False)

    # Delete all existing template HTML files so no stale/duplicate files remain
    removed = 0
    for fn in os.listdir(TEMPLATES_DIR):
        if fn.endswith(".html"):
            os.remove(os.path.join(TEMPLATES_DIR, fn))
            removed += 1

    print(f"Deduplicated portfolios.json to {len(selected)} unique templates (removed {removed} old files).")


if __name__ == "__main__":
    main()
