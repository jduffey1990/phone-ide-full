def test_example():
    """[1, 3] is the one to drop"""
    assert fewest_removals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1


def test_long_one_first():
    """A long interval that starts first is the one to drop, not the two short ones"""
    assert fewest_removals([[1, 100], [2, 3], [4, 5]]) == 1


def test_duplicates():
    """Identical intervals overlap each other"""
    assert fewest_removals([[1, 2], [1, 2], [1, 2]]) == 2


def test_touching():
    """Touching intervals all stay"""
    assert fewest_removals([[1, 2], [2, 3]]) == 0


def test_negative_times():
    """Intervals below zero count like any other"""
    assert fewest_removals([[-10, -5], [-7, -1], [-5, 0]]) == 1


def test_empty():
    """Nothing to remove from nothing"""
    assert fewest_removals([]) == 0
