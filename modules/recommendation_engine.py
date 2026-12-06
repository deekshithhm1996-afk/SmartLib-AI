"""
SmartLib AI - Intelligent Book Recommendation Engine
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)

Mathematical formulation:
1. Vector Space Model (VSM): Category and section one-hot basis vectors.
2. Cosine Similarity: S_C(u, v) = (u . v) / (||u|| * ||v||)
3. Jaccard Lexical Similarity: S_J(A, B) = |A ∩ B| / |A ∪ B|
4. Weighted Hybrid Score: H = 0.7 * S_C + 0.3 * S_J
5. Angular Proximity: θ = arccos(S_C) in degrees.
"""

from __future__ import annotations
import math
from typing import Any, Dict, List, Optional, Set, Tuple
import numpy as np


def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """
    Compute Cosine Similarity between two real vectors:
    S_C(u, v) = (u . v) / (||u|| * ||v||)
    Returns float in range [0.0, 1.0].
    Handles zero-vectors safely by returning 0.0.
    """
    u = np.asarray(vec_a, dtype=float)
    v = np.asarray(vec_b, dtype=float)

    if u.shape != v.shape:
        raise ValueError(f"Vectors must have the same dimension. Got {u.shape} and {v.shape}.")

    norm_u = float(np.linalg.norm(u))
    norm_v = float(np.linalg.norm(v))

    if norm_u == 0.0 or norm_v == 0.0:
        return 0.0

    dot_prod = float(np.dot(u, v))
    cos_val = dot_prod / (norm_u * norm_v)
    # Clamp to [-1.0, 1.0] to prevent floating point inaccuracies
    cos_val = max(-1.0, min(1.0, cos_val))
    # Non-negative feature space
    return max(0.0, cos_val)


def jaccard_similarity(set_a: Set[str], set_b: Set[str]) -> float:
    """
    Compute Jaccard similarity coefficient between two finite token sets:
    J(A, B) = |A ∩ B| / |A ∪ B|
    Convention: If both sets are empty, J(∅, ∅) = 1.0.
    If only one is empty, J = 0.0.
    """
    if not isinstance(set_a, set):
        set_a = set(set_a)
    if not isinstance(set_b, set):
        set_b = set(set_b)

    if not set_a and not set_b:
        return 1.0
    if not set_a or not set_b:
        return 0.0

    intersection_len = len(set_a & set_b)
    union_len = len(set_a | set_b)

    if union_len == 0:
        return 1.0

    return float(intersection_len / union_len)


def calculate_hybrid_score(
    cos_sim: float,
    jac_sim: float,
    alpha: float = 0.7,
) -> float:
    """
    Compute weighted hybrid similarity score:
    Score = alpha * S_C + (1 - alpha) * S_J
    Bounded in [0.0, 1.0].
    """
    if not 0.0 <= alpha <= 1.0:
        raise ValueError(f"Alpha weight must be between 0.0 and 1.0. Got: {alpha}")

    c = max(0.0, min(1.0, float(cos_sim)))
    j = max(0.0, min(1.0, float(jac_sim)))
    score = (alpha * c) + ((1.0 - alpha) * j)
    return round(max(0.0, min(1.0, score)), 4)


def extract_book_features(
    book: Dict[str, Any],
    categories: List[str],
    sections: List[str],
) -> Tuple[np.ndarray, Set[str]]:
    """
    Extract categorical feature vector and lexical token set from book record.
    Handles missing or None metadata gracefully.
    """
    cat = str(book.get("category") or "").strip()
    sec = str(book.get("section") or "").strip()

    cat_vec = [1.0 if cat == c else 0.0 for c in categories]
    sec_vec = [1.0 if sec == s else 0.0 for s in sections]
    vec = np.array(cat_vec + sec_vec, dtype=float)

    title_tokens = str(book.get("title") or "").lower().split()
    author_tokens = str(book.get("author") or "").lower().split()
    tokens = set(t.strip(",.()[]:-_") for t in title_tokens + author_tokens if t.strip(",.()[]:-_"))

    return vec, tokens


def compute_recommendations(
    target_book: Dict[str, Any],
    catalog: List[Dict[str, Any]],
    alpha: float = 0.7,
) -> List[Dict[str, Any]]:
    """
    Compute ranking of recommended books from a catalog relative to a target book.
    - Excludes the target book itself (by ID or exact title+author match).
    - Robust against missing or empty catalog metadata.
    - Returns list of book dicts enriched with:
        cosine_sim, jaccard_sim, hybrid_score, vector_angle.
    - Sorted descending by hybrid_score.
    """
    if not target_book or not catalog:
        return []

    # Build feature dimensions
    categories = sorted(list(dict.fromkeys(
        str(b.get("category") or "").strip()
        for b in [target_book] + catalog
        if str(b.get("category") or "").strip()
    )))
    sections = sorted(list(dict.fromkeys(
        str(b.get("section") or "").strip()
        for b in [target_book] + catalog
        if str(b.get("section") or "").strip()
    )))

    target_vec, target_tokens = extract_book_features(target_book, categories, sections)
    target_id = target_book.get("id")

    recommendations: List[Dict[str, Any]] = []

    for b in catalog:
        # Exclude reference/seed book itself
        if target_id is not None and b.get("id") == target_id:
            continue
        if target_id is None and b.get("title") == target_book.get("title") and b.get("author") == target_book.get("author"):
            continue

        b_vec, b_tokens = extract_book_features(b, categories, sections)

        cos_sim = cosine_similarity(target_vec, b_vec)
        jac_sim = jaccard_similarity(target_tokens, b_tokens)
        hybrid_score = calculate_hybrid_score(cos_sim, jac_sim, alpha=alpha)

        # Vector angle in degrees: cos(0) = 1 -> 0 deg, cos(pi/2) = 0 -> 90 deg
        cos_clamped = min(1.0, max(0.0, cos_sim))
        angle_deg = round(math.degrees(math.acos(cos_clamped)), 2)

        rec_entry = {
            "id": b.get("id"),
            "title": b.get("title", "Untitled"),
            "author": b.get("author", "Unknown Author"),
            "category": b.get("category", "General"),
            "section": b.get("section", "General Section"),
            "total_copies": b.get("total_copies", 0),
            "available_copies": b.get("available_copies", 0),
            "cosine_sim": round(cos_sim, 4),
            "jaccard_sim": round(jac_sim, 4),
            "hybrid_score": hybrid_score,
            "vector_angle": angle_deg,
        }
        recommendations.append(rec_entry)

    # Stable descending sort by hybrid score; secondary tiebreak on cosine_sim, tertiary on title
    recommendations.sort(
        key=lambda x: (-x["hybrid_score"], -x["cosine_sim"], str(x["title"]))
    )
    return recommendations

