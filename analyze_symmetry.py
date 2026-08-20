"""Exact symmetry diagnostics for the published point-set certificates.

For each certificate this script enumerates all 48 isometries of the cubic
grid (coordinate permutations and independent coordinate reflections), then
counts pointwise squared-distance signatures.  Pairwise-distinct signatures
force every distance-preserving permutation of the finite set to fix every
point.  Together with affine span three, this proves that the full Euclidean
automorphism group is trivial.

The script uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
from pathlib import Path


CERTIFICATE_RE = re.compile(r"^RECORD_(?P<count>\d+)_points_n(?P<n>\d+)\.json$")


def load_certificate(path: Path) -> tuple[list[tuple[int, int, int]], int]:
    match = CERTIFICATE_RE.match(path.name)
    if not match:
        raise ValueError(f"unrecognized certificate filename: {path.name}")
    expected_count = int(match.group("count"))
    n = int(match.group("n"))
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("certificate root must be a JSON list")
    points = []
    for index, point in enumerate(raw):
        if (
            not isinstance(point, list)
            or len(point) != 3
            or any(type(coordinate) is not int for coordinate in point)
        ):
            raise ValueError(f"point {index} is not a three-integer JSON list")
        points.append(tuple(point))
    if len(points) != expected_count:
        raise ValueError(f"expected {expected_count} points, found {len(points)}")
    if len(set(points)) != len(points):
        raise ValueError("certificate contains duplicate points")
    if any(not 0 <= coordinate < n for point in points for coordinate in point):
        raise ValueError(f"certificate contains a point outside [0,{n - 1}]^3")
    return points, n


def transform_point(point, n, permutation, reflections):
    return tuple(
        n - 1 - point[permutation[axis]]
        if reflections[axis]
        else point[permutation[axis]]
        for axis in range(3)
    )


def cubic_stabilizer_order(points, n):
    target = set(points)
    order = 0
    for permutation in itertools.permutations(range(3)):
        for reflections in itertools.product((False, True), repeat=3):
            image = {
                transform_point(point, n, permutation, reflections)
                for point in points
            }
            order += image == target
    return order


def squared_distance(left, right):
    return sum((a - b) ** 2 for a, b in zip(left, right))


def distance_signature(point, points):
    return tuple(
        sorted(squared_distance(point, other) for other in points if other != point)
    )


def det3(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def has_affine_span_three(points):
    origin = points[0]
    differences = [
        tuple(coordinate - base for coordinate, base in zip(point, origin))
        for point in points[1:]
    ]
    return any(det3(*triple) != 0 for triple in itertools.combinations(differences, 3))


def analyze(path):
    points, n = load_certificate(path)
    signatures = {distance_signature(point, points) for point in points}
    stabilizer = cubic_stabilizer_order(points, n)
    affine_span_three = has_affine_span_three(points)
    full_euclidean_trivial = len(signatures) == len(points) and affine_span_three
    return {
        "certificate": path.name,
        "n": n,
        "points": len(points),
        "cubic_stabilizer": stabilizer,
        "distinct_signatures": len(signatures),
        "affine_span_three": affine_span_three,
        "full_euclidean_trivial": full_euclidean_trivial,
    }


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "certificates",
        nargs="*",
        type=Path,
        help="certificate files; defaults to every RECORD_*_points_n*.json beside this script",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    script_dir = Path(__file__).resolve().parent
    paths = args.certificates or sorted(script_dir.glob("RECORD_*_points_n*.json"))
    if not paths:
        raise SystemExit("no certificates found")
    print(
        "certificate\tn\tpoints\tcubic_stabilizer\tdistinct_signatures\t"
        "affine_span_three\tfull_euclidean_trivial"
    )
    for raw_path in paths:
        path = raw_path if raw_path.is_absolute() else Path.cwd() / raw_path
        result = analyze(path.resolve())
        print(
            f"{result['certificate']}\t{result['n']}\t{result['points']}\t"
            f"{result['cubic_stabilizer']}\t"
            f"{result['distinct_signatures']}/{result['points']}\t"
            f"{str(result['affine_span_three']).lower()}\t"
            f"{str(result['full_euclidean_trivial']).lower()}"
        )


if __name__ == "__main__":
    main()
