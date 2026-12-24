import csv
import statistics
from pathlib import Path
from dpll import random_3sat, solve as baseline, verify
from improved_dpll import solve as improved


def main():
    rows = []
    for n in (10, 20, 30, 40):
        for seed in range(40):
            formula = random_3sat(n, round(4.26*n), seed)
            a, _, old, _ = baseline(formula, n)
            b, model, new = improved(formula)
            if old.budget_hit:
                raise RuntimeError('Baseline budget exhausted')
            assert a == b
            assert not b or verify(formula, model)
            rows.append((n, seed, int(b), old.decisions, new.decisions))
    out = Path('results/random_comparison.csv')
    out.parent.mkdir(exist_ok=True)
    with out.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(('n', 'seed', 'sat', 'baseline_decisions', 'improved_decisions'))
        writer.writerows(rows)
    for n in (10, 20, 30, 40):
        group = [r for r in rows if r[0] == n]
        print(n, statistics.median(r[3] for r in group),
              statistics.median(r[4] for r in group))


if __name__ == '__main__':
    main()
