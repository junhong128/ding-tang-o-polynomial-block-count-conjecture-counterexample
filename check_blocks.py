"""
Run with Python 3.9+ (standard library only). Does not read or write any files.
Check the o-polynomial conditions and the exclusion on the two given tables.
Count distinct half-size images over all choices of the two coefficients.
See method.md for the justification. No novelty claim.
"""
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

G32 = [0, 1, 16, 17, 13, 12, 11, 10,
    21, 20, 28, 29, 3, 2, 23, 22,
    27, 26, 6, 7, 15, 14, 18, 19,
    8, 9, 5, 4, 30, 31, 24, 25]
G128 = [0, 1, 86, 87, 114, 115, 58, 59,
    54, 55, 108, 109, 60, 61, 8, 9,
    122, 123, 28, 29, 90, 91, 34, 35,
    104, 105, 82, 83, 116, 117, 2, 3,
    100, 101, 70, 71, 92, 93, 106, 107,
    84, 85, 12, 13, 26, 27, 20, 21,
    18, 19, 30, 31, 36, 37, 102, 103,
    76, 77, 32, 33, 62, 63, 126, 127,
    10, 11, 98, 99, 40, 41, 56, 57,
    66, 67, 42, 43, 22, 23, 74, 75,
    78, 79, 4, 5, 64, 65, 110, 111,
    118, 119, 24, 25, 80, 81, 48, 49,
    68, 69, 16, 17, 124, 125, 52, 53,
    46, 47, 120, 121, 14, 15, 50, 51,
    88, 89, 44, 45, 94, 95, 96, 97,
    112, 113, 72, 73, 6, 7, 38, 39]


def field(m, modulus):
    q = 1 << m

    def multiply(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a >= q:
                a ^= modulus
        return result

    table = [[multiply(a, b) for b in range(q)] for a in range(q)]
    assert all(sorted(row) == list(range(q)) for row in table[1:])
    return table


def require_admissible(f, table, m):
    q = 1 << m
    if sorted(f) != list(range(q)) or f[:2] != [0, 1]:
        raise ValueError("Not a normalized permutation")
    inverses = [0] + [row.index(1) for row in table[1:]]
    for t in range(q):
        values = {table[f[x ^ t] ^ f[t]][inverses[x]] for x in range(q)}
        if len(values) != q:
            raise ValueError("Failed slope test")
    # At x=1, the scale must have 2^h-th power 1.
    power = list(range(q))
    for h in range(1, m):
        power = [table[y][y] for y in power]
        if gcd(h, m) == 1 and f == power:
            raise ValueError("Excluded power")


def count(f, table, m):
    require_admissible(f, table, m)
    q = 1 << m
    blocks = set()
    labels = 0
    for b in range(q):
        image = {f[x] ^ table[b][x] for x in range(q)}
        assert len(image) == (q if b == 0 else q // 2)
        if len(image) == q // 2:
            for c in range(q):
                labels += 1
                blocks.add(sum(1 << (y ^ c) for y in image))
    return labels, len(blocks)


def controls():
    table = field(5, 0x25)
    def power(e):
        values = [1] * 32
        for _ in range(e):
            values = [table[x][y] for x, y in enumerate(values)]
        return values

    assert count(power(6), table, 5) == (992, 992)
    for e, reason in [(3, "Failed slope test"), (2, "Excluded power")]:
        try:
            require_admissible(power(e), table, 5)
        except ValueError as exc:
            assert str(exc) == reason
        else:
            raise AssertionError("Invalid control accepted")
    print("Passed Segre, invalid slope and excluded power controls.")


if __name__ == "__main__":
    controls()
    print("m    q    predicted    eligible labels    distinct blocks")
    for m, modulus, f in [(5, 0x25, G32), (7, 0x83, G128)]:
        labels, distinct = count(f, field(m, modulus), m)
        q = 1 << m
        predicted = q * (q - 1)
        assert labels == predicted and distinct < predicted
        print(f"{m} {q:4d} {predicted:12d} {labels:18d} {distinct:18d}")
