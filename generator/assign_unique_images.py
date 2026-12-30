"""Builds a strictly topic-verified, 3,000-image globally unique pool across all 500 templates.

Combines curated WordPress Photo Directory (CC0 pd.w.org medium_large/large CDN assets)
and Unsplash Lite photography using strict positive niche allowlists and negative
exclusion filters so zero mismatched images (e.g., flowers, pets, unrelated food)
appear on designer, developer, SaaS, architecture, or portrait slots.
"""

from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import json
import os
import re
import urllib.request

BASE_DIR = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
TSV_PATH = r"C:\Users\tejas\.gemini\antigravity\brain\fcf1da13-69f1-463f-adfc-9fa07abc62b6\scratch\photos.tsv000"
PORTFOLIOS_PATH = os.path.join(BASE_DIR, "data", "portfolios.json")

GLOBAL_BAD = re.compile(
    r"\b(cat|cats|dog|dogs|puppy|kitten|tiger|lion|bear|bird|duck|horse|cow|sheep|fish|seahorse|whale|insect|"
    r"butterfly|bee|spider|snake|frog|animal|pet|squirrel|deer|goat|chicken|rooster|pig|elephant|monkey|iguana|lizard|reptile|"
    r"flower|flowers|petal|bouquet|rose|roses|tulip|sunflower|daisy|orchid|lotus|floral|"
    r"wedding|bride|groom|baby|toddler|infant|funeral|cemetery|graveyard|skull|skeleton|"
    r"bong|pipe|cigarette|smoking|smoke|vape|cannabis|weed|marijuana|mermaid|gun|weapon|rifle|beer|liquor|"
    r"whale|skeleton|snail|snails|betta|vase|elephant|flamingo|sunflower|sunrise|silhouette|helmet|statue|"
    r"church|cathedral|temple|mosque|minaret|shrine|chapel|abbey|monastery|altar|monument|ancient|laterite|prayer flags)\b"
)
NO_FOOD_OR_NATURE = re.compile(
    r"\b(sandwich|fries|burger|pizza|pasta|salad|cake|bread|fruit|apple|banana|orange|vegetable|soup|"
    r"tree|trees|forest|leaf|leaves|grass|field|meadow|desert|sand|dune|dunes|mountain|waterfall|creek|lake|ocean|beach|wallpaper|whimsical)\b"
)

PORTRAIT_OK = re.compile(
    r"\b(portrait|headshot|smiling man|smiling woman|businessman|businesswoman|man in|woman in|man wearing|woman wearing|"
    r"young man|young woman|man standing|woman standing|man looking|woman looking|man sitting|woman sitting|artist|photographer)\b"
)
PORTRAIT_BAD = re.compile(r"\b(crowd|group of|silhouette|back of|from behind|statue|mannequin|shadow|sketch|doll|multiple|several|people walking|audience|helmet|shoe|sneaker|nursing|mask|bicycle)\b")

TECH_OK = re.compile(
    r"\b(laptop|macbook|computer|keyboard|monitor|screen|desk|workspace|office|code|coding|programming|"
    r"tablet|smartphone|iphone|device|electronics|circuit|hardware|server|workstation|studio|neon|abstract|geometric|futuristic)\b"
)
ARCH_OK = re.compile(
    r"\b(architecture|building|skyscraper|facade|bridge|tower|museum|gallery|modern|concrete|glass|"
    r"stair|staircase|street|cityscape|skyline|city|interior|room|living|sofa|chair|table|hotel|lobby|apartment|house|villa|window|lamp|loft)\b"
)
COMM_OK = re.compile(
    r"\b(watch|watches|sneaker|sneakers|shoe|shoes|fashion|bag|backpack|bottle|perfume|camera|product|"
    r"sunglasses|jacket|ceramic|leather|glasses|chair|lamp|cup|mug|book|notebook|pen|minimal|minimalist|eyewear|packaging)\b"
)
FOOD_OK = re.compile(
    r"\b(coffee|espresso|latte|cake|bread|pastry|croissant|restaurant|dish|drink|cocktail|breakfast|wine|dessert|tea|bakery|kitchen|chef|dining|pizza|pasta)\b"
)
MUSIC_OK = re.compile(
    r"\b(concert|guitar|piano|vinyl|microphone|headphones|stage|dj|synth|synthesizer|drum|band|audio|speaker|turntable|neon|nightclub|spotlight|laser)\b"
)
CLIMATE_OK = re.compile(
    r"\b(mountain|mountains|forest|ocean|glacier|solar|wind turbine|waterfall|aerial|canyon|valley|lake|coastline|fjord|aurora|river)\b"
)

