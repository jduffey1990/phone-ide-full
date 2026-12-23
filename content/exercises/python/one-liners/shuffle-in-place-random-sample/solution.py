import random


def shuffle_in_place(arr):
    random.shuffle(arr)


def random_sample(arr, k):
    return random.sample(arr, k)
