# Proof Attempt: P = NP

## 1. Objective

The objective of this project is to investigate whether an
improved deterministic DPLL algorithm can solve SAT in
polynomial time.

Since SAT is NP-complete, a deterministic polynomial-time
algorithm for SAT would imply P = NP.

## 2. Proposed Approach

The original DPLL algorithm was improved using:

- Weighted branching decisions.
- Repeated formula simplification.
- Unit propagation.
- Pure literal elimination.

The main idea was to reduce unnecessary branching by selecting
variables that have a greater influence on the remaining formula.

## 3. Correctness

Unit propagation preserves satisfiability because a unit clause
must be satisfied by every satisfying assignment.

Pure literal elimination preserves satisfiability because a
variable that appears with only one polarity can be assigned
to satisfy all clauses containing that literal.

Branching considers both possible assignments of a selected
variable. Therefore, changing the branching order does not
remove possible satisfying assignments.

The implemented solver was also tested against exhaustive
brute-force search on small instances.

## 4. Complexity Analysis

Let n be the number of variables and L be the encoded input
length of a SAT formula.

In the worst case, DPLL may explore both branches of a variable.
A general upper-bound recurrence is:

T(n, L) <= 2T(n-1, L) + poly(L)

This gives an exponential upper bound of the form:

T(n, L) = O(2^n * poly(L))

The improved branching heuristic may reduce the actual number
of explored branches, but this upper bound does not establish
polynomial-time complexity.

## 5. Required Polynomial Bound

To complete the proof, it would be necessary to establish that
the total number of explored search nodes is bounded by O(L^k)
for some fixed constant k, for every possible SAT formula.

The experiments investigate whether the proposed improvements
provide evidence for such a bound.

## 6. Outcome

The improved algorithm reduced branching decisions on many
random SAT instances.

However, the pigeonhole experiments showed that both algorithms
required the same number of branching decisions on all tested
hard instances.

Therefore, the proposed approach does not establish a
polynomial-time algorithm for SAT.

The proof attempt remains incomplete, and P = NP has not
been proved.
