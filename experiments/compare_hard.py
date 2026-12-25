import csv
from pathlib import Path
from time import perf_counter

from dpll import solve as baseline
from improved_dpll import solve as improved
from hard_instances import pigeonhole


def main():
    rows = []

    for holes in range(2, 7):
        pigeons = holes + 1
        formula = pigeonhole(pigeons, holes)
        n = pigeons * holes

        start = perf_counter()
        a, _, old, _ = baseline(formula, n)
        baseline_time = perf_counter() - start

        if old.budget_hit:
            raise RuntimeError("Baseline budget exhausted")

        start = perf_counter()
        b, _, new = improved(formula)
        improved_time = perf_counter() - start

        assert a == b == False

        rows.append([
            pigeons,
            holes,
            n,
            len(formula),
            old.decisions,
            new.decisions,
            baseline_time,
            improved_time
        ])

        print(f"\nPHP({pigeons}, {holes})")
        print(f"Variables: {n}")
        print(f"Clauses: {len(formula)}")
        print(f"Baseline decisions: {old.decisions}")
        print(f"Improved decisions: {new.decisions}")
        print(f"Baseline time: {baseline_time:.6f} s")
        print(f"Improved time: {improved_time:.6f} s")

    out = Path("results/hard_comparison.csv")
    out.parent.mkdir(exist_ok=True)

    with out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "pigeons",
            "holes",
            "variables",
            "clauses",
            "baseline_decisions",
            "improved_decisions",
            "baseline_seconds",
            "improved_seconds"
        ])
        writer.writerows(rows)

    print(f"\nResults saved to {out}")


if __name__ == "__main__":
    main()
