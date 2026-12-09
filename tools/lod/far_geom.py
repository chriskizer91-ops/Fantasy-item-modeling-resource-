"""The geometry and baking steps of make_far.py (the distance version of a model). numpy, scipy, scikit-image,
fast-simplification and xatlas only."""
import heapq
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree


def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-20)


def face_normals(V, F):
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    return unit(n), 0.5 * np.linalg.norm(n, axis=1)


# ---------------------------------------------------------------- rays

class RayCaster:
    """First hit of short rays on a triangle mesh: triangles grouped by size, each group in a KD-tree of centres,
    so a ray only tests the triangles whose bounding ball can reach it."""

    def __init__(self, V, F):
        self.V = np.asarray(V, float); self.F = np.asarray(F, np.int64)
        if len(self.F) == 0:
            self.bands = []; return
        A, B, C = self.V[self.F[:, 0]], self.V[self.F[:, 1]], self.V[self.F[:, 2]]
        self.A, self.E1, self.E2 = A, B - A, C - A
        cen = (A + B + C) / 3
        r = np.sqrt(np.max([((A - cen) ** 2).sum(1), ((B - cen) ** 2).sum(1), ((C - cen) ** 2).sum(1)], 0))
        r0 = max(np.median(r), 1e-7)
        band = np.maximum(0, np.ceil(np.log2(np.maximum(r, 1e-12) / r0))).astype(int)
        self.bands = []
        for b in np.unique(band):
            ids = np.nonzero(band == b)[0]
            self.bands.append((ids, cKDTree(cen[ids]), r[ids].max()))

    def cast(self, O, D, tmax, tmin=0.0, two_sided=True, chunk=20000):
        """Rays O + t D (D unit), tmin <= t <= tmax. Returns t (inf = miss), triangle index, u, v."""
        O = np.asarray(O, float); D = np.asarray(D, float); n = len(O)
        tmax = np.broadcast_to(np.asarray(tmax, float), (n,)).copy()
        tmin = np.broadcast_to(np.asarray(tmin, float), (n,)).copy()
        bt = np.full(n, np.inf); bf = np.full(n, -1); bu = np.zeros(n); bv = np.zeros(n)
        for s in range(0, n, chunk):
            o, d, tm, tn = O[s:s + chunk], D[s:s + chunk], tmax[s:s + chunk].copy(), tmin[s:s + chunk]
            for ids, tree, rmax in self.bands:
                mid = o + d * ((tm + tn) / 2)[:, None]
                lists = tree.query_ball_point(mid, (tm - tn) / 2 + rmax)
                cnt = np.fromiter((len(x) for x in lists), int, len(lists))
                if cnt.sum() == 0:
                    continue
                ri = np.repeat(np.arange(len(lists)), cnt)
                fi = ids[np.fromiter((j for x in lists for j in x), int, cnt.sum())]
                for q in range(0, len(ri), 3000000):
                    r_, f_ = ri[q:q + 3000000], fi[q:q + 3000000]
                    t, u, v = _mt(o[r_], d[r_], self.A[f_], self.E1[f_], self.E2[f_], two_sided)
                    ok = (t >= tn[r_]) & (t <= tm[r_])
                    if not ok.any():
                        continue
                    r_, f_, t, u, v = r_[ok], f_[ok], t[ok], u[ok], v[ok]
                    o_ = np.lexsort((t, r_)); r_, f_, t, u, v = r_[o_], f_[o_], t[o_], u[o_], v[o_]
                    first = np.r_[True, r_[1:] != r_[:-1]]
                    r_, f_, t, u, v = r_[first], f_[first], t[first], u[first], v[first]
                    g = r_ + s; better = t < bt[g]
                    g, r_ = g[better], r_[better]
                    bt[g] = t[better]; bf[g] = f_[better]; bu[g] = u[better]; bv[g] = v[better]
                    tm[r_] = np.minimum(tm[r_], t[better])
        return bt, bf, bu, bv


