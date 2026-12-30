import html
import json
import os
import re


def main():
    base = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    with open(os.path.join(base, "data", "portfolios.json"), encoding="utf-8") as f:
        data = json.load(f)

    assert len(data) == 30, f"Expected 30, got {len(data)}"
    names = {p["name"] for p in data}
    emails = {p["email"] for p in data}
    layout_ids = {p["layoutId"] for p in data}
    proj_titles = [pr["title"] for p in data for pr in p["projects"]]
    assert len(names) == 30, f"Duplicate names found: {len(names)}"
    assert len(emails) == 30, f"Duplicate emails found: {len(emails)}"
    assert len(layout_ids) == 30, f"Duplicate layoutId architectures found: {len(layout_ids)}"
    assert len(set(proj_titles)) == 120, f"Duplicate project titles found: {len(set(proj_titles))}"

    tpl_files = sorted(f for f in os.listdir(os.path.join(base, "templates")) if f.endswith(".html"))
    expected_files = sorted(p["filename"] for p in data)
    assert tpl_files == expected_files, f"Stale/missing template files: {len(tpl_files)} vs {len(expected_files)}"

    assets = set(os.listdir(os.path.join(base, "assets")))
    layouts = {}
    unique_imgs = set()
    json_img_bases = []
    remote_owners = {}
    for p in data:
        json_img_bases.append(p["portrait"].split("?")[0])
        json_img_bases.append(p["heroImage"].split("?")[0])
        for pr in p["projects"]:
            json_img_bases.append(pr["image"].split("?")[0])
        layouts[p["layoutId"]] = layouts.get(p["layoutId"], 0) + 1
        fp = os.path.join(base, "templates", p["filename"])
        assert os.path.isfile(fp), f"Missing {fp}"
        with open(fp, encoding="utf-8") as tf:
            txt = tf.read()
        assert "<!DOCTYPE html>" in txt and "</html>" in txt
        assert html.escape(p["name"]) in txt
        assert "<svg" not in txt, f"Unexpected SVG in {p['filename']}"
        local_refs = re.findall(r"\.\./assets/([^\s\"'\\]+)", txt)
        remote_refs = re.findall(r"https://(?:images\.unsplash\.com/photo-|pd\.w\.org/)[^\s\"'\\]+", txt)
        assert len(local_refs) + len(remote_refs) >= 1, f"No images found in {p['filename']}"
        for ref in local_refs:
            assert ref in assets, f"Missing asset {ref} in {p['filename']}"
        for rurl in remote_refs:
            rbase = rurl.split("?")[0]
            prev = remote_owners.get(rbase)
            assert prev is None or prev == p["filename"], f"Shared image {rbase} between {prev} and {p['filename']}"
            remote_owners[rbase] = p["filename"]
        unique_imgs.update(local_refs)
        unique_imgs.update(remote_refs)

    assert len(json_img_bases) == 180 and len(set(json_img_bases)) == 180, (
        f"Expected 180 globally unique URLs in portfolios.json, got {len(set(json_img_bases))}/{len(json_img_bases)}"
    )

    idx_path = os.path.join(base, "index.html")
    assert os.path.isfile(idx_path)
    idx_txt = open(idx_path, encoding="utf-8").read()
    assert "<title>Gallerielle" in idx_txt and "Galler<em>ielle</em>" in idx_txt, "Gallerielle title missing in index.html"

    prem_dir = os.path.join(base, "templates", "premium")
    prem_files = sorted(f for f in os.listdir(prem_dir) if f.endswith(".html"))
    expected_prem = ["aarogya-hospital.html", "kara-studio.html", "ovra-lamp.html"]
    assert prem_files == expected_prem, f"Unexpected premium template files: {prem_files}"

    cat_path = os.path.join(base, "assets", "premium", "catalog.json")
    with open(cat_path, encoding="utf-8") as cf:
        prem_cat = json.load(cf)
    assert len(prem_cat) == 3, f"Expected 3 premium catalog entries, got {len(prem_cat)}"
    cat_files = sorted(os.path.basename(item["file"]) for item in prem_cat)
    assert cat_files == expected_prem, f"Premium catalog mismatch: {cat_files}"
    for item in prem_cat:
        img = item.get("img", "")
        if img and not img.startswith("https://"):
            assert os.path.isfile(os.path.join(base, img)), f"Missing premium image {img}"
        html_path = os.path.join(base, item["file"])
        assert os.path.isfile(html_path), f"Missing premium HTML {html_path}"

    print("VERIFIED: 30 unique portfolio templates (30 distinct layouts, 180 unique images) + 3 unique premium templates, zero SVGs, zero duplicates")
    print("Unique photo assets rendered across portfolio templates:", len(unique_imgs))
    print("Layouts:", len(layouts))


if __name__ == "__main__":
    main()
