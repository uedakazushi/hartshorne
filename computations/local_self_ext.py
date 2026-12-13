#!/usr/bin/env python3
"""Exact full-torus-character checks of local self-Ext, not Ext(E,R).

The model and the general character proof are in notes/local_self_ext.md.
Every weight piece of E is a 0-, 1-, or 2-dimensional subspace of Q^2.
Expand Hom(P,E), for the displayed free resolution P of E, on these actual
subspaces and compute its two positive cohomology groups by exact Q-ranks.
The proved support box contains every possible nonzero self-Ext weight.
Compare with the character formulas obtained independently from two Ext
long exact sequences.  No matrices or large generated outputs are stored.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import product

from jet_defects import rank_over_q


Weight = tuple[int, int, int]
Vector = tuple[int, int]
Entry = tuple[int, Weight] | None
PolynomialMatrix = tuple[tuple[Entry, ...], ...]
DEFAULT_CASES = (
    (1, 1, 1), (2, 2, 1), (2, 2, 2), (2, 3, 3), (3, 4, 6),
    (4, 4, 8), (2, 2, 3), (2, 2, 4), (1, 2, 1), (1, 2, 2),
    (1, 2, 3), (1, 1, 4), (3, 1, 2), (3, 2, 4), (3, 3, 1),
    (3, 3, 5), (4, 2, 2), (4, 2, 7), (2, 4, 7),
)


def add(left: Weight, right: Weight) -> Weight:
    return tuple(a + b for a, b in zip(left, right))


def subtract(left: Weight, right: Weight) -> Weight:
    return tuple(a - b for a, b in zip(left, right))


def componentwise_leq(left: Weight, right: Weight) -> bool:
    return all(a <= b for a, b in zip(left, right))


@lru_cache(maxsize=None)
def module_basis(weight: Weight, b: int, c: int, p: int) -> tuple[Vector, ...]:
    """E_weight inside W=Q^2, with l0=(1,0), l1=(0,1), l2=(-1,-1)."""
    vectors = []
    if componentwise_leq((-1, 1, 0), weight) or componentwise_leq((-1, 0, p), weight):
        vectors.append((1, 0))
    if componentwise_leq((0, -b, 0), weight):
        vectors.append((0, 1))
    if componentwise_leq((0, 0, -c), weight):
        vectors.append((-1, -1))
    if len(vectors) > 1:
        return ((1, 0), (0, 1))
    return tuple(vectors)


def inclusion_coordinates(vector: Vector, target: tuple[Vector, ...]) -> tuple[int, ...]:
    if len(target) == 2:
        return vector
    assert len(target) == 1, (vector, target)
    generator = target[0]
    coordinate = next(i for i in range(2) if generator[i])
    assert vector[coordinate] % generator[coordinate] == 0
    scalar = vector[coordinate] // generator[coordinate]
    assert tuple(scalar * value for value in generator) == vector
    return (scalar,)


def hom_matrix(
    weight: Weight,
    source_degrees: tuple[Weight, ...],
    target_degrees: tuple[Weight, ...],
    entries: PolynomialMatrix,
    b: int, c: int, p: int,
) -> tuple[list[list[int]], int, int]:
    """Hom(R[-alpha],E)_q=E_(q+alpha); monomials act by inclusions in W."""
    source = [module_basis(add(weight, shift), b, c, p) for shift in source_degrees]
    target = [module_basis(add(weight, shift), b, c, p) for shift in target_degrees]
    source_dimension = sum(map(len, source))
    target_dimension = sum(map(len, target))
    matrix = [[0] * source_dimension for _ in range(target_dimension)]
    source_offset = 0
    for j, block in enumerate(source):
        target_offset = 0
        for i, target_block in enumerate(target):
            entry = entries[i][j]
            if entry is not None:
                coefficient, exponent = entry
                assert exponent == subtract(target_degrees[i], source_degrees[j])
                assert all(value >= 0 for value in exponent)
                for column, vector in enumerate(block):
                    for row, value in enumerate(inclusion_coordinates(vector, target_block)):
                        matrix[target_offset + row][source_offset + column] += coefficient * value
            target_offset += len(target_block)
        source_offset += len(block)
    return matrix, source_dimension, target_dimension


def predicted_characters(b: int, c: int, p: int) -> tuple[dict[Weight, int], dict[Weight, int]]:
    """Enumerate the independently proved quotient-module characters."""
    h1, h2 = Counter(), Counter()
    for i, j in product(range(b), range(c)):
        for beta in ((-1, 0, 0), (0, -b, 0), (0, 0, -c)):
            h1[add(beta, (0, i, j))] += 1
    for j in range(p):
        for gamma in ((0, -1, 0), (0, 0, -p), (-1, 0, c)):
            h1[add(gamma, (0, 0, j))] += 1
        for gamma in ((-1, 0, -p), (-1, -1, 0), (0, -b - 1, -p), (0, -1, -c - p)):
            h2[add(gamma, (0, 0, j))] += 1
    for j in range(min(c, p)):
        h1[(-1, b, j)] += 1
    return dict(h1), dict(h2)


@dataclass(frozen=True)
class CheckResult:
    case: tuple[int, int, int]
    checked_weights: int
    rank_evaluations: int
    nonempty_matrices: int
    h1: dict[Weight, int]
    h2: dict[Weight, int]


def verify_case(b: int, c: int, p: int) -> CheckResult:
    if min(b, c, p) < 1:
        raise ValueError("b, c, p must be positive")
    module_basis.cache_clear()
    generators = ((-1, 1, 0), (-1, 0, p), (0, -b, 0), (0, 0, -c))
    relations = ((-1, 1, p), (0, 1, 0), (0, 0, p))
    syzygy = ((0, 1, p),)
    dual_a: PolynomialMatrix = (
        ((1, (0, 0, p)), (-1, (0, 1, 0)), None, None),
        ((1, (1, 0, 0)), None, (1, (0, b + 1, 0)), (1, (0, 1, c))),
        (None, (1, (1, 0, 0)), (1, (0, b, p)), (1, (0, 0, p + c))),
    )
    dual_u: PolynomialMatrix = (
        ((1, (1, 0, 0)), (-1, (0, 0, p)), (1, (0, 1, 0))),
    )
    actual_h1, actual_h2 = {}, {}
    checked_weights = nonempty_matrices = 0

    # Outside this box the complex is zero or coincides with a localization
    # where E is free; see the proof in notes/local_self_ext.md.
    support_box = product(range(-1, 1), range(-b - 1, b + 1), range(-c - p, c + p))
    for weight in support_box:
        first, dim0, dim1 = hom_matrix(weight, generators, relations, dual_a, b, c, p)
        second, check_dim1, dim2 = hom_matrix(weight, relations, syzygy, dual_u, b, c, p)
        assert dim1 == check_dim1
        for row in second:
            for column in range(dim0):
                assert sum(row[k] * first[k][column] for k in range(dim1)) == 0
        rank0, rank1 = rank_over_q(first), rank_over_q(second)
        h1, h2 = dim1 - rank0 - rank1, dim2 - rank1
        assert min(h1, h2) >= 0
        if h1:
            actual_h1[weight] = h1
        if h2:
            actual_h2[weight] = h2
        checked_weights += 1
        nonempty_matrices += int(bool(dim0 and dim1)) + int(bool(dim1 and dim2))

    expected_h1, expected_h2 = predicted_characters(b, c, p)
    assert actual_h1 == expected_h1, ((b, c, p), "Ext^1", actual_h1, expected_h1)
    assert actual_h2 == expected_h2, ((b, c, p), "Ext^2", actual_h2, expected_h2)
    assert sum(actual_h1.values()) == 3 * b * c + 3 * p + min(c, p)
    assert sum(actual_h2.values()) == 4 * p
    assert actual_h1.get((0, 0, 0), 0) == actual_h2.get((0, 0, 0), 0) == 0
    return CheckResult((b, c, p), checked_weights, 2 * checked_weights,
                       nonempty_matrices, actual_h1, actual_h2)


def report(result: CheckResult, characters: bool = False) -> None:
    print(
        f"(b,c,p)={result.case}: Ext lengths=({sum(result.h1.values())},"
        f"{sum(result.h2.values())}); nonzero weights=({len(result.h1)},"
        f"{len(result.h2)}); {result.checked_weights} weights checked; "
        "weight-zero Ext^1=Ext^2=0"
    )
    if characters:
        for degree, character in ((1, result.h1), (2, result.h2)):
            print(f"  Ext^{degree} character = {dict(sorted(character.items()))}")


def verify(characters: bool = False) -> None:
    results = []
    for case in DEFAULT_CASES:
        result = verify_case(*case)
        results.append(result)
        report(result, characters)
    print(
        f"PASS: {len(results)} cases; {sum(r.checked_weights for r in results)} weights; "
        f"{sum(r.rank_evaluations for r in results)} exact Q-rank evaluations "
        f"({sum(r.nonempty_matrices for r in results)} nonempty matrices)."
    )
    print("Both full self-Ext characters match; support completeness uses the proof in the notes.")
    print("This computes local self-Ext, not a Kuranishi map or a global self-Ext group.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="run the 19 specified cases")
    parser.add_argument("--characters", action="store_true", help="print all nonzero character multiplicities")
    parser.add_argument("--b", type=int, default=2)
    parser.add_argument("--c", type=int, default=2)
    parser.add_argument("--p", type=int, default=2)
    args = parser.parse_args()
    if min(args.b, args.c, args.p) < 1:
        parser.error("b, c, p must be positive")
    if args.verify:
        verify(args.characters)
    else:
        report(verify_case(args.b, args.c, args.p), args.characters)
