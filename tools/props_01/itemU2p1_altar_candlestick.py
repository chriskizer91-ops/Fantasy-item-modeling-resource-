"""U2-p1 Altar Candlestick: sculpt, paint, bake.  (WORK IN PROGRESS: the reading below is being checked.)

Run: cd tools/props_01 && flock /home/claude/work/props01/build.lock python3 -B itemU2p1_altar_candlestick.py
     (--design: only draw the reading over his picture into the scratch folder)
"""
import os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L
from cutout import load, make_mask, bleed, save_cutout

NAME, TITLE, CAT = "u2-p1-altar-candlestick", "Altar Candlestick", "U2-p1"
REL = "refs/u2-the-bell-chapel/objects/altar-candlestick.png"
SCR = "/home/claude/work/props01/u2-p1-altar-candlestick"
HEIGHT_M = 0.20                    # proposal: bottom of the foot to the top of the candle's wax (not the flame)

# ------------------------------------------------------------------ the camera his picture was painted from
# Orthographic, looking down; the look-down angle changes with height (a close view): E0 at the floor, EK per unit up.
# He painted the axis leaning a little (the top 1.5 degrees to the left): each height is moved sideways by dx(Y).
E0, EK = 17.0, -5.0 / 700.0
OY = 1020.0                        # picture row of the middle of the foot's underside (y = 0)
# where he painted the middle line at each picture row (measured on rows where both sides of the outline are clean;
# the cup is 21 px left of the foot, the knop between)
CEN_ROWS = [250.0, 470.0, 605.0, 790.0, 1000.0, 1300.0]
CEN_COLS = [588.5, 588.5, 596.6, 597.5, 608.5, 608.5]
OX = 608.5


def elev(Y):
    return np.radians(E0 + EK * np.asarray(Y, float))


class Cam:
    """His camera: x right, y up, z toward him; project(V) -> picture column, row, nearness (bigger = nearer)."""
    def __init__(self):
        e = np.radians(E0)
        self.R = np.array([[1, 0, 0], [0, np.cos(e), -np.sin(e)], [0, np.sin(e), np.cos(e)]])
        self.s, self.ox, self.oy = 1.0, OX, OY

    def project(self, V):
        V = np.asarray(V, float)
        e = elev(V[:, 1])
        cy = V[:, 1] * np.cos(e) - V[:, 2] * np.sin(e)
        cz = V[:, 1] * np.sin(e) + V[:, 2] * np.cos(e)
        row = OY - cy
        col = axis_col(row) + V[:, 0]
        return col, row, cz

    def dirs(self, V):
        """Unit vectors from each point toward his eye (in the model's frame)."""
        e = elev(np.asarray(V, float)[:, 1])
        return np.c_[np.zeros(len(e)), np.sin(e), np.cos(e)]

    def view_dir_world(self):
        return self.R.T @ np.array([0, 0, 1.0])


CAM = Cam()


def axis_col(row):
    return np.interp(np.asarray(row, float), CEN_ROWS, CEN_COLS)


# ------------------------------------------------------------------ his picture
def picture():
    img = load(REL)
    return img


def cut_mask(img):
    """The cut-out: everything brighter than his black background, except the glow round the flame (light in the air,
    not candlestick). Near the flame the glow is orange with almost no blue; the flame itself, the wax and the wick
    are kept. The opening inside the handle stays open."""
    im = img.astype(np.int32)
    M = make_mask(img, thr=14)
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    rr, cc = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    core = (B > 55) & (im.max(-1) > 200) & (rr < 190) & (np.abs(cc - 596) < 40)
    core = nd.binary_opening(core, iterations=1)
    core = kit.largest(core)
    zone = nd.binary_dilation(core, iterations=70) & (rr < 215)
    keep = (B > 50) & (im.max(-1) > 90)
    wick = (np.abs(cc - 596) < 9) & (rr >= 170) & (rr <= 230)
    M = M & ~(zone & ~keep & ~wick)
    M = kit.largest(nd.binary_opening(M, iterations=1)) | nd.binary_fill_holes(core)
    holes = nd.binary_fill_holes(M) & ~M
    lab, n = nd.label(holes)
    if n:
        sz = nd.sum(holes, lab, range(1, n + 1))
        small = np.zeros(n + 1, bool); small[1:] = sz < 1500
        M = M | small[lab]
    return M, core


