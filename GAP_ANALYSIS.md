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

## 8. Formal Gap Register

| Gap | Missing Step | Evidence |
|-----|--------------|----------|
| GAP 1 | Polynomial bound on total search nodes | Pigeonhole experiments and binary-tree analysis |

A polynomial bound on search depth does not imply a
polynomial bound on total search-tree size.

## 9. Complexity-Theoretic Barriers

### Relativization

Baker, Gill and Solovay demonstrated that there exist
oracles relative to which P = NP and other oracles
relative to which P != NP.

The proposed DPLL approach operates directly on the
syntactic structure of explicit CNF formulas.

It has not been established that the proposed argument
relativizes. Therefore, relativization is not identified
as the direct cause of its failure.

### Natural Proofs

The natural proofs barrier concerns a broad class of
circuit lower-bound techniques under cryptographic
assumptions.

This project attempts to construct a polynomial-time
SAT algorithm rather than prove general circuit
lower bounds.

Therefore, the natural proofs barrier does not directly
invalidate the proposed construction.

### Algebrization

Algebrization extends the limitations of relativization
to certain algebraic proof techniques.

The proposed algorithm does not use algebraic
extensions or arithmetization.

No claim is made that this approach overcomes
the algebrization barrier.

### Overall Assessment

The immediate obstacle is the missing polynomial
search-tree bound.

The three known barriers provide theoretical context,
but none has been established as the direct reason
this particular proof attempt fails.

## 10. Comparison with Problems in P

The 2-SAT problem is known to be solvable in polynomial
time using implication graphs and strongly connected
components.

A branching algorithm may still perform unnecessary
search on problems that have polynomial-time solutions.

Therefore, inefficient behavior of a particular solver
does not establish that the underlying problem is
outside P.

## 11. Final Random SAT Statistics

| Variables | Baseline Median | Improved Median | Reduction |
|-----------|-----------------|-----------------|-----------|
| 10 | 4 | 4 | 2.44% |
| 20 | 7 | 7 | 8.33% |
| 30 | 16 | 14 | 13.34% |
| 40 | 22 | 18 | 21.07% |

Across all 160 instances:

- Baseline branching decisions: 2357
- Improved branching decisions: 1983
- Total reduction: 15.87%
- Improved instances: 85
- Equal instances: 46
- Worse instances: 29

The increasing reduction across the tested variable
counts is an empirical observation, not an asymptotic
complexity guarantee.

The improvement measures branching decisions rather
than total execution time.
