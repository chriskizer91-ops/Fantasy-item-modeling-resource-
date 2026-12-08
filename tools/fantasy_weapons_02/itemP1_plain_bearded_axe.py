"""P1 Plain Bearded Axe: sculpt, paint, bake.

How his picture was read (picture turned 59.36 degrees clockwise so the haft stands exactly upright, head
at the top; all numbers below are pixels of that upright picture):
  head         one piece of forged iron, dark grey, worn and scratched, seen from its flat side. Read off
               the picture's outline: a long curved cutting edge from the top horn (row 146) to the
               beard's point (row 638), 25 cm from point to point; a deep hollow curve between the beard
               and the haft, and another sweeping down from the top horn to the poll. So both corners
               hook: the top horn reaches higher above the eye than the beard hangs below it. The brighter
               ground bevel along the edge is about 24 px (1.2 cm) deep. The head is a wedge: under half a
               millimetre at the edge, about 3 mm just behind the bevel, 4 mm in the thin beard, 9 mm near
               the neck, then the neck swells to the eye and poll block, 4.5 cm thick, so the eye wraps
               right round the haft.
               Its scratches are raised from the picture's own light and dark.
  poll and     the squared block on the back of the eye. The picture sees it a little from the end and
  its faces    from below, so its end face shows as a 15 px light strip and its underside as a 26 px
               strip. They are built as real flat faces, placed at the middle of each strip, and painted
               from those strips (not smeared from the edge).
  collar       the socket's lower lip round the haft, a ring 6.5 x 4.8 cm that stands just proud of the
               cheeks. Painted from the iron round it.
  stud         the small round amber stud on the cheek near the neck, 1.4 cm across, domed. It is a rivet
               through the head, so the back cheek has one too.
  haft         dark oak, straight, read row by row: it tapers from 5.6 cm across at the head to 4.6 cm lower
               down, as painted. Oval: 0.8 as deep as it is wide, but never deeper than 3.8 cm, so it fits the
               eye (near the head it is 5.6 x 3.8 cm, shaped to the eye as real hafts are). Strong grain raised
               from the picture.
  butt         a flat cut end. The picture sees it from below as an oval face 38 px tall; the end is put
               at the middle of that oval and the end face is painted from it.
  rope         five tight turns of pale three-strand rope near the butt (rows 1562 to 1645), real round
               turns (a little flattened by the pull, 9.8 x 5.9 mm, pressed against each other), the
               strands twisted into the cord; each turn crosses the front where the picture's turn is (read
               from the light and dark down the rope; the middle turn is painted wider); its ends tuck under
               at the back.
The viewpoint: the picture looks at the axe from about 25 degrees below (from the butt end): the butt's end
face, the socket's lip and the poll's underside all show, and the rope turns curve. It is treated as
straight-on, as for every item so far, with those angled faces built as real faces (above).
Nothing glows and nothing hangs.
Size (proposal): 80 cm from the top horn to the butt.
Origin: the grip point is 0,0,0: on the haft's centre line 4.5 cm above the rope, where the middle of a hand
sits when the little finger rests on the rope (a one-hand axe is held low; the rope stops it slipping).
The haft is upright (+Y up, head at the top). As painted the cutting edge faces -X, so, like the hook
knife, the finished model is turned half round: the cutting edge faces +X and his painted side faces -Z
(the proof sheet looks at it from behind to match his picture).
Nodes: "blade" = the whole iron head (blade, neck, eye, poll, collar, studs); "hilt" = haft and rope.
For the effects, blade_base is the beard's point and tip the top horn's point, so the blade runs along the
cutting edge; blade_curve_m has 16 points along that edge.
"""
import os, time, json
import numpy as np
from scipy import ndimage as nd
import kit, lib17 as L

