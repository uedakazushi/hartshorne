#!/usr/bin/env python3
"""Exact graded-dual-complex checks for the local model in toric_smoothability.md.

Over R=Q[x,y,z], the resolution is R -> R^3 -> R^4 -> E -> 0,
with u=(x,-z^p,y)^t and
    A=((z^p,x,0),(-y,0,x),(0,y^(b+1),y^b*z^p),
       (0,y*z^c,z^(p+c))).
Use d=lcm(b,c) and weights (d,d/b,d/c).  Build the actual matrices of
the dual maps A^t and u^t in every checked weighted degree, and compute
their Q-ranks by the fraction-free routine in jet_defects.py.

The independently enumerated quotient bases predict
  Ext^1(E,R): y^i*z^j, 0<=i<b, 0<=j<c, generator degree -d;
  Ext^2(E,R): z^j, 0<=j<p, generator degree -(d+d/b+p*d/c).
Finite checks supplement, and do not replace, the general proof in the notes.
Only the Python standard library is required; no matrix outputs are saved.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import lcm

from jet_defects import rank_over_q


Exponent = tuple[int, int, int]
Term = tuple[int, Exponent]
Entry = Term | None
PolynomialMatrix = tuple[tuple[Entry, ...], ...]
DEFAULT_CASES = ((1, 1, 1), (2, 2, 2), (2, 3, 3), (3, 4, 6), (4, 4, 8))


@lru_cache(maxsize=None)
def monomials_of_weight(weights: Exponent, degree: int) -> tuple[Exponent, ...]:
    """Monomial basis of the indicated piece of Q[x,y,z], without relations."""
    if degree < 0:
        return ()
    wx, wy, wz = weights
    out = []
    for i in range(degree // wx + 1):
        residual = degree - i * wx
        for j in range(residual // wy + 1):
            remaining = residual - j * wy
            if remaining % wz == 0:
                out.append((i, j, remaining // wz))
    return tuple(out)


def dual_basis(
    weights: Exponent, shifts: tuple[int, ...], degree: int
) -> tuple[tuple[int, Exponent], ...]:
    """For Hom(R(-s),R)=R(s), degree q has monomials of weight q+s."""
    return tuple(
        (component, exponent)
        for component, shift in enumerate(shifts)
        for exponent in monomials_of_weight(weights, degree + shift)
    )


def degree_matrix(
    entries: PolynomialMatrix,
    weights: Exponent,
    source_shifts: tuple[int, ...],
    target_shifts: tuple[int, ...],
    degree: int,
) -> list[list[int]]:
    """Expand a homogeneous monomial matrix on actual weighted monomials."""
    source = dual_basis(weights, source_shifts, degree)
    target = dual_basis(weights, target_shifts, degree)
    target_index = {term: row for row, term in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, (source_component, exponent) in enumerate(source):
        for target_component, row in enumerate(entries):
            term = row[source_component]
            if term is None:
                continue
            coefficient, increment = term
            image = tuple(a + b for a, b in zip(exponent, increment))
            matrix[target_index[(target_component, image)]][column] += coefficient
    return matrix


def assert_homogeneous(
    entries: PolynomialMatrix,
    weights: Exponent,
    source_shifts: tuple[int, ...],
    target_shifts: tuple[int, ...],
) -> None:
    assert len(entries) == len(target_shifts)
    for i, row in enumerate(entries):
        assert len(row) == len(source_shifts)
        for j, term in enumerate(row):
            if term is not None:
                _, exponent = term
                weight = sum(a * b for a, b in zip(exponent, weights))
                assert weight == target_shifts[i] - source_shifts[j]


def assert_zero_composition(
    first: list[list[int]], second: list[list[int]], source_dimension: int
) -> None:
    """Check second*first=0 sparsely, still using the constructed matrices."""
    first_rows = [
        [(j, value) for j, value in enumerate(row) if value] for row in first
    ]
    for row in second:
        product = {}
        for middle, coefficient in enumerate(row):
            if coefficient:
                for column, value in first_rows[middle]:
                    product[column] = product.get(column, 0) + coefficient * value
        assert all(column < source_dimension for column in product)
        assert all(value == 0 for value in product.values()), product


@dataclass(frozen=True)
class CheckResult:
    case: tuple[int, int, int]
    degree_min: int
    degree_max: int
    degree_count: int
    rank_checks: int
    nonempty_rank_checks: int
    h1: dict[int, int]
    h2: dict[int, int]
    largest_matrix_shape: tuple[int, int]


def verify_case(b: int, c: int, p: int) -> CheckResult:
    if min(b, c, p) < 1:
        raise ValueError("b, c, p must be positive")
    d = lcm(b, c)
    wy, wz = d // b, d // c
    weights = (d, wy, wz)
    generators = (wy, p * wz, 0, 0)
    relations = (wy + p * wz, d + wy, d + p * wz)
    syzygy = (d + wy + p * wz,)

    # The transpose of the displayed 4-by-3 presentation matrix.
    dual_a: PolynomialMatrix = (
        ((1, (0, 0, p)), (-1, (0, 1, 0)), None, None),
        ((1, (1, 0, 0)), None, (1, (0, b + 1, 0)), (1, (0, 1, c))),
        (None, (1, (1, 0, 0)), (1, (0, b, p)), (1, (0, 0, p + c))),
    )
    dual_u: PolynomialMatrix = (
        ((1, (1, 0, 0)), (-1, (0, 0, p)), (1, (0, 1, 0))),
    )
    assert_homogeneous(dual_a, weights, generators, relations)
    assert_homogeneous(dual_u, weights, relations, syzygy)

    # These are quotient monomial bases, independent of the matrix ranks.
    expected_h1 = dict(Counter(-d + i * wy + j * wz for i in range(b) for j in range(c)))
    expected_h2 = dict(Counter(-syzygy[0] + j * wz for j in range(p)))
    degree_min = -max(generators + relations + syzygy)
    degree_max = max(0, max(expected_h1), max(expected_h2)) + 2 * max(weights)
    actual_h1, actual_h2 = {}, {}
    nonempty_rank_checks = 0
    largest_shape = (0, 0)

    for degree in range(degree_min, degree_max + 1):
        dimensions = tuple(
            len(dual_basis(weights, shifts, degree))
            for shifts in (generators, relations, syzygy)
        )
        first = degree_matrix(dual_a, weights, generators, relations, degree)
        second = degree_matrix(dual_u, weights, relations, syzygy, degree)
        assert_zero_composition(first, second, dimensions[0])
        first_rank = rank_over_q(first)
        second_rank = rank_over_q(second)
        for rows, columns in ((dimensions[1], dimensions[0]), (dimensions[2], dimensions[1])):
            nonempty_rank_checks += int(bool(rows and columns))
            if rows * columns > largest_shape[0] * largest_shape[1]:
                largest_shape = (rows, columns)
        h1 = dimensions[1] - first_rank - second_rank
        h2 = dimensions[2] - second_rank
        assert (h1, h2) == (expected_h1.get(degree, 0), expected_h2.get(degree, 0)), (
            (b, c, p), degree, dimensions, first_rank, second_rank,
            (h1, h2), (expected_h1.get(degree, 0), expected_h2.get(degree, 0)),
        )
        if h1:
            actual_h1[degree] = h1
        if h2:
            actual_h2[degree] = h2

    assert actual_h1 == expected_h1
    assert actual_h2 == expected_h2
    assert sum(actual_h1.values()) == b * c
    assert sum(actual_h2.values()) == p
    count = degree_max - degree_min + 1
    return CheckResult(
        (b, c, p), degree_min, degree_max, count, 2 * count,
        nonempty_rank_checks, actual_h1, actual_h2, largest_shape,
    )


def report(result: CheckResult) -> None:
    print(
        f"(b,c,p)={result.case}: degrees {result.degree_min}..{result.degree_max}; "
        f"{result.degree_count} graded pieces, {result.rank_checks} Q-ranks "
        f"({result.nonempty_rank_checks} nonempty matrices); "
        f"lengths=({sum(result.h1.values())},{sum(result.h2.values())}); "
        f"largest matrix={result.largest_matrix_shape}"
    )
    print(f"  Ext^1 degree:dimension = {result.h1}")
    print(f"  Ext^2 degree:dimension = {result.h2}")


def verify() -> None:
    results = []
    for case in DEFAULT_CASES:
        result = verify_case(*case)
        results.append(result)
        report(result)
    print(
        f"PASS: {len(results)} cases; {sum(r.degree_count for r in results)} graded pieces; "
        f"{sum(r.rank_checks for r in results)} exact Q-rank evaluations "
        f"({sum(r.nonempty_rank_checks for r in results)} nonempty matrices)."
    )
    print("Both dual-complex homology groups and all shifts match the quotient bases.")
    print("Below the checked range all dual terms vanish; the positive tail is finite, not a proof of eventual exactness.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="run the five specified cases")
    parser.add_argument("--b", type=int, default=2)
    parser.add_argument("--c", type=int, default=3)
    parser.add_argument("--p", type=int, default=3)
    args = parser.parse_args()
    if min(args.b, args.c, args.p) < 1:
        parser.error("b, c, p must be positive")
    if args.verify:
        verify()
    else:
        report(verify_case(args.b, args.c, args.p))
