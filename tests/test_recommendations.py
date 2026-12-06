"""
Unit Tests for SmartLib AI - Recommendation Engine Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

import unittest
import numpy as np
from modules.recommendation_engine import (
    cosine_similarity,
    jaccard_similarity,
    calculate_hybrid_score,
    compute_recommendations,
)


class TestRecommendationEngine(unittest.TestCase):
    # --------------------------------------------------------------------------
    # 1. Cosine Similarity Tests
    # --------------------------------------------------------------------------
    def test_cosine_similarity_identical_vectors(self):
        # Angle θ = 0 deg, cos(0) = 1.0
        u = np.array([1.0, 0.0, 2.0])
        v = np.array([1.0, 0.0, 2.0])
        self.assertAlmostEqual(cosine_similarity(u, v), 1.0, places=5)

    def test_cosine_similarity_orthogonal_vectors(self):
        # Angle θ = 90 deg, dot product = 0.0
        u = np.array([1.0, 0.0, 0.0])
        v = np.array([0.0, 1.0, 0.0])
        self.assertAlmostEqual(cosine_similarity(u, v), 0.0, places=5)

    def test_cosine_similarity_zero_vector_handling(self):
        # Zero vector has norm 0; must return 0.0 without division by zero
        u = np.array([0.0, 0.0, 0.0])
        v = np.array([1.0, 2.0, 3.0])
        self.assertEqual(cosine_similarity(u, v), 0.0)
        self.assertEqual(cosine_similarity(u, u), 0.0)

    # --------------------------------------------------------------------------
    # 2. Jaccard Similarity Tests
    # --------------------------------------------------------------------------
    def test_jaccard_similarity_identical_sets(self):
        # |A ∩ B| / |A ∪ B| = 3 / 3 = 1.0
        s1 = {"discrete", "mathematics", "applications"}
        s2 = {"discrete", "mathematics", "applications"}
        self.assertEqual(jaccard_similarity(s1, s2), 1.0)

    def test_jaccard_similarity_disjoint_sets(self):
        # |A ∩ B| = 0
        s1 = {"algorithms", "cormen"}
        s2 = {"database", "oracle"}
        self.assertEqual(jaccard_similarity(s1, s2), 0.0)

    def test_jaccard_similarity_empty_set_handling(self):
        # Both empty sets conventionally identical: J(∅, ∅) = 1.0
        self.assertEqual(jaccard_similarity(set(), set()), 1.0)
        # One empty set: J = 0.0
        self.assertEqual(jaccard_similarity({"algorithms"}, set()), 0.0)
        self.assertEqual(jaccard_similarity(set(), {"algorithms"}), 0.0)

    # --------------------------------------------------------------------------
    # 3. Hybrid Score Tests
    # --------------------------------------------------------------------------
    def test_calculate_hybrid_score(self):
        # 0.7 * 1.0 + 0.3 * 0.5 = 0.7 + 0.15 = 0.85
        score = calculate_hybrid_score(1.0, 0.5, alpha=0.7)
        self.assertAlmostEqual(score, 0.85, places=4)

        # Alpha weight boundaries
        with self.assertRaises(ValueError):
            calculate_hybrid_score(0.5, 0.5, alpha=1.5)

    # --------------------------------------------------------------------------
    # 4. Catalog Recommendations Engine Tests (Synthetic Datasets)
    # --------------------------------------------------------------------------
    def setUp(self):
        # Small synthetic catalog without touching the database
        self.synthetic_catalog = [
            {
                "id": 101,
                "title": "Discrete Structures for Computing",
                "author": "Rosen",
                "category": "Discrete Mathematics",
                "section": "Section-A",
                "total_copies": 5,
                "available_copies": 3,
            },
            {
                "id": 102,
                "title": "Discrete and Combinatorial Mathematics",
                "author": "Grimaldi",
                "category": "Discrete Mathematics",
                "section": "Section-A",
                "total_copies": 4,
                "available_copies": 4,
            },
            {
                "id": 103,
                "title": "Introduction to Algorithms",
                "author": "Cormen",
                "category": "Computer Science",
                "section": "Section-B",
                "total_copies": 6,
                "available_copies": 2,
            },
            {
                "id": 104,
                "title": "Artificial Intelligence A Modern Approach",
                "author": "Russell Norvig",
                "category": "Artificial Intelligence",
                "section": "Section-C",
                "total_copies": 3,
                "available_copies": 1,
            },
        ]

    def test_exclusion_of_reference_book(self):
        target = self.synthetic_catalog[0]  # Book ID 101
        recs = compute_recommendations(target, self.synthetic_catalog)
        rec_ids = [r["id"] for r in recs]
        self.assertNotIn(101, rec_ids)
        self.assertEqual(len(recs), 3)

    def test_empty_catalog_handling(self):
        target = self.synthetic_catalog[0]
        recs = compute_recommendations(target, [])
        self.assertEqual(recs, [])

        recs_none = compute_recommendations({}, self.synthetic_catalog)
        self.assertEqual(recs_none, [])

    def test_missing_or_incomplete_metadata(self):
        # Incomplete book with missing category, author, and available copies
        incomplete_target = {
            "id": 999,
            "title": "Incomplete Book",
            # missing category, section, author
        }
        recs = compute_recommendations(incomplete_target, self.synthetic_catalog)
        self.assertIsInstance(recs, list)
        self.assertGreater(len(recs), 0)
        for r in recs:
            self.assertIn("hybrid_score", r)
            self.assertIn("cosine_sim", r)
            self.assertIn("vector_angle", r)

    def test_stable_ranking_order(self):
        # Target: Book 101 ("Discrete Structures for Computing" by Rosen)
        # Book 102 ("Discrete and Combinatorial Mathematics" by Grimaldi) shares category & section
        # and has lexical overlap ("discrete", "mathematics"), so it must rank #1.
        target = self.synthetic_catalog[0]
        recs = compute_recommendations(target, self.synthetic_catalog)
        self.assertEqual(recs[0]["id"], 102)
        # Verify strict descending order
        scores = [r["hybrid_score"] for r in recs]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_similarity_scores_within_valid_bounds(self):
        target = self.synthetic_catalog[0]
        recs = compute_recommendations(target, self.synthetic_catalog)
        for r in recs:
            self.assertGreaterEqual(r["cosine_sim"], 0.0)
            self.assertLessEqual(r["cosine_sim"], 1.0)
            self.assertGreaterEqual(r["jaccard_sim"], 0.0)
            self.assertLessEqual(r["jaccard_sim"], 1.0)
            self.assertGreaterEqual(r["hybrid_score"], 0.0)
            self.assertLessEqual(r["hybrid_score"], 1.0)
            self.assertGreaterEqual(r["vector_angle"], 0.0)
            self.assertLessEqual(r["vector_angle"], 90.0)


if __name__ == "__main__":
    unittest.main()

