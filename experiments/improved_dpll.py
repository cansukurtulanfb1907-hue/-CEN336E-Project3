"""DPLL with fixed-point simplification and short-clause weighted branching."""
from collections import Counter
from dpll import Stats, _simplify


def pick_literal(formula):
    scores = Counter()
    for clause in formula:
        for lit in clause:
            scores[lit] += 2 ** (-len(clause))
    return max(scores, key=lambda lit: (scores[lit], -abs(lit), lit))


def solve(formula):
    stats = Stats()

    def search(clauses, model):
        model = model.copy()
        while True:
            if clauses is None or any(not c for c in clauses):
                stats.conflicts += 1
                return None
            if not clauses:
                return model
            lit = next((c[0] for c in clauses if len(c) == 1), None)
            if lit is None:
                seen = {l for c in clauses for l in c}
                lit = next((l for l in sorted(seen) if -l not in seen), None)
            if lit is None:
                break
            stats.propagations += 1
            model[abs(lit)] = lit > 0
            clauses = _simplify(clauses, lit)
        lit = pick_literal(clauses)
        stats.decisions += 1
        for branch in (lit, -lit):
            child_model = dict(model)
            child_model[abs(branch)] = branch > 0
            result = search(_simplify(clauses, branch), child_model)
            if result is not None:
                return result
        return None

    model = search(formula, {})
    return model is not None, model, stats