def _mt(o, d, a, e1, e2, two_sided):
    p = np.cross(d, e2); det = np.einsum("ij,ij->i", e1, p)
    ok = np.abs(det) > 1e-20 if two_sided else det > 1e-20       # det > 0: the triangle faces the ray
    inv = 1.0 / np.where(ok, det, 1.0)
    s = o - a; u = np.einsum("ij,ij->i", s, p) * inv
    qv = np.cross(s, e1); v = np.einsum("ij,ij->i", d, qv) * inv
    t = np.einsum("ij,ij->i", e2, qv) * inv
    ok &= (u >= -1e-7) & (v >= -1e-7) & (u + v <= 1 + 1e-7)
    return np.where(ok, t, np.inf), u, v


# ---------------------------------------------------------------- the near model, welded

def weld(parts):
    """Join the near parts of one group into one mesh, with the texture seams welded by position. Keeps each
    triangle's corner UVs and normals (for the bake) and its part name."""
    Vs, Fs, UVc, Nc, node = [], [], [], [], []
    off = 0
    for p in parts:
        key, inv = np.unique(np.round(p["P"] / 1e-7).astype(np.int64), axis=0, return_inverse=True)
        inv = inv.ravel()
        W = np.zeros((len(key), 3)); np.add.at(W, inv, p["P"]); W /= np.bincount(inv, minlength=len(key))[:, None]
        Vs.append(W); Fs.append(inv[p["F"]] + off); off += len(key)
        UVc.append(p["UV"][p["F"]]); Nc.append(p["N"][p["F"]]); node += [p["name"]] * len(p["F"])
    V = np.concatenate(Vs); F = np.concatenate(Fs)
    near = dict(V=V, F=F, UVc=np.concatenate(UVc), Nc=np.concatenate(Nc), node=np.array(node, object))
    fn, ar = face_normals(V, F)
    near["fn"], near["area"] = fn, ar
    return near


def sample_faces(V, F, step, rng, cap=80, sel=None):
    """Random points on the triangles (about one per step x step), with the triangle and its barycentrics."""
    ids = np.arange(len(F)) if sel is None else np.nonzero(sel)[0]
    a, b, c = V[F[ids, 0]], V[F[ids, 1]], V[F[ids, 2]]
    ar = 0.5 * np.linalg.norm(np.cross(b - a, c - a), axis=1)
    k = np.minimum(cap, np.maximum(1, np.round(ar / step ** 2).astype(int)))
    ti = np.repeat(np.arange(len(ids)), k)
    u, v = rng.random(len(ti)), rng.random(len(ti)); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]
    X = a[ti] + u[:, None] * (b[ti] - a[ti]) + v[:, None] * (c[ti] - a[ti])
    return X, ids[ti], u, v


def details(near, size, h, thin, small, keep, back_frac=0.45, log=print):
    """Which near triangles are DETAILS: a small or thin piece (a connected piece of the near mesh) lying on another
    surface. Those are painted on the far model, not modelled. A thin piece that stands free stays."""
    V, F, node = near["V"], near["F"], near["node"]
    rng = np.random.default_rng(0)
    e = np.r_[F[:, [0, 1]], F[:, [1, 2]]]
    nc, lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(V), len(V))), directed=False)
    fl = lab[F[:, 0]]
    t_thin, d_small = thin * size, small * size
    comp = []
    order = np.argsort(fl, kind="stable"); bounds = np.searchsorted(fl[order], np.arange(nc + 1))
    for c in range(nc):
        s = order[bounds[c]:bounds[c + 1]]
        if len(s) == 0:
            continue
        P = V[np.unique(F[s])]
        D = float(np.linalg.norm(P.max(0) - P.min(0)))
        sub = F[s]
        X, ti, _, _ = sample_faces(V, sub, h / 2, rng, cap=40)
        Nn = near["fn"][s][ti]
        if D < d_small:
            th = 0.0
        else:
            t, _, _, _ = RayCaster(V, sub).cast(X - Nn * 1e-7, -Nn, 3 * t_thin, 1e-6)
            hit = np.isfinite(t)
            th = float(np.median(t[hit])) if hit.mean() > 0.5 else np.inf
        cand = (D < d_small or th < t_thin) and node[s[0]] not in keep
        comp.append(dict(s=s, D=D, th=th, X=X, N=Nn, cand=cand, node=node[s[0]]))
    for nm in set(node):        # the biggest piece of each part is never a detail
        cs = [d for d in comp if d["node"] == nm]
        max(cs, key=lambda d: len(d["s"]))["cand"] = False
    det = np.zeros(len(F), bool)
    base = [d["s"] for d in comp if not d["cand"]]
    if not base:
        return det
    rb = RayCaster(V, F[np.concatenate(base)])
    Lb = 2.5 * t_thin
    kept = []
    for d in comp:
        if not d["cand"]:
            continue
        t1, _, _, _ = rb.cast(d["X"], -d["N"], Lb)
        t2, _, _, _ = rb.cast(d["X"], d["N"], Lb)
        d["back"] = float(np.mean(np.isfinite(t1) | np.isfinite(t2)))
        if d["back"] >= back_frac:
            det[d["s"]] = True
        else:
            kept.append(f"{d['node']} {d['D'] * 1000:.0f} mm")
    if log:
        n_det = sum(1 for d in comp if d["cand"] and d["back"] >= back_frac)
        log(f"    {len(comp)} pieces: {n_det} details painted, thin or small pieces kept (free-standing): {len(kept)}"
            + (f" ({', '.join(kept[:8])}{' ...' if len(kept) > 8 else ''})" if kept else ""))
    return det


