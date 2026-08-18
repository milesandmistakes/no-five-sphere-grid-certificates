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
