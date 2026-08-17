import sys, itertools
import numpy as np

def lift(pts):
    p = np.asarray(pts, dtype=np.int64)
    sq = (p*p).sum(1)
    return np.column_stack([p, sq, np.ones(len(p), np.int64)])

def det5_batch(mats):
    def det2(m,r,c): return m[:,r[0],c[0]]*m[:,r[1],c[1]] - m[:,r[0],c[1]]*m[:,r[1],c[0]]
    def det3(m,r,c):
        return (m[:,r[0],c[0]]*det2(m,(r[1],r[2]),(c[1],c[2]))
              - m[:,r[0],c[1]]*det2(m,(r[1],r[2]),(c[0],c[2]))
              + m[:,r[0],c[2]]*det2(m,(r[1],r[2]),(c[0],c[1])))
    def det4(m,r,c):
        s = np.zeros(m.shape[0], np.int64)
        for i in range(4):
            cols = tuple(c[j] for j in range(4) if j != i)
            t = m[:,r[0],c[i]]*det3(m,r[1:],cols)
            s += t if i%2==0 else -t
        return s
    r=(0,1,2,3,4); out=np.zeros(mats.shape[0], np.int64)
    for i in range(5):
        cols = tuple(c for c in r if c != i)
        t = mats[:,0,i]*det4(mats,r[1:],cols)
        out += t if i%2==0 else -t
    return out

def verify(pts):
    assert len(set(pts)) == len(pts), "duplicates"
    for p in pts:
        assert all(0 <= c <= 16 for c in p), ("out of range", p)
    Lf = lift(pts)
    idx = np.array(list(itertools.combinations(range(len(pts)),5)), np.int64)
    bad = 0
    for s in range(0, len(idx), 200000):
        mats = Lf[idx[s:s+200000]]
        d = det5_batch(mats)
        bad += int((d==0).sum())
    return bad

if __name__ == "__main__":
    line = sys.stdin.read().strip()
    parts = line.split(":",1)[1].split()
    pts = [tuple(int(v) for v in t.split(",")) for t in parts]
    print(len(pts), "points, violations:", verify(pts))