# ---------------------------------------------------------------- wrap

def _surface_samples(V, F, step, rng):
    X, _, _, _ = sample_faces(V, F, step, rng, cap=4000)
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    t = np.linspace(0, 1, 5)[:, None, None]
    E = np.concatenate([(a + t * (b - a)).reshape(-1, 3), (b + t * (c - b)).reshape(-1, 3), (c + t * (a - c)).reshape(-1, 3)])
    return np.concatenate([X, E])


def wrap(V, F, h, t0, rc, bias=0.6):
    """One closed skin round the triangles: t0 outside them, with gaps narrower than about 2 rc closed.
    Returns the skin as a triangle mesh (marching cubes on a grid of spacing h)."""
    from skimage.measure import marching_cubes
    rng = np.random.default_rng(1)
    S = _surface_samples(V, F, h / 4, rng)
    pad = rc + 4 * h
    lo = V.min(0) - pad; hi = V.max(0) + pad
    shape = tuple(np.ceil((hi - lo) / h).astype(int) + 1)
    B = rc + 3 * h
    occ = np.zeros(shape, bool)
    ij = np.clip(np.round((S - lo) / h).astype(int), 0, np.array(shape) - 1)
    occ[ij[:, 0], ij[:, 1], ij[:, 2]] = True
    coarse = nd.distance_transform_edt(~occ) * h
    d = np.full(shape, B)
    near_ = coarse < B + h
    G = np.stack(np.nonzero(near_), 1) * h + lo
    dd, _ = cKDTree(S).query(G, distance_upper_bound=B, workers=2)
    d[near_] = np.minimum(dd, B)

    def outside(thr):
        lab, n = nd.label(d >= thr)
        faces = [lab[0], lab[-1], lab[:, 0], lab[:, -1], lab[:, :, 0], lab[:, :, -1]]
        border = np.unique(np.concatenate([f.ravel() for f in faces])); border = border[border > 0]
        return np.isin(lab, border)
    O0 = outside(t0)
    Fs = np.where(O0 | (d < t0), d - t0, -d - t0)
    Orc = outside(rc)
    fc = rc - nd.distance_transform_edt(~Orc) * h
    fld = np.minimum(Fs, fc + bias * h)
    vv, ff, _, _ = marching_cubes(fld, level=0.0, spacing=(h, h, h))
    vv += lo
    ff = ff.astype(np.int64)
    # outward-facing triangles
    if _signed_volume(vv, ff) < 0:
        ff = ff[:, [0, 2, 1]]
    return vv, ff


def _signed_volume(V, F):
    return float(np.einsum("ij,ij->i", V[F[:, 0]], np.cross(V[F[:, 1]], V[F[:, 2]])).sum() / 6)


