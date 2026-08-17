# Certificate-backed lower bounds for the no-five-on-a-sphere grid problem

## Claims

Let `C(n)` be the maximum size of a subset of `{1,...,n}^3` such that no
five points lie on a common sphere or a common plane. The following explicit
certificates establish:

- `C(14) >= 38`;
- `C(15) >= 40`;
- `C(16) >= 41`;
- `C(17) >= 44`.

Translation identifies the certificates in `{0,...,n-1}^3` with the problem's
`{1,...,n}^3` convention.

For five points `p_i=(x_i,y_i,z_i)`, the forbidden condition is equivalent
to a zero determinant of the 5x5 matrix with rows

    [x_i, y_i, z_i, x_i^2 + y_i^2 + z_i^2, 1].

A nonzero coefficient on the squared-norm column gives a sphere equation; a
zero coefficient gives a plane equation.

## Certificates and exact checks

| certificate | five-subsets | zero determinants | minimum absolute determinant | maximum absolute determinant |
|---|---:|---:|---:|---:|
| `RECORD_38_points_n14.json` | 501,942 | 0 | 2 | 162,960 |
| `RECORD_40_points_n15.json` | 658,008 | 0 | 2 | 404,016 |
| `RECORD_41_points_n16.json` | 749,398 | 0 | 2 | 447,906 |
| `RECORD_42_points_n17.json` | 850,668 | 0 | 2 | 447,906 |
| `RECORD_44_points_n17.json` | 1,086,008 | 0 | 2 | 776,880 |

The standalone verifier checks grid bounds, exact point count from the
filename, distinctness, and every five-subset. The practical battery contains
two separate exact algorithms—vectorized int64 cofactor expansion and
Python-integer Bareiss elimination—plus the problem authors' published float
reference logic. An optional fourth exact SymPy route is available with
`--sympy`.

All int64 operations are safe at these grid sizes. A determinant expansion
has at most 120 signed products, and each product uses one entry from each
column; the observed maxima above are also far below the int64 limit.

## Structure

### `C(14) >= 38`

The 38-point set consists of 19 antipodal pairs under

    p -> (13,13,13) - p.

The involution has no fixed grid point. Each pair lies on a distinct central
shell, and six points use coordinate 13, which is unavailable in the 13-grid.

### `C(15) >= 40`

The 40-point set consists of 20 antipodal pairs about `(7,7,7)` under

    p -> (14,14,14) - p.

The center is unused. The same point set was produced by the Claude/OpenEvolve
run and by the separately implemented C ruin-and-recreate search preserved in
`independent_c_search/`.

### `C(16) >= 41`

The 41-point set is asymmetric. Because the involution

    p -> (15,15,15) - p

is fixed-point-free, every fully symmetric set has even cardinality. The
41-point certificate therefore records a genuine symmetry-breaking extension.

### `C(17) >= 44`

The 44-point set consists of 22 antipodal pairs about `(8,8,8)` under

    p -> (16,16,16) - p.

The center is unused, and the C search enforced a distinct squared central
radius for every pair. By monotonicity, this certificate also establishes
`C(n) >= 44` for every `n >= 17`, including `C(18) >= 44`.

## Prior public bounds and novelty status

The AlphaEvolve paper and repository published values through
`C(12) >= 33`. Demonstrandum Research subsequently published a certificate
for `C(13) >= 36`.

Numaro's 2026-07-03 web report states lower bounds 34, 35, 39, and 40 for
`n=14,15,16,17`, respectively. It describes integer-coordinate witnesses and
exact determinant checks, although the report page inspected during this
review did not expose downloadable coordinates or a checker. The four
certificates here exceed those reported values as well as the monotone public
floors.

A same-day search on 2026-08-17 found no stronger public claim or inspectable
certificate. The official DeepMind issue list showed the Demonstrandum
`C(13) >= 36` issue and no issue for a stronger `n>=14` construction.
Accordingly, at the initial release these are best described as
**apparently new, certificate-backed lower bounds**, not as proved priority or
as optimal values. The freshness search was repeated immediately before the
release package was frozen.

Sources:

- https://github.com/google-deepmind/alphaevolve_repository_of_problems
- https://github.com/google-deepmind/alphaevolve_repository_of_problems/issues
- https://github.com/demonstrandum-research/artifacts
- https://numaro.tech/research/no-5-on-sphere-2026/
- https://arxiv.org/abs/2511.02864

## Method and attribution

The n=14 certificate was found at iteration 3 of a Claude-driven OpenEvolve
run seeded with the public 36-point n=13 construction and prompted to exploit
fixed-point-free central symmetry.

The n=15 certificate was found at iteration 3 of the next OpenEvolve run and
independently by a C ruin-and-recreate search. Both systems produced the same
40-point set.

The n=16 certificate was found at iteration 3 of the next run by extending an
embedded n=15 certificate and breaking symmetry.

The n=17 OpenEvolve run found a 42-point stepping stone at iteration 1,
at 2026-08-17 15:51 Europe/Paris. A later iteration produced a second valid
42-point set; both evaluation-time records and the saved best generator are
preserved.

After that run shut down, a Codex continuation mechanically adapted the
independent exact C ruin-and-recreate search from the 15-grid to the 17-grid.
Seed 1 found 43 points after 11 seconds. Seed 2 found the reported 44-point set,
22 centrally symmetric pairs, after 12 seconds. Rebuilding the frozen
`search_n17.c` source and rerunning seed 2 reproduced the same 44-point set;
the console output is preserved in `independent_c_search/run_n17_seed2.log`.

Author: Greg Jackson. Computational pipeline: Claude-driven OpenEvolve plus
independent exact verification and a separate C local-search implementation.

## Scope

These certificates prove lower bounds only. They do not prove maximality,
uniqueness, or priority over unpublished work. Search convergence on the same
n=15 set is useful provenance and structural evidence, not a proof of local or
global optimality. At initial release, `C(17) >= 44` is described as an
**apparently new, certificate-backed lower bound**, not as an established world
record.
