# Version 1.0.1 — DOI archival release

This metadata-only release triggers archival through the newly enabled Zenodo
integration. The mathematical claims, certificate coordinates, search source,
and verification code are unchanged from version 1.0.0.

Zenodo version DOI: <https://doi.org/10.5281/zenodo.21985441>
Zenodo all-versions DOI: <https://doi.org/10.5281/zenodo.21985440>

# Version 1.0.0 — certificate-backed lower bounds

Initial public release.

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