def pre_thin(V, F, n):
    import fast_simplification
    if len(F) <= n:
        return V, F
    v, f = fast_simplification.simplify(V, F, target_count=n, agg=2)
    return np.asarray(v, float), np.asarray(f, np.int64)


def vertex_normals(V, F):
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    N = np.zeros_like(V)
    for k in range(3):
        np.add.at(N, F[:, k], fn)
    return unit(N)


def thin_weight(V, F, size, ref=0.06, wmax=16.0):
    """Per vertex: how much more a thinning error counts there, (ref x size / local thickness)^2 between 1 and wmax,
    so thin parts (a ring, a strap, a leg) keep enough triangles to stay round and whole."""
    N = vertex_normals(V, F)
    t, _, _, _ = RayCaster(V, F).cast(V - N * 1e-6, -N, 0.2 * size, 1e-5, two_sided=True)
    t = np.where(np.isfinite(t), t, 0.2 * size)
    return np.clip((ref * size / np.maximum(t, 1e-6)) ** 2, 1.0, wmax)


# ---------------------------------------------------------------- thinning (edge collapse with a priority queue)

def _plane_quadrics(V, F):
    n, ar = face_normals(V, F)
    p = np.c_[n, -np.einsum("ij,ij->i", n, V[F[:, 0]])]
    K = p[:, :, None] * p[:, None, :] * ar[:, None, None]
    Q = np.zeros((len(V), 4, 4))
    for k in range(3):
        np.add.at(Q, F[:, k], K)
    return Q


def qem_groups(V, F, gid, target, weight=None, floors=None, min_quality=0.12):
    """Garland-Heckbert thinning of closed meshes (several at once, one budget): never closes a hole (link
    condition), never flips or squashes a triangle, never takes a group below its floor of triangles.
    gid: group per vertex. Returns V, F, group per face."""
    V = np.asarray(V, float).copy(); F = np.asarray(F, np.int64).copy()
    n, m = len(V), len(F)
    Q = _plane_quadrics(V, F)
    if weight is not None:
        Q *= np.asarray(weight, float)[:, None, None]
    # a tiny pull toward each vertex's own place keeps the optimum stable on flat areas
    Q[:, :3, :3] += np.eye(3) * 1e-12
    fg = gid[F[:, 0]]
    gcount = np.bincount(fg, minlength=gid.max() + 1).astype(int)
    floors = floors or {}
    vf = [[] for _ in range(n)]
    for i, f in enumerate(F):
        vf[f[0]].append(i); vf[f[1]].append(i); vf[f[2]].append(i)
    vf = [set(x) for x in vf]
    falive = np.ones(m, bool); valive = np.ones(n, bool); ver = np.zeros(n, np.int64)
    nf = m

    def nbrs(x):
        s = set()
        for i in vf[x]:
            s.update(F[i].tolist())
        s.discard(x); return s

    def cost(u, v):
        q = Q[u] + Q[v]
        cands = [V[u], V[v], (V[u] + V[v]) / 2]
        A = q[:3, :3]
        if abs(np.linalg.det(A)) > 1e-24:
            p = np.linalg.solve(A, -q[:3, 3])
            mid = (V[u] + V[v]) / 2; L = np.linalg.norm(V[u] - V[v])
            if np.linalg.norm(p - mid) < 1.5 * L + 1e-12:
                cands.insert(0, p)
        best = None
        for p in cands:
            hh = np.r_[p, 1.0]; c = float(hh @ q @ hh)
            if best is None or c < best[0] - 1e-30:
                best = (c, p)
        return best

    heap = []

    def push(u, v):
        if u > v:
            u, v = v, u
        c, p = cost(u, v)
        heap.append((c, u, v, ver[u], ver[v], p[0], p[1], p[2]))

    e = np.sort(np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], 1)
    for a, b in np.unique(e, axis=0):
        push(int(a), int(b))
    heapq.heapify(heap)

    def ok_tri(i, x, p):
        f = F[i]; P = V[f].copy(); P[f == x] = p
        n0 = np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]); n1 = np.cross(P[1] - P[0], P[2] - P[0])
        l0, l1 = np.linalg.norm(n0), np.linalg.norm(n1)
        if l1 < 1e-24 or (l0 > 1e-24 and (n0 @ n1) / (l0 * l1) < 0.3):
            return False
        s2 = ((P[1] - P[0]) ** 2).sum() + ((P[2] - P[1]) ** 2).sum() + ((P[0] - P[2]) ** 2).sum()
        return 2 * np.sqrt(3) * l1 / max(s2, 1e-30) >= min_quality

    while nf > target and heap:
        c, u, v, vu, vv, px, py, pz = heapq.heappop(heap)
        if not (valive[u] and valive[v]) or ver[u] != vu or ver[v] != vv:
            continue
        shared = vf[u] & vf[v]
        if not shared:
            continue
        g = fg[next(iter(shared))]
        if gcount[g] - len(shared) < floors.get(int(g), 4):
            continue
        opp = set()
        for i in shared:
            opp.update(F[i].tolist())
        opp.discard(u); opp.discard(v)
        if (nbrs(u) & nbrs(v)) != opp or len(vf[u]) + len(vf[v]) - len(shared) < 4:
            continue
        p = np.array([px, py, pz])
        if not all(ok_tri(i, x, p) for x in (u, v) for i in vf[x] if i not in shared):
            continue
        for i in shared:
            falive[i] = False; nf -= 1; gcount[g] -= 1
            for x in F[i]:
                vf[x].discard(i)
        for i in vf[v]:
            F[i][F[i] == v] = u; vf[u].add(i)
        vf[v] = set(); valive[v] = False
        V[u] = p; Q[u] = Q[u] + Q[v]; ver[u] += 1
        for w_ in nbrs(u):
            c2, pp = cost(min(u, w_), max(u, w_))
            a_, b_ = min(u, w_), max(u, w_)
            heapq.heappush(heap, (c2, a_, b_, ver[a_], ver[b_], pp[0], pp[1], pp[2]))
    F2 = F[falive]; g2 = fg[falive]
    used = np.unique(F2); remap = -np.ones(n, np.int64); remap[used] = np.arange(len(used))
    return V[used], remap[F2], g2


