from random import randint, random, sample, seed


def draw(items: list, k: int) -> list:
    return sample(items, k)
