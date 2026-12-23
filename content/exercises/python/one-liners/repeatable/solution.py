from random import randint, random, sample, seed


def repeatable(n: int) -> float:
    seed(n)
    return random()