# ---------------------------------------------------------------- which part each far triangle belongs to

def _face_adjacency(F):
    e = np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]
    fi = np.tile(np.arange(len(F)), 3)
    es = np.sort(e, 1)
    key = es[:, 0] * (F.max() + 1) + es[:, 1]
    o = np.argsort(key, kind="stable"); k2 = key[o]
    same = np.nonzero(k2[1:] == k2[:-1])[0]
    return fi[o][same], fi[o][same + 1], es[o][same]


def label_faces(V, F, near, size, h, thin):
    """The near part (body, glow ...) each far triangle stands for: the outermost near surface behind it that is not
    a detail (so a pane with bars painted on it is still glow), tidied so no triangle is alone."""
    names = np.array(sorted(set(near["node"])), object)
    if len(names) == 1 or len(F) == 0:
        return np.full(len(F), names[0], object)
    keep = ~near["detail"]
    sub = np.nonzero(keep)[0]
    rc = RayCaster(near["V"], near["F"][sub])
    fn, _ = face_normals(V, F); cen = V[F].mean(1)
    D = 1.5 * thin * size + 3 * h
    t, fi, _, _ = rc.cast(cen + fn * D, -fn, D + 3 * h, two_sided=False)
    lab = np.full(len(F), -1)
    hit = np.isfinite(t)
    nidx = {n: i for i, n in enumerate(names)}
    lab[hit] = [nidx[x] for x in near["node"][sub[fi[hit]]]]
    if (~hit).any():
        X, ti, _, _ = sample_faces(near["V"], near["F"], h / 2, np.random.default_rng(0), sel=keep)
        _, j = cKDTree(X).query(cen[~hit])
        lab[~hit] = [nidx[x] for x in near["node"][ti[j]]]
    a, b, _ = _face_adjacency(F)
    for _ in range(3):
        votes = np.zeros((len(F), len(names)))
        np.add.at(votes, (a, lab[b]), 1); np.add.at(votes, (b, lab[a]), 1)
        best = votes.argmax(1)
        flip = (votes[np.arange(len(F)), lab] == 0) & (votes.max(1) >= 2)
        lab[flip] = best[flip]
    return names[lab]


