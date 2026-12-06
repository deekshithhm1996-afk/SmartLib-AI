"""
Unit Tests for SmartLib AI - Unit 4: Recurrence Relations Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

import unittest
from modules.unit4_recurrence import (
    solve_first_order_recurrence,
    solve_second_order_recurrence,
    get_library_recurrence_presets,
    build_live_library_recurrence_scenarios,
)


class TestUnit4Recurrence(unittest.TestCase):
    # --------------------------------------------------------------------------
    # 1. First-Order Recurrence Relations
    # --------------------------------------------------------------------------
    def test_first_order_homogeneous_geometric(self):
        # a_n = 2 * a_{n-1}, a_0 = 3 => a_n = 3 * 2^n
        res = solve_first_order_recurrence(c=2.0, d=0.0, a0=3.0, num_terms=6)
        self.assertTrue(res["is_homogeneous"])
        self.assertEqual(res["terms"], [3.0, 6.0, 12.0, 24.0, 48.0, 96.0])

    def test_first_order_arithmetic(self):
        # c = 1: a_n = 1 * a_{n-1} + 5, a_0 = 10 => a_n = 10 + 5n
        res = solve_first_order_recurrence(c=1.0, d=5.0, a0=10.0, num_terms=5)
        self.assertEqual(res["terms"], [10.0, 15.0, 20.0, 25.0, 30.0])
        self.assertIn("Arithmetic", res["solution_type"])

    def test_first_order_non_homogeneous(self):
        # a_n = 2 * a_{n-1} + 1, a_0 = 1 => terms: 1, 3, 7, 15, 31 (2^(n+1) - 1)
        res = solve_first_order_recurrence(c=2.0, d=1.0, a0=1.0, num_terms=5)
        self.assertFalse(res["is_homogeneous"])
        self.assertEqual(res["terms"], [1.0, 3.0, 7.0, 15.0, 31.0])

    def test_first_order_invalid_num_terms_raises(self):
        with self.assertRaises(ValueError):
            solve_first_order_recurrence(c=2.0, d=0.0, a0=1.0, num_terms=0)
        with self.assertRaises(ValueError):
            solve_first_order_recurrence(c=2.0, d=0.0, a0=1.0, num_terms=150)

    # --------------------------------------------------------------------------
    # 2. Second-Order Recurrence Relations
    # --------------------------------------------------------------------------
    def test_second_order_distinct_real_roots_fibonacci(self):
        # Classic Fibonacci: a_n = a_{n-1} + a_{n-2}, a0 = 1, a1 = 1
        # r^2 - r - 1 = 0 => Delta = 5 > 0
        res = solve_second_order_recurrence(c1=1.0, c2=1.0, a0=1.0, a1=1.0, num_terms=7)
        self.assertIn("Distinct Real Roots", res["root_case"])
        self.assertEqual(res["terms"], [1.0, 1.0, 2.0, 3.0, 5.0, 8.0, 13.0])

    def test_second_order_distinct_real_roots_general(self):
        # a_n = 5 * a_{n-1} - 6 * a_{n-2}, a_0 = 1, a_1 = 4
        # r^2 - 5r + 6 = 0 => (r - 2)(r - 3) = 0 => r1 = 3, r2 = 2
        # a_n = 2 * 3^n - 2^n => n=0: 1, n=1: 4, n=2: 14, n=3: 46, n=4: 146
        res = solve_second_order_recurrence(c1=5.0, c2=-6.0, a0=1.0, a1=4.0, num_terms=5)
        self.assertIn("Distinct Real Roots", res["root_case"])
        self.assertEqual(res["terms"], [1.0, 4.0, 14.0, 46.0, 146.0])

    def test_second_order_repeated_root(self):
        # a_n = 4 * a_{n-1} - 4 * a_{n-2}, a_0 = 1, a_1 = 4
        # r^2 - 4r + 4 = 0 => (r - 2)^2 = 0 => Delta = 0, r = 2
        # a_n = (A + Bn) * 2^n => a0 = 1 => A = 1, a1 = 4 => (1+B)*2 = 4 => B = 1 => a_n = (1+n)*2^n
        # n=0: 1, n=1: 4, n=2: 12, n=3: 32
        res = solve_second_order_recurrence(c1=4.0, c2=-4.0, a0=1.0, a1=4.0, num_terms=5)
        self.assertIn("Repeated Real Root", res["root_case"])
        self.assertEqual(res["terms"], [1.0, 4.0, 12.0, 32.0, 80.0])

    def test_second_order_complex_roots(self):
        # a_n = 2 * a_{n-1} - 2 * a_{n-2}, a_0 = 1, a_1 = 2
        # r^2 - 2r + 2 = 0 => Delta = 4 - 8 = -4 < 0
        # roots = 1 +- i
        res = solve_second_order_recurrence(c1=2.0, c2=-2.0, a0=1.0, a1=2.0, num_terms=6)
        self.assertIn("Complex Conjugate", res["root_case"])
        self.assertEqual(res["terms"][:3], [1.0, 2.0, 2.0])

    def test_second_order_invalid_inputs(self):
        with self.assertRaises(ValueError):
            solve_second_order_recurrence(c1=1.0, c2=1.0, a0=0.0, a1=1.0, num_terms=1)

    def test_first_order_constant_sequence_boundary(self):
        """Test boundary case when c=1, d=0 (stationary constant sequence a_n = a_0)."""
        res = solve_first_order_recurrence(c=1.0, d=0.0, a0=5.0, num_terms=4)
        self.assertEqual(res["terms"], [5.0, 5.0, 5.0, 5.0])
        self.assertTrue(res["is_homogeneous"])

    def test_second_order_zero_coefficients_boundary(self):
        """Test boundary case when c1=0, c2=0 (repeated root r=0)."""
        res = solve_second_order_recurrence(c1=0.0, c2=0.0, a0=3.0, a1=4.0, num_terms=5)
        self.assertEqual(res["terms"], [3.0, 4.0, 0.0, 0.0, 0.0])
        self.assertIn("Repeated Real Root", res["root_case"])

    # --------------------------------------------------------------------------
    # 3. Presets Catalog
    # --------------------------------------------------------------------------
    def test_library_presets(self):
        presets = get_library_recurrence_presets()
        self.assertGreaterEqual(len(presets), 3)
        self.assertIn("Daily Circulation Growth", presets)
        self.assertIn("Fibonacci Book Reservation Backlog", presets)

    def test_live_library_workflow_scenarios(self):
        mock_stats = {
            "total_titles": 12,
            "total_copies": 48,
            "available_copies": 35,
            "active_loans": 13,
            "active_reservations": 4,
            "active_students": 10,
        }
        scenarios = build_live_library_recurrence_scenarios(
            mock_stats, weeding_rate=0.05, new_acquisitions_per_period=10.0, new_reservations_per_period=2.0
        )
        inv = scenarios["Live Inventory Capacity & Weeding Forecast"]
        self.assertEqual(inv["a0"], 48.0)
        res_inv = solve_first_order_recurrence(inv["c"], inv["d"], inv["a0"], num_terms=5)
        self.assertEqual(res_inv["terms"][0], 48.0)

        hold = scenarios["Live Reservation Backlog & Hold Queue"]
        self.assertEqual(hold["a0"], 4.0)
        res_hold = solve_first_order_recurrence(hold["c"], hold["d"], hold["a0"], num_terms=5)
        self.assertEqual(res_hold["terms"][0], 4.0)

        circ = scenarios["Live Active Circulation Momentum (2nd Order)"]
        res_circ = solve_second_order_recurrence(circ["c1"], circ["c2"], circ["a0"], circ["a1"], num_terms=5)
        self.assertEqual(res_circ["terms"][0], 13.0)
        self.assertEqual(res_circ["terms"][1], 17.0)


if __name__ == "__main__":
    unittest.main()
