#!/usr/bin/env python3
"""Exact homogeneous Chen matrix identities over Z; standard library only.

The minors are computed as integer polynomials, not sampled numerically.
Chern-class checks are finite checks separate from the proof in the paper.
"""
from __future__ import annotations
import argparse
from itertools import combinations, permutations


def add(*polys):
    result = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return {e: c for e, c in result.items() if c}


def neg(poly):
    return {e: -c for e, c in poly.items()}


def mul(left, right):
    result = {}
    for e, a in left.items():
        for f, b in right.items():
            exponent = tuple(x + y for x, y in zip(e, f))
            result[exponent] = result.get(exponent, 0) + a * b
    return {e: c for e, c in result.items() if c}


def determinant(matrix):
    result = {}
    for perm in permutations(range(len(matrix))):
        inversions = sum(perm[i] > perm[j]
                         for i in range(len(matrix)) for j in range(i + 1, len(matrix)))
        term = {(0, 0, 0, 0): 1}
        for i, j in enumerate(perm):
            term = mul(term, matrix[i][j])
        result = add(result, neg(term) if inversions % 2 else term)
    return result


def matrix_and_column():
    variables = [{tuple(int(i == j) for i in range(4)): 1} for j in range(4)]
    x, y, z, h = variables
    matrix = [[y, neg(x), neg(h), z],
              [neg(z), {}, x, {}],
              [{}, z, neg(y), {}],
              [{}, neg(h), {}, y],
              [neg(h), {}, {}, x]]
    return matrix, variables


def minor_certificate():
    matrix, column = matrix_and_column()
    assert all(not add(*(mul(entry, value) for entry, value in zip(row, column)))
               for row in matrix)
    for rows in combinations(range(5), 4):
        assert not determinant([[matrix[i][j] for j in range(4)] for i in rows])
    witnesses = {}
    for rows in combinations(range(5), 3):
        for columns in combinations(range(4), 3):
            minor = determinant([[matrix[i][j] for j in columns] for i in rows])
            assert all(sum(e) == 3 for e in minor)
            if len(minor) == 1:
                exponent, coefficient = next(iter(minor.items()))
                if abs(coefficient) == 1:
                    witnesses.setdefault(exponent,
                        (tuple(i + 1 for i in rows), tuple(j + 1 for j in columns), coefficient))
    expected = {(i, j, k, 3 - i - j - k)
                for i in range(4) for j in range(4 - i) for k in range(4 - i - j)}
    assert set(witnesses) == expected and len(expected) == 20
    return witnesses


def chern_from_line_bundles(positive, negative, degree=5):
    coefficients = [1] + [0] * degree
    for weight in positive:
        coefficients = [coefficients[i] + (weight * coefficients[i - 1] if i else 0)
                        for i in range(degree + 1)]
    for weight in negative:
        quotient = [coefficients[0]]
        for i in range(1, degree + 1):
            quotient.append(coefficients[i] - weight * quotient[i - 1])
        coefficients = quotient
    return coefficients


def verify_chern_and_degrees():
    cases = {(a, b) for a in range(1, 9) for b in range(1, 13) if b + 1 >= a}
    cases.update((a, 2 * a) for a in range(1, 13))
    matrix, _ = matrix_and_column()
    for a, b in sorted(cases):
        delta = b + 1 - a
        weights = (1, b, a, delta)
        p2 = a - b - 1
        p1 = [a - b, a - 1, 2 * a - b - 1, 0]
        p0 = [a, 2 * a - b, 2 * a - 1, b, 1]
        assert all(p2 + w == target for w, target in zip(weights, p1))
        for i, row in enumerate(matrix):
            for j, entry in enumerate(row):
                for exponent in entry:
                    assert sum(e * w for e, w in zip(exponent, weights)) == p0[i] - p1[j]
        actual = chern_from_line_bundles(p0 + [p2], p1)
        expected = [1, 1 + b + 2 * a, b + 2 * a + 2 * a * b, 0,
                    -5 * a * b * delta, a * b * delta * (10 * a - 7 * b - 7)]
        assert actual == expected, (a, b, actual, expected)
        if delta == 0:
            assert actual == chern_from_line_bundles([a + 1, 2 * a - 1], [])
    return len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--certificate', action='store_true')
    args = parser.parse_args()
    witnesses = minor_certificate()
    cases = verify_chern_and_degrees()
    print('PASS: M u = 0; all five 4-minors vanish; Fitt_2 = (X,Y,Z,h)^3 over Z.')
    print(f'PASS: 20 signed single-minor witnesses; homogeneous twists and Chern c1,...,c5 in {cases} cases.')
    if args.certificate:
        print('exponent (X,Y,Z,h): rows / columns / sign (indices start at 1)')
        for exponent, (rows, columns, sign) in sorted(witnesses.items()):
            print(f'{exponent}: {rows} / {columns} / {sign:+d}')


if __name__ == '__main__':
    main()
