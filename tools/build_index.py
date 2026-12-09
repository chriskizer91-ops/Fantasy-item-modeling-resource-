"""Rebuild the finding aids after adding pictures or models.

Run from anywhere:  python3 tools/build_index.py

It reads each collection's catalog.csv and writes:
  - index.json                         every item in the repo, with its picture and model paths (for people and agents)
  - collections/<name>/README.md       a picture gallery of that collection with what's done
  - collections/<name>/contact-sheet.jpg  all of the collection's pictures on one sheet

The ritual-items catalog is made from its models/manifest.json the first time.
"""
import csv, glob, json, os
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = os.path.join(REPO, "collections")

COLLECTIONS = {
    "fantasy-weapons": ("Fantasy Weapons",
                        "Knives, daggers, swords, great axes, spears and magic weapons: 30 designs from the prompts, "
                        "plain realistic extras (P), realistic swords, knives, spears, pikes and staffs (R), six colour variants of the "
                        "Bog Oak Knife (B), two weapons designed in words with no picture (D), and his own extra designs (X), "
                        "several of them faceted, low-poly style."),
    "ritual-items": ("Ritual Items",
                     "Ritual knives and scythes, bangles, necklaces, a ring, a bell and altar pieces. All 17 are modeled."),
    "altar-pieces-and-places": ("Altar Pieces and Places",
                                "Candle arrangements, charms and books for altars, and the outsides and insides of nomad "
                                "tents and ruins, with their props. The first prop models are three lanterns."),
}
FIELDS = ["id", "name", "kind", "group", "carried_by", "land_or_tie", "size_cm_proposal", "magic", "art_file",
          "picture", "model", "model_file", "game_triangles", "sculpt_triangles", "prompt", "lore"]


def ritual_catalog(folder):
    """One-time: a catalog.csv for the 17 ritual items, from their manifest."""
    path = os.path.join(folder, "catalog.csv")
    if os.path.exists(path):
        return
    man = json.load(open(os.path.join(folder, "models", "manifest.json")))
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        for m in man:
            w.writerow({"id": m["id"][:2], "name": m["name"], "kind": m.get("kind", ""), "group": m["group"],
                        "carried_by": m.get("owner", ""), "size_cm_proposal": round(max(m["size_m"]) * 100, 1),
                        "magic": "no", "art_file": "art/" + m["file"].replace(".glb", ".png"), "picture": "yes",
                        "model": "yes", "model_file": "models/" + m["file"],
                        "game_triangles": m["triangles"], "sculpt_triangles": m.get("sculpt_triangles", ""),
                        "prompt": "", "lore": ""})


