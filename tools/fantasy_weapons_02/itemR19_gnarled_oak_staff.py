"""R19 The Gnarled Oak Staff: sculpt, paint, bake.

How his picture was read (the picture is turned 29.9 degrees so the staff stands straight up; all
the numbers below are in that upright picture, 1 px is about 1 mm):
  crown        two heavy strands rise out of the shaft (one up the left, one sweeping up the right),
               wrap round and merge into a THICK ring of wood, about as wide as the shaft (6 to 7 cm),
               round a clean, nearly round opening about 10 to 11 cm across. Round that ring, and set
               back behind it, are thinner twigs with cut stubs: a lattice on the left, a few at the top,
               one branch down the right.
                 ring       built as one rounded piece cut straight from the picture's own outline: it
                            is as thick as a round strand of its width would be, growing from the edge
                            inward, up to 6.4 cm thick where the wood is widest; the opening stays open.
                            The dark cracks between strands inside the ring are filled (they are grooves,
                            not holes); the little black gap above the knot at the top right of the
                            opening is filled too, so the opening is the clean round one he painted.
                            The ring bulges a little toward the viewer round the opening; low down it
                            turns into the round neck of the shaft.
                 twigs      everything else in the crown (the thinner twigs and their cut stubs) is a
                            second layer of rounded pieces, each as thick as its own width, set 2 to 3.5
                            cm behind the ring (further back the further out they are), so from the side
                            the crown is a rounded tangle, not a flat cut-out. Where a twig meets the ring
                            it runs on behind the ring a little, so there is no gap.
               Paint: his picture, projected straight on (the back is the front, mirrored). As round the
               shaft, the steep sides are painted from inside the front band, softened, so they don't
               stripe. The bark grooves are raised from the picture's own light and dark (two sizes: fine cracks and the
               long grooves along each strand) and the colours are taken before the grooves are raised,
               so the grooves keep their paint. Hidden parts of the twigs (behind the ring) take paint
               from their own seen wood nearby, not from the ring in front of them.
  binding      the twisted wood carries straight on through the binding at its painted width (no collar
               wider than the wood). The grey-green metal strip shows in two places between the wire
               turns (rows 537 to 553 and 573 to 596), so it is two thin strips lying on the wood (1 mm
               proud), with wood between; they are painted from the picture where it shows grey-green
               metal, elsewhere in the strip's own grey-green. Five turns of copper wire (5.4 mm thick)
               hug the wood and cross each other. Each turn is a round wire on a tilted loop; where it
               leaves the left edge, where it crosses the front and where it reaches the right edge were
               first read by eye, then fitted to the copper the picture shows (each moved by 8 px at most).
               The wood under the wire is painted from its own wood nearby, not from the copper in front.
  shaft        one long piece of oak, round in section, as wide as the picture shows it row by row
               (about 6 to 8 cm), keeping the picture's gentle side-to-side bends. Two strands of grain
               twist round it like rope (5% twist in the shape, the grooves raised from the picture). The
               two knot eyes half way down swell out a little.
  foot         a plain iron cap (ferrule), 10 cm long, with a flat end; the pitting is raised from the
               picture.
Hidden sides of the shaft: round the shaft the picture is used for the front band (up to 50 degrees
either side); the sides and back copy that band, mirrored, so the paint never smears.
Nothing glows and nothing hangs, so there is no glow map and no charm.
Size (proposal): 175 cm from the top of the crown to the bottom of the iron cap.
Nodes: on a staff the "blade" (where the live effects play) is the crown: everything above the
metal binding. "hilt" is the binding, the shaft and the iron cap.
Origin: a walking staff is held a bit above the middle, about chest height: the grip point is the
middle of the shaft 118 cm above the foot, on a slightly narrower stretch above the shaft's first
swelling. The staff stands up +Y, crown at the top, the ring's opening faces +Z (his painted side).
"""
import os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "r19-the-gnarled-oak-staff", "The Gnarled Oak Staff"
LENGTH_M = 1.75                       # proposal
ANG, CEN, PAD = -29.91933, (424.68, 626.61), 300
SCRATCH = "/home/claude/work/fw02/r19-the-gnarled-oak-staff/"

a_ = np.radians(ANG); CA, SA = np.cos(a_), np.sin(a_); CX, CY = CEN[0] + PAD, CEN[1] + PAD


