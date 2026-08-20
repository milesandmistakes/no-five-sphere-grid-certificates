"""Compare two grid certificates under all 48 cubic-grid isometries.

The canonical hash is SHA-256 of the compact JSON serialization of the
lexicographically least sorted image under coordinate permutations and
independent coordinate reflections.  The serialization rule is part of this
script so the hashes are reproducible.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path


def load_points(path: Path, n: int) -> list[tuple[int, int, int]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError(f"{path}: root must be a JSON list")
    points = []
    for index, point in enumerate(raw):
        if (
            not isinstance(point, list)
            or len(point) != 3
            or any(type(coordinate) is not int for coordinate in point)
        ):
            raise ValueError(f"{path}: point {index} is not a three-integer list")
        points.append(tuple(point))
    if len(set(points)) != len(points):
        raise ValueError(f"{path}: duplicate points")
    if any(not 0 <= coordinate < n for point in points for coordinate in point):
        raise ValueError(f"{path}: point outside [0,{n - 1}]^3")
    return points


def transformed_image(points, n, permutation, reflections):
    return tuple(
        sorted(
            tuple(
                n - 1 - point[permutation[axis]]
                if reflections[axis]
                else point[permutation[axis]]
                for axis in range(3)
            )
            for point in points
        )
    )


def canonical_form(points, n):
    return min(
        transformed_image(points, n, permutation, reflections)
        for permutation in itertools.permutations(range(3))
        for reflections in itertools.product((False, True), repeat=3)
    )


def canonical_hash(canonical):
    encoded = json.dumps(canonical, separators=(",", ":")).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="grid side length")
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    return parser.parse_args()


def main():
    args = parse_args()
    if args.n <= 0:
        raise SystemExit("n must be positive")
    left = load_points(args.left, args.n)
    right = load_points(args.right, args.n)
    left_canonical = canonical_form(left, args.n)
    right_canonical = canonical_form(right, args.n)
    print(f"left_points={len(left)}")
    print(f"right_points={len(right)}")
    print(f"direct_overlap={len(set(left) & set(right))}")
    print(f"isometric={str(left_canonical == right_canonical).lower()}")
    print(f"left_canonical_sha256={canonical_hash(left_canonical)}")
    print(f"right_canonical_sha256={canonical_hash(right_canonical)}")


if __name__ == "__main__":
    main()
