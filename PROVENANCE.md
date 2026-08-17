# Provenance and release record

All times below are Europe/Paris. Evaluation-time candidate dumps and the
completed independent C-search evidence are preserved inside this directory so
the claims no longer depend on mutable run outputs or `/tmp`.

## Timeline

### Prior-art correction

- 2026-08-14 23:06 — n=13 OpenEvolve attack launched from the published
  AlphaEvolve `C(12) >= 33` construction.
- 2026-08-15 16:10 — a valid 34-point n=13 set was found.
- 2026-08-15 21:30 — the pre-claim search surfaced Demonstrandum Research's
  prior `C(13) >= 36` certificate. The 34-point record claim was abandoned;
  the object remains a valid calibration artifact.
- 2026-08-15 21:45 — expanded novelty sweep across the official repository and
  issues/forks, GitHub, Zenodo, Hugging Face, OSF, OEIS, Semantic Scholar,
  Hacker News, and MathOverflow. No certificate-backed bound above the
  monotone 36 floor was found for n >= 14. Numaro's previously reported values
  were recorded rather than ignored.

### `C(14) >= 38`

- 2026-08-15 22:09 — n=14 run launched with the public 36-point seed and a
  fixed-point-free central-symmetry construction prompt.
- 2026-08-16 00:07 — iteration 3, program
  `285cb4e5-d09f-4fb9-8fa5-986ee363c032`, evaluated a valid 38-point set.
- 2026-08-16 00:10-00:20 — exact verification and structure checks completed.
- The evaluation-time dump is
  `evaluation_time/record_candidates_38pts.jsonl`; the archived generator is
  `generating_program.py`.

### `C(15) >= 40`

- 2026-08-16 23:38 — n=15 run launched from the 38-point certificate.
- 2026-08-17 01:07 — iteration 3, program
  `554c72b0-9185-466b-a9cc-cba8718184b2`, evaluated the valid 40-point set.
- The evaluator persisted it at Unix timestamp `1786921635.5590088` in
  `evaluation_time/record_candidates_40pts.jsonl`.
- Separately, the C ruin-and-recreate search's run 7 produced the identical set
  at 24 seconds. Its source, exact-check helper, and original log are preserved
  under `independent_c_search/`.
- The completed OpenEvolve generator is `generating_program_n15.py`.

### `C(16) >= 41`

- 2026-08-17 08:16 — n=16 run launched from the 40-point certificate with
  random seed 42.
- 2026-08-17 10:08 — iteration 3, program
  `e45da1f7-dd55-45cd-bcc8-920c3fad3b0a`, evaluated a valid 41-point set.
- The evaluator persisted the set at Unix timestamp `1786954102.883991`.
  A later evaluation persisted the same set in a different order; both records
  are retained in `evaluation_time/record_candidates_41pts.jsonl`.
- 2026-08-17 11:35 — the n=16 runner exited after preserving a best-program
  snapshot and checkpoint. The supervisor detected the record candidate and
  stopped rather than restarting the run.
- The completed generator is archived as `generating_program_n16.py`.

### `C(17) >= 44`, via a 42-point OpenEvolve stepping stone

- 2026-08-17 15:20 — n=17 run launched from the 41-point certificate.
- 2026-08-17 15:51 — iteration 1, program
  `7a6340b9-24b0-4298-bdf9-b691385a9add`, evaluated a valid 42-point set.
- The evaluator persisted it at Unix timestamp `1786974660.562252` in
  `evaluation_time/record_candidates_42pts.jsonl`. That point set matches
  `RECORD_42_points_n17.json`.
- 2026-08-17 16:07 — a later iteration evaluated and persisted a second valid
  42-point set at Unix timestamp `1786975631.7576709`; both records are kept.
- 2026-08-17 17:50 — after repeated model-service overloads and timeouts, the
  run received SIGTERM and shut down gracefully. It saved checkpoint 10 and
  best program `7a6340b9-24b0-4298-bdf9-b691385a9add`. The best generator is
  archived as `generating_program_n17_42.py`.
- 2026-08-17, Codex continuation — the independent exact C search used for n=15
  was mechanically adapted to the 17-grid. Seed 1 found a valid 43-point set
  at 11 seconds. Seed 2 found the frozen 44-point set, consisting of 22
  antipodal pairs, at 12 seconds. A third 120-second seed found another
  44-point set but no larger set.
- The archived `search_n17.c` was rebuilt independently and seed 2 was rerun
  for 20 seconds. It reproduced the frozen 44-point set at iteration 904 and
  12 seconds; the complete output is `independent_c_search/run_n17_seed2.log`.
- 2026-08-17 18:14 — exact cofactor, exact Bareiss, and published-reference
  checks completed for all 1,086,008 five-subsets of the 44-point certificate,
  with zero violations.

## Artifact integrity

`SHA256SUMS` covers every frozen certificate, evaluator dump, verifier,
generator, independent-search source/log, and publication document in this
bundle. It intentionally does not cover the stopped n=17 OpenEvolve run files
outside this directory.

This standalone publication repository was created from the frozen claim
bundle after all bounded search processes stopped. Git history and tagged
releases provide version provenance in addition to the per-file hashes.

## Verification record

See `VERIFICATION.md`. The primary certificates for n=14 through n=17 were
checked with exact int64 cofactor expansion, exact Python-integer Bareiss
elimination, and the published float reference logic. For the 44-point n=17
certificate, all three routes tested all 1,086,008 five-subsets and found zero
violations; the saved output is `verification_44_n17.log`. The independent C
search also constructed the set using a different exact incremental
determinant representation.

The optional full SymPy pass remains deferred because it is CPU-heavy on
this machine. The hardened verifier
will now fail if a requested SymPy route is missing or finds a violation.

## Release hardening

Completed before the initial public release:

- [x] Preserve the stopped n=17 checkpoint and archive its exact 42-point best
      generator without modifying the run directory.
- [x] Rebuild and reproduce the independent n=17 C search from frozen source.
- [x] Save the complete exact-cofactor, exact-Bareiss, and float-reference
      verification output for `RECORD_44_points_n17.json`.
- [x] Recheck every entry in `SHA256SUMS`.
- [x] Repeat the same-day novelty search across the official DeepMind
      repository, Demonstrandum, Numaro, GitHub, and the general web.
- [x] Prepare a standalone repository with licensing, citation metadata,
      reproducibility instructions, and AI-method disclosure.

Optional follow-up:

- Run and save the full SymPy route on a well-cooled machine.
- Seek independent public review of the certificate and verifier.
- Continue targeted searches for 45 or 46 points in a later release.
- Submit the released repository to the AlphaEvolve problem maintainers.

Use “apparently new, certificate-backed lower bounds” until independent public
review; never claim that any listed `C(n)` is determined exactly.
