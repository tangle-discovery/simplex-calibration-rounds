"""Independent node-index audit via subtrees as intervals of leaf times."""
from fractions import Fraction
import json
import sys

params = json.load(sys.stdin)
assert params["branching"] == params["depth"] == 2

# The integer for a node is its index in a binary heap, starting with root 1.
leaves = range(4, 8)
parents = [[t//2, t] for t in leaves]
answers = {}
for mode in ("full", "omit_leaf", "use_past"):
    min_weight, max_chance = 1, 0
    for t in leaves:
        history = {n for leaf, path in zip(leaves, parents) if leaf < t for n in path}
        selected = {n+1 for n in (t//2, t) if n % 2 == 0}
        if mode != "omit_leaf":
            selected.add(t)
        if mode == "use_past" and t > 4:
            selected.add(2)
        for s in leaves:
            if s >= t:
                min_weight = min(min_weight, Fraction(len(selected & {s//2, s}), 2))
        # At a given depth and digit, unseen node colors are independent uniforms.
        groups = {(n.bit_length(), n % 2) for n in selected}
        for depth, digit in groups:
            nodes = {n for n in selected if (n.bit_length(), n % 2) == (depth, digit)}
            cap = 1 if nodes & history else 1 - Fraction(params["witness_colors"] - 1, params["witness_colors"])**len(nodes)
            max_chance = max(cap, max_chance)
    answers[mode] = [str(min_weight), str(max_chance)]
print(json.dumps(answers, sort_keys=True))
