#!/usr/bin/env python3
"""Check the rational bounds and the balanced Fano-plane construction."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


GAP_BOUND = F(431, 3000)
INTERVALS = (
    (2, 4, F(0), F(1, 3), F(3, 20), F(3, 20), F(3, 10)),
    (2, 4, F(1, 3), F(1), F(1, 5), F(1, 10), F(2, 5)),
    (3, 2, F(0), F(3, 4), F(5, 24), F(1, 6), F(3, 8)),
    (3, 2, F(3, 4), F(1), F(1, 6), F(0), F(1, 3)),
)
LINES = (
    (1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6),
    (2, 5, 7), (3, 4, 7), (3, 5, 6),
)


def check_exact_bounds():
    ends = {(2, 4): F(0), (3, 2): F(0)}
    for a, b, left, right, alpha, beta, u in INTERVALS:
        assert ends[a, b] == left and left < right <= 1 and 0 <= beta <= alpha
        ends[a, b] = right
        square = min(3*u*u - 2*alpha, 0)

        def lower(t):
            return (2*alpha - a*alpha**2 - b*beta**2 - 2*u**3*t
                    + 2*(beta-alpha)*(1-t)**2 + square*t*t)

        minimum = min(lower(left), lower(right))
        assert minimum >= GAP_BOUND > F(1, 7)
        print(f"Anchor sizes {a},{b}, t in [{left},{right}]: bound {minimum}.")
    assert all(t == 1 for t in ends.values())
    assert min(F(2727, 16384), F(4, 27), F(1, 6)) >= GAP_BOUND
    delta = GAP_BOUND - F(1, 7)
    n = 6000
    assert delta * F(99, 100)**2 * n / 8 > F(1, 2) + F(32, n)
    print(f"Gap {delta}; comparison holds for n >= {n}.")


def fano_coloring(n):
    """Assign nearly equal groups to the seven lines and color the edges."""
    classes = [i % 7 for i in range(n)]
    internal_indices = [0] * 7
    colors = {}
    for u, v in combinations(range(n), 2):
        a, b = classes[u], classes[v]
        if a == b:
            colors[u, v] = LINES[a][internal_indices[a] % 3]
            internal_indices[a] += 1
        else:
            colors[u, v], = set(LINES[a]) & set(LINES[b])
    return colors


def check_fano_constructions():
    incidence = Counter(x for line in LINES for x in line)
    assert incidence == Counter({c: 3 for c in range(1, 8)})
    assert all(len(set(a) & set(b)) == 1 for a,b in combinations(LINES,2))
    for n in range(7, 85):
        colors = fano_coloring(n)
        assert set(colors) == set(combinations(range(n), 2))
        counts = Counter(colors.values())
        degrees = [Counter() for _ in range(n)]
        for (u,v), c in colors.items():
            degrees[u][c] += 1
            degrees[v][c] += 1
        assert all(len(p) <= 3 for p in degrees) and len(counts) <= n
        N = comb(n, 2)
        assert all(abs(7*counts[c] - N) <= 21*n for c in range(1, 8))
        score = sum(comb(k,2) for k in counts.values())
        score -= sum(comb(k,2) for deg in degrees for k in deg.values())
        assert score <= F(N*N,14) - F(N,2) + 32*n*n
        if n <= 18:
            direct = 0
            for a,b,c,d in combinations(range(n),4):
                direct += colors[a,b] == colors[c,d]
                direct += colors[a,c] == colors[b,d]
                direct += colors[a,d] == colors[b,c]
            assert direct == score
    print("Checked Fano colorings for n = 7 through 84.")
    print("Direct four-vertex count agrees through n = 18.")


if __name__ == "__main__":
    check_exact_bounds()
    check_fano_constructions()
    print("PASS: rational bounds and constructions.")
