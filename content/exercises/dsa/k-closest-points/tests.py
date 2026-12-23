def closest(points, k):
    result = k_closest(points, k)
    if not isinstance(result, (list, tuple)):
        return result
    return sorted(list(p) for p in result)


def test_one_of_two():
    """The nearer of two points"""
    assert closest([[1, 3], [-2, 2]], 1) == [[-2, 2]]


def test_two_of_three():
    """Two of three, leaving out the farthest"""
    assert closest([[3, 3], [5, -1], [-2, 4]], 2) == [[-2, 4], [3, 3]]


def test_k_is_all():
    """K equal to the number of points returns them all"""
    assert closest([[0, 1], [1, 0]], 2) == [[0, 1], [1, 0]]


def test_farthest_arrives_last():
    """The farthest point arrives last"""
    assert closest([[1, 1], [2, 2], [3, 3], [4, 4]], 3) == [[1, 1], [2, 2], [3, 3]]


def test_farthest_arrives_first():
    """The farthest point arrives first"""
    assert closest([[4, 4], [3, 3], [2, 2], [1, 1]], 3) == [[1, 1], [2, 2], [3, 3]]


def test_straight_line_distance():
    """Distance is straight-line: [2, 2] is nearer than [0, 3]"""
    assert closest([[0, 3], [2, 2]], 1) == [[2, 2]]


def test_negative_coordinates():
    """A negative coordinate is as far as a positive one"""
    assert closest([[-5, 0], [1, 1], [0, -2]], 2) == [[0, -2], [1, 1]]


def test_the_origin():
    """The origin itself is the closest point there is"""
    assert closest([[2, 1], [0, 0], [-1, 2]], 1) == [[0, 0]]


def test_many_points_small_k():
    """20,000 points on a line, the 2 nearest"""
    points = [[i, 0] for i in range(20000, 0, -1)]
    assert closest(points, 2) == [[1, 0], [2, 0]]
