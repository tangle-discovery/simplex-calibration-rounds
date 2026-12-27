"""Branch on observable histories. Encode forecasts as primitive count vectors."""
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from math import gcd
import json
import sys

params = json.load(sys.stdin)
n = params["classes"]
m = params["colors"]
assert (params["depth"], params["branching"], n) == (2, 2, 4*m)
assert params["horizons"] == list(range(1, 5))


def normalized_counts(observations, coefficients):
    counts = [0] * n
    for i, k in zip(observations, coefficients):
        counts[i] += k
    divisor = reduce(gcd, counts)
    return tuple(x // divisor for x in counts)


def table(seq):
    # Unroll the published rules for four rounds. Each row lists (bin, weight).
    u = (1,) * n
    first = normalized_counts(seq, [1])
    third = normalized_counts(seq[2:], [1])
    first_two = normalized_counts(seq, [1, 1])
    smooth_two = normalized_counts(seq, [1, 3])
    smooth_three = normalized_counts(seq, [3, 5, 15])
    half = Q(1, 2)
    return {
        "Harmonic": [[(u, 1)], [(first, 1)],
                     [(first, Q(1, 4)), (smooth_two, Q(3, 4))],
                     [(first, Q(3, 23)), (smooth_two, Q(5, 23)),
                      (smooth_three, Q(15, 23))]],
        "TreeCal": [[(u, 1)], [(u, half), (first, half)],
                    [(first_two, half), (u, half)],
                    [(first_two, half), (third, half)]],
        "Peng": [[(u, 1)] for _ in seq],
    }


def cal(seq, rows):
    bins = {p for row in rows for p, weight in row}
    result = Q(0)
    for p in bins:
        assigned = Counter()
        for x, row in zip(seq, rows):
            assigned[x] += sum(w for key, w in row if key == p)
        total = sum(assigned.values())
        result += sum(abs(assigned[i] - total * Q(count, sum(p)))
                      for i, count in enumerate(p))
    return result


def histories(seq=(), node_colors=None, mass=Q(1)):
    if len(seq) == 4:
        yield seq, mass
        return
    if node_colors is None:
        node_colors = {}
    i, j = divmod(len(seq), 2)
    # For each of the two possible observed levels, expose only its node color.
    for group, node in ((i, (i,)), (2 + j, (i, j))):
        if node in node_colors:
            choices = [(node_colors[node], Q(1))]
        else:
            used = {color for key, color in node_colors.items()
                    if (key[0] if len(key) == 1 else 2 + key[1]) == group}
            choices = [(c, Q(1, m)) for c in sorted(used)]
            if len(used) < m:
                choices.append((len(used), Q(m - len(used), m)))
        for c, prob in choices:
            updated = dict(node_colors)
            updated[node] = c
            yield from histories(seq + (group*m + c,), updated, mass * prob / 2)


scores = {name: [Q(0)] * 4 for name in ("Peng", "Harmonic", "TreeCal")}
total_mass = Q(0)
for seq, mass in histories():
    total_mass += mass
    for name, rows in table(seq).items():
        for k in params["horizons"]:
            scores[name][k-1] += mass * cal(seq[:k], rows[:k])
assert total_mass == 1
print(json.dumps({name: [str(x) for x in xs] for name, xs in scores.items()},
                 sort_keys=True))