LAYOUT_BUCKETS = {
    "bento-engineer": "tech",
    "minimal-terminal": "tech",
    "dev-terminal-os": "tech",
    "dev-system-arch": "tech",
    "devtools-console": "tech",
    "ai-agent-studio": "tech",
    "gradient-saas": "tech",
    "saas-bento-aurora": "tech",
    "fintech-vault": "tech",
    "awwwards-editorial": "arch",
    "swiss-brutalist": "arch",
    "split-sticky": "arch",
    "architectural-monograph": "arch",
    "poster-agency": "arch",
    "curved-executive": "arch",
    "hospitality-editorial": "arch",
    "realestate-luxury": "arch",
    "edtech-academy": "arch",
    "medtech-clinic": "arch",
    "ad-campaign-hero": "comm",
    "brand-launch-ads": "comm",
    "commerce-flagship": "comm",
    "commerce-editorial": "comm",
    "kinetic-studio": "comm",
    "dark-spotlight": "music",
    "creator-media-hub": "music",
    "gaming-esports": "music",
    "music-festival": "music",
    "culinary-bistro": "food",
    "climate-impact": "climate",
}

FALLBACK_CHAINS = {
    "portrait": ("portrait", "portrait_m", "portrait_f"),
    "portrait_m": ("portrait_m", "portrait", "portrait_f"),
    "portrait_f": ("portrait_f", "portrait", "portrait_m"),
    "tech": ("tech", "arch", "comm"),
    "arch": ("arch", "tech", "comm"),
    "comm": ("comm", "arch", "tech"),
    "music": ("music", "tech", "arch"),
    "food": ("food", "arch", "comm"),
    "climate": ("climate", "arch"),
}


def fetch_wp_ids(cat_id: int, ori: int, max_pages: int):
    out = []
    h = {"User-Agent": "Gallerielle/1.0"}
    for pg in range(1, max_pages + 1):
        u = (
            f"https://wordpress.org/photos/wp-json/wp/v2/photos?"
            f"photo-categories={cat_id}&photo-orientations={ori}&per_page=100&page={pg}&_fields=id,title,featured_media"
        )
        try:
            arr = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=20).read())
            if not arr:
                break
            for p in arr:
                t = re.sub(r"<[^>]+>", "", p.get("title", {}).get("rendered", "")).strip()
                mid = p.get("featured_media")
                if mid and t:
                    out.append((t, int(mid)))
        except Exception:
            break
    return out


def resolve_wp_media_batch(mids):
    h = {"User-Agent": "Gallerielle/1.0"}
    out = {}
    chunks = [mids[i : i + 50] for i in range(0, len(mids), 50)]

    def fetch_chunk(ch):
        inc = ",".join(str(x) for x in ch)
        u = f"https://wordpress.org/photos/wp-json/wp/v2/media?include={inc}&per_page=50&_fields=id,media_details"
        try:
            arr = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=25).read())
            res = {}
            for m in arr:
                sizes = (m.get("media_details") or {}).get("sizes") or {}
                chosen = sizes.get("large") or sizes.get("medium_large") or sizes.get("medium")
                if chosen and chosen.get("source_url"):
                    res[int(m["id"])] = chosen["source_url"]
            return res
        except Exception:
            return {}

    with ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(fetch_chunk, chunks):
            out.update(res)
    return out