def contact_sheet(folder, rows, out):
    have = [r for r in rows if r["picture"] == "yes"]
    if not have:
        return
    cols, cell, lab = 4, 300, 34
    rws = (len(have) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell, rws * (cell + lab)), (18, 14, 22))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
    except OSError:
        font = ImageFont.load_default()
    for k, r in enumerate(have):
        im = Image.open(os.path.join(folder, r["art_file"])).convert("RGB")
        im.thumbnail((cell - 16, cell - 16))
        x, y = (k % cols) * cell, (k // cols) * (cell + lab)
        sheet.paste(im, (x + (cell - im.width) // 2, y + (cell - im.height) // 2))
        d.text((x + 8, y + cell + 6), f"{r['id']}  {r['name']}"[:34], fill=(243, 232, 214), font=font)
    sheet.save(out, quality=85)


def gallery(key, title, desc, rows, folder):
    done_p = sum(r["picture"] == "yes" for r in rows)
    done_m = len({r["model_file"] for r in rows if r["model"] == "yes"})   # a building's outside and inside rows share one model
    done_d = sum(r["picture"] == "described" and r["model"] == "yes" for r in rows)
    lines = [f"# {title}", "", desc, "",
             f"**{len(rows)} items · {done_p} pictures · {done_m} 3D models"
             + (f" ({done_d} of them built from words, with no picture)" if done_d else "") + ".** "
             "Every item, with its paths, is also in the repo's `index.json`.", ""]
    if os.path.exists(os.path.join(folder, "contact-sheet.jpg")):
        lines += ["![All the pictures in this collection](contact-sheet.jpg)", ""]
    extras = []
    if os.path.exists(os.path.join(folder, "prompts.md")):
        extras.append("[the picture prompts](prompts.md)")
    if os.path.exists(os.path.join(folder, "descriptions.md")):
        extras.append("[the weapons designed in words](descriptions.md)")
    for viewer in ("items-viewer.html", "ruins-viewer.html"):
        if os.path.exists(os.path.join(folder, "models", viewer)):
            extras.append(f"[a phone viewer of the models](models/{viewer}) (download it, then open it)")
    if os.path.exists(os.path.join(folder, "models", "props", "objects-viewer.html")):
        extras.append("[a phone viewer of the lanterns and other objects](models/props/objects-viewer.html) "
                      "(download it, then open it)")
    if extras:
        lines += ["Also here: " + " and ".join(extras) + ".", ""]
    lines += ["| Picture | # | Name | Kind | Size (proposal) | 3D model |", "|---|---|---|---|---|---|"]
    for r in rows:
        pic = (f'<img src="{r["art_file"]}" width="120" alt="{r["name"]}">' if r["picture"] == "yes" else
               "none: [built from words](descriptions.md)" if r["picture"] == "described" else "not yet")
        mod = f'[GLB]({r["model_file"]})' if r["model"] == "yes" else "not yet"
        size = f'{r["size_cm_proposal"]} cm' if r["size_cm_proposal"] else ""
        lines.append(f'| {pic} | {r["id"]} | {r["name"]} | {r["kind"]} | {size} | {mod} |')
    open(os.path.join(folder, "README.md"), "w").write("\n".join(lines) + "\n")


def main():
    index = {"repo": "Fantasy Item Modeling Resource",
             "about": "Painted fantasy item pictures and the 3D game models made from them (GLB, with colour and "
                      "normal maps baked from million-triangle sculpts). Paths are relative to the repo root.",
             "collections": []}
    for key, (title, desc) in COLLECTIONS.items():
        folder = os.path.join(COLS, key)
        if key == "ritual-items":
            ritual_catalog(folder)
        rows = list(csv.DictReader(open(os.path.join(folder, "catalog.csv"))))
        for r in rows:
            r.setdefault("model_file", "")
            if r["model"] == "yes" and not r.get("model_file"):
                if r["art_file"]:
                    r["model_file"] = "models/" + os.path.splitext(os.path.basename(r["art_file"]))[0] + ".glb"
                else:       # built from a written description: no picture, so find the model by its id
                    found = glob.glob(os.path.join(folder, "models", r["id"].lower() + "-*.glb"))
                    r["model_file"] = "models/" + os.path.basename(found[0])
        contact_sheet(folder, rows, os.path.join(folder, "contact-sheet.jpg"))
        gallery(key, title, desc, rows, folder)
        base = f"collections/{key}/"
        index["collections"].append({
            "id": key, "title": title, "description": desc, "folder": base,
            "items": [{"id": r["id"], "name": r["name"], "kind": r["kind"], "group": r["group"],
                       "magic": r.get("magic") == "yes",
                       "size_cm_proposal": r["size_cm_proposal"] or None,
                       "picture": base + r["art_file"] if r["picture"] == "yes" else None,
                       "model": base + r["model_file"] if r["model"] == "yes" else None,
                       "lore": r.get("lore") or None} for r in rows]})
    json.dump(index, open(os.path.join(REPO, "index.json"), "w"), indent=1, ensure_ascii=False)
    for c in index["collections"]:
        n = len(c["items"])
        print(f'{c["id"]}: {n} items, {sum(1 for i in c["items"] if i["picture"])} pictures, '
              f'{sum(1 for i in c["items"] if i["model"])} models')


if __name__ == "__main__":
    main()
