from itertools import combinations
from dpll import solve as baseline, verify
from improved_dpll import solve as improved


def pigeonhole(pigeons, holes):
    if pigeons < 1 or holes < 1:
        raise ValueError("Positive dimensions required")

    def var(p, h):
        return p * holes + h + 1

    clauses = []

    # Every pigeon must occupy at least one hole.
    for p in range(pigeons):
        clauses.append([var(p, h) for h in range(holes)])

    # Two pigeons cannot occupy the same hole.
    for h in range(holes):
        for p1, p2 in combinations(range(pigeons), 2):
            clauses.append([-var(p1, h), -var(p2, h)])

    return clauses


def main():
    cases = [
        (2, 2, True),
        (3, 3, True),
        (2, 1, False),
        (3, 2, False),
        (4, 3, False),
    ]

    for pigeons, holes, expected in cases:
        formula = pigeonhole(pigeons, holes)
        n = pigeons * holes

        a, _, old, _ = baseline(formula, n)
        b, model, new = improved(formula)

        assert not old.budget_hit
        assert a == b == expected
        assert not b or verify(formula, model)

        print(
            f"PHP({pigeons}, {holes}): "
            f"{'SAT' if b else 'UNSAT'} - PASS"
        )


if __name__ == '__main__':
    main()
