"""Standalone verification for no-five-on-a-sphere-or-plane certificates.

The default command verifies every RECORD_*_points_n*.json certificate in
this directory with three routes:

1. vectorized exact int64 cofactor expansion;
2. exact Bareiss fraction-free elimination using Python integers;
3. the problem authors' published floating-point reference logic.

Pass --sympy for a fourth, slower exact route. Filename metadata is treated
as part of the certificate: RECORD_40_points_n15.json must contain exactly 40
distinct points in {0,...,14}^3.

Examples:
    python3 verify_independent.py --fast
    python3 verify_independent.py
    ../../../.venv/bin/python verify_independent.py --sympy
    python3 verify_independent.py RECORD_41_points_n16.json
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from pathlib import Path


CERTIFICATE_RE = re.compile(r"^RECORD_(?P<count>\d+)_points_n(?P<n>\d+)\.json$")
CHUNK_SIZE = 200_000


def bareiss_det(mat):
    """Return an integer determinant via Bareiss fraction-free elimination."""
    m = [list(map(int, row_)) for row_ in mat]
    size = len(m)
    sign = 1
    previous_pivot = 1
    for k in range(size - 1):
        if m[k][k] == 0:
            for pivot_row in range(k + 1, size):
                if m[pivot_row][k] != 0:
                    m[k], m[pivot_row] = m[pivot_row], m[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = m[i][j] * m[k][k] - m[i][k] * m[k][j]
                m[i][j] = numerator // previous_pivot
            m[i][k] = 0
        previous_pivot = m[k][k]
    return sign * m[size - 1][size - 1]


def lifted_row(point):
    x, y, z = point
    return [x, y, z, x * x + y * y + z * z, 1]


def _det5_batch(matrices):
    """Exact int64 determinants for a stack of 5x5 integer matrices."""
    import numpy as np

    def det2(m, rows, cols):
        return (
            m[:, rows[0], cols[0]] * m[:, rows[1], cols[1]]
            - m[:, rows[0], cols[1]] * m[:, rows[1], cols[0]]
        )

    def det3(m, rows, cols):
        return (
            m[:, rows[0], cols[0]]
            * det2(m, (rows[1], rows[2]), (cols[1], cols[2]))
            - m[:, rows[0], cols[1]]
            * det2(m, (rows[1], rows[2]), (cols[0], cols[2]))
            + m[:, rows[0], cols[2]]
            * det2(m, (rows[1], rows[2]), (cols[0], cols[1]))
        )

    def det4(m, rows, cols):
        result = np.zeros(m.shape[0], dtype=np.int64)
        for index in range(4):
            minor_cols = tuple(cols[j] for j in range(4) if j != index)
            term = m[:, rows[0], cols[index]] * det3(m, rows[1:], minor_cols)
            result += term if index % 2 == 0 else -term
        return result

    indices = (0, 1, 2, 3, 4)
    result = np.zeros(matrices.shape[0], dtype=np.int64)
    for index in range(5):
        minor_cols = tuple(col for col in indices if col != index)
        term = matrices[:, 0, index] * det4(matrices, indices[1:], minor_cols)
        result += term if index % 2 == 0 else -term
    return result


def cofactor_check(points):
    """Return (tested, zero_count, min_abs_det, max_abs_det)."""
    import numpy as np

    lifted = np.asarray([lifted_row(point) for point in points], dtype=np.int64)
    combinations = itertools.combinations(range(len(points)), 5)
    tested = 0
    zero_count = 0
    min_abs_det = None
    max_abs_det = 0
    while True:
        indices = np.asarray(
            list(itertools.islice(combinations, CHUNK_SIZE)), dtype=np.int64
        )
        if indices.size == 0:
            break
        determinants = _det5_batch(lifted[indices])
        absolute = np.abs(determinants)
        tested += len(determinants)
        zero_count += int(np.count_nonzero(determinants == 0))
        chunk_min = int(absolute.min())
        chunk_max = int(absolute.max())
        min_abs_det = chunk_min if min_abs_det is None else min(min_abs_det, chunk_min)
        max_abs_det = max(max_abs_det, chunk_max)
    return tested, zero_count, min_abs_det, max_abs_det


def bareiss_check(points):
    bad = []
    tested = 0
    for five in itertools.combinations(range(len(points)), 5):
        tested += 1
        determinant = bareiss_det([lifted_row(points[i]) for i in five])
        if determinant == 0:
            bad.append(five)
            if len(bad) == 3:
                break
    return tested, bad


def sympy_check(points):
    try:
        import sympy
    except ImportError:
        return None, ["SymPy is not installed"]

    tested = 0
    bad = []
    for five in itertools.combinations(range(len(points)), 5):
        tested += 1
        if sympy.Matrix([lifted_row(points[i]) for i in five]).det() == 0:
            bad.append(five)
            if len(bad) == 3:
                break
    return tested, bad


def deepmind_reference_check(points):
    """Run the published float determinant/isclose acceptance logic."""
    import numpy as np

    tested = 0
    for five in itertools.combinations(points, 5):
        tested += 1
        matrix = np.asarray([lifted_row(point) for point in five], dtype=np.float64)
        if np.isclose(np.linalg.det(matrix), 0):
            return tested, five
    return tested, None


def certificate_metadata(path):
    match = CERTIFICATE_RE.match(path.name)
    if not match:
        raise ValueError(
            f"certificate filename must match RECORD_<count>_points_n<n>.json: {path.name}"
        )
    return int(match.group("count")), int(match.group("n"))


def load_certificate(path):
    expected_count, grid_size = certificate_metadata(path)
    with path.open(encoding="utf-8") as handle:
        raw_points = json.load(handle)
    if not isinstance(raw_points, list):
        raise ValueError("certificate root must be a JSON list")
    points = []
    for index, point in enumerate(raw_points):
        if not isinstance(point, list) or len(point) != 3:
            raise ValueError(f"point {index} is not a three-integer JSON list")
        if any(type(coordinate) is not int for coordinate in point):
            raise ValueError(f"point {index} contains a non-integer coordinate")
        points.append(tuple(point))
    if len(points) != expected_count:
        raise ValueError(f"expected {expected_count} points, found {len(points)}")
    if len(set(points)) != len(points):
        raise ValueError("certificate contains duplicate points")
    outside = [point for point in points if any(not 0 <= c < grid_size for c in point)]
    if outside:
        raise ValueError(f"points outside [0,{grid_size - 1}]^3: {outside[:3]}")
    return points, expected_count, grid_size


def verify_certificate(path, *, fast=False, use_sympy=False):
    points, expected_count, grid_size = load_certificate(path)
    print(f"\n{path.name}: {expected_count} distinct points in [{grid_size}]^3")

    tested, zero_count, minimum, maximum = cofactor_check(points)
    cofactor_ok = zero_count == 0
    print(
        "  cofactor exact-int64: "
        f"{'PASS' if cofactor_ok else 'FAIL'}; tested={tested}; "
        f"zeros={zero_count}; min_abs_det={minimum}; max_abs_det={maximum}"
    )
    if fast:
        return cofactor_ok

    bareiss_tested, bareiss_bad = bareiss_check(points)
    bareiss_ok = not bareiss_bad and bareiss_tested == tested
    print(
        "  Bareiss exact-integer: "
        f"{'PASS' if bareiss_ok else 'FAIL'}; tested={bareiss_tested}; bad={bareiss_bad}"
    )

    sympy_ok = True
    if use_sympy:
        sympy_tested, sympy_bad = sympy_check(points)
        sympy_ok = sympy_tested == tested and not sympy_bad
        print(
            "  SymPy exact: "
            f"{'PASS' if sympy_ok else 'FAIL'}; tested={sympy_tested}; bad={sympy_bad}"
        )

    reference_tested, reference_bad = deepmind_reference_check(points)
    reference_ok = reference_bad is None and reference_tested == tested
    print(
        "  published float reference: "
        f"{'PASS' if reference_ok else 'FAIL'}; "
        f"tested={reference_tested}; bad={reference_bad}"
    )

    verified = cofactor_ok and bareiss_ok and sympy_ok and reference_ok
    print(f"  VERDICT: {'VERIFIED' if verified else 'REJECTED'}")
    return verified


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "certificates",
        nargs="*",
        type=Path,
        help="certificate files; defaults to every RECORD_*_points_n*.json beside this script",
    )
    parser.add_argument(
        "--fast",
        action="store_true",
        help="run only the fast exact-int64 route (smoke test, not the publication battery)",
    )
    parser.add_argument(
        "--sympy",
        action="store_true",
        help="also run the slow exact SymPy route; use on a well-cooled machine",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    script_dir = Path(__file__).resolve().parent
    certificates = args.certificates or sorted(script_dir.glob("RECORD_*_points_n*.json"))
    if not certificates:
        print("No certificate files found.", file=sys.stderr)
        return 2

    all_verified = True
    for raw_path in certificates:
        path = raw_path if raw_path.is_absolute() else Path.cwd() / raw_path
        try:
            all_verified &= verify_certificate(
                path.resolve(), fast=args.fast, use_sympy=args.sympy
            )
        except (OSError, ValueError, json.JSONDecodeError) as error:
            all_verified = False
            print(f"\n{raw_path}: REJECTED before determinant checks: {error}")
    print(f"\nOVERALL: {'VERIFIED' if all_verified else 'REJECTED'}")
    return 0 if all_verified else 1


if __name__ == "__main__":
    sys.exit(main())
