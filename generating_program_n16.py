# EVOLVE-BLOCK-START
"""No-5-on-a-sphere-or-plane in {0..15}^3, n=16. Target: 41+ (world record).

Strategy: seed with our verified 40-point C(15) set (20 antipodal pairs),
placed at each of the 8 corner offsets of {0..15}^3, then use a FAST exact
extension engine: for the current set S we precompute, for every 4-subset,
the 5-vector of cofactors of its lifted 4x5 matrix.  A candidate c then
violates iff dot(lift(c), coeffs)==0 for some 4-subset — a single matmul
over all ~4k free cells.  All values fit far below 2^53, so float64 BLAS
matmuls are EXACT; fine checks use int64.  Extensions are tried as grid
antipodal pairs (p, 15-p) first (42 = 21 pairs), then singles (41).
Remaining time: restarts from (a) best-set with random points dropped and
(b) a re-symmetrized seed variant whose pairs are antipodal about
(7.5,7.5,7.5) — the exact involution structure of the 16-grid.
"""
import itertools
import random
import time

import numpy as np

SEED_40 = [(9,10,2), (5,4,12), (14,14,6), (0,0,8), (9,6,7), (5,8,7),
           (12,7,3), (2,7,11), (13,14,14), (1,0,0), (14,3,0), (0,11,14),
           (11,13,7), (3,1,7), (10,2,3), (4,12,11), (12,3,12), (2,11,2),
           (14,12,10), (0,2,4), (13,10,0), (1,4,14), (9,13,2), (5,1,12),
           (8,0,1), (6,14,13), (11,3,8), (3,11,6), (13,3,13), (1,11,1),
           (11,12,13), (3,2,1), (12,0,14), (2,14,0), (7,10,10), (7,4,4),
           (13,7,12), (1,7,2), (14,1,13), (0,13,1)]


def _lift(pts):
    if len(pts) == 0:
        return np.zeros((0, 5), np.int64)
    p = np.asarray(pts, dtype=np.int64)
    return np.column_stack([p, (p * p).sum(1), np.ones(len(p), np.int64)])


def _det3(a):
    return (a[:, 0, 0] * (a[:, 1, 1] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 1])
            - a[:, 0, 1] * (a[:, 1, 0] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 0])
            + a[:, 0, 2] * (a[:, 1, 0] * a[:, 2, 1] - a[:, 1, 1] * a[:, 2, 0]))


def _det4(a):
    s = np.zeros(a.shape[0], np.int64)
    sign = 1
    for j in range(4):
        cols = [c for c in range(4) if c != j]
        s += sign * a[:, 0, j] * _det3(a[:, 1:, :][:, :, cols])
        sign = -sign
    return s


def _coeffs(quads):
    """quads (N,4,5) int64 -> (N,5): det5([c;quad]) == dot(lift(c), row)."""
    out = np.empty((quads.shape[0], 5), np.int64)
    sign = 1
    for j in range(5):
        cols = [c for c in range(5) if c != j]
        out[:, j] = sign * _det4(quads[:, :, cols])
        sign = -sign
    return out


class State:
    def __init__(self, pts=()):
        self.pts = []
        self.L = np.zeros((0, 5), np.int64)
        self.Q = np.zeros((0, 5), np.int64)
        self.Qf = np.zeros((0, 5), np.float64)
        for p in pts:
            self.add(p)

    def _new_quads(self, row):
        k = len(self.pts)
        ti = np.fromiter(itertools.chain.from_iterable(
            itertools.combinations(range(k), 3)), np.int64).reshape(-1, 3)
        trip = self.L[ti]
        quads = np.concatenate(
            [np.broadcast_to(row, (trip.shape[0], 1, 5)), trip], axis=1)
        return _coeffs(quads)

    def add(self, p):
        row = _lift([p])
        if len(self.pts) >= 3:
            nq = self._new_quads(row)
            self.Q = np.concatenate([self.Q, nq])
            self.Qf = np.concatenate([self.Qf, nq.astype(np.float64)])
        self.pts.append(tuple(int(v) for v in p))
        self.L = np.concatenate([self.L, row])

    def ok_single(self, lp):
        return self.Q.shape[0] == 0 or not np.any(self.Q @ lp == 0)


