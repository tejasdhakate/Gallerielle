"""Assigns 3,000 globally unique, HTTP-verified Unsplash photography URLs across all 500 templates.

Each template receives 1 unique portrait, 1 unique hero scene, and 4 unique project scenes
(500 * 6 = 3,000 distinct base photo URLs) so no image used in any template or slot
is ever repeated anywhere else across the collection.
"""

from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import json
import os
import urllib.request

BASE_DIR = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
TSV_PATH = r"C:\Users\tejas\.gemini\antigravity\brain\fcf1da13-69f1-463f-adfc-9fa07abc62b6\scratch\photos.tsv000"
PORTFOLIOS_PATH = os.path.join(BASE_DIR, "data", "portfolios.json")

LAYOUT_BUCKETS = {
    "bento-engineer": "tech",
    "minimal-terminal": "tech",
    "dev-terminal-os": "tech",
    "dev-system-arch": "tech",
    "devtools-console": "tech",
    "ai-agent-studio": "gaming",
    "awwwards-editorial": "arch",
    "swiss-brutalist": "arch",
    "split-sticky": "arch",
    "architectural-monograph": "arch",
    "poster-agency": "arch",
    "kinetic-studio": "gaming",
    "gradient-saas": "gaming",
    "saas-bento-aurora": "gaming",
    "fintech-vault": "arch",
    "ad-campaign-hero": "commerce",
    "brand-launch-ads": "commerce",
    "dark-spotlight": "music",
    "curved-executive": "arch",
    "creator-media-hub": "music",
    "commerce-flagship": "commerce",
    "commerce-editorial": "commerce",
    "hospitality-editorial": "realestate",
    "edtech-academy": "edu_med",
    "medtech-clinic": "edu_med",
    "realestate-luxury": "realestate",
    "gaming-esports": "gaming",
    "culinary-bistro": "food",
    "music-festival": "music",
    "climate-impact": "climate",
}

BUCKET_KEYWORDS = {
    "portrait": ("portrait", "headshot", "face", "smiling", "person", "woman", "man ", "artist", "girl", "boy", "selfie"),
    "tech": ("laptop", "computer", "code", "coding", "macbook", "keyboard", "workspace", "desk", "monitor", "office", "software", "screen", "workstation", "typing", "work", "phone", "tablet", "typewriter", "minimal desk"),
    "food": ("food", "coffee", "bakery", "bread", "cake", "pasta", "restaurant", "kitchen", "dish", "cocktail", "drink", "breakfast", "espresso", "pastry", "dinner", "meal", "tea", "cafe", "pizza", "fruit", "culinary"),
    "music": ("music", "concert", "guitar", "piano", "vinyl", "studio", "microphone", "headphones", "stage", "dj", "synth", "drum", "band", "audio", "speaker", "singing"),
    "commerce": ("watch", "shoe", "sneaker", "fashion", "bag", "bottle", "perfume", "camera", "product", "sunglasses", "jacket", "minimalist", "ceramic", "shoes", "wear", "leather", "apparel", "glasses"),
    "realestate": ("house", "home", "apartment", "villa", "living room", "bedroom", "penthouse", "real estate", "cabin", "hotel", "resort", "pool", "sofa", "interior", "room", "lobby"),
    "arch": ("architecture", "building", "concrete", "museum", "gallery", "staircase", "facade", "geometric", "sculpture", "skyscraper", "bridge", "modern", "hall", "window", "minimal", "roof", "tower"),
    "gaming": ("neon", "cyberpunk", "arcade", "abstract", "laser", "futuristic", "3d", "glow", "night", "city", "street", "lights", "light", "purple", "blue", "smoke", "digital"),
    "edu_med": ("book", "library", "study", "notebook", "university", "laboratory", "science", "microscope", "plant", "leaves", "zen", "medical", "classroom", "paper", "journal", "pen", "research"),
    "climate": ("mountain", "forest", "ocean", "solar", "wind", "lake", "nature", "river", "waterfall", "glacier", "tree", "aurora", "valley", "desert", "canyon", "sea", "clouds"),
}

FALLBACK_CHAINS = {
    "portrait": ("portrait",),
    "tech": ("tech", "gaming", "arch", "commerce", "edu_med"),
    "arch": ("arch", "realestate", "commerce", "gaming"),
    "gaming": ("gaming", "arch", "music", "tech"),
    "commerce": ("commerce", "arch", "realestate", "food"),
    "realestate": ("realestate", "arch", "climate", "commerce"),
    "food": ("food", "commerce", "realestate", "edu_med"),
    "music": ("music", "gaming", "arch", "commerce"),
    "edu_med": ("edu_med", "arch", "tech", "climate"),
    "climate": ("climate", "realestate", "arch", "edu_med"),
}


