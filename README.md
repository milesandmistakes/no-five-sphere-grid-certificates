# Certificate-backed lower bounds for AlphaEvolve Problem 6.60

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21985440.svg)](https://doi.org/10.5281/zenodo.21985440)

This repository contains explicit integer-grid point sets for the
“no five points on a sphere or plane” problem. If `C(n)` is the largest
size of a subset of `{1,...,n}^3` with no five points on a common sphere or
plane, the primary certificates establish:

The JSON certificates use the translated convention `{0,...,n-1}^3`, which
is mathematically equivalent.

| grid size | lower bound | primary certificate |
|---:|---:|---|
| 14 | `C(14) >= 38` | `RECORD_38_points_n14.json` |
| 15 | `C(15) >= 40` | `RECORD_40_points_n15.json` |
| 16 | `C(16) >= 41` | `RECORD_41_points_n16.json` |
| 17 | `C(17) >= 44` | `RECORD_44_points_n17.json` |
| 18 | `C(18) >= 45` | `RECORD_45_points_n18.json` |
| 19 | `C(19) >= 49` | `RECORD_49_points_n19.json` |
| 20 | `C(20) >= 50` | `RECORD_50_points_n20.json` |

The n=17 certificate consists of 22 antipodal pairs about `(8,8,8)`. The
strongest new certificates are asymmetric. By monotonicity, the table gives
`C(n) >= 49` for every `n >= 19` and `C(n) >= 50` for every `n >= 20`.

These are lower bounds only. This repository does not claim optimality,
uniqueness, or guaranteed priority over unpublished work. The result is
described as an apparently new, certificate-backed lower bound.

## Quick verification

Requirements: Python 3.10 or newer and NumPy. The recorded review used Python
3.12.3 and NumPy 2.4.6.

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    sha256sum -c SHA256SUMS
    .venv/bin/python verify_independent.py --fast
    .venv/bin/python verify_independent.py RECORD_49_points_n19.json RECORD_50_points_n20.json

The complete practical verification outputs for the 44-, 49-, and 50-point
certificates are in `verification_44_n17.log` and `verification_49_50.log`.
For the two strongest certificates, they record:

- 49 distinct points in `{0,...,18}^3` and 50 in `{0,...,19}^3`;
- all 1,906,884 and 2,118,760 five-point subsets tested, respectively;
- zero forbidden determinants;
- minimum absolute determinant 2;
- exact int64 cofactor and Python-integer Bareiss checks passing;
- the published AlphaEvolve floating-point reference logic passing.

An optional slower symbolic route is available:

    .venv/bin/pip install -r requirements-sympy.txt
    .venv/bin/python verify_independent.py --sympy

No SymPy result is claimed in the frozen review; the two completed exact
algorithms already establish the finite certificate claim.

## Reproduce the independent n=17 search

A GCC 13.3.0 build was used for the recorded reproduction.

    cd independent_c_search
    cc -O3 -std=gnu11 -march=native -o search_n17 search_n17.c
    ./search_n17 2 1 20 > run_n17_seed2-reproduced.log
    grep '^SET 44' run_n17_seed2-reproduced.log | tail -1 | python3 verify_n17.py

Seed 2 reaches 44 points at iteration 904 and approximately 12 seconds in the
preserved run. Compiled binaries are intentionally excluded.

## Why the determinant test works

Lift each point `(x,y,z)` to

    [x, y, z, x^2 + y^2 + z^2, 1].

Five original points lie on a common sphere or plane exactly when the
corresponding 5-by-5 determinant is zero. See `WRITEUP.md` for the
construction structure, prior bounds, method, and scope.

## Repository map

- `WRITEUP.md` — mathematical claim and comparison with prior public bounds.
- `PROVENANCE.md` — dated discovery and verification history.
- `VERIFICATION.md` — independently reproduced checks.
- `RECORD_*_points_n*.json` — frozen integer-coordinate certificates.
- `verification_44_n17.log` — complete three-route verification output.
- `verification_49_50.log` — complete three-route output for the two strongest certificates.
- `auxiliary_search/RECOVERY.md` — recovery and hash provenance for n=19 and n=20.
- `independent_c_search/` — reproducible exact C searches and logs.
- `evaluation_time/` — candidate records persisted at discovery time.
- `generating_program*.py` — archived OpenEvolve generators.

The archived generator docstrings preserve discovery-time wording for
provenance. They are not the authoritative novelty or verification claims;
this README and `WRITEUP.md` are.

## Attribution and AI-method disclosure

Author and project owner: Greg Jackson.

The n=14 through n=18 stepping-stone constructions were produced through
Claude-driven OpenEvolve searches. After the n=17 OpenEvolve run stopped at
42 points, an OpenAI Codex continuation adapted and ran the independent exact
C ruin-and-recreate search, finding the 44-point certificate. The n=19 and
n=20 certificates were recovered from Claude-run auxiliary search artifacts
during a Codex audit, frozen, and independently reverified. All mathematical
claims rest on the published coordinates and reproducible checkers, not on
trust in model output. No experimental theorem claim is included in this
release.

The problem is Problem 6.60 in Georgiev, Gómez-Serrano, Tao, and Wagner,
“Mathematical exploration and discovery at scale,” arXiv:2511.02864.

## Citation and license

Citation metadata are provided in `CITATION.cff`. Code and accompanying
materials in this repository are released under the Apache License 2.0; see
`LICENSE` and `NOTICE`.
