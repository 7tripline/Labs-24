import pytest
from main import add, multiply, transpose, determinant, is_square_2x2

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

def test_add():
    assert add(A, B) == [[6, 8], [10, 12]]

def test_add_zero_and_negative():
    assert add(A, [[-1, -2], [-3, -4]]) == [[0, 0], [0, 0]]

def test_multiply_order():
    assert multiply(A, B) == [[19, 22], [43, 50]]
    assert multiply(B, A) == [[23, 34], [31, 46]]

def test_identity_and_zero():
    assert multiply(A, [[1, 0], [0, 1]]) == A
    assert multiply(A, [[0, 0], [0, 0]]) == [[0, 0], [0, 0]]

def test_transpose():
    assert transpose(A) == [[1, 3], [2, 4]]
    assert transpose(transpose(A)) == A

def test_determinant():
    assert determinant(A) == -2
    assert determinant([[2, 4], [1, 2]]) == 0
    assert determinant([[0.5, 0], [0, 2]]) == 1

@pytest.mark.parametrize('matrix, expected', [(A, True), ([], False), ([[1, 2]], False), ([[1, 2], [3]], False), ([[1], [2, 3]], False), ([[1,2,3], [4,5,6]], False)])
def test_shape(matrix, expected):
    assert is_square_2x2(matrix) is expected

@pytest.mark.parametrize('fn,args', [(add, ([], B)), (multiply, (A, [])), (transpose, ([],)), (determinant, ([[1]],))])
def test_invalid_shape_raises_index_error(fn, args):
    with pytest.raises(IndexError):
        fn(*args)
