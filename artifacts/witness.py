"""Small exhaustive audit of the two random-set properties and negative controls."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
import sys

params = json.load(sys.stdin)
assert params["branching"] == params["depth"] == 2

# Six node colors, four leaves. The bounds are checked even when all past
# path colors, including their prefix identities, have been revealed.
C = params["witness_colors"]
edges = [(0,), (1,), (0, 0), (0, 1), (1, 0), (1, 1)]
leaves = edges[2:]


def audit(mode):
    history_sizes = Counter()
    hits = defaultdict(Counter)
    min_cover = 2
    for assignment in product(range(C), repeat=len(edges)):
        colors = dict(zip(edges, assignment))
        def coordinate(node):
            return len(node), node[-1], colors[node]
        paths = [[coordinate(leaf[:r]) for r in (1, 2)] for leaf in leaves]
        past = ()
        for t, leaf in enumerate(leaves):
            right = [leaf[:r] + (j,) for r in range(2)
                     for j in range(leaf[r] + 1, 2)]
            chosen = set(map(coordinate, right))
            if mode != "omit_leaf":
                chosen.add(coordinate(leaf))
            if mode == "use_past" and t:
                chosen.add(paths[0][0])
            min_cover = min(min_cover, *(sum(c in chosen for c in row) for row in paths[t:]))
            history_sizes[past] += 1
            hits[past].update(chosen)
            past = past + (tuple(paths[t]),)
    max_prob = max(Fraction(n, history_sizes[h])
                   for h, counts in hits.items() for n in counts.values())
    return [str(Fraction(min_cover, 2)), str(max_prob)]


print(json.dumps({mode: audit(mode) for mode in ("full", "omit_leaf", "use_past")},
                 sort_keys=True))
