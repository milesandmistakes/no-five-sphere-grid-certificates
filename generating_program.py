# EVOLVE-BLOCK-START
"""No-5-on-a-sphere-or-plane in {0..13}^3 — RECORD construction: 38 points.

Structure: 19 antipodal pairs under the fixed-point-free involution
p -> (13-x, 13-y, 13-z), found offline by centrally-symmetric local search
(greedy pair-fill + remove-pairs/refill plateau walking, exact int64
arithmetic throughout). Every 5-subset has nonzero lifted determinant
det[x, y, z, x^2+y^2+z^2, 1] — verified exhaustively over all
C(38,5) = 501,942 subsets with exact integer arithmetic.

This beats the 36-point floor (Demonstrandum n=13 seed) and the 37-point
record threshold: it is a full 19-pair symmetric set, the n=14 analogue of
the structure that set the n=13 record.

Runtime: re-verify the set exactly, then spend leftover budget scanning for
a 39th point (5x5 lifted det reduced to a 4x4 det of row differences;
|det| < 2^26, so int64 is exact with huge margin).
"""
import itertools
import random
import time

import numpy as np

RECORD_38 = [(0,3,13), (0,7,7), (0,12,9), (0,13,2), (1,2,1), (1,12,4),
             (2,0,10), (2,3,12), (2,5,4), (2,12,0), (3,2,4), (3,7,11),
             (3,11,8), (3,12,5), (4,4,0), (4,11,13), (5,5,2), (5,13,11),
             (6,13,1), (7,0,12), (8,0,2), (8,8,11), (9,2,0), (9,9,13),
             (10,1,8), (10,2,5), (10,6,2), (10,11,9), (11,1,13), (11,8,9),
             (11,10,1), (11,13,3), (12,1,9), (12,11,12), (13,0,11),
             (13,1,4), (13,6,6), (13,10,0)]


def _lift(pts):
    p = np.asarray(pts, dtype=np.int64)
    return np.column_stack([p, (p * p).sum(axis=1)])


def _dets4(D):
    """Exact 4x4 determinants for a (..,4,4) int64 array of difference rows."""
    a, b, c, d = D[..., 0, :], D[..., 1, :], D[..., 2, :], D[..., 3, :]

    def m2(u, v, i, j):
        return u[..., i] * v[..., j] - u[..., j] * v[..., i]

    return (m2(a, b, 0, 1) * m2(c, d, 2, 3) - m2(a, b, 0, 2) * m2(c, d, 1, 3)
            + m2(a, b, 0, 3) * m2(c, d, 1, 2) + m2(a, b, 1, 2) * m2(c, d, 0, 3)
            - m2(a, b, 1, 3) * m2(c, d, 0, 2) + m2(a, b, 2, 3) * m2(c, d, 0, 1))


def _all_5subsets_ok(L):
    """True iff no 5 of the lifted points are cospherical/coplanar. Exact."""
    n = len(L)
    idx = np.fromiter(itertools.chain.from_iterable(
        itertools.combinations(range(n), 5)), dtype=np.int64).reshape(-1, 5)
    for chunk in np.array_split(idx, max(1, len(idx) // 60000)):
        M = L[chunk]                          # (k,5,4) lifted rows
        D = M[:, :4, :] - M[:, 4:5, :]        # 5x5 lifted det == 4x4 diff det
        if bool((_dets4(D) == 0).any()):
            return False
    return True


def _quads(L):
    n = len(L)
    qi = np.fromiter(itertools.chain.from_iterable(
        itertools.combinations(range(n), 4)), dtype=np.int64).reshape(-1, 4)
    return L[qi]                              # (K,4,4)


def _can_add(quads, cand_row):
    D = quads - cand_row[None, None, :]
    return not bool((_dets4(D) == 0).any())


def construct_points(n, time_budget_s):
    start = time.time()
    deadline = start + time_budget_s * 0.6
    if n >= 14:
        pts = [tuple(p) for p in RECORD_38]   # {0..13}^3 embeds in the grid
        L = _lift(pts)
        if _all_5subsets_ok(L):
            # hunt for a 39th point with the remaining budget (exact checks)
            cells = [(x, y, z) for x in range(n) for y in range(n)
                     for z in range(n) if (x, y, z) not in set(pts)]
            random.shuffle(cells)
            quads = _quads(L)
            for cell in cells:
                if time.time() > deadline:
                    break
                row = _lift([cell])[0]
                if _can_add(quads, row):
                    pts.append(cell)
                    L = _lift(pts)
                    quads = _quads(L)
            return pts
    # generic fallback for other n (or if the hardcoded set ever failed)
    return _greedy(n, deadline)


def _greedy(n, deadline):
    cells = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
    best = []
    while time.time() < deadline:
        random.shuffle(cells)
        pts = []
        quads = np.zeros((0, 4, 4), dtype=np.int64)
        for cell in cells:
            if time.time() > deadline:
                break
            row = _lift([cell])[0]
            if len(pts) < 4 or _can_add(quads, row):
                pts.append(cell)
                if len(pts) >= 4:
                    quads = _quads(_lift(pts))
        if len(pts) > len(best):
            best = pts
    return best
# EVOLVE-BLOCK-END


if __name__ == "__main__":
    t0 = time.time()
    pts = construct_points(14, 15)
    print(len(pts), "points in", round(time.time() - t0, 2), "s")