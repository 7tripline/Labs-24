# main.py
from typing import List

Matrix = List[List[float]]


def add(a: Matrix, b: Matrix) -> Matrix:
    return [[a[i][j] + b[i][j] for j in range(2)] for i in range(2)]


def multiply(a: Matrix, b: Matrix) -> Matrix:
    result = [[0.0, 0.0], [0.0, 0.0]]
    for i in range(2):
        for j in range(2):
            result[i][j] = a[i][0] * b[0][j] + a[i][1] * b[1][j]
    return result


def transpose(a: Matrix) -> Matrix:
    return [[a[0][0], a[1][0]], [a[0][1], a[1][1]]]


def determinant(a: Matrix) -> float:
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def is_square_2x2(a: Matrix) -> bool:
    return len(a) == 2 and all(len(row) == 2 for row in a)
