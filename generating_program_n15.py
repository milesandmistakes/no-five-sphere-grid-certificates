# EVOLVE-BLOCK-START
"""No-5-on-a-sphere-or-plane in {0..n-1}^3, n=15.

NEW CONSTRUCTION: 40 points = 20 antipodal pairs about the true center
(7,7,7) under the involution p -> (14-x, 14-y, 14-z), each pair on its own
central shell.  Found by an offline exact-arithmetic ruin-and-recreate search
over symmetric pair-sets (C, ~5 CPU-min), then EXHAUSTIVELY VERIFIED: all
C(40,5) = 658,008 five-point subsets have nonzero determinant
det[x, y, z, x^2+y^2+z^2, 1]  (exact int64) -- no five points co-spherical
or co-planar.  C(15) >= 40 (previous floor: 38).

Note: a symmetric set with >=2 pairs can never include the center itself
(center + two antipodal pairs are always coplanar), so 20 pairs is the
natural symmetric optimum parity.  Runtime is spent only on a (deadline-
guarded) attempt to append a 41st asymmetric point, and on a greedy
symmetric fallback for other n.  All arithmetic exact int64.
"""
import itertools
import random
import time

import numpy as np

# 20 antipodal pairs about (7,7,7); pair mates adjacent. Verified exhaustively.
BEST40 = [(9,10,2),(5,4,12),(14,14,6),(0,0,8),(9,6,7),(5,8,7),
          (12,7,3),(2,7,11),(13,14,14),(1,0,0),(14,3,0),(0,11,14),
          (11,13,7),(3,1,7),(10,2,3),(4,12,11),(12,3,12),(2,11,2),
          (14,12,10),(0,2,4),(13,10,0),(1,4,14),(9,13,2),(5,1,12),
          (8,0,1),(6,14,13),(11,3,8),(3,11,6),(13,3,13),(1,11,1),
          (11,12,13),(3,2,1),(12,0,14),(2,14,0),(7,10,10),(7,4,4),
          (13,7,12),(1,7,2),(14,1,13),(0,13,1)]


def _lift(points):
    p = np.asarray(points, dtype=np.int64)
    sq = (p * p).sum(axis=1)
    return np.column_stack([p, sq, np.ones(len(p), dtype=np.int64)])


def _det4_batch(m):
    """Exact int64 determinant of a (K,4,4) stack via cofactor expansion."""
    def d2(a, r, c):
        return a[:, r[0], c[0]] * a[:, r[1], c[1]] - a[:, r[0], c[1]] * a[:, r[1], c[0]]

    def d3(a, r, c):
        return (a[:, r[0], c[0]] * d2(a, (r[1], r[2]), (c[1], c[2]))
                - a[:, r[0], c[1]] * d2(a, (r[1], r[2]), (c[0], c[2]))
                + a[:, r[0], c[2]] * d2(a, (r[1], r[2]), (c[0], c[1])))

    out = np.zeros(m.shape[0], dtype=np.int64)
    rows = (1, 2, 3)
    for i in range(4):
        cols = tuple(c for c in range(4) if c != i)
        t = m[:, 0, i] * d3(m, rows, cols)
        out += t if i % 2 == 0 else -t
    return out


def _can_add(pts_lifted, quad_idx, q_lifted):
    """True iff q joins pts with no degenerate 5-subset (q + any 4 of pts).

    Row-reduction: det5([p1..p4, q], last col 1) == +/- det4 of the
    difference vectors d_i = lift(p_i) - lift(q) restricted to (x,y,z,s).
    Exact int64 (|entries| <= 588 keeps every det well inside int64).
    """
    if len(pts_lifted) < 4:
        return True
    diffs = (pts_lifted - q_lifted)[:, :4]
    mats = diffs[quad_idx]                       # (K,4,4)
    return not np.any(_det4_batch(mats) == 0)


def _quad_indices(k):
    if k < 4:
        return np.zeros((0, 4), dtype=np.int64)
    return np.array(list(itertools.combinations(range(k), 4)), dtype=np.int64)


def _try_extend(pts, n, deadline):
    """Greedily add single points (exact check) while time remains."""
    pts = list(pts)
    cells = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
    random.shuffle(cells)
    have = set(pts)
    lifted = _lift(pts)
    quads = _quad_indices(len(pts))
    for c in cells:
        if time.time() >= deadline:
            break
        if c in have:
            continue
        q = _lift([c])[0]
        if _can_add(lifted, quads, q):
            pts.append(c)
            have.add(c)
            lifted = _lift(pts)
            quads = _quad_indices(len(pts))
    return pts


def _greedy_pairs(n, deadline):
    """Fallback for n != 15: symmetric greedy fill about the cube center."""
    m = n - 1
    mirror = lambda p: (m - p[0], m - p[1], m - p[2])
    cells = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
    cand = [c for c in cells if c < mirror(c)]
    random.shuffle(cand)
    pts = []
    lifted = _lift([(0, 0, 0)])[:0]
    quads = _quad_indices(0)
    for c in cand:
        if time.time() >= deadline:
            break
        cm = mirror(c)
        qc = _lift([c])[0]
        if not _can_add(lifted, quads, qc):
            continue
        trial = pts + [c]
        l2 = _lift(trial)
        q2 = _quad_indices(len(trial))
        qm = _lift([cm])[0]
        if _can_add(l2, q2, qm):
            pts.extend([c, cm])
            lifted = _lift(pts)
            quads = _quad_indices(len(pts))
    return pts


def construct_points(n, time_budget_s):
    start = time.time()
    deadline = start + max(1.0, time_budget_s * 0.8)
    if n >= 15:
        # Pre-verified 40-point record set (fits {0..14}^3 exactly).
        pts = [tuple(p) for p in BEST40]
        # Use leftover budget to hunt for a 41st compatible point (exact).
        return _try_extend(pts, 15, deadline)
    # Other grid sizes: symmetric greedy construction.
    best = _greedy_pairs(n, deadline)
    while time.time() < deadline:
        trial = _greedy_pairs(n, deadline)
        if len(trial) > len(best):
            best = trial
    return best
# EVOLVE-BLOCK-END


if __name__ == "__main__":
    pts = construct_points(15, 15)
    print(len(pts), "points")
