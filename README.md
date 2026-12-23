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
Initial research and project setup.
