import itertools
import unittest
from dpll import random_3sat, verify
from improved_dpll import solve


def brute_force(formula, n):
    return any(verify(formula, dict(zip(range(1, n+1), bits)))
               for bits in itertools.product((False, True), repeat=n))


class SolverTests(unittest.TestCase):
    def check_formula(self, formula, n):
        sat, model, _ = solve(formula)
        self.assertEqual(sat, brute_force(formula, n), formula)
        if sat:
            self.assertTrue(verify(formula, model))

    def test_exhaustive_two_variables(self):
        clauses = [(), (1,), (-1,), (2,), (-2,),
                   (1, 2), (1, -2), (-1, 2), (-1, -2)]
        for mask in range(1 << len(clauses)):
            self.check_formula([c for i, c in enumerate(clauses)
                                if mask & (1 << i)], 2)

    def test_random(self):
        for n in range(3, 9):
            for seed in range(50):
                self.check_formula(random_3sat(n, 4*n, seed), n)


if __name__ == '__main__':
    unittest.main()
