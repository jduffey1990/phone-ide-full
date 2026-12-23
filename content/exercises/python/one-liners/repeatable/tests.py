import random


def test_repeatable():
    """Fix the random generator's starting point to n, then return its next float in [0, 1). The """
    assert repeatable(42) == random.Random(42).random()
    assert repeatable(7) == random.Random(7).random()
    assert repeatable(42) == random.Random(42).random()
