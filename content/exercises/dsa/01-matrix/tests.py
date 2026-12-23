def test_one_surrounded_by_zeros():
    """A 1 surrounded by 0s is at distance 1"""
    mat = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    assert update_matrix(mat) == [[0, 0, 0], [0, 1, 0], [0, 0, 0]]


def test_second_ring():
    """A 1 whose neighbors are all 1s is one step farther than they are"""
    mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]
    assert update_matrix(mat) == [[0, 0, 0], [0, 1, 0], [1, 2, 1]]


def test_single_zero():
    """A lone 0 is at distance 0"""
    assert update_matrix([[0]]) == [[0]]


def test_no_diagonal_steps():
    """The diagonal neighbor of a 0 is two steps away"""
    assert update_matrix([[0, 1], [1, 1]]) == [[0, 1], [1, 2]]


def test_nearest_of_two_zeros():
    """Each cell takes the nearer of two 0s"""
    assert update_matrix([[0, 1, 1, 1, 0]]) == [[0, 1, 2, 1, 0]]


def test_distance_grows_along_a_row():
    """Distance keeps growing away from the only 0"""
    assert update_matrix([[0, 1, 1, 1, 1]]) == [[0, 1, 2, 3, 4]]


def test_zero_in_the_last_cell():
    """A 0 in the last cell is found from cells scanned before it"""
    assert update_matrix([[1, 1, 1], [1, 1, 0]]) == [[3, 2, 1], [2, 1, 0]]


def test_large_grid_single_zero():
    """A 100 by 100 grid with one 0 in the corner"""
    n = 100
    mat = [[1] * n for _ in range(n)]
    mat[0][0] = 0
    assert update_matrix(mat) == [[r + c for c in range(n)] for r in range(n)]