# ---------------------------------------------------------------- hard edges, layout

def hard_edges(V, F, fgroup, nears, h, flat=0.03, angle_flat=20.0, angle_any=70.0):
    """Edges to draw hard: two flat faces of the near model meeting at an angle (the corners of a six-sided body),
    or any fold sharper than angle_any. Round parts stay smooth."""
    fn, _ = face_normals(V, F)
    spread = np.zeros(len(F))
    W = np.array([[1, 1, 1], [4, 1, 1], [1, 4, 1], [1, 1, 4], [2, 2, 1], [1, 2, 2], [2, 1, 2]], float)
    W /= W.sum(1, keepdims=True)
    rng = np.random.default_rng(2)
    for gi, near in nears.items():
        sel = np.nonzero(fgroup == gi)[0]
        if len(sel) == 0:
            continue
        keep = ~near["detail"]
        X, ti, _, _ = sample_faces(near["V"], near["F"], h / 2, rng, sel=keep)
        _, j = cKDTree(X).query(np.einsum("kc,fcd->fkd", W, V[F[sel]]).reshape(-1, 3))
        nn = near["fn"][ti[j]].reshape(len(sel), len(W), 3)
        spread[sel] = 1 - np.linalg.norm(nn.mean(1), axis=1)
    a, b, e = _face_adjacency(F)
    ang = np.degrees(np.arccos(np.clip(np.einsum("ij,ij->i", fn[a], fn[b]), -1, 1)))
    hard = (ang > angle_any) | ((ang > angle_flat) & (spread[a] < flat) & (spread[b] < flat))
    return set(map(tuple, e[hard].tolist()))


def layout(V, F, hard, px, padding=2):
    """Split the far mesh at hard edges (one normal per smooth fan), lay out its texture with xatlas.
    Returns V, N, UV (glTF: t down), F and, per final triangle, its index in the input."""
    import xatlas
    m = len(F)
    fn, ar = face_normals(V, F)
    # corners: (face, k) -> group; join the corners of two faces across a smooth edge
    parent = np.arange(3 * m)

    def find(x):
        r = x
        while parent[r] != r:
            r = parent[r]
        while parent[x] != r:
            parent[x], x = r, parent[x]
        return r
    pos = {}
    for f in range(m):
        for k in range(3):
            pos[(f, F[f, k])] = 3 * f + k
    a, b, e = _face_adjacency(F)
    for fa, fb, (u, v) in zip(a.tolist(), b.tolist(), e.tolist()):
        if (u, v) in hard:
            continue
        for x in (u, v):
            ra, rb = find(pos[(fa, x)]), find(pos[(fb, x)])
            if ra != rb:
                parent[ra] = rb
    roots = np.array([find(i) for i in range(3 * m)])
    _, corner_vid = np.unique(roots, return_inverse=True)
    corner_vid = corner_vid.ravel()
    nv = corner_vid.max() + 1
    # corner angle weights
    P = V[F]
    def ang(i, j, k):
        x = unit(P[:, j] - P[:, i]); y = unit(P[:, k] - P[:, i])
        return np.arccos(np.clip(np.einsum("ij,ij->i", x, y), -1, 1))
    wc = np.c_[ang(0, 1, 2), ang(1, 2, 0), ang(2, 0, 1)]
    Ns = np.zeros((nv, 3))
    np.add.at(Ns, corner_vid, (fn[:, None, :] * wc[:, :, None]).reshape(-1, 3))
    Ns = unit(Ns)
    Vs = np.zeros((nv, 3)); Vs[corner_vid] = V[F].reshape(-1, 3)
    Fs = corner_vid.reshape(m, 3)
    atlas = xatlas.Atlas()
    atlas.add_mesh(Vs.astype(np.float32), Fs.astype(np.uint32), Ns.astype(np.float32))
    co = xatlas.ChartOptions(); co.max_iterations = 2
    po = xatlas.PackOptions(); po.resolution = px; po.padding = padding; po.bilinear = True; po.bruteForce = True
    atlas.generate(co, po)
    vmap, idx, uv = atlas[0]
    vmap = vmap.astype(np.int64); idx = idx.astype(np.int64)
    return dict(V=Vs[vmap], N=Ns[vmap], UV=np.c_[uv[:, 0], uv[:, 1]].astype(np.float64), F=idx, src_face=np.arange(m))


