"""
Unit Tests for SmartLib AI - Unit 6: Mathematics for AI & Optimization Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

import unittest
import sympy as sp
from modules.unit6_optimization import (
    compute_partial_derivatives_and_gradient,
    compute_hessian_and_classify,
    solve_lagrange_multipliers,
    run_gradient_descent_2d,
    plot_gradient_descent_contour,
    get_optimization_presets,
    safe_parse_math_expression,
    analyze_convexity,
)


class TestUnit6Optimization(unittest.TestCase):
    """Test suite for Multivariate Calculus, Hessian, Lagrange, and Gradient Descent."""

    def test_partial_derivatives_and_gradient_at_point(self):
        """Test symbolic gradient and numerical evaluation at a point."""
        res = compute_partial_derivatives_and_gradient("x**2 + y**2", eval_point=(3.0, 4.0))
        self.assertEqual(res["f_at_point"], 25.0)
        self.assertEqual(res["grad_at_point"], (6.0, 8.0))
        self.assertEqual(res["grad_norm"], 10.0)

    def test_partial_derivatives_invalid_expression_raises(self):
        """Test that malformed mathematical expression raises ValueError."""
        with self.assertRaises(ValueError):
            compute_partial_derivatives_and_gradient("x + * 5")

    def test_partial_derivatives_empty_string_raises(self):
        """Test that empty string raises ValueError."""
        with self.assertRaises(ValueError):
            compute_partial_derivatives_and_gradient("   ")

    def test_hessian_local_minimum(self):
        """Test Hessian and classification of a convex paraboloid (Local Minimum)."""
        res = compute_hessian_and_classify("x**2 + y**2")
        self.assertTrue(res["schwarz_valid"])
        self.assertEqual(len(res["critical_points"]), 1)
        cp = res["critical_points"][0]
        self.assertEqual(cp["point"], (0.0, 0.0))
        self.assertGreater(cp["det_H"], 0)
        self.assertGreater(cp["f_xx"], 0)
        self.assertEqual(cp["classification"], "Local Minimum")

    def test_hessian_local_maximum(self):
        """Test Hessian and classification of a concave paraboloid (Local Maximum)."""
        res = compute_hessian_and_classify("-x**2 - y**2")
        self.assertTrue(res["schwarz_valid"])
        self.assertEqual(len(res["critical_points"]), 1)
        cp = res["critical_points"][0]
        self.assertEqual(cp["point"], (0.0, 0.0))
        self.assertGreater(cp["det_H"], 0)
        self.assertLess(cp["f_xx"], 0)
        self.assertEqual(cp["classification"], "Local Maximum")

    def test_hessian_saddle_point(self):
        """Test Hessian and classification of a hyperbolic paraboloid (Saddle Point)."""
        res = compute_hessian_and_classify("x**2 - y**2")
        self.assertTrue(res["schwarz_valid"])
        self.assertEqual(len(res["critical_points"]), 1)
        cp = res["critical_points"][0]
        self.assertEqual(cp["point"], (0.0, 0.0))
        self.assertLess(cp["det_H"], 0)
        self.assertEqual(cp["classification"], "Saddle Point")

    def test_lagrange_multipliers_simple(self):
        """Test constrained optimization: maximize x*y subject to x + y = 10."""
        res = solve_lagrange_multipliers("x * y", "x + y", 10.0)
        self.assertGreaterEqual(len(res["stationary_points"]), 1)
        # Optimal point is x=5, y=5, f=25
        found_opt = False
        for pt in res["stationary_points"]:
            if abs(pt["x"] - 5.0) < 1e-3 and abs(pt["y"] - 5.0) < 1e-3:
                found_opt = True
                self.assertAlmostEqual(pt["f_val"], 25.0, places=2)
        self.assertTrue(found_opt, "Did not find expected optimal point (5, 5).")

    def test_gradient_descent_convergence(self):
        """Test that Gradient Descent successfully converges to the minimum of a paraboloid."""
        res = run_gradient_descent_2d(
            expr_str="x**2 + y**2",
            start_point=(4.0, 4.0),
            learning_rate=0.1,
            max_iter=100,
            tol=1e-3,
        )
        self.assertEqual(res["status"], "converged")
        self.assertAlmostEqual(res["final_point"][0], 0.0, delta=0.05)
        self.assertAlmostEqual(res["final_point"][1], 0.0, delta=0.05)
        self.assertLess(res["final_cost"], 0.01)

    def test_gradient_descent_divergence_large_step(self):
        """Test divergence detection when learning rate is excessively large."""
        res = run_gradient_descent_2d(
            expr_str="x**2 + y**2",
            start_point=(5.0, 5.0),
            learning_rate=10.0,
            max_iter=50,
        )
        self.assertEqual(res["status"], "diverged")

    def test_gradient_descent_invalid_learning_rate_raises(self):
        """Test that non-positive learning rate raises ValueError."""
        with self.assertRaises(ValueError):
            run_gradient_descent_2d("x**2 + y**2", (1.0, 1.0), learning_rate=-0.05)

    def test_gradient_descent_max_iter_termination(self):
        """Test termination with status max_iter_reached when max iterations are exceeded."""
        res = run_gradient_descent_2d(
            expr_str="x**2 + y**2",
            start_point=(10.0, 10.0),
            learning_rate=0.001,
            max_iter=3,
            tol=1e-6,
        )
        self.assertEqual(res["status"], "max_iter_reached")
        self.assertEqual(res["iterations_taken"], 3)

    def test_hessian_determinant_zero_inconclusive(self):
        """Test Second Derivative Test classification when Hessian determinant D = 0."""
        # For f(x, y) = x**4 + y**4 at (0, 0), D = 0 (inconclusive second derivative test)
        res = compute_hessian_and_classify("x**4 + y**4")
        self.assertGreaterEqual(len(res["critical_points"]), 1)
        cp = res["critical_points"][0]
        self.assertEqual(cp["point"], (0.0, 0.0))
        self.assertAlmostEqual(cp["det_H"], 0.0, places=4)
        self.assertEqual(cp["classification"], "Inconclusive (D = 0)")

    def test_optimization_presets_and_contour_plot(self):
        """Test preset retrieval and Matplotlib contour generation."""
        presets = get_optimization_presets()
        self.assertIn("Recommendation Algorithm MSE Loss Minimization (Descent)", presets)
        preset = presets["Recommendation Algorithm MSE Loss Minimization (Descent)"]
        sim = run_gradient_descent_2d(
            expr_str=preset["objective"],
            start_point=preset["start_point"],
            learning_rate=preset["learning_rate"],
            max_iter=20,
        )
        fig = plot_gradient_descent_contour(preset["objective"], sim["trajectory"])
        self.assertIsNotNone(fig)

    def test_safe_parse_math_valid_functions_and_constants(self):
        """Test safe parsing with allowed mathematical functions and constants."""
        valid_expressions = [
            "sin(x) + cos(y)",
            "exp(x) * sqrt(y)",
            "log(x) + ln(y)",
            "abs(x - y)",
            "sinh(x) + cosh(y) + tanh(x)",
            "asin(x) + acos(y) + atan(x)",
            "pi * x**2 + e*y",
            "(x + y)**3 - 4*x*y",
        ]
        for expr in valid_expressions:
            res = safe_parse_math_expression(expr, ("x", "y"))
            self.assertIsNotNone(res, f"Failed to parse valid expression: {expr}")

    def test_safe_parse_math_syntax_error(self):
        """Test that syntax errors raise ValueError."""
        with self.assertRaises(ValueError):
            safe_parse_math_expression("x + * y", ("x", "y"))
        with self.assertRaises(ValueError):
            safe_parse_math_expression("(x + y", ("x", "y"))
        with self.assertRaises(ValueError):
            safe_parse_math_expression("", ("x", "y"))

    def test_safe_parse_math_security_rejection_forbidden_tokens(self):
        """Test that code execution attempts via forbidden tokens are blocked."""
        malicious_inputs = [
            "__import__('os').system('dir')",
            "open('passwords.txt')",
            "eval('2 + 2')",
            "exec('import sys')",
            "lambda x: x**2",
        ]
        for bad_expr in malicious_inputs:
            with self.assertRaises(ValueError) as ctx:
                safe_parse_math_expression(bad_expr, ("x", "y"))
            self.assertIn("Security validation failed", str(ctx.exception))

    def test_safe_parse_math_security_rejection_dunder_and_attribute(self):
        """Test that attribute access and method calls are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x.__class__", ("x", "y"))
        self.assertIn("Security validation failed", str(ctx.exception))

    def test_safe_parse_math_security_rejection_unauthorized_functions(self):
        """Test that non-whitelisted function calls are blocked."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("system(x)", ("x", "y"))
        self.assertIn("Security validation failed", str(ctx.exception))

    def test_safe_parse_math_security_rejection_undeclared_variables(self):
        """Test that undeclared variables are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x + y + z", ("x", "y"))
        self.assertIn("Unknown identifier 'z'", str(ctx.exception))

    def test_safe_parse_math_rejects_string_constants(self):
        """Test that string literals are rejected in math expressions."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x + 'hello'", ("x", "y"))
        self.assertIn("Constant of type 'str' is not permitted", str(ctx.exception))

    def test_safe_parse_math_rejects_boolean_constants(self):
        """Test that Boolean values (True, False) are rejected in math expressions."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x + True", ("x", "y"))
        self.assertIn("Boolean constants", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("False * y", ("x", "y"))
        self.assertIn("Boolean constants", str(ctx.exception))

    def test_safe_parse_math_rejects_very_large_exponents(self):
        """Test that large exponents exceeding resource limits are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x ** 100", ("x", "y"))
        self.assertIn("Exponent magnitude", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x ** 25.5", ("x", "y"))
        self.assertIn("Exponent magnitude", str(ctx.exception))

    def test_safe_parse_math_computed_exponent_validation(self):
        """Test validation of computed numeric exponents (expressions in exponent position)."""
        # Exponents exceeding MAX_EXPONENT_MAGNITUDE (20.0) must be rejected
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x**(10+20)", ("x", "y"))
        self.assertIn("Exponent magnitude", str(ctx.exception))

        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x**(100/1)", ("x", "y"))
        self.assertIn("Exponent magnitude", str(ctx.exception))

        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("x**(2**5)", ("x", "y"))
        self.assertIn("Exponent magnitude", str(ctx.exception))

        # Exponent within limit must be accepted
        res = safe_parse_math_expression("x**(2+3)", ("x", "y"))
        self.assertIsNotNone(res)
        self.assertEqual(res, sp.Symbol("x", real=True) ** 5)

    def test_safe_parse_math_rejects_excessive_numeric_magnitude(self):
        """Test that excessively large numeric constants are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("1000000000000000 * x", ("x", "y"))
        self.assertIn("magnitude", str(ctx.exception))

    def test_safe_parse_math_rejects_deeply_nested_expressions(self):
        """Test that expressions exceeding maximum nesting depth are rejected."""
        deep_expr = "sin(" * 14 + "x" + ")" * 14
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression(deep_expr, ("x", "y"))
        self.assertIn("nesting depth", str(ctx.exception))

    def test_safe_parse_math_rejects_unsupported_function_argument_counts(self):
        """Test that functions called with incorrect arities are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("sin(x, y)", ("x", "y"))
        self.assertIn("expects", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("sqrt(x, y)", ("x", "y"))
        self.assertIn("expects", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("abs()", ("x", "y"))
        self.assertIn("expects", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression("log(x, y, 10)", ("x", "y"))
        self.assertIn("expects", str(ctx.exception))

    def test_safe_parse_math_rejects_expression_length_limits(self):
        """Test that expression length limits are enforced."""
        long_expr = "x + " * 80 + "y"
        with self.assertRaises(ValueError) as ctx:
            safe_parse_math_expression(long_expr, ("x", "y"))
        self.assertIn("exceeds maximum allowed limit", str(ctx.exception))

    def test_convexity_strictly_convex_quadratic(self):
        """Strictly convex quadratic has H > 0 globally."""
        res = analyze_convexity("(x - 2)**2 + 3*(y + 1)**2 + 4")
        self.assertTrue(res["is_convex"])
        self.assertTrue(res["is_strictly_convex"])
        self.assertFalse(res["is_concave"])
        self.assertEqual(res["classification"], "Strictly Convex")

    def test_convexity_strictly_concave_and_nonconvex(self):
        """Test strictly concave (-x^2 - y^2), non-convex saddle (x^2 - y^2), and cubic."""
        concave = analyze_convexity("-x**2 - 2*y**2")
        self.assertTrue(concave["is_concave"])
        self.assertTrue(concave["is_strictly_concave"])
        self.assertFalse(concave["is_convex"])

        saddle = analyze_convexity("x**2 - y**2")
        self.assertFalse(saddle["is_convex"])
        self.assertFalse(saddle["is_concave"])

        cubic = analyze_convexity("x**3 - 3*x + y**2")
        self.assertFalse(cubic["is_convex"])
        self.assertEqual(cubic["classification"], "Non-Convex & Non-Concave")

    def test_convexity_quartic_global_psd_and_security(self):
        """Test higher-order convex x**4 + y**4 and security rejection."""
        quartic = analyze_convexity("x**4 + y**4")
        self.assertTrue(quartic["is_convex"])
        with self.assertRaises(ValueError):
            analyze_convexity("__import__('os').system('dir')")


if __name__ == "__main__":
    unittest.main()
