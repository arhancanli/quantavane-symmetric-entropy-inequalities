"""Exact test of the two combinatorial statements of the paper, with integers and fractions only (standard library).

Points P_1..P_n are placed on the parabola y = x^2 at integer x. It bounds a convex set, so all chords lie in a convex disc.
The elementary interval I_a is the part of the parabola between P_a and P_(a+1); I_n is the part after P_n (and before P_1).

Part 1  Lemma on the weights: for random symmetric functions L with L(P,P) = 0 the weights w reproduce L.
Part 2  Proposition on the graph: for random weights w >= 0 the least cut of the graph of cells equals the least pairing of the
        end points of J, for every union J of elementary intervals.
Part 3  Monogamy and the cyclic inequalities for 5 and 7 parties, for random weights w >= 0.
Controls (wrong statements that must be rejected): A, some weights are negative; B, one test line is left out of the graph;
        C, a wrong inequality (last term of the cyclic inequality counted twice).
"""
import random
from collections import deque
from fractions import Fraction

rnd = random.Random(20261223)
ok = True


def report(name, tested, wrong, expected_wrong):
    global ok
    good = (wrong > 0) if expected_wrong else (wrong == 0)
    ok = ok and good and tested > 0
    print(f"{name}: {tested} tested, {wrong} wrong" + (" (control, must be > 0)" if expected_wrong else "")
          + ("" if good else "  FAILED"), flush=True)


