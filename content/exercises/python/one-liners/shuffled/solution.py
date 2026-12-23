from random import randint, random, sample, seed


def shuffled(items: list) -> list:
    return sample(items, len(items))
