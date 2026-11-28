"""Small math helpers for the CERAG proposer drill."""


def clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


def add(a, b):
    return a + b


def sub(a, b):
    return a - b