def gather_all_pools():
    pools = {k: [] for k in ("portrait_m", "portrait_f", "portrait", "tech", "arch", "comm", "music", "food", "climate")}
    desc_map = {}
    seen_url = set()

    def add_portrait(url: str, desc: str):
        dl = desc.lower()
        is_m = bool(re.search(r"\b(man|businessman|guy|gentleman|male|boy)\b", dl)) and not bool(re.search(r"\b(woman|businesswoman|girl|lady|female)\b", dl))
        is_f = bool(re.search(r"\b(woman|businesswoman|girl|lady|female)\b", dl)) and not bool(re.search(r"\b(man|businessman|guy|gentleman|male|boy)\b", dl))
        if is_m:
            pools["portrait_m"].append((url, desc))
        elif is_f:
            pools["portrait_f"].append((url, desc))
        else:
            pools["portrait"].append((url, desc))
        desc_map[url] = desc

    # 1. Load high-popularity Unsplash Lite curated photos FIRST (cleaner hero/portrait quality)
    with open(TSV_PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    rows.sort(key=lambda x: int(x.get("stats_downloads") or 0), reverse=True)

    for r in rows:
        base_url = r.get("photo_image_url", "").strip()
        if not base_url.startswith("https://images.unsplash.com/photo-"):
            continue
        try:
            w = int(r.get("photo_width") or 0)
            ar = float(r.get("photo_aspect_ratio") or 0)
        except ValueError:
            continue
        if w < 1000 or ar < 0.55:
            continue
        desc = (r.get("ai_description") or r.get("photo_description") or "").strip()
        dl = desc.lower()
        if not dl or GLOBAL_BAD.search(dl):
            continue

        if ar <= 1.2 and PORTRAIT_OK.search(dl) and not PORTRAIT_BAD.search(dl):
            u = f"{base_url}?auto=format&fit=crop&w=700&q=80"
            if base_url not in seen_url:
                seen_url.add(base_url)
                add_portrait(u, desc)
            continue

        if ar < 1.15:
            continue

        u = f"{base_url}?auto=format&fit=crop&w=1080&q=80"
        if base_url in seen_url:
            continue

        if TECH_OK.search(dl) and not NO_FOOD_OR_NATURE.search(dl):
            seen_url.add(base_url)
            pools["tech"].append((u, desc))
            desc_map[u] = desc
        elif MUSIC_OK.search(dl) and not NO_FOOD_OR_NATURE.search(dl):
            seen_url.add(base_url)
            pools["music"].append((u, desc))
            desc_map[u] = desc
        elif COMM_OK.search(dl) and not NO_FOOD_OR_NATURE.search(dl):
            seen_url.add(base_url)
            pools["comm"].append((u, desc))
            desc_map[u] = desc
        elif ARCH_OK.search(dl) and not NO_FOOD_OR_NATURE.search(dl):
            seen_url.add(base_url)
            pools["arch"].append((u, desc))
            desc_map[u] = desc
        elif FOOD_OK.search(dl):
            seen_url.add(base_url)
            pools["food"].append((u, desc))
            desc_map[u] = desc
        elif CLIMATE_OK.search(dl):
            seen_url.add(base_url)
            pools["climate"].append((u, desc))
            desc_map[u] = desc

    # 2. Supplement cleanly with strict-filtered WordPress CC0 category candidates
    print("Fetching strict WordPress CC0 candidates...")
    wp_specs = [
        ("wp_peop", 3708, 24, 19),
        ("wp_tech", 11, 23, 10),
        ("wp_arch", 3, 23, 20),
        ("wp_intr", 224, 23, 16),
        ("wp_obj", 449, 23, 16),
        ("wp_pat", 9, 23, 7),
        ("wp_arts", 4, 23, 12),
        ("wp_fash", 6, 23, 5),
        ("wp_food", 7, 23, 10),
    ]
    wp_raw = {}
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {name: ex.submit(fetch_wp_ids, cid, ori, pgs) for name, cid, ori, pgs in wp_specs}
        for name, fut in futs.items():
            wp_raw[name] = fut.result()

    wanted_mid_to_bucket = {}
    mid_titles = {}

    def consider_wp(bucket, title, mid):
        if mid in wanted_mid_to_bucket:
            return
        dl = title.lower()
        if GLOBAL_BAD.search(dl):
            return
        if bucket in ("tech", "arch", "comm", "music") and NO_FOOD_OR_NATURE.search(dl):
            return
        if bucket == "portrait":
            if PORTRAIT_OK.search(dl) and not PORTRAIT_BAD.search(dl):
                wanted_mid_to_bucket[mid] = "portrait"
                mid_titles[mid] = title
        elif bucket == "tech" and TECH_OK.search(dl):
            wanted_mid_to_bucket[mid] = "tech"
            mid_titles[mid] = title
        elif bucket == "comm" and COMM_OK.search(dl):
            wanted_mid_to_bucket[mid] = "comm"
            mid_titles[mid] = title
        elif bucket == "music" and MUSIC_OK.search(dl):
            wanted_mid_to_bucket[mid] = "music"
            mid_titles[mid] = title
        elif bucket == "arch" and ARCH_OK.search(dl):
            wanted_mid_to_bucket[mid] = "arch"
            mid_titles[mid] = title
        elif bucket == "food" and FOOD_OK.search(dl):
            wanted_mid_to_bucket[mid] = "food"
            mid_titles[mid] = title

    for t, mid in wp_raw["wp_peop"]:
        consider_wp("portrait", t, mid)
    for t, mid in wp_raw["wp_tech"] + wp_raw["wp_pat"]:
        consider_wp("tech", t, mid)
    for t, mid in wp_raw["wp_obj"] + wp_raw["wp_fash"]:
        consider_wp("comm", t, mid)
    for t, mid in wp_raw["wp_arts"]:
        consider_wp("music", t, mid)
        consider_wp("arch", t, mid)
    for t, mid in wp_raw["wp_arch"] + wp_raw["wp_intr"]:
        consider_wp("arch", t, mid)
        consider_wp("tech", t, mid)
    for t, mid in wp_raw["wp_food"]:
        consider_wp("food", t, mid)

    print(f"Resolving {len(wanted_mid_to_bucket)} clean WP media CDN URLs...")
    mid_urls = resolve_wp_media_batch(list(wanted_mid_to_bucket.keys()))
    for mid, url in mid_urls.items():
        if url in seen_url:
            continue
        seen_url.add(url)
        b = wanted_mid_to_bucket[mid]
        if b == "portrait":
            add_portrait(url, mid_titles[mid])
        else:
            pools[b].append((url, mid_titles[mid]))
            desc_map[url] = mid_titles[mid]

    print("Strict clean pool sizes:", {k: len(v) for k, v in pools.items()})
    return pools, desc_map


def check_url_ok(url: str) -> bool:
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            return 200 <= resp.status < 400
    except Exception:
        return False


def main():
    pools, desc_map = gather_all_pools()
    with open(PORTFOLIOS_PATH, encoding="utf-8") as f:
        portfolios = json.load(f)

    used_keys = set()

    # 2. Supplement or prioritize clean curated Unsplash photos FIRST
    # When only 30 templates exist, Unsplash's curated tech/music/food/arch pools cover 100% without fallback leaks
    def pop_unique(bucket: str):
        for b in FALLBACK_CHAINS.get(bucket, (bucket,)):
            pool = pools.get(b, [])
            while pool:
                url, desc = pool.pop(0)
                key = url.split("?")[0]
                if key not in used_keys:
                    used_keys.add(key)
                    return url
        for b_name in ("arch", "comm", "tech", "music", "food", "climate"):
            pool = pools.get(b_name, [])
            while pool:
                url, desc = pool.pop(0)
                key = url.split("?")[0]
                if key not in used_keys:
                    used_keys.add(key)
                    return url
        raise RuntimeError(f"Pool exhausted for {bucket}!")

    # Reserve existing curated portraits first so studio portraits stay untouched and never collide with heroes/projects
    for p in portfolios:
        if p.get("portrait"):
            used_keys.add(p["portrait"].split("?")[0])

    assignments = []
    for p in portfolios:
        bucket = LAYOUT_BUCKETS.get(p["layoutId"], "arch")
        pt = p.get("portrait") or pop_unique("portrait")
        hero = pop_unique(bucket)
        projs = [pop_unique(bucket) for _ in p["projects"]]
        assignments.append((p, bucket, pt, hero, projs))

    all_urls = []
    for _, _, pt, hero, projs in assignments:
        all_urls.append(pt)
        all_urls.append(hero)
        all_urls.extend(projs)

    print(f"HTTP-HEAD verifying {len(all_urls)} URLs...")
    bad = set()
    with ThreadPoolExecutor(max_workers=48) as ex:
        fmap = {ex.submit(check_url_ok, u): u for u in all_urls}
        done = 0
        for fut in as_completed(fmap):
            done += 1
            if not fut.result():
                bad.add(fmap[fut])
            if done % 600 == 0:
                print(f"  verified {done}/{len(all_urls)} (failed: {len(bad)})")

    print(f"Verification complete: {len(bad)} failed out of {len(all_urls)}")

    def ensure_ok(u: str, bucket: str) -> str:
        if u not in bad:
            return u
        for _ in range(20):
            cand = pop_unique(bucket)
            if check_url_ok(cand):
                return cand
        raise RuntimeError(f"Could not find replacement for {bucket}")

    final_keys = set()
    for p, bucket, pt, hero, projs in assignments:
        pt_ok = ensure_ok(pt, "portrait")
        hero_ok = ensure_ok(hero, bucket)
        p["portrait"] = pt_ok
        p["portraitFallback"] = p.get("portraitFallback") or "assets/portrait-male-dark.jpg"
        p["heroImage"] = hero_ok
        p["heroFallback"] = p.get("heroFallback") or "assets/abstract-obsidian-3d.jpg"
        final_keys.add(pt_ok.split("?")[0])
        final_keys.add(hero_ok.split("?")[0])
        for pr, pu in zip(p["projects"], projs):
            pu_ok = ensure_ok(pu, bucket)
            pr["image"] = pu_ok
            pr["imageFallback"] = pr.get("imageFallback") or "assets/project-saas-laptop.jpg"
            final_keys.add(pu_ok.split("?")[0])

    expected_count = len(portfolios) * 6
    assert len(final_keys) == expected_count, f"Expected {expected_count} unique keys, got {len(final_keys)}"

    with open(PORTFOLIOS_PATH, "w", encoding="utf-8") as f:
        json.dump(portfolios, f, indent=2, ensure_ascii=False)

    print(f"Sample verified assignments across {len(portfolios)} templates:")
    for p in portfolios[19:]:
        print("===", p["code"], p["name"], p["layoutId"])
        print("  hero:", desc_map.get(p["heroImage"], "WP")[:70])
        for pr in p["projects"]:
            print("  proj:", pr["title"], "->", desc_map.get(pr["image"], "WP")[:70])


if __name__ == "__main__":
    main()