# ---------------------------------------------------------------- bake

def _bilinear(img, s, t):
    """Sample an image at glTF texture coordinates (s right, t down), clamped."""
    H, W = img.shape[:2]
    x = np.clip(s * W - 0.5, 0, W - 1); y = np.clip(t * H - 0.5, 0, H - 1)
    x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int)
    x1 = np.minimum(x0 + 1, W - 1); y1 = np.minimum(y0 + 1, H - 1)
    fx = (x - x0)[:, None]; fy = (y - y0)[:, None]
    im = img.reshape(H, W, -1).astype(np.float32)
    return (im[y0, x0] * (1 - fx) * (1 - fy) + im[y0, x1] * fx * (1 - fy) + im[y1, x0] * (1 - fx) * fy + im[y1, x1] * fx * fy)


def _near_frames(near):
    """Per near triangle: tangent and bitangent of its normal map (v up, as lib17 bakes it)."""
    V, F, UVc = near["V"], near["F"], near["UVc"]
    uv = np.stack([UVc[..., 0], 1 - UVc[..., 1]], -1)
    e1 = V[F[:, 1]] - V[F[:, 0]]; e2 = V[F[:, 2]] - V[F[:, 0]]
    d1 = uv[:, 1] - uv[:, 0]; d2 = uv[:, 2] - uv[:, 0]
    r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; r = np.where(np.abs(r) < 1e-14, 1e-14, r)
    T = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]) / r[:, None]
    B = (e2 * d1[:, 0:1] - e1 * d2[:, 0:1]) / r[:, None]
    return T, B