def _feasible_idx(Lc_f, Qf, chunk=4096):
    idx = np.arange(Lc_f.shape[0])
    if Qf.shape[0] == 0:
        return idx
    for i in range(0, Qf.shape[0], chunk):
        if idx.size == 0:
            break
        keep = ~np.any(Lc_f @ Qf[i:i + chunk].T == 0.0, axis=1)
        idx, Lc_f = idx[keep], Lc_f[keep]
    return idx


def build_valid(pts):
    st, seen = State([]), set()
    for p in pts:
        p = tuple(p)
        if p not in seen and st.ok_single(_lift([p])[0]):
            st.add(p)
            seen.add(p)
    return st


def extend(st, n, deadline, rng):
    while time.time() < deadline:
        have = set(st.pts)
        cells = [(x, y, z) for x in range(n) for y in range(n)
                 for z in range(n) if (x, y, z) not in have]
        fid = _feasible_idx(_lift(cells).astype(np.float64), st.Qf)
        feas = [cells[i] for i in fid]
        if not feas:
            return
        fset = set(feas)
        rng.shuffle(feas)
        added, tries = False, 0
        for c in feas:  # antipodal pairs first -> even (42-type) targets
            m = (n - 1 - c[0], n - 1 - c[1], n - 1 - c[2])
            if m in fset and m != c and m > c:
                tries += 1
                nq = st._new_quads(_lift([c]))
                if not np.any(nq @ _lift([m])[0] == 0):
                    st.add(c)
                    st.add(m)
                    added = True
                    break
                if tries > 300 or time.time() > deadline:
                    break
        if not added:
            st.add(feas[0])  # asymmetric single -> odd (41-type) targets


def _resym_pts(n, rng):
    """Seed pairs re-anchored to the true 16-grid involution p -> 15-p."""
    reps, used = [], set()
    for p in SEED_40:
        if p in used:
            continue
        q = (14 - p[0], 14 - p[1], 14 - p[2])
        used.add(p)
        used.add(q)
        reps.append(q if rng.random() < 0.5 else p)
    rng.shuffle(reps)
    pts = []
    for p in reps:
        pts.append(p)
        pts.append((n - 1 - p[0], n - 1 - p[1], n - 1 - p[2]))
    return pts


def construct_points(n, time_budget_s):
    start = time.time()
    deadline = start + max(2.0, min(float(time_budget_s), 60.0) * 0.85)
    rng = random.Random(0xC0FFEE)
    best = []
    if n >= 15:
        offs = sorted(itertools.product(range(n - 14), repeat=3),
                      key=lambda o: -min(o))
        half = start + (deadline - start) * 0.55
        for off in offs:
            if time.time() > half and best:
                break
            pts = [(x + off[0], y + off[1], z + off[2]) for x, y, z in SEED_40]
            st = State(pts)  # seed verified valid; adds are exact-checked
            extend(st, n, min(deadline, time.time() + 2.0), rng)
            if len(st.pts) > len(best):
                best = list(st.pts)
            if len(best) >= 42:
                return best
        while time.time() < deadline:  # restart loop: perturb / re-symmetrize
            if rng.random() < 0.45:
                cand = _resym_pts(n, rng)
            else:
                cand = list(best)
                for _ in range(rng.choice([2, 2, 3, 4])):
                    if len(cand) > 30:
                        cand.pop(rng.randrange(len(cand)))
                rng.shuffle(cand)
            st = build_valid(cand)
            extend(st, n, min(deadline, time.time() + 2.5), rng)
            if len(st.pts) > len(best):
                best = list(st.pts)
            if len(best) >= 42:
                break
        return best
    st = State([])  # small-n fallback: exact greedy from scratch
    extend(st, n, deadline, rng)
    return st.pts
# EVOLVE-BLOCK-END


if __name__ == "__main__":
    pts = construct_points(16, 15)
    print(len(pts), "points")