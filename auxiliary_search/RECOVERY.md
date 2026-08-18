# Recovery of the n=19 and n=20 auxiliary-search certificates

These two certificates were recovered on 2026-08-18 during a read-only audit
of Claude's active auxiliary searches. They were stronger than the values in
the contemporaneous `PLAN.md` status log and existed only under `/tmp/s5`.

| frozen certificate | temporary source | source modification time (Europe/Paris) | source SHA-256 |
|---|---|---|---|
| `../RECORD_49_points_n19.json` | `/tmp/s5/best.json` | 2026-08-18 10:33:18 | `10c5e635b303a46c940bf4c9dc75bb5903d284bf3229631705d15e8d52006e1d` |
| `../RECORD_50_points_n20.json` | `/tmp/s5/best_50.json` | 2026-08-18 14:41:51 | `94fe5e4650eaca3a3b3a1e4d5769cb5fb3cf7dc062c46de78078f11ca260bd91` |

The n=19 loop began from a valid 47-point seed and wrote successively stronger
sets to `best.json`. The recovered file contains 49 distinct points with all
coordinates in `{0,...,18}`.

The n=20 multiprocessing search wrote `best_47.json`, `best_48.json`,
`best_49.json`, and finally `best_50.json`. Its surviving one-line log reads:

```text
W8 NEW 50 it=173
```

The `/tmp/s5` source files were being edited in place while processes retained
older imported modules. The final on-disk source snapshot therefore has
dependency drift and is not represented here as a reproducible generating
program. This does not affect the certificate claims: both frozen coordinate
sets are independently and exhaustively verified by `../verify_independent.py`.

Before the copy, both temporary files passed the vectorized exact-integer
five-subset checker and a separate modular cofactor certificate modulo
1,000,000,007. The publication-bundle verification results are recorded in
`../VERIFICATION.md` and `../verification_49_50.log`.
