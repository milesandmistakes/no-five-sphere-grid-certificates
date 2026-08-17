# Independent exact C searches

This directory preserves search systems separate from the Claude/OpenEvolve
Python-program evolution runs.

## n=15

- `search.c` is the seeded C ruin-and-recreate search over centrally
  symmetric antipodal-pair sets.
- `run7.log` records seed 7 producing the same 40-point set as
  `../RECORD_40_points_n15.json`, up to point order.
- `verify.py` is the small exact-int64 checker used with the C output.

Reproduction example:

    cc -O3 -std=gnu11 -o search search.c
    ./search 7 1 240 > run7-reproduced.log
    grep '^SET 40' run7-reproduced.log | tail -1 | python3 verify.py

## n=17

- `search_n17.c` is the mechanical 17-grid adaptation. It retains exact
  int64 determinant tests and the internal direct-determinant self-test.
- `run_n17_seed2.log` is a clean rebuild-and-rerun log. Seed 2 reaches 22
  antipodal pairs, hence 44 points, at iteration 904 and 12 seconds. The
  reported set matches `../RECORD_44_points_n17.json` up to point order.
- `verify_n17.py` is the 17-grid adaptation of the exact log checker.

Reproduction example:

    cc -O3 -std=gnu11 -march=native -o search_n17 search_n17.c
    ./search_n17 2 1 20 > run_n17_seed2-reproduced.log
    grep '^SET 44' run_n17_seed2-reproduced.log | tail -1 | python3 verify_n17.py

Compiled binaries are intentionally not preserved. The search logs establish
discovery and reproducibility provenance; final certificate verification is
provided by `../verify_independent.py` and `../verification_44_n17.log`.
