# CEN336E - Project 3: P versus NP

## Student Information
- Name: Cansu Kurtulan
- Student ID: 820240732
- Course: Analysis of Algorithms II

## Position
This project attempts to prove P = NP.

## Attack Route
Route 4 - Build a Fast Solver.

## Motivation
I chose this approach because I wanted to investigate whether
improving an existing SAT solver could lead to a polynomial-time
algorithm. The project will examine the limitations of DPLL
through mathematical reasoning and computational experiments.

## Formal Statement
The objective is to construct a deterministic algorithm A
that correctly decides SAT for every input formula F, with
a running time bounded by O(|F|^k) for some fixed constant k.

Since SAT is NP-complete, such an algorithm would imply P = NP.

## Project Plan
- Improve the baseline DPLL solver.
- Test correctness against brute-force search.
- Construct difficult SAT instances.
- Analyze the running time.
- Identify gaps in the proof attempt.
- Document experiments and AI-assisted analysis.

## Status
The implementation, correctness tests, experiments and
proof-gap analysis have been completed.

The proposed improvements reduce branching decisions on
many random SAT instances, but do not establish a
polynomial-time worst-case bound.

This project does not prove P = NP or P != NP.

## Repository Structure

- README.md: Project overview and reproduction instructions.
- PROOF_ATTEMPT.md: Mathematical claims and proof attempt.
- GAP_ANALYSIS.md: Missing proof steps and experimental evidence.
- AI_LOG.md: AI interaction and critical analysis.
- experiments/: Solver implementations and experiment scripts.
- results/: Experimental measurements, summaries and figures.

## Requirements

- Python 3
- Matplotlib

Install the plotting dependency with:

    python3 -m pip install matplotlib

## Reproducing the Experiments

Run the following commands from the repository root.

### Correctness Tests

    python3 experiments/test_improved.py
    python3 experiments/hard_instances.py

### Random SAT Comparison

    python3 experiments/compare_solvers.py

### Hard SAT Comparison

    python3 experiments/compare_hard.py

### Statistical Summary

    python3 experiments/summarize_results.py

### Generate All Figures

    python3 experiments/plot_results.py

The generated CSV files and figures are stored in results/.

## Experimental Results

The random SAT experiment included 160 instances.

| Variables | Baseline Median | Improved Median | Reduction |
|-----------|-----------------|-----------------|-----------|
| 10 | 4 | 4 | 2.44% |
| 20 | 7 | 7 | 8.33% |
| 30 | 16 | 14 | 13.34% |
| 40 | 22 | 18 | 21.07% |

Overall branching decisions:

- Baseline DPLL: 2357
- Improved DPLL: 1983
- Reduction: 15.87%
- Improved instances: 85
- Equal instances: 46
- Worse instances: 29

The reduction measures branching decisions, not runtime.

## Figures

### Random SAT Branching Decisions

![Random SAT comparison](results/random_decisions.png)

### Hard Instance Branching Decisions

![Hard instance decisions](results/hard_decisions.png)

### Hard Instance Running Time

![Hard instance runtime](results/hard_runtime.png)

## Limitations

Both algorithms required identical branching decision
counts on the tested unsatisfiable pigeonhole formulas.

The observed growth suggests that the branching problem
remains unresolved.

Finite experiments cannot establish a polynomial-time
worst-case guarantee or prove P != NP.

## Conclusion

The improved DPLL algorithm provides practical benefits
on many tested random SAT instances.

However, a polynomial bound on the total search-tree
size has not been established.

The proof attempt remains incomplete.

## AI Assistance

AI assistance was used during implementation, analysis
and documentation. Details are recorded in AI_LOG.md.