def outline_widths(M):
    """Half width of the body's outline on each picture row, measured from his picture: from both edges where both are
    clean, from one edge (and the middle line) where the handle or the long wax run is in the way."""
    H = M.shape[0]
    Lx = np.full(H, np.nan); Rx = np.full(H, np.nan)
    for r in range(H):
        xs = np.nonzero(M[r])[0]
        if not len(xs):
            continue
        br = np.nonzero(np.diff(xs) > 1)[0]
        st = np.r_[0, br + 1]; en = np.r_[br, len(xs) - 1]
        a = axis_col(r)
        kk = [j for j in range(len(st)) if xs[st[j]] <= a <= xs[en[j]]]
        k = kk[0] if kk else int(np.argmax(en - st))
        Lx[r] = xs[st[k]]; Rx[r] = xs[en[k]]
    rows = np.arange(H).astype(float); ax = axis_col(rows)
    both = ((rows >= 288) & (rows <= 482)) | ((rows >= 600) & (rows <= 798)) | ((rows >= 935) & (rows <= 1124))
    left = ((rows >= 483) & (rows <= 569)) | ((rows >= 799) & (rows <= 934))
    right = (rows >= 570) & (rows <= 599)
    um = np.full(H, np.nan)
    um[both] = ((Rx - Lx) / 2)[both]; um[left] = (ax - Lx)[left]; um[right] = (Rx - ax)[right]
    return um


def solve_outline(um, R0=288, R1=1124, its=80):
    """The turned outline r(y), bottom of the foot (y = 0) to the lip, such that the outline of the turned body seen
    through his camera matches his outline row by row. Each height is a horizontal circle, seen as an ellipse; the
    outline on a row is the widest of those ellipses there. Every row's error moves the circle that makes it."""
    yg = np.arange(0.0, 760.0, 0.5)
    e = elev(yg); c = OY - yg * np.cos(e); se = np.sin(e)
    V = np.arange(R0, R1 + 1)[:, None].astype(float)

    def env(r):
        b = np.maximum(r * se, 1e-3)
        t = 1 - ((V - c[None]) / b[None]) ** 2
        w = np.where(t > 0, r[None] * np.sqrt(np.clip(t, 0, 1)), -1)
        j = np.argmax(w, 1)
        return w[np.arange(len(V)), j], j
    r = np.interp(yg, (OY - np.arange(R1, R0 - 1, -1)) / np.cos(np.radians(14)), um[R1:R0 - 1:-1])
    r = np.nan_to_num(r, nan=100.0)
    tg = um[R0:R1 + 1]
    for it in range(its):
        w, j = env(r)
        good = ~np.isnan(tg) & (w > 0)
        corr = np.zeros(len(yg)); cnt = np.zeros(len(yg))
        np.add.at(corr, j[good], (tg - w)[good] * r[j[good]] / np.maximum(w[good], 5))
        np.add.at(cnt, j[good], 1)
        upd = nd.gaussian_filter1d(np.where(cnt > 0, corr / np.maximum(cnt, 1), 0), 1.0)
        r = np.maximum(r + 0.6 * upd, 1)
    w, j = env(r); good = ~np.isnan(tg) & (w > 0)
    err = np.abs(tg - w)[good]
    return yg, r, float(err.mean()), float(np.percentile(err, 95))


def design_overlay():
    img = picture()
    M = make_mask(img, thr=14)
    um = outline_widths(M)
    yg, rg, e1, e2 = solve_outline(um)
    print(f"outline fit: mean {e1:.2f} px, 95% within {e2:.2f} px")
    os.makedirs(SCR, exist_ok=True)
    S = 2
    ov = Image.fromarray(img).resize((img.shape[1] * S, img.shape[0] * S), Image.LANCZOS)
    d = ImageDraw.Draw(ov)

    def ell(r, Y, colr, w=1, phis=None):
        ph = np.radians(np.arange(-180, 181, 2) if phis is None else phis)
        V = np.c_[r * np.sin(ph), np.full(len(ph), Y), r * np.cos(ph)]
        c, rw, z = CAM.project(V)
        pts = list(zip(c * S, rw * S))
        d.line(pts, fill=colr, width=w)

    def merid(phi, y0, y1, colr):
        Y = np.linspace(y0, y1, 200); r = np.interp(Y, yg, rg)
        ph = np.radians(phi)
        V = np.c_[r * np.sin(ph), Y, r * np.cos(ph)]
        c, rw, z = CAM.project(V)
        d.line(list(zip(c * S, rw * S)), fill=colr, width=1)
    for Y in DESIGN_Y:
        ell(float(np.interp(Y, yg, rg)), Y, (0, 255, 0), phis=np.arange(-90, 91, 2))
    for ph in DESIGN_PHI_FOOT:
        merid(ph, 46, 270, (255, 80, 80))
    for ph in DESIGN_PHI_CUP:
        merid(ph, 505, 690, (80, 200, 255))
    ov.save(os.path.join(SCR, "design.png"))
    print("design.png written")


DESIGN_Y = [0, 13, 42, 45, 300, 340, 380, 500, 696]
DESIGN_PHI_FOOT = list(range(-90, 91, 15))
DESIGN_PHI_CUP = list(range(-90, 91, 15))


if __name__ == "__main__":
    if "--design" in sys.argv:
        design_overlay()
