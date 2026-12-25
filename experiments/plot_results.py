import csv
import statistics
from pathlib import Path

import matplotlib.pyplot as plt


RESULTS = Path("results")


def read_csv(filename):
    with (RESULTS / filename).open() as f:
        return list(csv.DictReader(f))


def plot_random():
    rows = read_csv("random_comparison.csv")
    sizes = sorted({int(r["n"]) for r in rows})

    baseline = []
    improved = []

    for n in sizes:
        group = [r for r in rows if int(r["n"]) == n]

        baseline.append(statistics.median(
            int(r["baseline_decisions"]) for r in group
        ))

        improved.append(statistics.median(
            int(r["improved_decisions"]) for r in group
        ))

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, baseline, "o-", label="Baseline DPLL")
    plt.plot(sizes, improved, "s--", label="Improved DPLL")
    plt.xlabel("Number of variables")
    plt.ylabel("Median branching decisions")
    plt.title("Random 3-SAT Solver Comparison")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(RESULTS / "random_decisions.png", dpi=200)
    plt.close()


def plot_hard():
    rows = read_csv("hard_comparison.csv")

    holes = [int(r["holes"]) for r in rows]
    baseline = [int(r["baseline_decisions"]) for r in rows]
    improved = [int(r["improved_decisions"]) for r in rows]

    plt.figure(figsize=(8, 5))
    plt.plot(holes, baseline, "o-", label="Baseline DPLL")
    plt.plot(holes, improved, "s--", label="Improved DPLL")
    plt.xlabel("Number of holes")
    plt.ylabel("Branching decisions (log scale)")
    plt.yscale("log")
    plt.title("Decision Growth on Pigeonhole Instances")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(RESULTS / "hard_decisions.png", dpi=200)
    plt.close()

    baseline_time = [float(r["baseline_seconds"]) for r in rows]
    improved_time = [float(r["improved_seconds"]) for r in rows]

    plt.figure(figsize=(8, 5))
    plt.plot(holes, baseline_time, "o-", label="Baseline DPLL")
    plt.plot(holes, improved_time, "s--", label="Improved DPLL")
    plt.xlabel("Number of holes")
    plt.ylabel("Running time in seconds (log scale)")
    plt.yscale("log")
    plt.title("Running Time on Pigeonhole Instances")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(RESULTS / "hard_runtime.png", dpi=200)
    plt.close()


if __name__ == "__main__":
    plot_random()
    plot_hard()
    print("All three plots generated successfully.")
