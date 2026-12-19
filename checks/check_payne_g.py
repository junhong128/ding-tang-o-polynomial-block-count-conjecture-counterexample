#!/usr/bin/env python3
"""Independent check (Method 2).
Python stdlib only.  No log tables: carry-less multiplication modulo an irreducible
polynomial given on the command line, inverses by exponentiation.  g is obtained
geometrically: the hyperoval H(f) of the Payne o-polynomial f (source coordinates
(f(c), c, 1), (1,0,0), (0,1,0)) is mapped by pi: (X,Y,Z) -> (X+Y, Y, Y+Z) and g is read
off the image.  Then: hyperoval test of H(f) and H(g) over all lines of PG(2,q),
Theorem 7 test of g, g(t+1) = g(t)+1, brute-force counts of distinct blocks.
Usage: check_payne_g.py M MODULUS_HEX [--bhat] [--table]
"""
import sys


def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def make_field(m, poly):
    q = 1 << m

    def red(a):
        while a.bit_length() > m:
            a ^= poly << (a.bit_length() - 1 - m)
        return a

    def mul(a, b):
        return red(clmul(a, b))

    def pw(a, e):
        r = 1
        while e:
            if e & 1:
                r = mul(r, a)
            a = mul(a, a)
            e >>= 1
        return r

    # irreducibility: x^(2^m) = x and no proper subfield root structure (check x^(2^d) != x, d | m, d < m)
    x = 2
    y = x
    for _ in range(m):
        y = mul(y, y)
    assert y == x, 'x^(2^m) != x'
    for d in range(1, m):
        if m % d == 0:
            y = x
            for _ in range(d):
                y = mul(y, y)
            assert y != x, 'reducible'
    return q, mul, pw


def main():
    m = int(sys.argv[1])
    poly = int(sys.argv[2], 16)
    do_bhat = '--bhat' in sys.argv
    q, mul, pw = make_field(m, poly)
    inv = lambda a: pw(a, q - 2)
    n = q - 1
    e6 = [e for e in range(1, n) if (6 * e) % n == 1]
    assert len(e6) == 1
    e6 = e6[0]
    exps = (e6, 1 << (m - 1), (5 * e6) % n)
    f = [pw(x, exps[0]) ^ pw(x, exps[1]) ^ pw(x, exps[2]) if x else 0 for x in range(q)]
    print('m', m, 'q', q, 'modulus', hex(poly), 'Payne exponents (1/6, 1/2, 5/6 mod q-1):', exps)
    print('Payne f(0), f(1):', f[0], f[1])

    def norm(P):
        X, Y, Z = P
        if Z:
            i = inv(Z)
            return (mul(X, i), mul(Y, i), 1)
        if Y:
            i = inv(Y)
            return (mul(X, i), 1, 0)
        return (1, 0, 0)

    Hf = [(f[c], c, 1) for c in range(q)] + [(1, 0, 0), (0, 1, 0)]

    def hyperoval_lines(H):
        # every line [l0,l1,l2] (normalized) meets H in 0 or 2 points
        lines = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
        dist = {}
        for (l0, l1, l2) in lines:
            k = 0
            for (X, Y, Z) in H:
                if mul(l0, X) ^ mul(l1, Y) ^ mul(l2, Z) == 0:
                    k += 1
            dist[k] = dist.get(k, 0) + 1
        return dist

    dHf = hyperoval_lines(Hf)
    print('H(f): points', len(set(Hf)), 'line intersection sizes', dHf)
    # bar symmetry: (X,Y,Z) -> (X,Z,Y) stabilizes H(f)
    Hset = set(norm(P) for P in Hf)
    sig = set(norm((X, Z, Y)) for (X, Y, Z) in Hf)
    print('sigma (X,Y,Z)->(X,Z,Y) stabilizes H(f):', sig == Hset)
    # map by pi
    img = [norm((X ^ Y, Y, Y ^ Z)) for (X, Y, Z) in Hf]
    imgset = set(img)
    frame = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    print('pi(H(f)) has', len(imgset), 'points; contains frame:', all(P in imgset for P in frame))
    aff = [P for P in img if P[2] == 1]
    assert len(aff) == q and len(set(P[1] for P in aff)) == q
    g = [0] * q
    for (X, Y, Z) in aff:
        g[Y] = X
    # closed form in this arithmetic
    gc = [1 if t == 1 else mul(t ^ 1, f[mul(t, inv(t ^ 1))]) ^ t for t in range(q)]
    print('g read from pi(H(f)) equals closed form (t+1)f(t/(t+1))+t, g(1)=1:', g == gc)
    print('pi(H(f)) == H(g):', imgset == set([(g[t], t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]))
    print('H(g): line intersection sizes', hyperoval_lines([(g[t], t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]))
    # Theorem 7 conditions for g
    ok = g[0] == 0 and g[1] == 1 and len(set(g)) == q
    for a in range(q):
        vals = set(mul(g[x ^ a] ^ g[a], inv(x) if x else 0) for x in range(q))
        ok = ok and len(vals) == q
    print('g satisfies Theorem 7 conditions:', ok)
    print('g(t+1) = g(t)+1 for all t:', all(g[t ^ 1] == g[t] ^ 1 for t in range(q)))
    # translation symmetries of g
    ts = [(bt, g[bt]) for bt in range(1, q) if all(g[t ^ bt] == g[t] ^ g[bt] for t in range(q))]
    print('translation symmetries (beta, delta):', ts)
    # brute-force distinct blocks B_(g,b,c) of size q/2
    blocks = set()
    sizes = {}
    for b in range(q):
        for c in range(q):
            B = frozenset(g[x] ^ mul(b, x) ^ c for x in range(q))
            sizes[len(B)] = sizes.get(len(B), 0) + 1
            if len(B) == q // 2:
                blocks.add(B)
    print('|script-B_(g,q/2)| =', len(blocks), ' claimed q(q-1) =', q * (q - 1), ' sizes:', sorted(sizes.items()))
    # explicit coincidences for every b not in {0,1}
    allc = all(frozenset(g[x] ^ mul(b, x) for x in range(q)) == frozenset(g[x] ^ mul(b, x) ^ b ^ 1 for x in range(q))
               for b in range(2, q))
    print('B_(g,b,0) = B_(g,b,b+1) for all b not in {0,1}:', allc)
    # Payne control
    blocksf = set()
    for b in range(1, q):
        for c in range(q):
            blocksf.add(frozenset(f[x] ^ mul(b, x) ^ c for x in range(q)))
    print('control |script-B_(Payne,q/2)| =', len(blocksf))
    if do_bhat:
        bh = set()
        cnt = 0
        for a in range(1, q):
            for b in range(1, q):
                base = [mul(a, g[x]) ^ mul(b, x) for x in range(q)]
                for c in range(q):
                    B = frozenset(v ^ c for v in base)
                    assert len(B) == q // 2
                    bh.add(B)
                    cnt += 1
        print('|script-B-hat_(g,q/2)| =', len(bh), ' from', cnt, 'triples; claimed q(q-1)^2 =', q * (q - 1) ** 2)
        bhf = set()
        for a in range(1, q):
            for b in range(1, q):
                base = [mul(a, f[x]) ^ mul(b, x) for x in range(q)]
                for c in range(q):
                    bhf.add(frozenset(v ^ c for v in base))
        print('control |script-B-hat_(Payne,q/2)| =', len(bhf))
    if '--table' in sys.argv:
        print('g table:', g)


if __name__ == '__main__':
    main()
