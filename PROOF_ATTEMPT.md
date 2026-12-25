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

## 7. Formal Claims and Lemmas

### Claim 1: Branching preserves satisfiability

For any CNF formula F and unassigned variable x:

SAT(F) = SAT(F|x=0) OR SAT(F|x=1).

Proof:
Every satisfying assignment assigns either true or false
to x. Therefore, at least one restricted formula must
be satisfiable if F is satisfiable.

Conversely, a satisfying assignment of either restricted
formula can be extended to satisfy F.

### Lemma 1: Polynomial search-path depth

Every search path contains at most n branching decisions,
where n is the number of variables.

Proof:
Each branching decision assigns a previously unassigned
variable. Simplification may assign additional variables,
but it does not introduce new variables.

Therefore, a single search path cannot contain more
than n branching decisions.

### Lemma 2: Proposed polynomial search-tree bound

The proposed hypothesis is that weighted branching and
repeated simplification restrict the total number of
search nodes to O(L^k), for a fixed constant k.

If this hypothesis holds for every SAT formula, and each
node requires polynomial processing time, the complete
algorithm runs in polynomial time.

[GAP 1]

Lemma 1 establishes a bound on search depth, not on
the total number of search nodes.

A binary tree of depth n may contain 2^(n+1)-1 nodes.

Consequently, Lemma 2 remains unproved.

## 8. Formal Objective and Computational Model

The computational model is a deterministic Turing machine.

The objective is to establish:

There exist a deterministic algorithm A and constants
c > 0 and k >= 1 such that, for every encoded CNF formula F:

1. A(F) correctly decides whether F is satisfiable.
2. T_A(F) <= c * (|F|+1)^k.

A correctness counterexample or a proved superpolynomial
worst-case lower bound for A would invalidate this
specific algorithmic approach.

Such a result would not disprove P = NP in general.
