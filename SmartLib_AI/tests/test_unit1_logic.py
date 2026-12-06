"""
Unit Tests for SmartLib AI - Unit 1: Mathematical Logic Module
Institution: GM University, Davanagere
"""

import unittest
from modules.unit1_logic import (
    LogicRuleEngine,
    generate_truth_table_from_vars,
    get_preset_library_propositions,
    safe_parse_logic_expression,
    get_inference_rule_catalog,
    verify_argument_validity,
    demonstrate_inference_rule,
)


class TestUnit1LogicModule(unittest.TestCase):
    def test_issue_eligibility_all_true(self):
        student = {
            "status": "Active",
            "fine_amount": 0.0,
            "max_allowed_books": 3,
        }
        book = {
            "available_copies": 2,
            "total_copies": 4,
        }
        res = LogicRuleEngine.evaluate_issue_eligibility(
            student=student,
            book=book,
            active_loans=1,
            overdue_loans=0,
            already_borrowed=False,
        )
        self.assertTrue(res["eligible"])
        self.assertEqual(len(res["failed_propositions"]), 0)
        self.assertEqual(len(res["reasons"]), 0)

    def test_issue_eligibility_with_fine(self):
        student = {
            "status": "Active",
            "fine_amount": 25.0,  # Has fine
            "max_allowed_books": 3,
        }
        book = {
            "available_copies": 2,
            "total_copies": 4,
        }
        res = LogicRuleEngine.evaluate_issue_eligibility(
            student=student,
            book=book,
            active_loans=0,
            overdue_loans=0,
            already_borrowed=False,
        )
        self.assertFalse(res["eligible"])
        self.assertIn("Q", res["failed_propositions"])
        self.assertTrue(any("fine" in r.lower() for r in res["reasons"]))

    def test_issue_eligibility_out_of_stock(self):
        student = {
            "status": "Active",
            "fine_amount": 0.0,
            "max_allowed_books": 3,
        }
        book = {
            "available_copies": 0,  # Zero available
            "total_copies": 3,
        }
        res = LogicRuleEngine.evaluate_issue_eligibility(
            student=student,
            book=book,
            active_loans=0,
            overdue_loans=0,
            already_borrowed=False,
        )
        self.assertFalse(res["eligible"])
        self.assertIn("S", res["failed_propositions"])

    def test_truth_table_generator_tautology(self):
        # Law of Excluded Middle: P or not P is a Tautology
        df, meta = generate_truth_table_from_vars(["P"], "P | ~P")
        self.assertEqual(len(df), 2)
        self.assertIn("Tautology", meta["classification"])
        self.assertEqual(meta["satisfying_rows"], 2)

    def test_truth_table_generator_contingency(self):
        # P & Q is Contingent (True only when P=T, Q=T)
        df, meta = generate_truth_table_from_vars(["P", "Q"], "P & Q")
        self.assertEqual(len(df), 4)
        self.assertIn("Contingency", meta["classification"])
        self.assertEqual(meta["satisfying_rows"], 1)

    def test_preset_catalog(self):
        presets = get_preset_library_propositions()
        self.assertGreaterEqual(len(presets), 4)
        for name, data in presets.items():
            self.assertIn("vars", data)
            self.assertIn("expr", data)
            self.assertIn("latex", data)

    def test_safe_parse_logic_valid_expressions(self):
        """Test that approved Boolean logic expressions parse safely."""
        vars_list = ["P", "Q", "R"]
        valid_cases = [
            "P & Q",
            "P | ~Q",
            "P >> Q",
            "P => Q",
            "P == Q",
            "P <=> Q",
            "P <-> Q",
            "P ^ Q",
            "Implies(P, Q)",
            "Equivalent(P, Q)",
            "And(P, Or(Q, ~R))",
        ]
        for expr in valid_cases:
            parsed = safe_parse_logic_expression(expr, vars_list)
            self.assertIsNotNone(parsed, f"Failed to parse valid expression: {expr}")

    def test_safe_parse_logic_syntax_error(self):
        """Test that malformed syntax is caught and raises ValueError."""
        with self.assertRaises(ValueError):
            safe_parse_logic_expression("P && Q", ["P", "Q"])
        with self.assertRaises(ValueError):
            safe_parse_logic_expression("P | ", ["P", "Q"])
        with self.assertRaises(ValueError):
            safe_parse_logic_expression("", ["P", "Q"])

    def test_safe_parse_logic_security_rejection_forbidden_tokens(self):
        """Test that code injection attempts via forbidden tokens are rejected."""
        malicious_inputs = [
            "__import__('os').system('dir')",
            "open('passwords.txt')",
            "eval('1 + 1')",
            "exec('import sys')",
            "lambda P: P",
        ]
        for bad_expr in malicious_inputs:
            with self.assertRaises(ValueError) as ctx:
                safe_parse_logic_expression(bad_expr, ["P", "Q"])
            self.assertIn("Security validation failed", str(ctx.exception))

    def test_safe_parse_logic_security_rejection_dunder_and_attribute(self):
        """Test that attribute access and dunder lookups are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("P.__class__", ["P"])
        self.assertIn("Security validation failed", str(ctx.exception))

    def test_safe_parse_logic_security_rejection_undeclared_variables(self):
        """Test that undeclared proposition variables are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("P & Z", ["P", "Q"])
        self.assertIn("Unknown proposition variable", str(ctx.exception))

    def test_safe_parse_logic_rejects_string_constants(self):
        """Test that string constants in logic expressions are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("P & 'hello'", ["P"])
        self.assertIn("Only Boolean constants", str(ctx.exception))

    def test_safe_parse_logic_rejects_numeric_constants(self):
        """Test that numeric constants (int, float) in logic expressions are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("P & 1", ["P"])
        self.assertIn("Only Boolean constants", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("P | 3.14", ["P"])
        self.assertIn("Only Boolean constants", str(ctx.exception))

    def test_safe_parse_logic_rejects_unsupported_function_arity(self):
        """Test that invalid argument counts to logic functions are rejected."""
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("Not(P, Q)", ["P", "Q"])
        self.assertIn("expects exactly 1 argument", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("Implies(P)", ["P"])
        self.assertIn("expects exactly 2 argument", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression("Equivalent(P, Q, R)", ["P", "Q", "R"])
        self.assertIn("expects exactly 2 argument", str(ctx.exception))

    def test_safe_parse_logic_resource_limits(self):
        """Test that expression length and nesting depth limits trigger ValueErrors."""
        long_expr = "P & " * 80 + "P"
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression(long_expr, ["P"])
        self.assertIn("exceeds maximum allowed limit", str(ctx.exception))

        deep_expr = "~" * 15 + "P"
        with self.assertRaises(ValueError) as ctx:
            safe_parse_logic_expression(deep_expr, ["P"])
        self.assertIn("nesting depth", str(ctx.exception))

    def test_inference_rule_modus_ponens_and_tollens(self):
        """Test valid Modus Ponens and Modus Tollens inference rules."""
        mp = demonstrate_inference_rule("Modus Ponens (Law of Detachment)", {"P": True, "Q": True})
        self.assertTrue(mp["is_valid"])
        self.assertEqual(mp["counterexamples"], [])
        self.assertTrue(mp["all_premises_satisfied"])
        self.assertTrue(mp["conclusion_value"])

        mt = demonstrate_inference_rule("Modus Tollens (Law of Contraposition)", {"P": False, "Q": False})
        self.assertTrue(mt["is_valid"])
        self.assertTrue(mt["all_premises_satisfied"])
        self.assertTrue(mt["conclusion_value"])

    def test_inference_rule_catalog_validity_and_fallacies(self):
        """Test that all cataloged inference rules match expected validity."""
        catalog = get_inference_rule_catalog()
        self.assertGreaterEqual(len(catalog), 8)
        for name, cfg in catalog.items():
            res = demonstrate_inference_rule(name)
            self.assertEqual(res["is_valid"], cfg["expected_valid"], f"Mismatch for {name}")
            if not cfg["expected_valid"]:
                self.assertGreater(len(res["counterexamples"]), 0)

    def test_custom_argument_validity_and_security(self):
        """Test custom argument checker for valid syllogism, fallacy, and unsafe input."""
        valid = verify_argument_validity(["P >> Q", "Q >> R"], "P >> R", ["P", "Q", "R"])
        self.assertTrue(valid["is_valid"])

        invalid = verify_argument_validity(["P >> Q", "Q"], "P", ["P", "Q"])
        self.assertFalse(invalid["is_valid"])
        self.assertIn({"P": "F", "Q": "T"}, invalid["counterexamples"])

        with self.assertRaises(ValueError):
            verify_argument_validity(["__import__('os')"], "P", ["P"])



if __name__ == "__main__":
    unittest.main()