def load_pools():
    with open(TSV_PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    # Prioritize clean high-res popular Unsplash photos first
    rows.sort(key=lambda x: int(x.get("stats_downloads") or 0), reverse=True)

    seen_base = set()
    pools = {k: [] for k in BUCKET_KEYWORDS}
    reserve_landscape = []

    for r in rows:
        base_url = r.get("photo_image_url", "").strip()
        if not base_url.startswith("https://images.unsplash.com/photo-") or base_url in seen_base:
            continue
        try:
            w = int(r.get("photo_width") or 0)
            ar = float(r.get("photo_aspect_ratio") or 0)
        except ValueError:
            continue
        if w < 1000 or ar < 0.55:
            continue

        desc = ((r.get("ai_description") or "") + " " + (r.get("photo_description") or "")).lower()
        seen_base.add(base_url)

        if ar <= 1.15 and any(kw in desc for kw in BUCKET_KEYWORDS["portrait"]):
            pools["portrait"].append(base_url)
            continue

        if ar < 1.15:
            continue

        matched = False
        for bucket in ("tech", "food", "music", "commerce", "realestate", "arch", "gaming", "edu_med", "climate"):
            if any(kw in desc for kw in BUCKET_KEYWORDS[bucket]):
                pools[bucket].append(base_url)
                matched = True
                break
        if not matched:
            reserve_landscape.append(base_url)

    return pools, reserve_landscape


def check_url_ok(url: str) -> bool:
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            return 200 <= resp.status < 400
    except Exception:
        return False


def main():
    pools, reserve = load_pools()
    print("Loaded candidate pools:", {k: len(v) for k, v in pools.items()}, "reserve:", len(reserve))

    with open(PORTFOLIOS_PATH, encoding="utf-8") as f:
        portfolios = json.load(f)

    used_base = set()

    def pop_unique(bucket: str) -> str:
        for b in FALLBACK_CHAINS.get(bucket, (bucket,)):
            pool = pools.get(b, [])
            while pool:
                cand = pool.pop(0)
                if cand not in used_base:
                    used_base.add(cand)
                    return cand
        while reserve:
            cand = reserve.pop(0)
            if cand not in used_base:
                used_base.add(cand)
                return cand
        for b_list in pools.values():
            while b_list:
                cand = b_list.pop(0)
                if cand not in used_base:
                    used_base.add(cand)
                    return cand
        raise RuntimeError("Exhausted unique photo pool!")

    # Step 1: Collect candidate URLs (1 portrait + 1 hero + 4 projects per template = 3,000)
    assignments = []
    for p in portfolios:
        bucket = LAYOUT_BUCKETS.get(p["layoutId"], "arch")
        pt_base = pop_unique("portrait")
        hero_base = pop_unique(bucket)
        proj_bases = [pop_unique(bucket) for _ in p["projects"]]
        assignments.append((p, bucket, pt_base, hero_base, proj_bases))

    all_urls_to_check = []
    for _, _, pt_base, hero_base, proj_bases in assignments:
        all_urls_to_check.append(f"{pt_base}?auto=format&fit=crop&w=700&q=80")
        all_urls_to_check.append(f"{hero_base}?auto=format&fit=crop&w=1200&q=80")
        for pb in proj_bases:
            all_urls_to_check.append(f"{pb}?auto=format&fit=crop&w=1000&q=80")

    print(f"Verifying {len(all_urls_to_check)} unique URLs via parallel HTTP HEAD...")
    bad_urls = set()
    with ThreadPoolExecutor(max_workers=48) as ex:
        fut_map = {ex.submit(check_url_ok, u): u for u in all_urls_to_check}
        done = 0
        for fut in as_completed(fut_map):
            done += 1
            u = fut_map[fut]
            if not fut.result():
                bad_urls.add(u)
            if done % 500 == 0:
                print(f"  checked {done}/{len(all_urls_to_check)} (bad so far: {len(bad_urls)})")

    print(f"HEAD check complete: {len(bad_urls)} failed out of {len(all_urls_to_check)}")

    def ensure_live(base_url: str, params: str, bucket: str) -> str:
        full = f"{base_url}?{params}"
        if full not in bad_urls:
            return full
        for _ in range(15):
            repl = pop_unique(bucket)
            repl_full = f"{repl}?{params}"
            if check_url_ok(repl_full):
                return repl_full
        raise RuntimeError(f"Could not replace broken URL for {bucket}")

    final_bases = set()
    for p, bucket, pt_base, hero_base, proj_bases in assignments:
        pt_url = ensure_live(pt_base, "auto=format&fit=crop&w=700&q=80", "portrait")
        hero_url = ensure_live(hero_base, "auto=format&fit=crop&w=1200&q=80", bucket)
        p["portrait"] = pt_url
        if not p.get("portraitFallback"):
            p["portraitFallback"] = "assets/portrait-male-dark.jpg"
        p["heroImage"] = hero_url
        if not p.get("heroFallback"):
            p["heroFallback"] = "assets/abstract-obsidian-3d.jpg"

        final_bases.add(pt_url.split("?")[0])
        final_bases.add(hero_url.split("?")[0])

        for pr, pb in zip(p["projects"], proj_bases):
            pr_url = ensure_live(pb, "auto=format&fit=crop&w=1000&q=80", bucket)
            pr["image"] = pr_url
            if not pr.get("imageFallback"):
                pr["imageFallback"] = "assets/project-saas-laptop.jpg"
            final_bases.add(pr_url.split("?")[0])

    assert len(final_bases) == 3000, f"Expected 3000 globally unique URLs, got {len(final_bases)}"

    with open(PORTFOLIOS_PATH, "w", encoding="utf-8") as f:
        json.dump(portfolios, f, indent=2, ensure_ascii=False)

    print(f"SUCCESS: Assigned {len(final_bases)} unique verified Unsplash URLs across {len(portfolios)} portfolios.")


if __name__ == "__main__":
    main()