NAME, TITLE = "p1-plain-bearded-axe", "Plain Bearded Axe"
LENGTH_M = 0.80               # proposal: top horn to butt
ANG, CEN, PAD = -59.36, (768, 512), 400
BUTT = 1709.0                 # true end of the haft: middle of the painted butt-face oval (rows 1690 to 1728)
GRIP_ROW = 1475.0             # middle of the hand, just above the rope
TB = 44.0                     # half thickness of the eye and poll block (px): 4.5 cm
SQ = 0.80                     # haft depth / width
ROPE = (1562.0, 1645.0)
TURNS = [1569.0, 1584.0, 1603.5, 1622.0, 1636.5]   # where each of the five turns crosses the front (picture)
HEAD_GAME_STEP = 4.0


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def main():
    t0 = time.time()
    P = kit.Pic("p1-plain-bearded-axe.png", angle=ANG, center=CEN, pad=PAD, thr=14, name=NAME)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    TOP = float(P.top)

    # ---------------- haft: straight centre line fitted to the picture, width row by row
    rr = np.arange(470, 1729)
    ext = np.array([(np.nonzero(M[r, 1080:1290])[0][[0, -1]] + 1080) if M[r, 1080:1290].any() else (0, 0) for r in rr], float)
    cfit = np.polyfit(rr[30:1080], (ext[30:1080, 0] + ext[30:1080, 1]) / 2, 1)
    hcen = lambda row: np.polyval(cfit, row)
    half = (ext[:, 1] - ext[:, 0]) / 2
    under = (rr > ROPE[0] - 8) & (rr < ROPE[1] + 12)          # the rope hides the wood's own width here
    half[under] = np.interp(rr[under], rr[~under], half[~under]) - 1.0
    half[rr > BUTT - 12] = half[rr == int(BUTT - 12)][0]      # below that the oval end face widens the outline
    half = nd.uniform_filter1d(half, 25)
    hrad = lambda row: np.interp(row, rr, half)
    ZMAX = 37.5                # the haft is never deeper than this (px): it fits the eye, whose walls are 3.5 mm
    hsq = lambda row: np.minimum(SQ, ZMAX / np.maximum(hrad(np.clip(row, 470, 1728)), 1))
    print(f"  haft: leans {np.degrees(np.arctan(cfit[0])):.3f} deg in the turned picture; "
          f"{2 * hrad(500):.0f} px across at the head, {2 * hrad(1400):.0f} px low down")

    # ---------------- head outline (built), and the iron the head is painted from
    def x_end(row):            # the poll's end face: at the middle of its painted strip
        return 1337.0 - (row - 350.0) * 7.0 / 95.0
    haftzone = (np.abs(cols - hcen(rows)) <= 66) & (rows > 445)
    endcut = (cols > x_end(rows)) & (cols > 1250)
    botcut = (cols >= 1245) & (rows > 441)
    head_geo = M & (rows < 670) & ~haftzone & ~endcut & ~botcut
    head_geo = kit.largest(nd.binary_opening(head_geo, iterations=1))
    STUD = np.array([1172.0, 358.0]); RS = 13.5
    head_reg = M & (rows < 670) & ~((np.abs(cols - hcen(rows)) <= 58) & (rows > 440)) & (np.hypot(cols - STUD[0], rows - STUD[1]) > RS + 1)

    # sharp cutting edge: the outline where it lies on the head's convex hull, left of the eye
    from skimage.morphology import convex_hull_image
    hull = convex_hull_image(head_geo)
    sharp = kit.outline(head_geo) & nd.binary_dilation(kit.outline(hull), iterations=3) & (cols < 1040)
    print(f"  cutting edge: {sharp.sum()} px of outline")
    d_e = nd.distance_transform_edt(~sharp).astype(np.float32)
    block = head_geo & (cols >= 1120) & (rows >= 280) & (rows <= 460)
    d_b = nd.distance_transform_edt(~block).astype(np.float32)

    def thick(x, row):         # full half-thickness of the head at a point (px), before rounding the outline
        de = L.bilinear(d_e, x, row); db = L.bilinear(d_b, x, row)
        body = 2.6 + 6.0 * np.clip(de / 240.0, 0, 1)
        return body + (TB - body) * smoothstep(1 - db / 80.0), de

    def head_prof(sd, x, y, e):
        T, de = thick(x, -y)
        wedge = 0.35 + 0.13 * de                                   # the ground bevel: a straight wedge to the edge
        R = np.clip(0.5 * T, 1.2, 6.0); p = 2.5
        rnd = T * (1 - (1 - np.minimum(sd, R) / R) ** p) ** (1 / p)   # rounded-square outline elsewhere
        return np.minimum(wedge, rnd) * (sd > 0)

    sdf_h = L.sdf_of_mask(head_geo); gy_h, gx_h = np.gradient(sdf_h)
    def head_map(Q):           # hidden points: the back copies the front; the narrow sides copy iron just inside the edge
        x, row, z = Q[:, 0], -Q[:, 1], Q[:, 2]
        T, _ = thick(x, row)
        sd = L.bilinear(sdf_h, x, row)
        gx, gy = L.bilinear(gx_h, x, row), L.bilinear(gy_h, x, row); gl = np.maximum(np.hypot(gx, gy), 1e-6)
        zf = np.clip(1 - np.abs(z) / np.maximum(T, 0.5), 0, 1)
        sh = np.where(sd < 10, np.minimum(3.0 + 16.0 * zf, 2.0 + 0.5 * T), 0.0)   # past the bright rim of the outline
        return np.c_[x + gx / gl * sh, -(row + gy / gl * sh), np.abs(z)]

    parts = []
    head = kit.plate("head", head_geo, head_prof, 0.62, head_reg, 3000, [(P.det, 0.55)], fill="map")
    head.mapfn = head_map
    # the game head: a coarse copy of the same shape with straight full-height sides (built every 4 px, then
    # thinned to 3,000 triangles). Thinning the million-triangle sculpt that far swallowed the thin blade, and
    # a coarse copy with rounded sides came out saw-toothed along the poll; the baked surface map gives back
    # the sculpt's rounded edges.
    def head_full(sd, x, y, e):
        T, de = thick(x, -y)
        return np.minimum(0.35 + 0.13 * de, T)
    r_, c_ = np.nonzero(head_geo); r0_, c0_ = r_.min() - 4, c_.min() - 4
    def head_game():
        Vg, Fg = slab_walled(head_geo[r0_:r_.max() + 5, c0_:c_.max() + 5], (r0_, c0_), HEAD_GAME_STEP, head_full)
        return L.simplify(Vg, Fg, 3000)
    head.game = head_game
    parts.append(head)

    # amber stud, both cheeks (it is a rivet through the head)
    zst = float(thick(np.array([STUD[0]]), np.array([STUD[1]]))[0][0]) - 1.5
    for side, sg in (("front", 1), ("back", -1)):
        c = [STUD[0], -STUD[1], sg * zst]
        Vs, Fs = L.ellipsoid(c, [RS, RS, 6.5], n=128)
        ps = L.Part(f"stud_{side}", Vs, Fs, fill="map", region=M & (np.hypot(cols - STUD[0], rows - STUD[1]) < RS - 1),
                    budget=64, relief=[], game=lambda c=c: L.ellipsoid(c, [RS, RS, 6.5], n=10))
        ps.mapfn = lambda Q: np.c_[Q[:, 0], Q[:, 1], np.abs(Q[:, 2])]
        parts.append(ps)

    # socket collar: the eye's lower lip, wrapping the haft
    HC = float(hcen(440))
    iron = (s < 0.36)
    col_reg = M & (rows >= 418) & (rows <= 472) & (np.abs(cols - HC) < 76) & iron
    parts.append(kit.turned("collar", 428, 457, lambda r: np.full_like(np.asarray(r, float), HC),
                            lambda r: np.full_like(np.asarray(r, float), 64.0), col_reg, 360, [(P.det, 0.5)],
                            ends=(3.0, 6.0), squash=47.0 / 64.0, game_theta=24, n_theta=384, step=0.4))

    # ---------------- haft: oval, turned, with a flat cut end built of many rings (so it can be painted)
    def haft_mesh(step, nt, nface):
        side = np.arange(405.0, BUTT - 3.0 + 1e-6, step)
        ch = np.linspace(BUTT - 3.0, BUTT, 6)[1:]                 # 3 px rounded chamfer
        rt = np.r_[hrad(side), hrad(BUTT) - 3.0 * (1 - np.sqrt(np.clip(1 - ((ch - (BUTT - 3)) / 3.0) ** 2, 0, 1)))]
        yt = np.r_[side, ch]
        f = np.linspace(1, 0, nface + 1)[1:]
        rt = np.r_[rt, (hrad(BUTT) - 3.0) * f]; yt = np.r_[yt, np.full_like(f, BUTT)]
        rt = np.r_[0.0, rt]; yt = np.r_[405.0, yt]                 # closed top (hidden inside the head)
        V, F = L.lathe(rt, -yt, None, np.zeros(3), axis=(0, 1, 0), ref=(1, 0, 0), n_theta=nt)
        V[:, 0] += hcen(-V[:, 1]); V[:, 2] *= hsq(-V[:, 1])
        return V, F
    Vh, Fh = haft_mesh(1.0, 320, 60)
    fibres = (rows > ROPE[0] - 40) & (rows < ROPE[0] + 4) & (s < 0.42) & (v > 0.3)    # frayed rope ends over the wood
    fibres = nd.binary_dilation(fibres, iterations=2)
    haft_reg = M & (rows >= 452) & (rows <= 1730) & (np.abs(cols - hcen(rows)) <= hrad(rows) + 4) & ~((rows > ROPE[0] - 2) & (rows < ROPE[1] + 2)) & ~fibres
    haft = L.Part("haft", Vh, Fh, fill="rot", axis=(np.array([float(hcen(1000)), 0, 0]), np.array([0, 1.0, 0])),
                  region=haft_reg, budget=1500, relief=[(P.det, 1.1)], game=lambda: haft_mesh(1304 / 34, 22, 3))
    parts.append(haft)

    # ---------------- rope: five turns of three-strand cord, a helix round the oval haft
    AH = float(hrad((ROPE[0] + ROPE[1]) / 2)) - 1.0            # the haft, pressed in a little by the pull
    CA, CR = 9.6, 5.8                                           # cord half size: along the haft, outward
    kk = np.arange(5.0); tl = np.polyfit(kk, TURNS, 1)
    def rope_path(n):
        k = np.linspace(-0.62, 4.62, n)                           # turns; starts and ends round the back
        ph = k * 2 * np.pi + 2 * np.pi
        row = np.where((k >= 0) & (k <= 4), np.interp(k, kk, TURNS), np.polyval(tl, k))   # through the painted turns
        tuck = np.clip(np.minimum(ph - ph[0], ph[-1] - ph) / (0.25 * 2 * np.pi), 0, 1)
        off = CR - 1.0 - (CR + 1.5) * (1 - smoothstep(tuck))    # the ends dive under the turns
        x = hcen(row) + (AH + off) * np.sin(ph); z = (AH * hsq(row) + off) * np.cos(ph)
        return np.c_[x, -row, z]
    rp = rope_path(3000)
    Lp = float(np.sum(np.linalg.norm(np.diff(rp, axis=0), axis=1)))
    def rope_r(t, q):
        base = 1 / np.sqrt(np.cos(q) ** 2 / CA ** 2 + np.sin(q) ** 2 / CR ** 2)
        return base * (1 + 0.07 * np.cos(3 * q - 2 * np.pi * t * Lp / 21.0))
    def rope_r_game(t, q):
        return 1 / np.sqrt(np.cos(q) ** 2 / CA ** 2 + np.sin(q) ** 2 / CR ** 2) + 0 * t
    Vr, Fr = L.tube(rp, rope_r, n_around=48, up=[0, 1, 0])
    rope_reg = M & (rows >= ROPE[0] - 2) & (rows <= ROPE[1] + 2) & (np.abs(cols - hcen(rows)) < 62)
    parts.append(L.Part("rope", Vr, Fr, fill="rot", axis=(np.array([float(hcen(1600)), 0, 0]), np.array([0, 1.0, 0])),
                        region=rope_reg, budget=1000, relief=[(P.det, 0.9)],
                        game=lambda: L.tube(rope_path(70), rope_r_game, n_around=8, up=[0, 1, 0])))

    # ---------------- faces the picture sees at an angle: paint them from their own strips
    out_r = {}
    for r in range(330, 470):
        xs = np.nonzero(M[r, 1250:1400])[0]
        if len(xs):
            out_r[r] = 1250 + xs.max()
    def fix_src(parts):
        for p in parts:
            if p.name == "head":
                x, row, z = p.V[:, 0], -p.V[:, 1], p.V[:, 2]
                T, _ = thick(x, row); zf = np.clip(z / np.maximum(T, 1), -1, 1)
                endf = (x > x_end(row) - 4) & (p.N[:, 0] > 0.6)
                corner = x_end(row) - 7.5
                outl = np.array([out_r.get(int(round(r)), 1345) for r in row])
                c = corner + (1 - zf) / 2 * (outl - corner)
                p.src[endf] = np.c_[c, row][endf]
                botf = (x > 1245) & (row > 434) & (p.N[:, 1] < -0.6) & ~endf
                p.src[botf] = np.c_[x, 427.0 + (1 - zf) * 13.0][botf]
                print(f"  poll end face: {endf.sum()} points, underside: {botf.sum()} points painted from their strips")
            if p.name == "haft":
                x, row, z = p.V[:, 0], -p.V[:, 1], p.V[:, 2]
                endf = (row > BUTT - 0.5) & (p.N[:, 1] < -0.7)
                zr = (hrad(BUTT) - 3.0) * hsq(BUTT)
                p.src[endf] = np.c_[x, BUTT + np.clip(z / zr, -1, 1) * 17.0][endf]
                print(f"  butt face: {endf.sum()} points painted from the oval")

    # ---------------- blade points for the effects: along the cutting edge, beard point to top horn
    sr, sc = np.nonzero(sharp)
    ang = np.arctan2(-(sr - 420.0), -(sc - 1080.0))                 # angle round a point inside the head (seam toward the poll)
    o = np.argsort(ang)                                             # beard (low angle) to horn (high)
    curve = np.c_[sc[o], sr[o]].astype(float)
    curve = nd.uniform_filter1d(curve, 9, axis=0, mode="nearest")
    BEARD = np.array([902.0, 638.0]); HORN = np.array([1018.0, TOP])
    curve = np.r_[[BEARD], curve, [HORN]]
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(curve, axis=0).T))]
    pick = np.interp(np.linspace(0, seg[-1], 16), seg, np.arange(len(curve)))
    curve16 = np.c_[np.interp(pick, np.arange(len(curve)), curve[:, 0]), np.interp(pick, np.arange(len(curve)), curve[:, 1])]

    # ---------------- save
    scale = LENGTH_M / (BUTT - TOP)
    lean = -np.arctan(cfit[0])
    FLIP = np.diag([-1.0, 1.0, -1.0])            # half turn round Y: the cutting edge faces +X
    ROT = FLIP @ np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    origin = np.array([float(hcen(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    base_b = np.array([BEARD[0], -BEARD[1], 0.0]); tip_b = np.array([HORN[0], -HORN[1], 0.0])
    cm = lambda px: round(px * scale * 100, 1)
    extra = dict(pic_view=dict(roll=round(float(ANG + np.degrees(lean)), 3), back=1),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_curve_m=[w(np.array([c, -r, 0.0])) for c, r in curve16],
                 blade_curve_length_m=round(float(seg[-1] * scale), 4),
                 blade_half_width_base_m=round(float(12.0 * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 catalog_id="P1", owner=None, kind="bearded axe", group_label="Fantasy weapons",
                 origin=("The grip point: on the haft's centre line 4.5 cm above the rope wrap, the middle of a hand "
                         "whose little finger rests on the rope. The haft is upright (+Y), head at the top; the "
                         "cutting edge faces +X; his painted side faces -Z."),
                 size_note=(f"80 cm from the top horn to the butt (proposal). Head {cm(1337 - 826)} cm from edge to poll, "
                            f"cutting edge {cm(np.linalg.norm(tip_b - base_b))} cm from beard point to top horn; "
                            f"eye and poll 4.5 cm thick; haft {cm(2 * hrad(500))} x {cm(2 * ZMAX)} cm at the head, {cm(2 * hrad(1400))} x {cm(2 * hrad(1400) * hsq(1400))} cm low down (oval). "
                            "For an axe, blade_base, tip and blade_curve_m follow the cutting edge (beard point to top horn)."))
    finish_nodes(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin, rot=ROT,
                 groups={"blade": ["head", "stud_front", "stud_back", "collar"], "hilt": None}, t0=t0, extra=extra,
                 pre_relief=fix_src)


def slab_walled(mask, origin_rc, step, profile):
    """Like lib17.slab, but the outline keeps the full thickness and front and back are joined by a straight
    wall (for a light game mesh whose sides stay clean). profile(sd, x, y, e) -> half thickness."""
    sdf = L.sdf_of_mask(mask)
    gy, gx = np.gradient(sdf)
    H, W = mask.shape
    rr_ = np.arange(0, H - 1, step); cc_ = np.arange(0, W - 1, step)
    R, C = np.meshgrid(rr_, cc_, indexing="ij")
    sv = L.bilinear(sdf, C.ravel(), R.ravel()).reshape(R.shape)
    inside = sv > 0
    cin = inside[:-1, :-1] | inside[1:, :-1] | inside[:-1, 1:] | inside[1:, 1:]
    used = np.zeros_like(inside)
    used[:-1, :-1] |= cin; used[1:, :-1] |= cin; used[:-1, 1:] |= cin; used[1:, 1:] |= cin
    idx = -np.ones(R.shape, np.int64); n = used.sum(); idx[used] = np.arange(n)
    pr, pc, ps = R[used].astype(float), C[used].astype(float), sv[used]
    out = ps <= 0
    g_r = L.bilinear(gy, pc[out], pr[out]); g_c = L.bilinear(gx, pc[out], pr[out])
    gl2 = np.maximum(g_r ** 2 + g_c ** 2, 1e-6)
    r_s, c_s = pr[out].copy(), pc[out].copy()
    for _ in range(3):
        s_ = L.bilinear(sdf, pc[out], pr[out]); pr[out] -= s_ * g_r / gl2; pc[out] -= s_ * g_c / gl2
    dr, dc = pr[out] - r_s, pc[out] - c_s; dl = np.hypot(dr, dc); k = np.where(dl > 1.5 * step, 1.5 * step / np.maximum(dl, 1e-9), 1.0)
    pr[out] = r_s + dr * k; pc[out] = c_s + dc * k
    x = pc + origin_rc[1]; y = -(pr + origin_rc[0])
    hh = np.maximum(profile(np.maximum(ps, 0), x, y, None), 0.2)
    V = np.r_[np.c_[x, y, hh], np.c_[x, y, -hh]]
    a = idx[:-1, :-1][cin]; b = idx[:-1, 1:][cin]; c = idx[1:, :-1][cin]; d = idx[1:, 1:][cin]
    Ff = np.r_[np.c_[a, c, b], np.c_[b, c, d]]
    Ff = Ff[(Ff[:, 0] != Ff[:, 1]) & (Ff[:, 1] != Ff[:, 2]) & (Ff[:, 0] != Ff[:, 2])]
    # drop cells lying wholly outside (all three points snapped onto the outline and the cell centre outside)
    cen = V[Ff].mean(1); cs = L.bilinear(sdf, cen[:, 0] - origin_rc[1], -cen[:, 1] - origin_rc[0])
    Ff = Ff[~(out[Ff].all(1) & (cs < 0))]
    ar = np.linalg.norm(np.cross(V[Ff[:, 1]] - V[Ff[:, 0]], V[Ff[:, 2]] - V[Ff[:, 0]]), axis=1)
    Ff = Ff[ar > 1e-6]
    Fb = Ff[:, [0, 2, 1]] + n
    E = np.r_[Ff[:, [0, 1]], Ff[:, [1, 2]], Ff[:, [2, 0]]]
    key = np.sort(E, 1); _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    bd = E[cnt[inv.ravel()] == 1]                               # outline edges, in the front faces' direction
    Fw = np.r_[np.c_[bd[:, 1], bd[:, 0], bd[:, 0] + n], np.c_[bd[:, 1], bd[:, 0] + n, bd[:, 1] + n]]
    return V, np.r_[Ff, Fb, Fw]


def finish_nodes(name, title, group, parts, cam, shape, pic, scale, origin, groups, rot=np.eye(3), t0=None,
                 extra=None, pre_relief=None, log=print):
    """kit.finish_nodes, with one step added: pre_relief(parts) may change where points are painted from
    after the painting step finds them and before relief and colour are taken (for faces the picture
    shows at an angle)."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    log(f"  sculpt total {tot:,} triangles")
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    if pre_relief:
        pre_relief(parts)
    L.apply_relief(parts)
    L.colours(parts, pic)
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    g = L.bake(parts, GV, GF, GL, 1024)
    M = np.asarray(rot, float) * scale
    g2 = L.transform_game(g, M, -(M @ np.asarray(origin, float)))
    names = [p.name for p in parts]
    taken = set(n for vv in groups.values() if vv for n in vv)
    gidx = {k: [names.index(n) for n in (vv if vv else [n for n in names if n not in taken])] for k, vv in groups.items()}
    path = os.path.join(kit.OUTROOT, name + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, title, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, vv).sum()) for k, vv in gidx.items()}
    info = dict(id=name, name=title, group=group, file=name + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info["part_triangles"] = {p.name: [int(p.ntri), int(p.game_tris)] for p in parts}
    if extra:
        info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, name + ".json"), "w"), indent=1)
    log(str(info))
    return info


if __name__ == "__main__":
    main()
