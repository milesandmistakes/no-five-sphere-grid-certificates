# Independent verification record

**Reviewed:** 2026-08-17
**Reviewer:** Codex session requested by Greg Jackson

## Reproduced certificate checks

The five preserved certificates were loaded independently, checked for exact
count, distinctness, and grid bounds, and exhaustively tested over every
five-subset.

| certificate | subsets | exact zero determinants | min abs(det) | max abs(det) |
|---|---:|---:|---:|---:|
| `RECORD_38_points_n14.json` | 501,942 | 0 | 2 | 162,960 |
| `RECORD_40_points_n15.json` | 658,008 | 0 | 2 | 404,016 |
| `RECORD_41_points_n16.json` | 749,398 | 0 | 2 | 447,906 |
| `RECORD_42_points_n17.json` | 850,668 | 0 | 2 | 447,906 |
| `RECORD_44_points_n17.json` | 1,086,008 | 0 | 2 | 776,880 |

The practical publication battery uses:

1. vectorized exact int64 cofactor expansion;
2. exact Bareiss fraction-free elimination using Python integers;
3. the AlphaEvolve problem notebook's float determinant plus `numpy.isclose`
   reference logic.

The n=14 through n=16 primary certificates passed all three routes during the
initial review. The 44-point n=17 certificate also passed all three routes,
each over all 1,086,008 five-subsets; the exact command output is saved in
`verification_44_n17.log`.

The 42-point n=17 certificate is retained as an OpenEvolve discovery artifact.
It passed the standalone exact-int64 route over all 850,668 five-subsets and
matches the first evaluator-persisted record. The stronger 44-point certificate
supersedes it for the stated lower bound.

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
result is asserted. The two exact routes that completed for the 44-point
certificate are sufficient to establish the finite lower-bound claim; SymPy
remains optional publication redundancy.

## Integrity

The current manifest can be checked with:

    sha256sum -c SHA256SUMS

## Scope of the verdict

The checks establish that the listed point sets satisfy the stated finite
condition and therefore prove lower bounds. They do not establish optimality
or mathematical/publication priority.