def bake(lay, fgroup, nears, tex, opt, size, h, S=2, light=(0.35, 0.8, 0.5)):
    """Colour (and glow) of the far model from the near model: for each texture pixel (S x S samples), the outermost
    near surface along the far surface's outward direction; its colour, glow and normal-map relief."""
    px = opt["px"]; R = px * S
    Vf, Nf, UVf, Ff = lay["V"], lay["N"], lay["UV"], lay["F"]
    gface = fgroup[lay["src_face"]]
    X = UVf[:, 0] * R; Y = UVf[:, 1] * R
    img = Image.new("I", (R, R), -1); dr = ImageDraw.Draw(img)
    for t, (a, b, c) in enumerate(Ff):
        dr.polygon([(X[a], Y[a]), (X[b], Y[b]), (X[c], Y[c])], fill=int(t))
    tid = np.asarray(img, np.int64).copy()
    cov = tid >= 0
    di, ind = nd.distance_transform_edt(~cov, return_indices=True)
    grow = (di <= 1.5) & ~cov
    tid[grow] = tid[ind[0][grow], ind[1][grow]]
    rr, cc = np.nonzero(tid >= 0); t = tid[rr, cc]; tri = Ff[t]
    x = cc + 0.5; y = rr + 0.5
    ax, ay = X[tri[:, 0]], Y[tri[:, 0]]; bx, by = X[tri[:, 1]], Y[tri[:, 1]]; cx, cy = X[tri[:, 2]], Y[tri[:, 2]]
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy); den = np.where(np.abs(den) < 1e-12, 1e-12, den)
    w0 = np.clip(((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den, -0.2, 1.2)
    w1 = np.clip(((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den, -0.2, 1.2); w2 = 1 - w0 - w1
    P = w0[:, None] * Vf[tri[:, 0]] + w1[:, None] * Vf[tri[:, 1]] + w2[:, None] * Vf[tri[:, 2]]
    N = unit(w0[:, None] * Nf[tri[:, 0]] + w1[:, None] * Nf[tri[:, 1]] + w2[:, None] * Nf[tri[:, 2]])
    gs = gface[t]
    col = np.zeros((len(t), 3)); emi = np.zeros((len(t), 3)); shade = np.ones(len(t))
    has_e = tex.get("emissive") is not None and tex["emissive"].max() > 8
    Dout = max(1.5 * opt["thin"] * size, 3 * h); Din = 3 * h
    L = unit(np.asarray(light, float))
    misses = 0
    # how many near texels one far sample covers, to soften the near maps by that much
    far_area = sum(face_normals(Vf, Ff)[1]); near_area = sum(n["area"].sum() for n in nears.values())
    nm = tex.get("color")
    blur = 0.0
    if nm is not None:
        ratio = nm.shape[0] / R * np.sqrt(far_area / max(near_area, 1e-12) / max(cov.mean(), 0.05) * 0.6)
        blur = max(0.0, 0.45 * ratio)
    soft = {k: (nd.gaussian_filter(v.astype(np.float32), (blur, blur, 0)) if (v is not None and blur > 0.3) else
                (v.astype(np.float32) if v is not None else None)) for k, v in tex.items() if k != "base_factor"}
    for gi, near in nears.items():
        s = np.nonzero(gs == gi)[0]
        if len(s) == 0:
            continue
        rc = RayCaster(near["V"], near["F"])
        tt, fi, u, v = rc.cast(P[s] + N[s] * Dout, -N[s], Dout + Din, two_sided=False)
        miss = ~np.isfinite(tt)
        if miss.any():
            misses += int(miss.sum())
            Xs, ti, su, sv = sample_faces(near["V"], near["F"], h / 3, np.random.default_rng(3))
            _, j = cKDTree(Xs).query(P[s][miss])
            fi[miss] = ti[j]; u[miss] = su[j]; v[miss] = sv[j]
        w = np.c_[1 - u - v, u, v]
        uvn = np.einsum("ik,ikd->id", w, near["UVc"][fi])
        nv = unit(np.einsum("ik,ikd->id", w, near["Nc"][fi]))
        if soft.get("color") is not None:
            col[s] = _bilinear(soft["color"], uvn[:, 0], uvn[:, 1])
        else:
            col[s] = 255 * np.asarray((tex.get("base_factor") or [0.8, 0.8, 0.8])[:3])
        if has_e:
            emi[s] = _bilinear(soft["emissive"], uvn[:, 0], uvn[:, 1])
        if soft.get("normal") is not None and opt["shade"] > 0:
            T, B = _near_frames(near)
            Ti = unit(T[fi] - nv * np.einsum("ij,ij->i", T[fi], nv)[:, None])
            Bi = unit(B[fi] - nv * np.einsum("ij,ij->i", B[fi], nv)[:, None])
            q = _bilinear(soft["normal"], uvn[:, 0], uvn[:, 1]) / 255 * 2 - 1
            ntrue = unit(Ti * q[:, 0:1] + Bi * q[:, 1:2] + nv * q[:, 2:3])
            def lit(n):
                return np.clip(0.62 + 0.38 * (n @ L), 0.25, 1.0)
            r_ = np.clip(lit(ntrue) / lit(N[s]), 0.6, 1.4)
            shade[s] = 1 + opt["shade"] * (r_ - 1)
    col = col * shade[:, None]
    def down(vals):
        acc = np.zeros((R, R, 3), np.float32); cnt = np.zeros((R, R), np.float32)
        acc[rr, cc] = vals; cnt[rr, cc] = 1
        acc = acc.reshape(px, S, px, S, 3).sum((1, 3)); cnt = cnt.reshape(px, S, px, S).sum((1, 3))
        got = cnt > 0
        out = np.zeros((px, px, 3), np.float32); out[got] = acc[got] / cnt[got][:, None]
        _, ind2 = nd.distance_transform_edt(~got, return_indices=True)
        return np.clip(out[ind2[0], ind2[1]], 0, 255).astype(np.uint8), got
    color, got = down(col)
    emis = down(emi)[0] if has_e else None
    info = dict(samples=int(len(t)), missed_rays=int(misses), texture_used=round(float(got.mean()), 2), blur_px=round(blur, 2))
    return color, emis, info
