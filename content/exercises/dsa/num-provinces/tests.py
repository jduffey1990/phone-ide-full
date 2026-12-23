def test_pair_and_single():
    """Two connected cities and one on its own are two provinces"""
    assert find_provinces([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2


def test_no_connections():
    """Cities connected only to themselves are one province each"""
    assert find_provinces([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3


def test_fully_connected():
    """Cities all connected to each other are one province"""
    assert find_provinces([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 1


def test_single_city():
    """One city is one province"""
    assert find_provinces([[1]]) == 1


def test_indirect_connection():
    """Cities joined only through a middle city share a province"""
    matrix = [[1, 1, 0, 0], [1, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]]
    assert find_provinces(matrix) == 2


def test_neighbors_far_apart_in_numbering():
    """Connected cities need not be next to each other in the numbering"""
    matrix = [[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]]
    assert find_provinces(matrix) == 2


def test_chain_reaching_back_to_a_lower_number():
    """A chain 0-3-1 pulls in a city the scan has not reached yet"""
    matrix = [[1, 0, 0, 1], [0, 1, 0, 1], [0, 0, 1, 0], [1, 1, 0, 1]]
    assert find_provinces(matrix) == 2


def test_long_chain():
    """A chain of five cities is one province"""
    matrix = [
        [1, 1, 0, 0, 0],
        [1, 1, 1, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 1, 1, 1],
        [0, 0, 0, 1, 1],
    ]
    assert find_provinces(matrix) == 1
