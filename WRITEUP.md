# Certificate-backed lower bounds for the no-five-on-a-sphere grid problem

## Claims

Let `C(n)` be the maximum size of a subset of `{1,...,n}^3` such that no
five points lie on a common sphere or a common plane. The following explicit
certificates establish:

- `C(14) >= 38`;
- `C(15) >= 40`;
- `C(16) >= 41`;
- `C(17) >= 44`;
- `C(18) >= 45`;
- `C(19) >= 49`;
- `C(20) >= 50`.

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
| `RECORD_43_points_n18.json` | 962,598 | 0 | 2 | 588,618 |
| `RECORD_45_points_n18.json` | 1,221,759 | 0 | 2 | 894,528 |
| `RECORD_46_points_n19.json` | 1,370,754 | 0 | 2 | 1,049,324 |
| `RECORD_49_points_n19.json` | 1,906,884 | 0 | 2 | 1,808,096 |
| `RECORD_50_points_n20.json` | 2,118,760 | 0 | 2 | 1,937,690 |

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
radius for every pair. It remains the published n=17 stepping stone; the
stronger bounds are included below.

### `C(18) >= 45`

The 45-point set is fully asymmetric under central reflection, with zero
mirror-paired points. It is the strongest frozen n=18 certificate in this
bundle.

### `C(19) >= 49`

The 49-point set is fully asymmetric under central reflection, with zero
mirror-paired points. It spans the full 19-grid on all three coordinate axes.

### `C(20) >= 50`

The 50-point set is fully asymmetric under central reflection, with zero
mirror-paired points. It spans the full 20-grid on all three coordinate axes.

By monotonicity, the certificates establish `C(n) >= 45` for every `n >= 18`,
`C(n) >= 49` for every `n >= 19`, and `C(n) >= 50` for every `n >= 20`.

## Prior public bounds and novelty status

The AlphaEvolve paper and repository published values through
`C(12) >= 33`. Demonstrandum Research subsequently published a certificate
for `C(13) >= 36`.

Numaro's 2026-07-03 web report states lower bounds 34, 35, 39, 40, 40, 43, and
45 for `n=14,15,16,17,18,19,20`, respectively. It describes integer-coordinate
witnesses and exact determinant checks, although the report page inspected
during this review did not expose downloadable coordinates or a checker. The
seven primary certificates here exceed those reported values and the monotone
public floors.

A same-day search on 2026-08-18 found no stronger public claim or inspectable
certificate for the new n=18 through n=20 results. The official DeepMind issue
and broader GitHub, Zenodo, and general searches were included. Accordingly,
the new results are described as **apparently new, certificate-backed lower
bounds**, not as guaranteed-priority or optimal values. The certificates prove
the stated lower bounds, independent of novelty.

Sources:

- https://github.com/google-deepmind/alphaevolve_repository_of_problems
- https://github.com/google-deepmind/alphaevolve_repository_of_problems/issues
- https://github.com/demonstrandum-research/artifacts
- https://numaro.tech/research/no-5-on-sphere-2026/
- https://arxiv.org/abs/2511.02864
- https://github.com/milesandmistakes/no-five-sphere-grid-certificates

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

On 2026-08-18, an audit of Claude's auxiliary searches recovered a 49-point
n=19 certificate and a 50-point n=20 certificate from temporary files under
`/tmp/s5`. Because the auxiliary source files had been edited while older
imports remained loaded in running processes, the final source snapshot is not
claimed as a reproducible generator. The coordinate certificates themselves
were frozen and independently exhaustively verified. Exact temporary-source
hashes and this limitation are recorded in `auxiliary_search/RECOVERY.md`.

Author: Greg Jackson. Computational pipeline: Claude-driven OpenEvolve plus
independent exact verification and a separate C local-search implementation.

## Scope

These certificates prove lower bounds only. They do not prove maximality,
uniqueness, or priority over unpublished work. Search convergence on the same
n=15 set is useful provenance and structural evidence, not a proof of local or
global optimality. Based on the same-day public search, the new n=18 through
n=20 results are described as **apparently new, certificate-backed lower
bounds**, not as established world records.

---

# Addendum 4 (2026-08-17): C(18) ≥ 43

`RECORD_43_points_n18.json`: 43 points in {0,…,17}³, no 5 co-spherical or
co-planar. All C(43,5) = 962,598 determinants are nonzero under the exhaustive
exact-int64 cofactor checker. It is fully asymmetric, with zero mirror-paired
points. Found at iteration 1 (2026-08-17 22:16), it is retained as a historical
stepping stone.

---

# Addendum 5 (2026-08-18): C(18) ≥ 45

`RECORD_45_points_n18.json`: 45 points in {0,…,17}³, no 5 co-spherical or
co-planar. All C(45,5) = 1,221,759 determinants are nonzero under the exhaustive
exact-int64 cofactor checker. It is fully asymmetric, with zero mirror-paired
points. Found on 2026-08-18 in a 100-iteration run seeded with the 44-point
n=17 certificate, it establishes the primary n=18 bound in this release.

---

# Addendum 6 (2026-08-18): C(19) ≥ 46

`RECORD_46_points_n19.json`: 46 points in {0,…,18}³, no 5 co-spherical or
co-planar. All C(46,5) = 1,370,754 determinants are nonzero under the exhaustive
exact-int64 cofactor checker, with minimum absolute determinant 2. It is fully
asymmetric and spans the full 19-grid on every axis. It is retained as a
historical stepping stone and is superseded by the 49-point certificate.

---

# Addendum 7 (2026-08-18): C(19) ≥ 49

`RECORD_49_points_n19.json`: 49 points in `{0,...,18}^3`, with no five on a
common sphere or common plane. All `C(49,5) = 1,906,884` five-subsets
passed exact int64 cofactor expansion, independent exact-integer Bareiss,
and the published float-reference logic. It also passed a separate check
modulo 1,000,000,007. The set has zero mirror-paired points under central
reflection and spans every axis from 0 to 18. This certificate strictly
supersedes the 46-point n=19 stepping stone. It was recovered from an auxiliary
search file whose frozen source hash and provenance are recorded separately.

---

# Addendum 8 (2026-08-18): C(20) ≥ 50

`RECORD_50_points_n20.json`: 50 points in `{0,...,19}^3`, with no five on a
common sphere or common plane. All `C(50,5) = 2,118,760` five-subsets
passed exact int64 cofactor expansion, independent exact-integer Bareiss,
and the published float-reference logic. It also passed a separate check
modulo 1,000,000,007. The set has zero mirror-paired points under central
reflection and spans every axis from 0 to 19. This is the strongest preserved
certificate in the current bundle. The auxiliary ladder reached 50 after
passing through 47, 48, and 49 points. The same-day novelty search supporting
the release wording is reported above.
