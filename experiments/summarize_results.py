import csv
import statistics
from pathlib import Path


def main():
    with open("results/random_comparison.csv") as f:
        rows = list(csv.DictReader(f))

    summary = []

    for n in (10, 20, 30, 40, "ALL"):
        group = rows if n == "ALL" else [
            r for r in rows if int(r["n"]) == n
        ]

        old = [int(r["baseline_decisions"]) for r in group]
        new = [int(r["improved_decisions"]) for r in group]

        summary.append([
            n,
            len(group),
            statistics.median(old),
            statistics.median(new),
            sum(old),
            sum(new),
            sum(b < a for a, b in zip(old, new)),
            sum(b == a for a, b in zip(old, new)),
            sum(b > a for a, b in zip(old, new)),
            round(100 * (sum(old) - sum(new)) / sum(old), 2)
        ])

    out = Path("results/random_summary.csv")

    with out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "variables",
            "instances",
            "baseline_median",
            "improved_median",
            "baseline_total",
            "improved_total",
            "improved",
            "equal",
            "worse",
            "reduction_percent"
        ])
        writer.writerows(summary)

    print(f"Summary saved to {out}")


if __name__ == "__main__":
    main()
