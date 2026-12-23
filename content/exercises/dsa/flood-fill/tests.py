def test_fills_the_connected_region():
    """Repaints the whole region connected to the start"""
    image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
    assert flood_fill(image, 1, 1, 2) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]


def test_same_color_terminates():
    """A new color equal to the old one returns the image unchanged"""
    image = [[0, 0, 0], [0, 0, 0]]
    assert flood_fill(image, 0, 0, 0) == [[0, 0, 0], [0, 0, 0]]


def test_same_color_small_region():
    """A region that already has the new color is left alone"""
    image = [[0, 0, 0], [0, 1, 1]]
    assert flood_fill(image, 1, 1, 1) == [[0, 0, 0], [0, 1, 1]]


def test_single_pixel():
    """A one-pixel image is repainted"""
    assert flood_fill([[5]], 0, 0, 9) == [[9]]


def test_diagonal_does_not_connect():
    """A pixel touching only at a corner keeps its color"""
    assert flood_fill([[1, 0], [0, 1]], 0, 0, 2) == [[2, 0], [0, 1]]


def test_same_color_behind_a_wall():
    """The same color on the far side of a wall is not reached"""
    assert flood_fill([[1, 0, 1]], 0, 0, 2) == [[2, 0, 1]]


def test_other_colors_are_not_painted():
    """Only the starting pixel's color is repainted, whatever the neighbors hold"""
    image = [[3, 1, 4], [1, 1, 1], [5, 1, 2]]
    assert flood_fill(image, 1, 1, 2) == [[3, 2, 4], [2, 2, 2], [5, 2, 2]]


def test_start_in_a_corner_of_a_wide_image():
    """A fill from the last row and column stays inside the grid"""
    image = [[0, 0, 0, 0], [0, 1, 1, 1]]
    assert flood_fill(image, 1, 3, 7) == [[0, 0, 0, 0], [0, 7, 7, 7]]
