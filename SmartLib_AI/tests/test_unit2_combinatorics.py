"""
Unit Tests for SmartLib AI - Unit 2: Counting and Combinatorics Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

import unittest
from modules.unit2_combinatorics import (
    addition_principle,
    multiplication_principle,
    calculate_factorial,
    calculate_permutations,
    calculate_combinations,
    generate_pascals_triangle,
    binomial_expansion,
    pigeonhole_principle,
    verify_induction_identity,
    get_wop_library_presets,
    demonstrate_well_ordering_principle,
)


class TestUnit2Combinatorics(unittest.TestCase):
    # --------------------------------------------------------------------------
    # 1. Fundamental Counting Principles
    # --------------------------------------------------------------------------
    def test_addition_principle(self):
        res = addition_principle([12, 15, 8], ["Math", "CS", "AI"])
        self.assertEqual(res["total"], 35)
        self.assertEqual(res["step_str"], "12 + 15 + 8")

    def test_addition_principle_invalid_raises(self):
        with self.assertRaises(ValueError):
            addition_principle([10, -5])

    def test_multiplication_principle(self):
        # 3 stages: pick 1 CS (4), 1 Math (3), 1 AI (2)
        res = multiplication_principle([4, 3, 2], ["CS", "Math", "AI"])
        self.assertEqual(res["total"], 24)

    def test_multiplication_principle_empty_input(self):
        # Empty product convention returns 1
        res = multiplication_principle([])
        self.assertEqual(res["total"], 1)
        self.assertIn("empty product", res["step_str"])

    def test_multiplication_principle_single_stage(self):
        res = multiplication_principle([7], ["Stage 1"])
        self.assertEqual(res["total"], 7)
        self.assertEqual(res["step_str"], "7")

    def test_multiplication_principle_zero_sized_stage(self):
        # When one stage has 0 choices, the total pipeline has 0 choices
        res = multiplication_principle([4, 0, 5])
        self.assertEqual(res["total"], 0)

    def test_multiplication_principle_negative_stage_raises(self):
        with self.assertRaises(ValueError):
            multiplication_principle([3, -1])

    def test_multiplication_principle_invalid_types_raises(self):
        with self.assertRaises(TypeError):
            multiplication_principle([3, "two"])  # string element
        with self.assertRaises(TypeError):
            multiplication_principle([3, 2.5])  # float element
        with self.assertRaises(TypeError):
            multiplication_principle([3, True])  # boolean element
        with self.assertRaises(TypeError):
            multiplication_principle("not_a_list")  # invalid container

    # --------------------------------------------------------------------------
    # 2. Factorials
    # --------------------------------------------------------------------------
    def test_factorial_valid(self):
        self.assertEqual(calculate_factorial(0)["result"], 1)
        self.assertEqual(calculate_factorial(1)["result"], 1)
        self.assertEqual(calculate_factorial(5)["result"], 120)
        self.assertEqual(calculate_factorial(6)["result"], 720)

    def test_factorial_negative_raises(self):
        with self.assertRaises(ValueError):
            calculate_factorial(-3)

    def test_factorial_non_integer_raises(self):
        with self.assertRaises(TypeError):
            calculate_factorial(4.5)  # type: ignore

    # --------------------------------------------------------------------------
    # 3. Permutations
    # --------------------------------------------------------------------------
    def test_permutations_basic(self):
        res = calculate_permutations(5, 2)
        self.assertEqual(res["result"], 20)  # 5 * 4 = 20

    def test_permutations_boundary_cases(self):
        # P(n, 0) = 1
        self.assertEqual(calculate_permutations(7, 0)["result"], 1)
        # P(n, n) = n!
        self.assertEqual(calculate_permutations(4, 4)["result"], 24)
        # P(n, 1) = n
        self.assertEqual(calculate_permutations(9, 1)["result"], 9)

    def test_permutations_r_greater_than_n_raises(self):
        with self.assertRaises(ValueError):
            calculate_permutations(3, 5)

    def test_permutations_negative_raises(self):
        with self.assertRaises(ValueError):
            calculate_permutations(-5, 2)
        with self.assertRaises(ValueError):
            calculate_permutations(5, -2)

    # --------------------------------------------------------------------------
    # 4. Combinations
    # --------------------------------------------------------------------------
    def test_combinations_basic(self):
        res = calculate_combinations(5, 2)
        self.assertEqual(res["result"], 10)  # 5! / (2! * 3!) = 10
        self.assertEqual(res["perm_result"], 20)

    def test_combinations_boundary_and_symmetry(self):
        # C(n, 0) = 1
        self.assertEqual(calculate_combinations(8, 0)["result"], 1)
        # C(n, n) = 1
        self.assertEqual(calculate_combinations(8, 8)["result"], 1)
        # C(n, 1) = n
        self.assertEqual(calculate_combinations(8, 1)["result"], 8)
        # Symmetry C(n, r) == C(n, n-r)
        self.assertEqual(
            calculate_combinations(10, 3)["result"],
            calculate_combinations(10, 7)["result"],
        )

    def test_combinations_r_greater_than_n_raises(self):
        with self.assertRaises(ValueError):
            calculate_combinations(4, 6)

    # --------------------------------------------------------------------------
    # 5. Binomial Theorem
    # --------------------------------------------------------------------------
    def test_pascals_triangle(self):
        triangle = generate_pascals_triangle(4)
        self.assertEqual(len(triangle), 5)  # rows 0, 1, 2, 3, 4
        self.assertEqual(triangle[0], [1])
        self.assertEqual(triangle[1], [1, 1])
        self.assertEqual(triangle[2], [1, 2, 1])
        self.assertEqual(triangle[3], [1, 3, 3, 1])
        self.assertEqual(triangle[4], [1, 4, 6, 4, 1])

    def test_binomial_expansion(self):
        exp = binomial_expansion("x", "y", 3)
        self.assertEqual(exp["coefficients"], [1, 3, 3, 1])
        self.assertEqual(len(exp["terms"]), 4)

    # --------------------------------------------------------------------------
    # 6. Pigeonhole Principle
    # --------------------------------------------------------------------------
    def test_pigeonhole_basic_collision(self):
        # 8 books across 7 racks: at least 1 rack has >= 2 books
        res = pigeonhole_principle(8, 7, "books", "racks")
        self.assertTrue(res["has_guaranteed_collision"])
        self.assertEqual(res["min_max_items"], 2)

    def test_pigeonhole_generalized(self):
        # 31 students across 7 categories: ceil(31/7) = 5
        res = pigeonhole_principle(31, 7, "students", "categories")
        self.assertEqual(res["min_max_items"], 5)

    def test_pigeonhole_invalid_inputs(self):
        with self.assertRaises(ValueError):
            pigeonhole_principle(10, 0)
        with self.assertRaises(ValueError):
            pigeonhole_principle(-5, 3)

    # --------------------------------------------------------------------------
    # 7. Mathematical Induction
    # --------------------------------------------------------------------------
    def test_induction_sum_integers(self):
        ind = verify_induction_identity("sum_integers", max_n=8)
        self.assertTrue(ind["base_valid"])
        for row in ind["verification_table"]:
            self.assertTrue(row["Matches"])
            self.assertEqual(row["LHS"], row["RHS"])

    def test_induction_sum_squares(self):
        ind = verify_induction_identity("sum_squares", max_n=6)
        self.assertTrue(ind["base_valid"])
        for row in ind["verification_table"]:
            self.assertTrue(row["Matches"])

    def test_induction_powers_of_two(self):
        ind = verify_induction_identity("powers_of_two", max_n=5)
        self.assertTrue(ind["base_valid"])
        for row in ind["verification_table"]:
            self.assertTrue(row["Matches"])

    # --------------------------------------------------------------------------
    # 8. Well Ordering Principle (WOP)
    # --------------------------------------------------------------------------
    def test_well_ordering_principle_valid_subset(self):
        res = demonstrate_well_ordering_principle([14, 7, 23, 3, 19, 3])
        self.assertTrue(res["is_well_ordered"])
        self.assertEqual(res["least_element"], 3)
        self.assertEqual(res["greatest_element"], 23)
        self.assertEqual(res["subset"], [3, 7, 14, 19, 23])

    def test_well_ordering_principle_rejects_empty_and_negative(self):
        with self.assertRaises(ValueError):
            demonstrate_well_ordering_principle([])
        with self.assertRaises(ValueError):
            demonstrate_well_ordering_principle([5, -1, 3])
        with self.assertRaises(ValueError):
            demonstrate_well_ordering_principle([True, 2])  # type: ignore

    def test_wop_library_presets(self):
        presets = get_wop_library_presets()
        self.assertGreaterEqual(len(presets), 2)
        for name, cfg in presets.items():
            res = demonstrate_well_ordering_principle(cfg["subset"], name)
            self.assertEqual(res["least_element"], min(cfg["subset"]))


if __name__ == "__main__":
    unittest.main()