def lengths(n, w):
    """L(P_a,P_b) = sum of w over pairs of intervals separated by P_a, P_b. Interval i = (P_i, P_(i+1))."""
    L = [[0] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            L[a][b] = L[b][a] = sum(w[i][j] for i in range(a, b) for j in range(n) if not a <= j < b)
    return L


def random_weights(n, low, high, zeros):
    w = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            w[i][j] = w[j][i] = 0 if rnd.random() < zeros else rnd.randint(low, high)
    return w


def entropy(n, L):
    """S(J) for J a bit mask of intervals: least pairing of the end points of J."""
    memo = {0: 0}

    def pair(T):
        if T not in memo:
            a = (T & -T).bit_length() - 1
            rest = T & (T - 1)
            memo[T] = min(L[a][b] + pair(rest & ~(1 << b)) for b in range(a + 1, n) if rest >> b & 1)
        return memo[T]

    def S(J):
        T = 0
        for a in range(n):
            if (J >> a & 1) != (J >> ((a - 1) % n) & 1):
                T |= 1 << a
        return pair(T)
    return S


def graph(n, w, omit=None):
    """Edges between cells, and the cell at each interval. A cell is a bit mask: bit k tells on which side of chord k it is."""
    while True:
        x = [0]
        for _ in range(n - 1):
            x.append(x[-1] + rnd.randint(200, 900))
        q = [rnd.randint(x[i] + 1, x[i + 1] - 1) for i in range(n - 1)] + [x[-1] + rnd.randint(100, 900)]
        chords = [(x[a], x[b]) for a in range(n) for b in range(a + 1, n)]
        cell = [sum(1 << k for k, (s, t) in enumerate(chords) if s < q[i] < t) for i in range(n)]
        edges, generic = {}, True
        for j in range(n):
            for i in range(j):
                if not w[i][j]:
                    continue
                u, v = q[i], q[j]
                # the chords st and uv meet at x = (uv - st)/(u + v - s - t) if and only if their ends alternate
                cross = sorted((Fraction(u * v - s * t, u + v - s - t), k) for k, (s, t) in enumerate(chords)
                               if (s < u < t) != (s < v < t))
                if len({c for c, _ in cross}) < len(cross):
                    generic = False
                here = cell[i]
                for _, k in cross:
                    there = here ^ (1 << k)
                    if (i, j) != omit:
                        e = (min(here, there), max(here, there))
                        edges[e] = edges.get(e, 0) + w[i][j]
                    here = there
                assert here == cell[j]
        if generic:
            return edges, cell


def least_cut(edges, cell, J, n):
    cap = {}
    def add(u, v, c, back):
        cap.setdefault(u, {})[v] = cap.get(u, {}).get(v, 0) + c
        cap.setdefault(v, {})[u] = cap.get(v, {}).get(u, 0) + back
    for (u, v), c in edges.items():
        add(u, v, c, c)
    big = 1 + sum(edges.values())
    for i in range(n):
        add('s', cell[i], big, 0) if J >> i & 1 else add(cell[i], 't', big, 0)
    flow = 0
    while True:
        prev, queue = {'s': None}, deque(['s'])
        while queue and 't' not in prev:
            u = queue.popleft()
            for v, c in cap[u].items():
                if c > 0 and v not in prev:
                    prev[v] = u
                    queue.append(v)
        if 't' not in prev:
            return flow
        path, v = [], 't'
        while prev[v] is not None:
            path.append((prev[v], v))
            v = prev[v]
        c = min(cap[u][v] for u, v in path)
        flow += c
        for u, v in path:
            cap[u][v] -= c
            cap[v][u] += c


def cyclic(S, party, last=1):
    """Cyclic inequality for an odd number n of parties, left side minus right side; n = 3 is monogamy."""
    n = len(party)
    k = n // 2
    def union(start, size):
        J = 0
        for i in range(size):
            J |= party[(start + i) % n]
        return J
    return sum(S(union(i, k + 1)) - S(union(i, k)) for i in range(n)) - last * S(union(0, n))


# Part 1
tested = wrong = 0
for n in range(2, 11):
    for _ in range(6):
        L = [[0] * n for _ in range(n)]
        for a in range(n):
            for b in range(a):
                L[a][b] = L[b][a] = rnd.randint(-50, 50)
        two_w = [[0 if i == j else L[i][j] + L[(i + 1) % n][(j + 1) % n] - L[i][(j + 1) % n] - L[(i + 1) % n][j]
                  for j in range(n)] for i in range(n)]
        M = lengths(n, two_w)
        for a in range(n):
            for b in range(a):
                tested += 1
                wrong += M[a][b] != 2 * L[a][b]
report("Part 1, weights reproduce L", tested, wrong, False)

# Part 2 and control B
tested = wrong = control = control_wrong = 0
for n, repetitions in ((4, 6), (5, 5), (6, 3)):
    for _ in range(repetitions):
        w = random_weights(n, 1, 30, 0.2)
        S = entropy(n, lengths(n, w))
        edges, cell = graph(n, w)
        pairs = [(i, j) for j in range(n) for i in range(j) if w[i][j]]
        bad_edges, bad_cell = graph(n, w, omit=rnd.choice(pairs))
        for J in range(1, 1 << (n - 1)):          # J and its complement have the same entropy
            tested += 1
            wrong += least_cut(edges, cell, J, n) != S(J)
            if n == 5:
                control += 1
                control_wrong += least_cut(bad_edges, bad_cell, J, n) != S(J)
report("Part 2, least cut equals least pairing", tested, wrong, False)
report("Control B, one test line left out", control, control_wrong, True)

# Part 3 and controls A, C
def run(low, last, samples):
    tested = wrong = 0
    for _ in range(samples):
        parties = rnd.choice((3, 5, 7))
        n = rnd.randint(parties + 1, 12)
        w = random_weights(n, low, 20, 0.3)
        L = lengths(n, w)
        if min(L[a][b] for a in range(n) for b in range(a)) <= 0:
            continue
        owner = list(range(parties + 1)) + [rnd.randrange(parties + 1) for _ in range(n - parties - 1)]
        rnd.shuffle(owner)                        # owner = parties is the purifier
        party = [sum(1 << i for i in range(n) if owner[i] == p) for p in range(parties)]
        tested += 1
        wrong += cyclic(entropy(n, L), party, last) < 0
    return tested, wrong

report("Part 3, monogamy and cyclic inequalities, 3 to 7 parties", *run(0, 1, 260), False)
report("Control A, negative weights allowed", *run(-12, 1, 260), True)
report("Control C, last term counted twice", *run(0, 2, 60), True)
print("RESULT ALL CHECKS PASSED" if ok else "RESULT SOME CHECKS DID NOT PASS")
