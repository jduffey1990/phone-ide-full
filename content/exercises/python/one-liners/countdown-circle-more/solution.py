import math


class Countdown:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        yield from range(self.n, 0, -1)


class Circle:
    def __init__(self, r):
        self.r = r

    @property
    def area(self):
        return math.pi * self.r ** 2


class Config:
    def __init__(self, host, port):
        self.host, self.port = host, port

    @classmethod
    def from_dict(cls, d):
        return cls(d["host"], d["port"])
