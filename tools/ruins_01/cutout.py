"""Cut each picture out of its background. For the buildings the background is a dark purple
(about RGB 30, 8, 26), not black, so "brighter than black" does not work.

In plain words: the background colour is measured from the picture's own border (it changes a
little from corner to corner, so it is measured as a smooth gradient). Every pixel that differs from
that background by more than a small amount counts as the building. Small specks are dropped, small
pin-holes are filled (big openings, like the gaps between roof timbers, are kept), and the edge is
softened by one pixel. The colours right at the edge are pushed outward from inside the building, so
no purple halo can be painted onto the model. Writes cutouts/<name>.png (see-through background).
"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ART = os.path.join(REPO, "collections", "altar-pieces-and-places", "art")
OUT = os.path.join(REPO, "collections", "altar-pieces-and-places", "models", "cutouts")


def load(rel):
    return np.asarray(Image.open(os.path.join(ART, rel)).convert("RGB"))


def background(img, border=6):
    """The background colour at every pixel: a smooth plane fitted to the picture's border pixels."""
    H, W = img.shape[:2]
    rr, cc = np.mgrid[0:H, 0:W]
    edge = np.zeros((H, W), bool)
    edge[:border] = edge[-border:] = True; edge[:, :border] = edge[:, -border:] = True
    A = np.c_[np.ones(edge.sum()), rr[edge] / H, cc[edge] / W]
    out = np.zeros_like(img, dtype=np.float32)
    for k in range(3):
        coef = np.linalg.lstsq(A, img[..., k][edge].astype(float), rcond=None)[0]
        out[..., k] = coef[0] + coef[1] * rr / H + coef[2] * cc / W
    return out


def make_mask(img, thr=22, hole_max=400, speck_min=300, bg=None):
    """True where the picture is not background."""
    bg = background(img) if bg is None else bg
    d = np.abs(img.astype(np.float32) - bg).sum(-1)
    m = d > thr
    m = nd.binary_opening(m, iterations=1)
    lab, n = nd.label(m)
    if n:
        sizes = nd.sum(m, lab, range(1, n + 1))
        keep = np.zeros(n + 1, bool); keep[1:] = sizes >= speck_min
        m = keep[lab]
    holes = nd.binary_fill_holes(m) & ~m
    hl, hn = nd.label(holes)
    if hn:
        hs = nd.sum(holes, hl, range(1, hn + 1))
        small = np.zeros(hn + 1, bool); small[1:] = hs < hole_max
        m = m | small[hl]
    return m


def bleed(img, mask, erode=2):
    """Colours of the building pushed outward past its edge (so edges are never painted purple)."""
    core = nd.binary_erosion(mask, iterations=erode)
    idx = nd.distance_transform_edt(~core, return_distances=False, return_indices=True)
    return img[idx[0], idx[1]]


def save_cutout(name, img, mask, max_side=640):
    """A small see-through copy of the cut-out (for the record of what was used)."""
    os.makedirs(OUT, exist_ok=True)
    a = nd.gaussian_filter(mask.astype(np.float32), 0.7)
    col = bleed(img, mask, 1)
    rgba = Image.fromarray(np.dstack([col, (a * 255).astype(np.uint8)]))
    k = max_side / max(rgba.size)
    if k < 1:
        rgba = rgba.resize((round(rgba.width * k), round(rgba.height * k)), Image.LANCZOS)
    p = os.path.join(OUT, name + ".png")
    rgba.save(p, optimize=True)
    return p
