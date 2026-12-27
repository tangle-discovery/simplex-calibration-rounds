"""Enumerate complete color trees modulo permutations, then all level draws."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
import sys

cfg = json.load(sys.stdin)
d, colors = cfg["classes"], cfg["colors"]
assert cfg["depth"] == cfg["branching"] == 2 and d == 4 * colors
assert cfg["horizons"] == [1, 2, 3, 4]
uniform = (F(1, d),) * d
vertex = [tuple(F(i == j) for i in range(d)) for j in range(d)]


def weighted_average(points, weights):
    return tuple(sum(w * p[i] for w, p in zip(weights, points)) / sum(weights)
                 for i in range(d))


def announcements(name, past):
    if name == "Peng" or not past:
        return [(uniform, F(1))]
    if name == "TreeCal":
        # For each level use completed sibling intervals of the current parent.
        bins = []
        for width in (2, 1):
            child_start = len(past) // width * width
            parent_start = len(past) // (2 * width) * (2 * width)
            window = past[parent_start:child_start]
            p = weighted_average(window, [F(1)] * len(window)) if window else uniform
            bins.append((p, F(1, 2)))
        return bins
    assert name == "Harmonic"
    stored = []
    for k in range(len(past)):
        weights = [F(1, 2 * (k - j) + 1) for j in range(k + 1)]
        stored.append(weighted_average(past[:k+1], weights))
    replay = [F(1, 2 * (len(past) - j) - 1) for j in range(len(past))]
    return [(p, w / sum(replay)) for p, w in zip(stored, replay)]


def score(name, sequence):
    residual = defaultdict(lambda: [F(0)] * d)
    scores = []
    for t, y in enumerate(sequence):
        for p, weight in announcements(name, sequence[:t]):
            for i in range(d):
                residual[p][i] += weight * (y[i] - p[i])
        scores.append(sum(abs(v) for values in residual.values() for v in values))
    return scores


totals = {name: [F(0)] * 4 for name in ("Harmonic", "Peng", "TreeCal")}
probability = F(0)
for changes in product((0, 1), repeat=2):
    # changes[j] says whether the two depth-two colors for digit j differ.
    multiplicity = (colors - 1) ** sum(changes)
    nodes = [(i * colors, (2 + j) * colors + (changes[j] if i else 0))
             for i, j in product(range(2), repeat=2)]
    for levels in product((0, 1), repeat=4):
        outcomes = [vertex[nodes[t][r]] for t, r in enumerate(levels)]
        mass = F(multiplicity, colors**2 * 2**4)
        probability += mass
        for name, total in totals.items():
            for t, value in enumerate(score(name, outcomes)):
                total[t] += mass * value
assert probability == 1
print(json.dumps({key: list(map(str, values)) for key, values in totals.items()},
                 sort_keys=True))
