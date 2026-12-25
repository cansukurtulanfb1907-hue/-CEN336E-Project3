# Gap Analysis

## 1. Missing Worst-Case Bound

The main gap in the proof attempt is the absence of a
polynomial upper bound on the number of search nodes.

Reducing branching decisions on selected instances does not
guarantee polynomial-time performance on every SAT formula.

## 2. Random SAT Experiments

The experiment included 160 random 3-SAT instances:

- 40 instances with 10 variables.
- 40 instances with 20 variables.
- 40 instances with 30 variables.
- 40 instances with 40 variables.

Both solvers returned consistent satisfiability results.

The improved solver required fewer branching decisions on
many instances, although it performed worse on some instances.

These results demonstrate practical improvements in branching
behavior, but they do not establish a worst-case guarantee.

## 3. Hard SAT Experiments

Unsatisfiable pigeonhole formulas were used to investigate
the limitations of the proposed algorithm.

| Pigeons | Holes | Variables | Baseline | Improved |
|---------|-------|-----------|----------|----------|
| 3       | 2     | 6         | 1        | 1        |
| 4       | 3     | 12        | 5        | 5        |
| 5       | 4     | 20        | 23       | 23       |
| 6       | 5     | 30        | 119      | 119      |
| 7       | 6     | 42        | 719      | 719      |

Both algorithms explored the same number of branching
decisions on every tested pigeonhole instance.

The observed decision counts follow the pattern:

D(h) = h! - 1

where h is the number of holes.

The corresponding observed recurrence is:

D(h) = h * D(h-1) + h - 1

with D(2) = 1.

If this recurrence were established for arbitrarily large
instances, it would demonstrate superpolynomial branching
growth for this solver on this family.

However, the recurrence is currently an experimental
observation rather than a formally proved result.

## 4. Runtime Limitations

For the largest tested pigeonhole instance, the baseline
solver required approximately 0.020798 seconds, while the
improved solver required approximately 0.025641 seconds.

The additional heuristic calculations did not reduce
branching decisions on this instance.

These measurements were obtained from individual runs and
may vary depending on hardware and system conditions.

## 5. Experimental Limitations

- Only a finite number of instances were tested.
- Random instances cannot represent all possible SAT formulas.
- Branching decisions are not identical to total running time.
- The observed factorial pattern has not been formally proved.
- Solver correctness tests cannot establish polynomial complexity.

## 6. Possible Future Improvements

Further research could investigate:

- Conflict-driven clause learning.
- Memoization of previously explored states.
- Symmetry-breaking techniques.
- Alternative variable-selection heuristics.
- Formal analysis of the search-tree size.

These techniques may improve practical performance, but
their use alone does not establish P = NP.

## 7. Conclusion

The proposed improvements provide practical benefits on
some random SAT instances.

Nevertheless, the hard-instance experiments reveal that
the branching problem remains unresolved.

The project does not prove P = NP or P != NP.
The main unresolved issue is establishing a polynomial
worst-case bound for a correct SAT algorithm.
