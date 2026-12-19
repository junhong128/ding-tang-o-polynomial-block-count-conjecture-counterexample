"""Count translation orbits of slope images using logarithm tables.
Run with Python 3.9+ and assertions enabled. No files or packages needed.
"""
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def verify(m, polynomial):
    q = 2**m
    F = range(q)
    powers = []
    z = 1
    for _ in range(q - 1):
        powers.append(z)
        z *= 2
        if z >= q:
            z ^= polynomial
    assert z == 1 and sorted(powers) == list(F[1:])
    log = {x: i for i, x in enumerate(powers)}

    def mul(a, b):
        return powers[(log[a] + log[b]) % (q - 1)] if a and b else 0

    def image_classes(f):
        assert f[:2] == [0, 1] and sorted(f) == list(F)
        assert any(f[x ^ y] != (f[x] ^ f[y]) for x in F for y in F)
        sizes = {}
        for b in F[1:]:
            fibers = Counter(f[x] ^ mul(x, b) for x in F)
            assert set(fibers.values()) == {2}
            # Every translate containing zero has a translating element in the set.
            anchored = [tuple(sorted(t ^ y for y in fibers)) for t in fibers]
            key = min(anchored)
            periods = anchored.count(key)
            assert q % periods == 0
            assert sizes.setdefault(key, q // periods) == q // periods
        return sum(sizes.values())

    # P(u^6) = u^5 + u^3 + u. Fill the table by its input values.
    P = [None] * q
    P[0] = 0
    for i, u in enumerate(powers):
        P[powers[6*i % (q-1)]] = powers[5*i % (q-1)] ^ powers[3*i % (q-1)] ^ u
    assert None not in P
    assert image_classes(P) == q * (q - 1)
    try:
        image_classes(list(F))
    except AssertionError:
        pass
    else:
        raise AssertionError("Identity accepted")
    g = []
    for t in F:
        if t == 1:
            g.append(1)
        else:
            u = mul(t, powers[-log[t ^ 1] % (q - 1)])
            g.append(mul(t ^ 1, P[u]) ^ t)
    print("m", m, "predicted", q * (q - 1), "distinct", image_classes(g))


if __name__ == "__main__":
    verify(5, 0x25)
    verify(7, 0x83)
