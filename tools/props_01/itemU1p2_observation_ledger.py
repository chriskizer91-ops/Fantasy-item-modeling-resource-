"""U1-p2 Observation Ledger: sculpt, paint, bake.  (work in progress: the reading part)
"""
import io, os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Rot
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cutout import load, make_mask, bleed, save_cutout
import lib17 as L
import kit

NAME, TITLE, CATALOG_ID = "u1-p2-observation-ledger", "Observation Ledger", "U1-p2"
ART_REL = "refs/u1-the-broken-watchtower/objects/observation-ledger.png"
SCR = "/home/claude/work/props01/u1-p2-observation-ledger"
SPINE_M = 0.24                      # proposal: the boards are 24 cm from the top edge to the bottom edge (spine length)
DEBUG = bool(os.environ.get("U1P2_DEBUG"))
RES = float(os.environ.get("U1P2_RES", "1"))     # < 1 for a quick light draft

# ================================================================== 1. the camera his picture was painted from
# Book frame, in cm (the model is built in it, then moved to the game frame): x from the spine-side edge of the boards
# (the hinge, x = 0) toward the fore-edge (x = W); y up from the table (the back cover's underside, y = 0) to the front
# cover's top (y = T); z from the top edge of the boards (z = -L/2) toward the bottom edge (z = +L/2, his near side).
PP = np.array([627.0, 627.0])       # the middle of his 1254 px picture
L_CM = 24.0
# measured on his picture (px):
BORDER_OUTER = {"TL": (262.7, 149.8), "TR": (766.0, 78.5), "BR": (1005.1, 729.7), "BL": (451.9, 838.8)}
#   the outer gold border line is a rectangle on the cover; its four sides were fitted to the gold pixels (0.5-0.9 px)
COVER_B = (804.0, 52.0)             # the cover's top-right (fore-edge, top) corner, from its two edges
COVER_C = (1068.0, 788.0)           # the cover's bottom-right corner (rubbed and curled: little weight)
SPINE_TAIL_LEFT = (300.0, 962.0)    # the spine's tail end (bottom end), its outermost point
SPINE_TAIL_BOTTOM = (398.0, 1025.0)  # ... and where it meets the back cover
BACK_BOTTOM_LINE = ((1007.0, 920.0), (540.0, 1020.0))   # the back cover's lower edge (the outline at the bottom)
HINGE_LINE = ((237.0, 200.0), (413.0, 850.0))            # the dark groove between the spine and the front cover
FRONT_EDGE_LINE = ((550.0, 856.0), (950.0, 788.0))       # the front cover's top-face edge above the pages
SPINE_SIL_LINE = ((125.0, 300.0), (280.0, 900.0))        # the spine's outline on the left (between the bands)


def _rc0():
    """Starting camera turn from the border's two vanishing points (where its opposite sides meet)."""
    def inter(c1, d1, c2, d2):
        c1, d1, c2, d2 = map(lambda a: np.array(a, float), (c1, d1, c2, d2))
        s = np.linalg.solve(np.c_[d1, -d2], c2 - c1); return c1 + s[0] * d1
    B = BORDER_OUTER
    vx = inter(B["TL"], np.subtract(B["TR"], B["TL"]), B["BL"], np.subtract(B["BR"], B["BL"]))
    vz = inter(B["TL"], np.subtract(B["BL"], B["TL"]), B["TR"], np.subtract(B["BR"], B["TR"]))
    f = np.sqrt(-(vx - PP) @ (vz - PP))
    dX = L.normalize(np.r_[vx - PP, f]); dZ = -L.normalize(np.r_[vz - PP, f]); dY = np.cross(dZ, dX)
    return np.c_[dX, dY, dZ], f


def _ldist(q, a, b):
    a = np.asarray(a, float); b = np.asarray(b, float); d = (b - a) / np.linalg.norm(b - a)
    return (q - a) @ np.array([-d[1], d[0]])


