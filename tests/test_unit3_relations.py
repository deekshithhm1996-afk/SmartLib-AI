"""
Unit Tests for SmartLib AI - Unit 3: Relations and Functions Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

import unittest
from modules.unit3_relations import (
    compute_cartesian_product,
    generate_relation_matrix,
    analyze_relation_properties,
    compute_equivalence_classes,
    analyze_partial_order,
    generate_hasse_diagram_edges,
    analyze_function_properties,
    compute_inverse_function,
    compose_functions,
)


class TestUnit3Relations(unittest.TestCase):
    # --------------------------------------------------------------------------
    # 1. Cartesian Products
    # --------------------------------------------------------------------------
    def test_cartesian_product(self):
        a = ["CS", "Math"]
        b = ["Sem1", "Sem2", "Sem3"]
        res = compute_cartesian_product(a, b)
        self.assertEqual(res["cardinality"], 6)
        self.assertEqual(len(res["product_pairs"]), 6)
        self.assertIn(("CS", "Sem1"), res["product_pairs"])
        self.assertIn(("Math", "Sem3"), res["product_pairs"])

    # --------------------------------------------------------------------------
    # 2. Relation Matrix
    # --------------------------------------------------------------------------
    def test_relation_matrix(self):
        elems = ["1", "2", "3"]
        pairs = [("1", "1"), ("1", "2"), ("2", "3")]
        mat, df = generate_relation_matrix(elems, pairs)
        self.assertEqual(mat.shape, (3, 3))
        self.assertEqual(mat[0, 0], 1)
        self.assertEqual(mat[0, 1], 1)
        self.assertEqual(mat[0, 2], 0)
        self.assertEqual(mat[1, 2], 1)

    # --------------------------------------------------------------------------
    # 3. Relation Properties
    # --------------------------------------------------------------------------
    def test_properties_reflexive_and_irreflexive(self):
        elems = ["a", "b", "c"]
        # Reflexive relation
        ref_pairs = [("a", "a"), ("b", "b"), ("c", "c"), ("a", "b")]
        p_ref = analyze_relation_properties(elems, ref_pairs)
        self.assertTrue(p_ref["is_reflexive"])
        self.assertFalse(p_ref["is_irreflexive"])

        # Irreflexive relation
        irref_pairs = [("a", "b"), ("b", "c")]
        p_irref = analyze_relation_properties(elems, irref_pairs)
        self.assertFalse(p_irref["is_reflexive"])
        self.assertTrue(p_irref["is_irreflexive"])

    def test_properties_symmetric(self):
        elems = ["1", "2", "3"]
        sym_pairs = [("1", "2"), ("2", "1"), ("3", "3")]
        p_sym = analyze_relation_properties(elems, sym_pairs)
        self.assertTrue(p_sym["is_symmetric"])

        asym_pairs = [("1", "2"), ("3", "3")]
        p_asym = analyze_relation_properties(elems, asym_pairs)
        self.assertFalse(p_asym["is_symmetric"])

    def test_properties_antisymmetric(self):
        elems = ["1", "2", "3"]
        anti_pairs = [("1", "1"), ("1", "2"), ("2", "3")]
        p_anti = analyze_relation_properties(elems, anti_pairs)
        self.assertTrue(p_anti["is_antisymmetric"])

        not_anti_pairs = [("1", "2"), ("2", "1"), ("3", "3")]
        p_not_anti = analyze_relation_properties(elems, not_anti_pairs)
        self.assertFalse(p_not_anti["is_antisymmetric"])

    def test_properties_transitive(self):
        elems = ["1", "2", "3"]
        # Transitive: (1, 2), (2, 3) => requires (1, 3)
        trans_pairs = [("1", "2"), ("2", "3"), ("1", "3")]
        p_trans = analyze_relation_properties(elems, trans_pairs)
        self.assertTrue(p_trans["is_transitive"])

        # Missing (1, 3)
        not_trans = [("1", "2"), ("2", "3")]
        p_not_trans = analyze_relation_properties(elems, not_trans)
        self.assertFalse(p_not_trans["is_transitive"])

    # --------------------------------------------------------------------------
    # 4. Equivalence Relations & Classes
    # --------------------------------------------------------------------------
    def test_equivalence_relation_valid(self):
        elems = ["a", "b", "c", "d"]
        # Partition: {a, b}, {c, d}
        eq_pairs = [
            ("a", "a"), ("b", "b"), ("c", "c"), ("d", "d"),
            ("a", "b"), ("b", "a"),
            ("c", "d"), ("d", "c"),
        ]
        res = compute_equivalence_classes(elems, eq_pairs)
        self.assertTrue(res["is_equivalence"])
        self.assertEqual(len(res["partition"]), 2)
        self.assertIn(["a", "b"], res["partition"])
        self.assertIn(["c", "d"], res["partition"])

    def test_equivalence_relation_invalid(self):
        elems = ["a", "b", "c"]
        # Not transitive
        bad_pairs = [("a", "a"), ("b", "b"), ("c", "c"), ("a", "b"), ("b", "c")]
        res = compute_equivalence_classes(elems, bad_pairs)
        self.assertFalse(res["is_equivalence"])

    # --------------------------------------------------------------------------
    # 5. Partial Orders & Hasse Diagram Reduction
    # --------------------------------------------------------------------------
    def test_partial_order_divisibility_poset(self):
        # Divisibility relation on {1, 2, 4, 8} is a total poset
        elems = ["1", "2", "4", "8"]
        div_pairs = [
            ("1", "1"), ("2", "2"), ("4", "4"), ("8", "8"),
            ("1", "2"), ("1", "4"), ("1", "8"),
            ("2", "4"), ("2", "8"),
            ("4", "8"),
        ]
        po = analyze_partial_order(elems, div_pairs)
        self.assertTrue(po["is_partial_order"])
        self.assertEqual(po["least_element"], "1")
        self.assertEqual(po["greatest_element"], "8")

        # Hasse diagram transitive reduction:
        # Should eliminate (1, 4), (1, 8), (2, 8) as redundant transitive edges
        # Remaining edges: 1->2, 2->4, 4->8 (exactly 3 covering edges!)
        hasse = generate_hasse_diagram_edges(elems, div_pairs)
        self.assertEqual(hasse["hasse_edges_count"], 3)
        self.assertIn(("1", "2"), hasse["hasse_edges"])
        self.assertIn(("2", "4"), hasse["hasse_edges"])
        self.assertIn(("4", "8"), hasse["hasse_edges"])
        self.assertNotIn(("1", "4"), hasse["hasse_edges"])
        self.assertNotIn(("1", "8"), hasse["hasse_edges"])

    def test_hasse_invalid_poset_raises(self):
        elems = ["1", "2"]
        bad_pairs = [("1", "2"), ("2", "1")]  # Not antisymmetric or reflexive
        with self.assertRaises(ValueError):
            generate_hasse_diagram_edges(elems, bad_pairs)

    # --------------------------------------------------------------------------
    # 6. Functions (Injective, Surjective, Bijective)
    # --------------------------------------------------------------------------
    def test_function_bijective(self):
        dom = ["1", "2", "3"]
        codom = ["A", "B", "C"]
        pairs = [("1", "A"), ("2", "B"), ("3", "C")]
        res = analyze_function_properties(dom, codom, pairs)
        self.assertTrue(res["is_function"])
        self.assertTrue(res["is_injective"])
        self.assertTrue(res["is_surjective"])
        self.assertTrue(res["is_bijective"])

    def test_function_injective_not_surjective(self):
        dom = ["1", "2"]
        codom = ["A", "B", "C"]
        pairs = [("1", "A"), ("2", "B")]
        res = analyze_function_properties(dom, codom, pairs)
        self.assertTrue(res["is_function"])
        self.assertTrue(res["is_injective"])
        self.assertFalse(res["is_surjective"])
        self.assertFalse(res["is_bijective"])

    def test_function_surjective_not_injective(self):
        dom = ["1", "2", "3"]
        codom = ["A", "B"]
        pairs = [("1", "A"), ("2", "A"), ("3", "B")]
        res = analyze_function_properties(dom, codom, pairs)
        self.assertTrue(res["is_function"])
        self.assertFalse(res["is_injective"])  # 1 and 2 collide on A
        self.assertTrue(res["is_surjective"])
        self.assertFalse(res["is_bijective"])

    def test_invalid_function_multiple_outputs(self):
        dom = ["1", "2"]
        codom = ["A", "B"]
        # Element 1 has two outputs A and B
        pairs = [("1", "A"), ("1", "B"), ("2", "A")]
        res = analyze_function_properties(dom, codom, pairs)
        self.assertFalse(res["is_function"])

    # --------------------------------------------------------------------------
    # 7. Relation Pair Validation & Edge Cases (Fix 2 QA)
    # --------------------------------------------------------------------------
    def test_unknown_first_element_raises(self):
        # "x" is not in {"a", "b"}
        with self.assertRaises(ValueError):
            analyze_relation_properties(["a", "b"], [("a", "a"), ("x", "b")])

    def test_unknown_second_element_raises(self):
        # "y" is not in {"a", "b"}
        with self.assertRaises(ValueError):
            analyze_relation_properties(["a", "b"], [("a", "a"), ("a", "y")])

    def test_malformed_relation_pair_length_raises(self):
        # Tuple with 3 elements instead of 2
        with self.assertRaises(ValueError):
            analyze_relation_properties(["a", "b"], [("a", "b", "extra")])
        # Non-tuple element
        with self.assertRaises(ValueError):
            analyze_relation_properties(["a", "b"], ["not_a_tuple"])

    def test_empty_relation_on_finite_set(self):
        # R = empty on set {a, b}
        res = analyze_relation_properties(["a", "b"], [])
        self.assertFalse(res["is_reflexive"])  # missing (a,a) and (b,b)
        self.assertTrue(res["is_irreflexive"])  # no self-loops
        self.assertTrue(res["is_symmetric"])  # vacuously true
        self.assertTrue(res["is_antisymmetric"])  # vacuously true
        self.assertTrue(res["is_transitive"])  # vacuously true
        self.assertFalse(res["is_equivalence"])  # not reflexive
        self.assertFalse(res["is_partial_order"])  # not reflexive

    def test_empty_underlying_set(self):
        # R = empty on empty set {}
        res = analyze_relation_properties([], [])
        self.assertTrue(res["is_reflexive"])  # vacuously true
        self.assertTrue(res["is_irreflexive"])  # vacuously true
        self.assertTrue(res["is_symmetric"])
        self.assertTrue(res["is_antisymmetric"])
        self.assertTrue(res["is_transitive"])
        self.assertTrue(res["is_equivalence"])
        self.assertTrue(res["is_partial_order"])

    def test_valid_reflexive_relation(self):
        res = analyze_relation_properties(["x", "y"], [("x", "x"), ("y", "y"), ("x", "y")])
        self.assertTrue(res["is_reflexive"])
        self.assertFalse(res["is_irreflexive"])

    def test_valid_symmetric_relation(self):
        res = analyze_relation_properties(["x", "y"], [("x", "y"), ("y", "x")])
        self.assertTrue(res["is_symmetric"])

    def test_valid_antisymmetric_relation(self):
        res = analyze_relation_properties(["x", "y"], [("x", "x"), ("x", "y")])
        self.assertTrue(res["is_antisymmetric"])

    def test_valid_transitive_relation(self):
        res = analyze_relation_properties(["x", "y", "z"], [("x", "y"), ("y", "z"), ("x", "z")])
        self.assertTrue(res["is_transitive"])

    def test_inverse_function_bijective_and_non_bijective(self):
        bijective = compute_inverse_function(
            ["A", "B", "C"], ["1", "2", "3"], [("A", "1"), ("B", "2"), ("C", "3")]
        )
        self.assertTrue(bijective["is_invertible"])
        self.assertEqual(bijective["inverse_mapping"], {"1": "A", "2": "B", "3": "C"})
        self.assertTrue(bijective["identity_a_verified"])
        self.assertTrue(bijective["identity_b_verified"])

        non_inj = compute_inverse_function(
            ["A", "B"], ["1", "2"], [("A", "1"), ("B", "1")]
        )
        self.assertFalse(non_inj["is_invertible"])
        self.assertTrue(non_inj["is_valid_function"])

    def test_function_composition_valid_and_invalid(self):
        res = compose_functions(
            ["s1", "s2"], ["b1", "b2"], [("s1", "b1"), ("s2", "b2")],
            ["r1", "r2"], [("b1", "r1"), ("b2", "r2")],
        )
        self.assertTrue(res["is_valid_composition"])
        self.assertEqual(res["composite_mapping"], {"s1": "r1", "s2": "r2"})
        self.assertTrue(res["is_bijective"])

        bad = compose_functions(
            ["s1", "s2"], ["b1", "b2"], [("s1", "b1")],  # s2 unmapped
            ["r1"], [("b1", "r1"), ("b2", "r1")],
        )
        self.assertFalse(bad["is_valid_composition"])


if __name__ == "__main__":
    unittest.main()

