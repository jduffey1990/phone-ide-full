import math
import statistics


def gcd(a, b):
    return math.gcd(a, b)


def nearly_equal(a, b):
    return math.isclose(a, b)


def average(arr):
    return statistics.mean(arr)