def o2u(x, y):
    """His picture (column, row) -> the upright picture (column, row)."""
    dx, dy = np.asarray(x, float) + PAD - CX, np.asarray(y, float) + PAD - CY
    return CX + dx * CA + dy * SA, CY - dx * SA + dy * CA


def staff_mask(img):
    """The usual cut-out, but in the crown the small gaps between the twigs stay open too (in the
    rest of the staff small dark spots are cracks in the bark and are filled as usual)."""
    full = make_mask(img, thr=12)
    fine = make_mask(img, thr=12, hole_max=30)
    holes = full & ~fine
    lab, n = nd.label(holes)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    crown = (yy < 250) & ~((xx > 185) & (yy > 215))         # above the neck, away from the binding
    keep = np.unique(lab[crown & holes]); keep = keep[keep > 0]
    ok = [k for k in keep if crown[lab == k].all()]
    return full & ~np.isin(lab, ok)


def neck_c(row):
    """Middle of the neck (upright picture column) where the roots gather into the binding, as painted."""
    return np.interp(row, [480, 500, 520, 540, 600], [740.0, 731.0, 723.0, 720.0, 718.0])


def neck_r(row):
    """Half the wood's width at the neck and through the binding, as painted (the wire left out)."""
    return np.interp(row, [480, 500, 520, 533, 560, 604], [60.0, 55.0, 48.0, 45.0, 42.0, 39.5])


def disk(r):
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    return (xx ** 2 + yy ** 2) <= r * r


def poly_mask(shape, pts):
    im = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=255)
    return np.asarray(im) > 0


# ------------------------------------------------------------------ the crown: ring and twigs
NECK_END = 560          # the ring piece runs down into the shaft and ends (hidden) at this row


def crown_masks(M, rows, cols):
    """Split the crown in the upright picture into: the opening, the thick ring (with the two strands
    feeding it), and the thinner twigs round it."""
    Mc = M & (rows < 548)
    hl = nd.binary_fill_holes(Mc) & ~Mc
    lab, n = nd.label(hl); sz = nd.sum(hl, lab, range(1, n + 1))
    op_id = 1 + int(np.argmax(sz))
    # the opening: the biggest hole, with the thin black crack above the knot (top right) cut off
    opening = nd.binary_fill_holes(nd.binary_opening(lab == op_id, structure=disk(9)))
    ol, on = nd.label(opening)
    opening = ol == 1 + int(np.argmax(nd.sum(opening, ol, range(1, on + 1))))
    gaps = np.isin(lab, [k + 1 for k in range(n) if sz[k] >= 300 and k + 1 != op_id])   # gaps between twigs
    F = nd.binary_fill_holes(Mc) & ~opening & ~gaps          # the crown's wood, cracks filled
    r_, c_ = np.nonzero(opening); oc = (float(c_.mean()), float(r_.mean()))
    # the ring: wood at least 24 px wide, near the opening (the cut stub of the left strand, and the
    # neck, included); the twigs further out are left for the second layer
    allowed = (np.hypot(cols - oc[0], rows - oc[1]) < 122) | poly_mask(M.shape, [(598, 282), (640, 280), (700, 345), (670, 372), (598, 335)]) \
        | ((rows > 450) & (cols > 650) & (cols < 825))
    allowed &= ~((cols > 845) & (rows > 318))
    ring = nd.binary_opening(F, structure=disk(12)) & allowed
    rl, rn = nd.label(ring); ring = rl == 1 + int(np.argmax(nd.sum(ring, rl, range(1, rn + 1))))
    ring = nd.binary_closing(nd.binary_opening(ring, structure=disk(5)), structure=disk(3)) & F
    # low down the ring becomes the neck: as wide as the painted wood (the wire left out), and it runs
    # on into the shaft, hidden, to NECK_END
    dx = np.abs(cols - neck_c(rows))
    ring &= ~((rows >= 525) & (dx > neck_r(rows) - 1))
    ring |= (rows >= 520) & (rows < NECK_END) & (dx <= neck_r(rows) - 2)
    twigs = F & ~ring & (rows < 520)
    twigs = nd.binary_opening(twigs, structure=disk(2))
    tl, tn = nd.label(twigs); tsz = nd.sum(twigs, tl, range(1, tn + 1))
    twigs = np.isin(tl, [k + 1 for k in range(tn) if tsz[k] >= 60])
    return F, opening, oc, ring, twigs


