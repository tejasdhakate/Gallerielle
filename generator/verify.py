import html
import json
import os
import re


def main():
    base = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    with open(os.path.join(base, "data", "portfolios.json"), encoding="utf-8") as f:
        data = json.load(f)

    assert len(data) == 500, f"Expected 500, got {len(data)}"
    names = {p["name"] for p in data}
    emails = {p["email"] for p in data}
    proj_titles = [pr["title"] for p in data for pr in p["projects"]]
    assert len(names) == 500, f"Duplicate names found: {len(names)}"
    assert len(emails) == 500, f"Duplicate emails found: {len(emails)}"
    assert len(set(proj_titles)) == 2000, f"Duplicate project titles found: {len(set(proj_titles))}"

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

    assert len(json_img_bases) == 3000 and len(set(json_img_bases)) == 3000, (
        f"Expected 3000 globally unique URLs in portfolios.json, got {len(set(json_img_bases))}/{len(json_img_bases)}"
    )

    idx_path = os.path.join(base, "index.html")
    assert os.path.isfile(idx_path)
    idx_txt = open(idx_path, encoding="utf-8").read()
    assert "<title>Gallerielle" in idx_txt and "Galler<em>ielle</em>" in idx_txt, "Gallerielle title missing in index.html"

    print("VERIFIED: 500 templates, 3000 unique images, Gallerielle title set, zero SVGs, all asset paths valid")
    print("Unique photo assets across templates:", len(unique_imgs))
    print("Layouts:", layouts)


if __name__ == "__main__":
    main()
