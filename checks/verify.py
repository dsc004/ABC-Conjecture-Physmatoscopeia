"""Reproduce ABC I's scan and selected ABC II calculations using integer arithmetic."""
from math import gcd
from fractions import Fraction


def scan(limit=3000):
    rad = [1] * (limit + 1)
    for p in range(2, limit + 1):
        if rad[p] == 1:
            for n in range(p, limit + 1, p):
                rad[n] *= p
    count = high = above = 0
    best = Fraction(0)
    triple = None
    for c in range(2, limit + 1):
        for a in range(1, c // 2 + 1):
            if gcd(a, c) != 1:
                continue
            b = c - a
            r = rad[a] * rad[b] * rad[c]
            count += 1
            high += c > r
            if c**6 > r**7:
                above += 1
                score = Fraction(c**6, r**7)
                if score > best:
                    best, triple = score, (a, b, c)
    return count, high, above, triple


def trace(p, a, b):
    total = 0
    for x in range(p):
        v = pow(x * (x-a) * (x+b), (p-1)//2, p)
        total += -1 if v == p-1 else v
    return -total


def check():
    result = scan()
    print("ABC I: primitive triples, c > R, c^6 > R^7, maximiser", result)
    assert result == (1368094, 57, 19, (1, 2400, 2401))
    b = 2
    for m in range(1, 21):
        power = 7**m
        u, rem = divmod(b*b+b+1, power)
        assert rem == 0 and trace(7, 1, b) == -4
        b += ((-3*u) % 7) * power
    assert [trace(p, 210, 143) for p in (271, 349)] == [28, 14]
    assert pow(210, 176, 353) == 352
    for k in range(1, 101):
        n = 3 * 2**k + 1
        assert (n-1) == 3 * 2**k and (n+1) % 2 == 0
        assert gcd(n*(n+1), 3) == 1
        assert 4*(n**4-n*n+1) >= n*n*(n*n+n+1)
    a, b, c = 2, 3**10 * 109, 23**5
    assert a+b == c and 16*(c*c-a*b) == 662823973455472
    print("ABC II: digit lifts, local traces, growth inequality samples and benchmark passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled")
    check()