def fit_camera():
    """A perspective camera (turn, eye, focal length) and the book's box (board width W, thickness T, spine bulge b,
    the border's place) fitted together to the measured corners and lines. Returns a dict."""
    Rc0, f0 = _rc0()
    def proj(P, x):
        Rc = Rot.from_rotvec(x[0:3]).as_matrix() @ Rc0
        Pc = (np.asarray(P, float) - x[3:6]) @ Rc.T
        return np.c_[PP[0] + x[6] * Pc[:, 0] / Pc[:, 2], PP[1] + x[6] * Pc[:, 1] / Pc[:, 2]]
    Lh = L_CM / 2
    def resid(x, rep=None):
        W, T, b, bx0, bx1, bz0, bz1, e = x[7:]
        pts = [((bx0, T, bz0), BORDER_OUTER["TL"], 2), ((bx1, T, bz0), BORDER_OUTER["TR"], 2),
               ((bx1, T, bz1), BORDER_OUTER["BR"], 2), ((bx0, T, bz1), BORDER_OUTER["BL"], 2),
               ((W, T, -Lh), COVER_B, 1), ((W, T, Lh), COVER_C, 0.4),
               ((0, 0, Lh), SPINE_TAIL_BOTTOM, 0.6), ((-b, T / 2, Lh), SPINE_TAIL_LEFT, 0.6)]
        q = proj([p for p, _, _ in pts], x)
        r = list(((q - np.array([o for _, o, _ in pts])) * np.array([w for _, _, w in pts])[:, None]).ravel())
        r += list(_ldist(proj([(fx * W, 0, Lh) for fx in (0.3, 0.6, 0.9)], x), *BACK_BOTTOM_LINE))
        r += list(_ldist(proj([(0, T, z) for z in (-0.4 * L_CM, 0, 0.35 * L_CM)], x), *HINGE_LINE))
        r += list(_ldist(proj([(fx * W, T, Lh - e) for fx in (0.25, 0.55, 0.85)], x), *FRONT_EDGE_LINE))
        ph = np.linspace(0, np.pi, 181)
        for z in (-0.3 * L_CM, 0.0, 0.3 * L_CM):
            qa = proj(np.c_[-b * np.sin(ph), T / 2 + T / 2 * np.cos(ph), np.full_like(ph, z)], x)
            r.append(_ldist(qa, *SPINE_SIL_LINE).max())
        r.append((e - 0.3) * 20)
        return np.array(r)
    fw = Rc0.T @ np.array([0, 0, 1.0])
    x0 = np.r_[0, 0, 0, np.array([9, 6, 0]) - fw * (f0 / 36.0), f0, 17, 7, 3.0, 1, 16, -11, 11, 0.3]
    lo = np.r_[-1, -1, -1, -200, -200, -200, 1500, 10, 3, 0.5, -5, 5, -14, 0, 0]
    hi = np.r_[1, 1, 1, 200, 200, 400, 9000, 26, 10, 5, 8, 30, 0, 14, 1.5]
    r = least_squares(resid, np.clip(x0, lo + 1e-6, hi - 1e-6), bounds=(lo, hi), x_scale="jac", max_nfev=20000)
    x = r.x
    Rc = Rot.from_rotvec(x[0:3]).as_matrix() @ Rc0
    fwd = Rc.T @ np.array([0, 0, 1.0])
    return dict(Rc=Rc, E=x[3:6], f=x[6], W=x[7], T=x[8], b=x[9], border=x[10:14], e=x[14],
                elev=float(np.degrees(np.arcsin(-fwd[1]))), az=float(np.degrees(np.arctan2(fwd[0], -fwd[2]))),
                rms=float(np.sqrt(np.mean(r.fun ** 2))))


class Cam:
    def __init__(self, d):
        self.Rc, self.E, self.f = d["Rc"], d["E"], d["f"]

    def cam(self, P):
        return (np.asarray(P, float) - self.E) @ self.Rc.T

    def project(self, P):
        Pc = self.cam(P)
        return np.c_[PP[0] + self.f * Pc[:, 0] / Pc[:, 2], PP[1] + self.f * Pc[:, 1] / Pc[:, 2]], Pc[:, 2]

    def ray(self, uv):
        uv = np.atleast_2d(np.asarray(uv, float))
        d = np.c_[(uv[:, 0] - PP[0]) / self.f, (uv[:, 1] - PP[1]) / self.f, np.ones(len(uv))] @ self.Rc
        return L.normalize(d)

    def on_plane_y(self, uv, y):
        d = self.ray(uv); s = (y - self.E[1]) / d[:, 1]; return self.E + d * s[:, None]

    def on_plane_z(self, uv, z):
        d = self.ray(uv); s = (z - self.E[2]) / d[:, 2]; return self.E + d * s[:, None]

    def to_eye(self, P):
        """Unit vectors from points toward the eye."""
        return L.normalize(self.E - np.asarray(P, float))
