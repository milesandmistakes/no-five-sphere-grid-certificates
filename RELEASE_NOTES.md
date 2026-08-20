# Version 1.1.1 — prior-art correction and symmetry audit

This corrective release changes attribution and novelty wording, not any
published coordinate certificate or finite validity result.

The initial releases overlooked four files nested inside the Demonstrandum
artifact bundle already cited for `C(13) >= 36`. Demonstrandum's initial public
GitHub commit and Zenodo version of 2026-06-13 contained valid certificates
establishing:

- `C(14) >= 38`;
- `C(15) >= 40`;
- `C(16) >= 42`;
- `C(17) >= 44`.

All four prior certificates were downloaded from commit-pinned paths and
passed this repository's complete practical battery: exact-int64 cofactor
expansion, independent exact Python-integer Bareiss elimination, and the
published floating-point reference logic over every five-subset. Exact hashes,
totals, and sources are recorded in `PRIOR_ART.md`.

Accordingly, this repository's n=14, n=15, and n=17 sets are independent,
non-isometric constructions of existing numerical bounds. Its asymmetric
41-point n=16 set remains valid but is one point below the earlier public
42-point set. Only the n=18 through n=20 numerical improvements retain the
“apparently new” wording, without guaranteed priority or optimality.

This release also adds `analyze_symmetry.py`, which exactly enumerates the 48
cubic-grid isometries and pointwise squared-distance signatures. It confirms
that the preserved 41-point n=16, both n=18, both n=19, and 50-point n=20
certificates have trivial full Euclidean automorphism group. The stronger
claim uses pairwise-distinct distance signatures and affine span three, not
only the cubic stabilizer count. `compare_certificates.py` independently
canonicalizes two point sets under the same 48 grid isometries and makes the
non-isometry comparisons in `PRIOR_ART.md` reproducible.

The correction audit was expanded across the complete 673-file Demonstrandum
problem subtree, all related DeepMind issue comments and pull requests, all 12
forks visible on 2026-08-20, and current repository, archive, research-index,
and web searches. It found no additional n=18 through n=20 certificate or
stronger claim. This supports, but does not prove, the retained “apparently
new” wording. A fresh saved run also passes all ten preserved certificates
through all three practical verification routes.

# Version 1.1.0 — verified bounds through C(20) >= 50

This release adds three primary, exhaustive-verified lower bounds:

- `C(18) >= 45`
- `C(19) >= 49`
- `C(20) >= 50`

The 49- and 50-point certificates pass exact int64 cofactor and Python-integer
Bareiss checks over all 1,906,884 and 2,118,760 five-point subsets,
respectively, as well as the published floating-point reference logic.

The release also includes the historical 43- and 46-point stepping stones,
their discovery-time candidate dumps, and a recovery record for the stronger
n=19 and n=20 artifacts. Some auxiliary generator source had drifted after
those artifacts were written; the frozen coordinates and exhaustive checks are
independent of that source drift.

These are lower bounds only. They are described conservatively as
apparently new, certificate-backed results; optimality and guaranteed priority
are not claimed. Experimental theorem work is deliberately excluded from this
release.

# Version 1.0.1 — DOI archival release

This metadata-only release triggers archival through the newly enabled Zenodo
integration. The mathematical claims, certificate coordinates, search source,
and verification code are unchanged from version 1.0.0.

Zenodo version DOI: <https://doi.org/10.5281/zenodo.21985441>
Zenodo all-versions DOI: <https://doi.org/10.5281/zenodo.21985440>

# Version 1.0.0 — certificate-backed lower bounds

Initial public release.

**Subsequent correction:** the coordinate certificates below are valid, but
Demonstrandum had already publicly established the same numerical bounds at
n=14, n=15, and n=17 and a stronger 42-point bound at n=16. See version 1.1.1
and `PRIOR_ART.md`. The original wording is retained below as release history.

Primary results:

- C(14) >= 38
- C(15) >= 40
- C(16) >= 41
- C(17) >= 44

For the 44-point n=17 certificate, all 1,086,008 five-point subsets pass exact
int64 cofactor and Python-integer Bareiss checks, as well as the published
AlphaEvolve reference logic. The independent C search reproduces 44 points
from seed 2 at iteration 904 and approximately 12 seconds on the recorded
machine.

These are lower bounds only; optimality and guaranteed priority are not
claimed.
