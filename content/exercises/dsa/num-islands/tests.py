def grid_of(*rows):
    """Strings like "110" to a grid of one-character cells."""
    return [list(row) for row in rows]


def test_three_islands():
    """A block, a single cell and a pair are three islands"""
    assert num_islands(grid_of("11000", "11000", "00100", "00011")) == 3


def test_one_winding_island():
    """Land that bends around water is still one island"""
    assert num_islands(grid_of("11110", "11010", "11000", "00000")) == 1


def test_diagonals_do_not_connect():
    """Cells touching only at a corner are separate islands"""
    assert num_islands(grid_of("10", "01")) == 2


def test_checkerboard():
    """A checkerboard has one island per land cell"""
    assert num_islands(grid_of("101", "010", "101")) == 5


def test_all_water():
    """A grid of water has no islands"""
    assert num_islands(grid_of("00", "00")) == 0


def test_empty_grid():
    """An empty grid has no islands"""
    assert num_islands([]) == 0


def test_single_land_cell():
    """A single land cell is one island"""
    assert num_islands(grid_of("1")) == 1


def test_single_row():
    """Land in one row is split by each water cell"""
    assert num_islands(grid_of("10101")) == 3


def test_joined_through_the_middle():
    """Two bars joined by one cell are a single island"""
    assert num_islands(grid_of("111", "010", "111")) == 1


def test_island_inside_a_ring():
    """An island inside a ring of land is counted separately"""
    grid = grid_of("11111", "10001", "10101", "10001", "11111")
    assert num_islands(grid) == 2


def test_interlocking_islands():
    """Two islands that hook around each other without touching stay two"""
    assert num_islands(grid_of("1011", "1001", "1101")) == 2


def test_large_all_land():
    """A 200 by 200 grid of land is one island"""
    assert num_islands([["1"] * 200 for _ in range(200)]) == 1
