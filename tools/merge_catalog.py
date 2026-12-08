"""Settle a clash in a collection's catalog.csv when two sessions' work is merged.

Several sessions often work at once: one adds his pictures, another marks models as done. Git compares lines, so two
edits on neighbouring rows look like a clash even when they don't really disagree. This merges row by row and cell by
cell instead: for each item (by its id) it keeps whatever each side changed, and adds new rows from both sides.

Run it in the middle of a merge that stopped on catalog.csv, from the repo root:
    python3 -I tools/merge_catalog.py fantasy-weapons
    git add collections/fantasy-weapons/catalog.csv && git commit --no-edit
    python3 -I tools/build_index.py      # then commit the rebuilt index, gallery and contact sheet

If both sides changed the same cell to different values, it keeps the incoming branch's value and prints the cell so it
can be checked by eye.
"""
import csv, io, subprocess, sys

col = sys.argv[1]
path = f"collections/{col}/catalog.csv"


def stage(n):  # 1 = the common starting point, 2 = this branch (ours), 3 = the branch being merged in (theirs)
    try:
        text = subprocess.run(["git", "show", f":{n}:{path}"], capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        return None, []
    rows = list(csv.DictReader(io.StringIO(text)))
    return text, rows


_, base = stage(1)
ours_text, ours = stage(2)
_, theirs = stage(3)
if ours_text is None:
    sys.exit(f"No merge clash in {path} right now (run this during a merge that stopped on it).")
B = {r["id"]: r for r in base}
T = {r["id"]: r for r in theirs}
fields = list(ours[0].keys()) + [f for f in theirs[0].keys() if f not in ours[0]]
out, seen, odd = [], set(), []
for o in ours:
    i = o["id"]; seen.add(i)
    t, b = T.get(i), B.get(i)
    if t is None:
        out.append(o); continue
    row = {}
    for f in fields:
        ov, tv, bv = o.get(f, ""), t.get(f, ""), (b or {}).get(f, "")
        if ov == tv or tv == bv:
            row[f] = ov
        elif ov == bv:
            row[f] = tv
        else:
            row[f] = tv; odd.append(f"{i}.{f}: ours={ov!r} theirs={tv!r}")
    out.append(row)
out += [t for t in theirs if t["id"] not in seen]
nl = "\r\n" if "\r\n" in ours_text else "\n"
with open(path, "w", newline="") as fh:
    w = csv.DictWriter(fh, fields, lineterminator=nl); w.writeheader(); w.writerows(out)
print(f"{path}: {len(out)} rows (ours {len(ours)}, theirs {len(theirs)}, start {len(base)}).")
for x in odd:
    print("  both sides changed, kept theirs:", x)
