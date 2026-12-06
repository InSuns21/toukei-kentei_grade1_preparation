"""FFT35: standard-library experiment; positive-exponent convention."""
import cmath
import math
from fractions import Fraction as Q
from time import perf_counter


def direct(x, w, mod=None):
    n = len(x)
    y = [sum(x[j] * w[(j*k) % n] for j in range(n)) for k in range(n)]
    return y if mod is None else [v % mod for v in y]


def radix2(x, w, mod=None):
    if len(x) == 1:
        return list(x)
    a = radix2(x[::2], w[::2], mod)
    b = radix2(x[1::2], w[::2], mod)
    t = [w[k]*b[k] for k in range(len(b))]
    y = [a[k]+t[k] for k in range(len(b))]
    y += [a[k]-t[k] for k in range(len(b))]
    return y if mod is None else [v % mod for v in y]


def ntt(x, inverse=False):
    n = len(x)
    assert n in (1, 2, 4, 8, 16)
    q = pow(3, 16//n, 17)
    if inverse:
        q = pow(q, -1, 17)
    w = [pow(q, k, 17) for k in range(n)]
    y = radix2([v % 17 for v in x], w, 17)
    return [v*pow(n, -1, 17) % 17 for v in y] if inverse else y


def repair(x, p, z):
    # ell=2, W=3, s=1; at most one exception per frequency.
    # Each row of x is in ordinary coordinates; S=(sum,difference).
    def S(row):
        a, b = row
        return [a+b, a-b]

    def inv(row):
        a, b = row
        return [(a+b)/2, (a-b)/2]

    def P(rows):
        return [inv([p[i][k]*v for k, v in enumerate(S(row))])
                for i, row in enumerate(rows)]

    def H(rows):
        return [sum(row[k] for row in rows) for k in range(2)]

    px = P(x)
    u, v = S(H(x)), S(H(px))
    a = []
    for k in range(2):
        J = [i for i in range(3) if p[i][k] != z[k]]
        assert len(J) <= 1 and z[k] in (-1, 1)
        e = v[k]-z[k]*u[k]
        a.append(-(p[J[0]][k]+2*z[k])*e/2 if J else Q(0))
    U, V = inv(a), inv([z[k]*a[k] for k in range(2)])
    pz = P([U]*3)
    p3x = P(P(px))
    return [[(3*px[i][k]-p3x[i][k])/2-pz[i][k]+V[k]
             for k in range(2)] for i in range(3)]


def main():
    for n in (4, 8, 16):
        x = list(range(1, n+1))
        w = [pow(3, 16//n*k, 17) for k in range(n)]
        y = ntt(x)
        assert y == direct(x, w, 17)
        assert ntt(y, True) == [v % 17 for v in x]
        print('NTT', n, y)
    a, b = [1, 2, 3, 0], [4, 5, 0, 0]
    c = ntt([u*v % 17 for u, v in zip(ntt(a), ntt(b))], True)
    assert c == [4, 13, 5, 15]
    print('convolution mod 17', c)
    p = [[Q(0), Q(-1)], [Q(1), Q(-1)], [Q(1), Q(0)]]
    z = [Q(1), Q(-1)]
    for i in range(3):
        for k in range(2):
            x = [[Q(int((j, l) == (i, k))) for l in range(2)] for j in range(3)]
            assert repair(x, p, z) == [row[::-1] for row in x]
    x = [[Q(1), Q(2)], [Q(3), Q(4)], [Q(5), Q(6)]]
    repaired = repair(x, p, z)
    assert repaired == [row[::-1] for row in x]
    print('repair', repaired)
    for n in (16, 64, 256):
        x = [complex((j % 7)-3, (j % 5)-2) for j in range(n)]
        w = [cmath.exp(2j*math.pi*k/n) for k in range(n)]
        times = []
        outputs = []
        for f in (direct, radix2):
            samples = []
            for _ in range(5):
                t = perf_counter()
                y = f(x, w)
                samples.append(perf_counter()-t)
            times.append(min(samples))
            outputs.append(y)
        ref, y = outputs
        err = max(abs(a-b) for a, b in zip(ref, y))
        back = radix2(y, [v.conjugate() for v in w])
        rt = max(abs(v/n-u) for u, v in zip(x, back))
        print(n, 'sec', *times, 'diff', err, 'roundtrip', rt)
        assert err < 1e-8 and rt < 1e-8


if __name__ == '__main__':
    main()