def round_height(mask, cap, reach):
    """How far the front of a rounded piece stands out from its middle, at each pixel: a round strand
    as wide as the wood there (width read from the distance to the edge, the widest within `reach` px),
    at most `cap`."""
    dt = nd.distance_transform_edt(mask).astype(np.float32)
    w = np.minimum(nd.maximum_filter(dt, footprint=disk(reach)), cap)
    d = np.minimum(dt, w)
    return np.sqrt(np.clip(d * (2 * w - d), 0, None)) * mask


def slab_squeeze(mask, cap, reach):
    """Where on the picture a point of a rounded piece is painted from. Seen from the front, the steep
    sides of a round strand are squeezed into a thin rim of the picture; so, as round the shaft, a point
    more than 50 degrees round from the front is painted from inside the front band instead (mirrored),
    and the sides don't smear."""
    dt = nd.distance_transform_edt(mask).astype(np.float32)
    w = np.maximum(np.minimum(nd.maximum_filter(dt, footprint=disk(reach)), cap), 1.0)
    gy, gx = np.gradient(nd.gaussian_filter(dt, 1.0))
    gl = np.maximum(np.hypot(gx, gy), 1e-3)
    ux, uy = gx / gl, gy / gl                       # inward, in picture columns and rows
    def sq(V):
        c, r = V[:, 0], -V[:, 1]
        d = L.bilinear(dt, c, r); ww = L.bilinear(w, c, r)
        sphi = np.clip(1 - np.minimum(d, ww) / ww, 0, 1)
        phi = np.arcsin(sphi); ph2 = fold_angle(phi)
        move = ww * (sphi - np.sin(ph2))           # how much further in the painted point is
        mx, my = L.bilinear(ux, c, r), L.bilinear(uy, c, r)
        return np.c_[c + move * mx, -(r + move * my), V[:, 2]]
    return sq


def height_prof(Himg):
    return lambda sd, x, y, e: L.bilinear(Himg, x, -y)


def slab_part(name, mask, Himg, zfn, step, region, budget, relief, cap, reach):
    r_, c_ = np.nonzero(mask)
    r0, r1, c0, c1 = r_.min() - 4, r_.max() + 5, c_.min() - 4, c_.max() + 5
    V, F = L.slab(mask[r0:r1, c0:c1], (r0, c0), step, height_prof(Himg))
    V[:, 2] += zfn(V[:, 0], V[:, 1])
    p = L.Part(name, V, F, fill="through", region=region, budget=budget, relief=relief)
    p.squeeze = slab_squeeze(mask, cap, reach)
    return p


# ------------------------------------------------------------------ the shaft's painting
FOLD = np.radians(50.0)


def fold_angle(phi):
    """Where round the shaft a point is painted from: the picture shows the front well up to about 50
    degrees either side; beyond that the paint folds back into that front band, mirrored."""
    a = np.abs(phi)
    return np.sign(phi) * np.where(a <= FOLD, a, FOLD - (a - FOLD) * FOLD / (np.pi - FOLD))


def turned_squeeze(cen):
    def sq(V):
        c = cen(-V[:, 1]); u, w = V[:, 0] - c, V[:, 2]
        r, ph = np.hypot(u, w), fold_angle(np.arctan2(u, w))
        return np.c_[c + r * np.sin(ph), V[:, 1], r * np.cos(ph)]
    return sq


