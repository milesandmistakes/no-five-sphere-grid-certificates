# Independent verification record

**Reviewed:** 2026-08-18
**Reviewer:** Codex session requested by Greg Jackson

## Reproduced certificate checks

The ten preserved certificates were loaded independently, checked for exact
count, distinctness, and grid bounds, and exhaustively tested over every
five-subset.

| certificate | subsets | exact zero determinants | min abs(det) | max abs(det) |
|---|---:|---:|---:|---:|
| `RECORD_38_points_n14.json` | 501,942 | 0 | 2 | 162,960 |
| `RECORD_40_points_n15.json` | 658,008 | 0 | 2 | 404,016 |
| `RECORD_41_points_n16.json` | 749,398 | 0 | 2 | 447,906 |
| `RECORD_42_points_n17.json` | 850,668 | 0 | 2 | 447,906 |
| `RECORD_44_points_n17.json` | 1,086,008 | 0 | 2 | 776,880 |
| `RECORD_43_points_n18.json` | 962,598 | 0 | 2 | 588,618 |
| `RECORD_45_points_n18.json` | 1,221,759 | 0 | 2 | 894,528 |
| `RECORD_46_points_n19.json` | 1,370,754 | 0 | 2 | 1,049,324 |
| `RECORD_49_points_n19.json` | 1,906,884 | 0 | 2 | 1,808,096 |
| `RECORD_50_points_n20.json` | 2,118,760 | 0 | 2 | 1,937,690 |

The practical publication battery uses:

1. vectorized exact int64 cofactor expansion;
2. exact Bareiss fraction-free elimination using Python integers;
3. the AlphaEvolve problem notebook's float determinant plus `numpy.isclose`
   reference logic.

The n=14 through n=16 primary certificates passed all three routes during the
initial review. The 44-point n=17 certificate also passed all three routes,
each over all 1,086,008 five-subsets. The recovered 49-point n=19 and 50-point
n=20 certificates passed all three routes over 1,906,884 and 2,118,760
five-subsets respectively. Exact command output is saved in
`verification_44_n17.log` and `verification_49_50.log`. A current
bundle-wide exact-int64 rerun passed all ten listed certificates.

The 42-point n=17, 43-point n=18, and 46-point n=19 certificates are retained
as discovery artifacts. Each passed the standalone exact-int64 route over all
of its five-subsets. The primary certificates at n=17 through n=20 are now 44,
45, 49, and 50 points respectively. In particular, the 49-point certificate
supersedes both the preserved 46-point set and the stale 47-point progress note.

## Recovered auxiliary certificates

Before being frozen, both recovered temporary files also passed a separate
modular cofactor certificate modulo 1,000,000,007. Source hashes, modification
times, the surviving search-log line, and the source dependency-drift caveat
are preserved in `auxiliary_search/RECOVERY.md`.

## Independent search reproduction

The n=15 certificate matches the independently produced 40-point set in
`independent_c_search/run7.log`.

For n=17, `independent_c_search/search_n17.c` is a mechanically adapted
version of that exact C ruin-and-recreate search. It uses an exterior-algebra
incremental determinant check and an internal direct-determinant self-test.
Rebuilding the frozen source and running seed 2 reproduced the 44-point
certificate at iteration 904 and 12 seconds. The complete console output is
`independent_c_search/run_n17_seed2.log`.

## SymPy status

The project virtual environment contains SymPy 1.14.0. A full symbolic pass is
supported by `verify_independent.py --sympy`, but the review-time rerun was
terminated by the machine's thermal/process guard before completion. No SymPy
result is asserted. The completed exact cofactor and Bareiss routes are
sufficient to establish the finite lower-bound claims; SymPy remains optional
publication redundancy.

## Integrity

The current manifest can be checked with:

    sha256sum -c SHA256SUMS

## Scope of the verdict

The checks establish that the listed point sets satisfy the stated finite
condition and therefore prove lower bounds. They do not establish optimality
or mathematical/publication priority.