def turned_free(name, r0, r1, cen, radius, region, budget, relief, step=0.6, n_theta=320, game_rows=40,
                game_theta=14, fill="through"):
    """Like kit.turned, but radius(row, theta) is any function (rope twist, knots). theta = 0 faces
    the viewer (+Z), theta = 90 degrees faces +X."""
    def make(rw, nt):
        V, F = L.revolve(-rw, lambda S, T: radius(-S, T), np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += cen(-V[:, 1])
        return V, F
    V, F = make(np.arange(r0, r1 + step, step), n_theta)
    gr = np.linspace(r0, r1, game_rows)
    p = L.Part(name, V, F, fill=fill, region=region, budget=budget, relief=relief,
               game=lambda: make(gr, game_theta))
    p.squeeze = turned_squeeze(cen)
    return p


def capped(r, row, r0, r1, ea, eb):
    if ea:
        r = r - ea * (1 - np.sqrt(np.clip(1 - (np.clip((r0 + ea) - row, 0, ea) / ea) ** 2, 0, 1)))
    if eb:
        r = r - eb * (1 - np.sqrt(np.clip(1 - (np.clip(row - (r1 - eb), 0, eb) / eb) ** 2, 0, 1)))
    return np.maximum(r, 0.4)


# ------------------------------------------------------------------ the copper wire
# Each turn: (row where it leaves the left edge, row where it reaches the right edge, row where it
# crosses the front), read by eye, then fitted to the picture's copper.
WIRES = [(580, 533, 541), (533, 606, 560), (600, 554, 561), (566, 612, 590), (588, 654, 601)]
RW = 2.7


def wire_rows(th, yl, yr, ym):
    yc = (yl + yr) / 2; aa = (yr - yl) / 2; bb = ym - yc
    return yc + aa * np.sin(th) + bb * np.cos(th)


def fit_wires(cop, cen, surf, log=print):
    """Move each wire turn (by at most 8 px at each of its three rows) so the front half of it lies
    on the copper the picture shows."""
    th = np.linspace(-np.radians(75), np.radians(75), 80)
    copd = nd.binary_dilation(cop, iterations=1).astype(np.float32)
    def score(w):
        y = wire_rows(th, *w); x = cen(y) + (surf(y) + RW) * np.sin(th)
        return float(L.bilinear(copd, x, y).mean())
    out = []
    for w0 in WIRES:
        w = list(w0); best = score(w)
        for _ in range(6):
            moved = False
            for i in range(3):
                for d in (-2, 2):
                    q = list(w); q[i] += d
                    if abs(q[i] - w0[i]) > 8:
                        continue
                    sc = score(q)
                    if sc > best:
                        best, w, moved = sc, q, True
            if not moved:
                break
        log(f"  wire {w0} -> {tuple(w)}: {best * 100:.0f}% of its front on the picture's copper")
        out.append(tuple(w))
    return out


# ------------------------------------------------------------------ painting and baking
def owner_map(parts, cam, shape):
    """Which part is seen in front at each picture pixel."""
    zb = np.full(shape, -np.inf, np.float32); own = np.full(shape, -1, np.int32)
    H, W = shape
    for i, p in enumerate(parts):
        pts = np.r_[p.V, p.V[p.F].mean(1)]
        c, r, z = cam.project(pts)
        zp = np.full(shape, -np.inf, np.float32)
        for dc in (0, 1):
            for dr in (0, 1):
                ci = np.clip(np.floor(c).astype(int) + dc, 0, W - 1)
                ri = np.clip(np.floor(r).astype(int) + dr, 0, H - 1)
                np.maximum.at(zp, (ri, ci), z.astype(np.float32))
        up = zp > zb; zb[up] = zp[up]; own[up] = i
    return own


def own_paint(parts, own, rules, log=print):
    """A point that would be painted from a pixel where some other part is seen in front takes the paint
    of its own nearest point that is painted from its own wood (so a twig behind the ring is not
    painted with the ring, and the wood under the wire not with copper)."""
    names = [p.name for p in parts]
    H, W = own.shape
    for i, p in enumerate(parts):
        ok_names = rules(p.name)
        if ok_names is None:
            continue
        ok_idx = np.array([names.index(n) for n in names if n in ok_names] + [i, -1])
        ci = np.clip(np.round(p.src[:, 0]).astype(int), 0, W - 1); ri = np.clip(np.round(p.src[:, 1]).astype(int), 0, H - 1)
        good = np.isin(own[ri, ci], ok_idx)
        if good.all() or not good.any():
            continue
        j = cKDTree(p.V[good]).query(p.V[~good])[1]
        p.src[~good] = p.src[good][j]
        log(f"  {p.name}: {100 * (~good).mean():.0f}% of points repainted from its own wood")


def weight(name):
    if name == "ring":
        return 4.0
    if name.startswith("twigs"):
        return 3.0
    if name == "shaft":
        return 0.7
    return 1.0


def finish(parts, cam, shape, pic, scale, origin, groups, rot, extra, t0, post, rules):
    """kit.finish_nodes, with two changes: the paint fix above, and the colours are taken before the
    relief is raised (the bake then looks the colour up on the un-raised surface, so the bark grooves keep
    their paint; the raised relief is kept in the normal map), as the heron spear does."""
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    own = owner_map(parts, cam, shape)
    own_paint(parts, own, rules)
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    L.colours(parts, pic)
    soft = np.stack([nd.gaussian_filter(pic[..., c].astype(np.float32), 3.0) for c in range(3)], -1)
    for p, v0 in zip(parts, V0):
        if p.name == "ring" or p.name.startswith("twigs"):
            # on the steep sides of the ring and twigs the picture can only give a few pixels across
            # the whole side wall, which would show as stripes: there the paint is a softened copy
            # (and the raised bark is eased off there too, for the same reason)
            N0 = L.vertex_normals(v0, p.F); nz = np.abs(N0[:, 2])
            a = np.clip((0.45 - nz) / 0.35, 0, 1)[:, None]
            p.C = p.C * (1 - a) + L.bilinear(soft, p.src[:, 0], p.src[:, 1]) * a
            p.N = L.normalize(p.N * (1 - 0.8 * a) + N0 * 0.8 * a)
    for p, v0 in zip(parts, V0):
        p.V = v0
    if post:
        post(parts)
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    # the texture is shared out by weight (as the heron spear does): the crown gets about twice the
    # texture pixels per cm of the plain shaft, so his bark stays sharp where it matters most
    GVs = GV.copy()
    for li, p in enumerate(parts):
        vi = np.unique(GF[GL == li])
        if len(vi):
            c = GV[vi].mean(0)
            GVs[vi] = c + (GV[vi] - c) * np.sqrt(weight(p.name))
    g = L.bake(parts, GV, GF, GL, 1024, layout=L.uv_layout(GVs, GF, 1024))
    print(f"  texture coverage {g['coverage'] * 100:.0f}%")
    M = np.asarray(rot, float) * scale
    g2 = L.transform_game(g, M, -(M @ np.asarray(origin, float)))
    names = [p.name for p in parts]
    taken = set(n for v in groups.values() if v for n in v)
    gidx = {k: [names.index(n) for n in (v if v else [n for n in names if n not in taken])] for k, v in groups.items()}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, pivots={}, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    print(str(info))
    json.dump({p.name: (p.ntri, p.game_tris) for p in parts}, open(SCRATCH + "parts.json", "w"), indent=1)
    return info


def main(mode="build"):
    t0 = time.time()
    os.makedirs(SCRATCH, exist_ok=True)
    P = kit.Pic("r19-the-gnarled-oak-staff.png", angle=ANG, center=CEN, pad=PAD, thr=12,
                name=NAME if mode == "build" else None, save=(mode == "build"), mask_fn=staff_mask)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    TOP, BOT = P.top, P.bottom
    BIND0, BIND1 = 533.0, 604.0          # the binding (wire and strip): top and bottom rows
    STRIPS = [(537.0, 553.0), (573.0, 596.0)]   # the grey-green metal strip, seen in two places under the wire
    STRIP0, STRIP1 = STRIPS[0][0], STRIPS[-1][1]
    FER0 = 1857.0                         # top of the iron cap

    # ---- the shaft's middle line and width, row by row
    cen_s, rad_s = kit.row_table(P, 650, BOT, colmask=(cols > 640) & (cols < 800), smooth_c=41, smooth_r=9)

    def cen(row):
        row = np.asarray(row, float)
        k = np.clip((row - 600) / 60.0, 0, 1)
        return neck_c(row) * (1 - k) + cen_s(np.maximum(row, 650)) * k

    def rad0(row):
        """The wood's own half width: the painted neck through the binding, then the shaft as painted."""
        row = np.asarray(row, float)
        k = np.clip((row - 590) / 70.0, 0, 1)
        return neck_r(row) * (1 - k) + rad_s(np.maximum(row, 650)) * k

    # ---- the crown
    F, opening, oc, ring, twigs = crown_masks(M, rows, cols)
    wood = F | M
    det = L.detail_map(P.R, wood, 0.8, 3.5)           # fine cracks
    gro = L.detail_map(P.R, wood, 1.5, 6.0)           # the long grooves along each strand
    gro9 = L.detail_map(P.R, wood, 2.0, 9.0)          # the shaft's broader grain
    print(f"  crown: opening {2 * np.sqrt(opening.sum() / np.pi):.0f} px across (as a circle of the same area), "
          f"centre {oc[0]:.0f}, {oc[1]:.0f}; ring {ring.sum()} px, twigs {twigs.sum()} px")

    def ring_z(x, y):
        """The ring bulges a little toward the viewer round the opening; low down it comes back to the
        shaft's middle."""
        row = -np.asarray(y, float); d = np.hypot(np.asarray(x, float) - oc[0], row - oc[1])
        fade = np.clip((520.0 - row) / 50.0, 0, 1)
        return (7.0 - 12.0 * (d / 130.0) ** 2) * fade

    def twig_z(x, y):
        """The twigs sit 2 to 3.5 cm behind the ring, further back the further out they are."""
        row = -np.asarray(y, float); d = np.hypot(np.asarray(x, float) - oc[0], row - oc[1])
        return -(20.0 + 15.0 * np.clip((d - 90.0) / 80.0, 0, 1))

    Hr = round_height(ring, 32.0, 14)
    # low down, the ring's thickness turns into the round neck (inside the shaft from row 525)
    hc = np.sqrt(np.clip(neck_r(rows) ** 2 - (cols - neck_c(rows)) ** 2, 0, None)) - 1.5
    k = np.clip((rows - 480.0) / 45.0, 0, 1)
    Hr = np.where(ring, Hr * (1 - k) + np.minimum(np.maximum(Hr, hc), hc + 0.0) * k, 0)
    Hr = nd.gaussian_filter(Hr.astype(np.float32), 1.5) * ring
    print(f"  ring: up to {2 * Hr[:470].max():.0f} px thick above the neck")

    if mode == "overlay":
        x0, y0, x1, y1 = 590, 200, 905, 680
        im = P.R[y0:y1, x0:x1].astype(float) * 1.2
        for m, c in [(ring, (0, 160, 255)), (twigs, (255, 200, 0))]:
            mm = m[y0:y1, x0:x1]; im[mm] = im[mm] * 0.55 + np.array(c) * 0.45
        mm = opening[y0:y1, x0:x1]; im[mm] = [120, 0, 0]
        Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).resize(((x1 - x0) * 2, (y1 - y0) * 2)).save(SCRATCH + "overlay.png")
        print(SCRATCH + "overlay.png")
        return

    crown_reg = wood & (rows < NECK_END)
    parts = [slab_part("ring", ring, Hr, ring_z, 0.42, crown_reg, 3000, [(det, 1.7), (gro, 5.0)], 32.0, 14)]
    tl, tn = nd.label(twigs)
    crown_names = ["ring"]
    for kk in range(1, tn + 1):
        m = tl == kk
        # the twig runs on behind the ring a little, so there is no gap where they meet
        ext = m | (nd.binary_dilation(m, structure=disk(10)) & ring)
        Ht = round_height(ext, 13.0, 10)
        Ht = nd.gaussian_filter(Ht.astype(np.float32), 1.0) * ext
        p = slab_part(f"twigs{kk}", ext, Ht, twig_z, 0.45, crown_reg, int(np.clip(m.sum() / 7, 150, 900)),
                      [(det, 1.4), (gro, 3.5)], 13.0, 10)
        parts.append(p); crown_names.append(p.name)

    # ---- the shaft: round, as wide as the picture shows the wood row by row, straight on through the
    # binding, with a gentle two-strand rope twist and the two knot eyes swelling out
    knots = []
    for (kx, ky) in [(470.0, 760.0), (643.0, 963.0)]:
        kc, kr = o2u(kx, ky)
        rk = float(rad0(kr))
        knots.append((float(kr), float(np.arcsin(np.clip((kc - cen(kr)) / rk, -1, 1)))))
    print("  knot eyes at rows " + ", ".join(f"{k[0]:.0f} ({np.degrees(k[1]):.0f} deg round from the front)" for k in knots))
    PITCH, TWIST = 520.0, 0.05
    SH0, SH1 = 512.0, FER0 + 8

    def shaft_r(row, T):
        # it comes out from inside the ring's neck between rows 512 and 545
        base = rad0(row) - 0.8 - 7.0 * np.clip((545.0 - row) / 33.0, 0, 1)
        r = base * (1 + TWIST * np.cos(2 * (T - 2 * np.pi * row / PITCH)))
        for kr, kt in knots:
            dT = np.angle(np.exp(1j * (T - kt)))
            r = r + 6.0 * np.exp(-((row - kr) ** 2 + (base * dT) ** 2) / (2 * 14.0 ** 2))
        return capped(r, row, SH0, SH1, 6.0, 0.0)
    shaft_reg = M & (rows > BIND0 - 10) & (rows < FER0)
    parts.append(turned_free("shaft", SH0, SH1, cen, shaft_r, shaft_reg, 1900, [(P.det, 1.8), (gro9, 4.5)],
                             step=1.0, n_theta=300, game_rows=72, game_theta=14))

    # ---- the thin metal strip lying on the wood under the wire
    def strip_r(row):
        return rad0(row) * (1 + TWIST) - 0.8 + 1.0
    for kk, (a0, a1) in enumerate(STRIPS):
        band_reg = M & (rows >= a0 - 2) & (rows <= a1 + 2)
        parts.append(turned_free(f"band{kk}", a0, a1, cen, lambda row, T, a0=a0, a1=a1: capped(strip_r(row) + 0 * T, row, a0, a1, 1.0, 1.0),
                                 band_reg, 180, [(P.det, 0.6)], step=0.5, n_theta=320, game_rows=5, game_theta=18))

    # ---- the copper wire
    wire_zone = (rows > BIND0 - 8) & (rows < 665)
    Rr = P.R.astype(float)
    cop = M & wire_zone & (h > 8) & (h < 32) & (s > 0.5) & (v > 0.35) & (Rr[..., 0] - Rr[..., 2] > 60)
    cop_col = np.median(P.R[cop].astype(float), 0)
    print(f"  copper colour read from {cop.sum()} px of the wire: {cop_col.round()}")

    def surface(row):
        on = np.zeros_like(np.asarray(row, float), bool)
        for a0, a1 in STRIPS:
            on |= (row >= a0) & (row <= a1)
        return np.where(on, strip_r(row), rad0(row) * (1 + TWIST) - 0.3)
    wires = fit_wires(cop & (rows < 616), cen, surface)
    for kk, w in enumerate(wires):
        def wpath(n, w=w):
            th = np.linspace(0, 2 * np.pi, n, endpoint=False)
            y = wire_rows(th, *w)
            R = surface(y) + RW
            return np.c_[cen(y) + R * np.sin(th), -y, R * np.cos(th)]
        Vw, Fw = L.tube(wpath(900), RW, n_around=26, closed=True)
        parts.append(L.Part(f"wire{kk}", Vw, Fw, fill="nearest", region=M & wire_zone, budget=200, relief=[],
                            game=lambda wpath=wpath: L.tube(wpath(28), RW, n_around=4, closed=True)))

    # ---- the iron cap at the foot, with a flat end
    fc, fr = kit.row_table(P, FER0, BOT, colmask=(cols > 640) & (cols < 820), smooth_c=21, smooth_r=5)
    FR = float(np.median(fr(np.arange(FER0 + 8, BOT - 12))))
    print(f"  iron cap: {FR * 2:.0f} px across, rows {FER0:.0f} to {BOT}")
    fer_cen = lambda row: fc(np.clip(row, FER0 + 8, BOT - 12))
    def fer_rad(row, T):
        return capped(np.full_like(np.asarray(row, float), FR) + 0 * T, row, FER0, BOT - 4, 1.5, 3.0)
    parts.append(turned_free("ferrule", FER0, BOT - 4, fer_cen, fer_rad, M & (rows >= FER0 - 2), 220,
                             [(P.det, 0.9)], step=0.5, n_theta=320, game_rows=6, game_theta=18))

    band_px = M & (((rows > 540) & (rows < 550)) | ((rows > 576) & (rows < 593))) & (s < 0.33) & (v > 0.22)
    band_col = np.median(P.R[band_px].astype(float), 0)
    print(f"  grey-green strip colour read from {band_px.sum()} px: {band_col.round()}")

    def post(parts):
        for p in parts:
            if p.name.startswith("band"):  # the strip: painted from the picture where it shows grey-green
                C = p.C.astype(float)          # metal; elsewhere its own grey-green, lighter and darker as the picture is
                mx, mn = C.max(1), C.min(1)
                grey = ((mx - mn) / np.maximum(mx, 1) < 0.42)[:, None]
                k = np.clip((C @ [0.3, 0.55, 0.15]) / (band_col @ [0.3, 0.55, 0.15]), 0.7, 1.15)[:, None]
                p.C = np.where(grey, C, band_col[None] * k)
            if p.name.startswith("wire"):
                C = p.C.astype(float)
                lum = C @ [0.3, 0.55, 0.15]
                ok = (C[:, 0] - C[:, 2] > 55) & (C[:, 0] > 90)
                k = np.clip(lum / (cop_col @ [0.3, 0.55, 0.15]), 0.55, 1.35)[:, None]
                p.C = np.where(ok[:, None], C, cop_col[None] * k)

    def rules(name):
        """Which parts' pixels a part may take its paint from (None: no check)."""
        if name == "ring":
            return {"ring", "shaft"}
        if name.startswith("twigs"):
            return {name}
        if name == "shaft":
            return {"shaft", "ring"}
        if name.startswith("band"):
            return {name}
        return None

    # ---- the paint: his picture. In the crown, the filled cracks keep the picture's dark (they are
    # grooves), only the very blackest is lifted a little toward the wood round it
    pic = P.pic.astype(np.float32)
    inF = F & ~M
    pic[inF] = P.R[inF]
    lum = pic @ np.array([0.3, 0.55, 0.15], np.float32)
    good = (wood & (lum > 55)).astype(np.float32)
    wsum = nd.gaussian_filter(good, 6) + 1e-4
    woodc = np.stack([nd.gaussian_filter(pic[..., c] * good, 6) / wsum for c in range(3)], -1)
    dark = np.clip((32 - lum) / 24, 0, 1) * (rows < BIND0) * wood * 0.35
    pic = pic * (1 - dark[..., None]) + woodc * 0.45 * dark[..., None]
    pic = np.clip(pic, 0, 255).astype(np.uint8)

    # ---- size, origin and the item's numbers
    rws = np.arange(TOP, BOT + 1)
    ok = np.array([M[r].any() for r in rws])
    la, lb = np.polyfit(rws[ok], [(np.nonzero(M[r])[0].min() + np.nonzero(M[r])[0].max()) / 2 for r in rws[ok]], 1)
    lean = -np.arctan(la)
    print(f"  straight line through the whole staff leans {np.degrees(lean):.2f} degrees in the turned picture")
    ROT = np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    ally = np.concatenate([(p.V @ ROT.T)[:, 1] for p in parts])
    scale = LENGTH_M / float(ally.max() - ally.min())
    foot_row = -float(np.concatenate([p.V[:, 1] for p in parts]).min())
    GRIP_ROW = float(foot_row - 1.18 / scale)
    origin = np.array([float(cen(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    axis_col = lambda row: la * row + lb
    base_b = np.array([axis_col(BIND0), -BIND0, 0.0])
    crown_parts = [p for p in parts if p.name in crown_names]
    crown_top = float(np.concatenate([(p.V @ ROT.T)[:, 1] for p in crown_parts]).max())
    tx = float(axis_col(TOP))
    tip_b = np.array([tx, (crown_top - ROT[1, 0] * tx) / ROT[1, 1], 0.0])
    ring_c = np.array([oc[0], -oc[1], float(ring_z(oc[0], -oc[1]))])
    open_d = 2 * np.sqrt(opening.sum() / np.pi)
    zc = np.concatenate([p.V[:, 2] for p in crown_parts])
    extra = dict(pic_view=dict(roll=round(ANG + float(np.degrees(lean)), 3)),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(neck_r(BIND0) * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 crown_opening_centre_m=w(ring_c),
                 crown_opening_diameter_m=round(float(open_d * scale), 4),
                 catalog_id="R19", owner=None, kind="staff", group_label="Staffs",
                 origin="The grip point: the middle of the shaft 118 cm above the foot, about chest height, where "
                        "the main hand holds a walking staff (a slightly narrower stretch just above the shaft's first "
                        "swelling). The staff stands up +Y, crown at the top; the crown's ring opening faces +Z "
                        "(his painted side).",
                 size_note=f"175 cm from the top of the crown to the bottom of the iron cap (proposal). The crown is "
                           f"about 28 cm across and {(zc.max() - zc.min()) * scale * 100:.0f} cm deep; its ring of wood is "
                           f"up to {2 * Hr[:470].max() * scale * 100:.1f} cm thick round an opening about "
                           f"{open_d * scale * 100:.0f} cm across; the shaft is 6 to 8 cm thick, as painted. On a staff "
                           "the \"blade\" (where the live effects play) is the crown: everything above the metal binding.")
    finish(parts, L.Camera(), M.shape, pic, scale, origin, {"blade": crown_names, "hilt": None}, ROT, extra, t0,
           post, rules)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "build")
