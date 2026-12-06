"""
SmartLib AI - Unit 2: Counting and Combinatorics Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)

This module implements discrete combinatorics engines for library computing:
1. Fundamental Counting Principles (Addition & Multiplication principles).
2. Factorials with input validation and step expansions.
3. Permutations: ordered arrangements P(n, r).
4. Combinations: unordered subsets C(n, r) and comparison with P(n, r).
5. Binomial Theorem: Pascal's triangle, coefficients, and symbolic expansions.
6. Pigeonhole Principle: basic & generalized formulations with library scenarios.
7. Mathematical Induction: base case, inductive hypothesis, inductive step,
   and computational vs formal deductive proof distinction.
"""

from __future__ import annotations
import math
from typing import Any, Dict, List, Optional, Tuple
import sympy as sp


# ==============================================================================
# 1. FUNDAMENTAL COUNTING PRINCIPLE
# ==============================================================================

def addition_principle(
    counts: List[int],
    event_names: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """
    Addition Principle (Rule of Sum):
    If mutually exclusive (disjoint) sets A_1, A_2, ..., A_k have sizes n_1, n_2, ..., n_k,
    then the number of ways to choose one element from ANY of the sets is:
    |A_1 ∪ A_2 ∪ ... ∪ A_k| = n_1 + n_2 + ... + n_k.
    """
    if not isinstance(counts, (list, tuple)):
        raise TypeError(f"Counts must be a list or tuple of integers. Got: {type(counts).__name__}")

    for idx, c in enumerate(counts):
        if type(c) is not int:
            raise TypeError(f"Count at index {idx} must be an integer. Got {type(c).__name__}: {c}")
        if c < 0:
            raise ValueError(f"Count at index {idx} must be a non-negative integer. Got: {c}")

    total = sum(counts)
    names = event_names or [f"Category {i+1}" for i in range(len(counts))]

    step_str = " + ".join(str(c) for c in counts) if counts else "0"
    formula_latex = r"|A_1 \cup A_2 \cup \dots \cup A_k| = \sum_{i=1}^k |A_i|"

    explanation = (
        f"By the Addition Principle, since choices are mutually exclusive (disjoint), "
        f"the total number of available choices is the sum of the subsets: {step_str} = {total}."
    )

    return {
        "counts": counts,
        "event_names": names,
        "total": total,
        "step_str": step_str,
        "formula_latex": formula_latex,
        "explanation": explanation,
    }


def multiplication_principle(
    stages: List[int],
    stage_names: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """
    Multiplication Principle (Rule of Product):
    If a sequential process can be broken down into k independent stages,
    where stage 1 can be performed in n_1 ways, stage 2 in n_2 ways, ...,
    then the entire sequence can be performed in:
    |A_1 × A_2 × ... × A_k| = n_1 × n_2 × ... × n_k ways.

    Mathematical Convention for Empty Stages:
    When k = 0 (stages is empty), the empty product convention holds:
    prod_{i in empty} |A_i| = 1, representing the single unique null choice.
    """
    if not isinstance(stages, (list, tuple)):
        raise TypeError(f"Stages must be a list or tuple of integers. Got: {type(stages).__name__}")

    for idx, s in enumerate(stages):
        if type(s) is not int:
            raise TypeError(f"Stage choice at index {idx} must be an integer. Got {type(s).__name__}: {s}")
        if s < 0:
            raise ValueError(f"Stage choice at index {idx} must be a non-negative integer. Got: {s}")

    total = 1
    for s in stages:
        total *= s

    names = stage_names or [f"Stage {i+1}" for i in range(len(stages))]
    if not stages:
        step_str = "1 (empty product)"
        explanation = (
            "By the Multiplication Principle, the product over zero stages is 1 "
            "(the conventional mathematical empty product representing the unique null sequence)."
        )
    else:
        step_str = " × ".join(str(s) for s in stages)
        explanation = (
            f"By the Multiplication Principle, for sequential independent decisions, "
            f"the total number of distinct outcomes is the product of stage choices: {step_str} = {total:,}."
        )

    formula_latex = r"|A_1 \times A_2 \times \dots \times A_k| = \prod_{i=1}^k |A_i|"

    return {
        "stages": list(stages),
        "stage_names": names,
        "total": total,
        "step_str": step_str,
        "formula_latex": formula_latex,
        "explanation": explanation,
    }


# ==============================================================================
# 2. FACTORIALS
# ==============================================================================

def calculate_factorial(n: int) -> Dict[str, Any]:
    """
    Calculate factorial of n: n! = n × (n-1) × ... × 1.
    By definition, 0! = 1.
    Validates input type and non-negativity.
    """
    if not isinstance(n, int):
        raise TypeError(f"Factorial input must be an integer, got {type(n).__name__}.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if n > 500:
        raise ValueError("Input exceeds maximum safe display bound (n <= 500).")

    val = math.factorial(n)

    if n == 0:
        expansion = "0! = 1 (by mathematical convention and empty product definition)"
        steps = ["0! = 1"]
    elif n <= 10:
        factors = [str(i) for i in range(n, 0, -1)]
        expansion = f"{n}! = " + " × ".join(factors) + f" = {val}"
        steps = [f"{i}! = {math.factorial(i)}" for i in range(1, n + 1)]
    else:
        expansion = f"{n}! = {n} × {n-1} × ... × 2 × 1 = {val}"
        steps = [f"Truncated display: {n}! has {len(str(val))} decimal digits."]

    return {
        "n": n,
        "result": val,
        "expansion": expansion,
        "steps": steps,
        "digits_count": len(str(val)),
        "formula_latex": r"n! = \prod_{i=1}^n i = n \times (n-1) \times \dots \times 1 \quad (0! = 1)",
    }


# ==============================================================================
# 3. PERMUTATIONS
# ==============================================================================

def calculate_permutations(n: int, r: int) -> Dict[str, Any]:
    """
    Calculate Permutations: P(n, r) = n! / (n-r)!
    Represents the number of ordered arrangements of r distinct objects from a set of n.
    """
    if not isinstance(n, int) or not isinstance(r, int):
        raise TypeError("Inputs n and r must be integers.")
    if n < 0 or r < 0:
        raise ValueError("Inputs n and r must be non-negative integers.")
    if r > n:
        raise ValueError(f"Cannot choose r = {r} items from n = {n} items (r cannot exceed n).")

    ans = math.perm(n, r)
    n_fact = math.factorial(n)
    n_minus_r_fact = math.factorial(n - r)

    if n <= 15:
        # Explicit product expansion: n * (n-1) * ... * (n-r+1)
        factors = [str(n - i) for i in range(r)]
        expansion_str = " × ".join(factors) if factors else "1"
    else:
        expansion_str = f"{n}! / ({n} - {r})!"

    explanation = (
        f"In a permutation, ORDER MATTERS. Selecting and arranging {r} items out of {n} "
        f"distinct items yields {ans:,} ordered sequences."
    )

    return {
        "n": n,
        "r": r,
        "result": ans,
        "n_fact": n_fact,
        "n_minus_r_fact": n_minus_r_fact,
        "expansion_str": expansion_str,
        "explanation": explanation,
        "formula_latex": r"P(n, r) = \frac{n!}{(n-r)!} = n(n-1)\dots(n-r+1)",
    }


# ==============================================================================
# 4. COMBINATIONS
# ==============================================================================

def calculate_combinations(n: int, r: int) -> Dict[str, Any]:
    """
    Calculate Combinations: C(n, r) = n! / (r! * (n-r)!)
    Represents the number of unordered subsets of r objects from a set of n.
    """
    if not isinstance(n, int) or not isinstance(r, int):
        raise TypeError("Inputs n and r must be integers.")
    if n < 0 or r < 0:
        raise ValueError("Inputs n and r must be non-negative integers.")
    if r > n:
        raise ValueError(f"Cannot select r = {r} items from n = {n} items (r cannot exceed n).")

    ans = math.comb(n, r)
    perm_val = math.perm(n, r)
    r_fact = math.factorial(r)

    explanation = (
        f"In a combination, ORDER DOES NOT MATTER. Selecting an unordered subset of {r} items "
        f"from {n} items yields {ans:,} possible combinations. Notice that "
        f"P({n}, {r}) = {r}! × C({n}, {r}) ({perm_val:,} = {r_fact} × {ans:,})."
    )

    return {
        "n": n,
        "r": r,
        "result": ans,
        "perm_result": perm_val,
        "r_factorial": r_fact,
        "symmetry_value": math.comb(n, n - r),
        "explanation": explanation,
        "formula_latex": r"C(n, r) = \binom{n}{r} = \frac{n!}{r!(n-r)!} = \frac{P(n, r)}{r!}",
    }


# ==============================================================================
# 5. BINOMIAL THEOREM
# ==============================================================================

def generate_pascals_triangle(num_rows: int) -> List[List[int]]:
    """Generate Pascal's triangle up to num_rows (0 <= num_rows <= 20)."""
    if not isinstance(num_rows, int) or num_rows < 0:
        raise ValueError("Number of rows must be a non-negative integer.")
    if num_rows > 25:
        raise ValueError("Pascal's triangle display bound is 25 rows.")

    triangle: List[List[int]] = []
    for row in range(num_rows + 1):
        current_row = [math.comb(row, k) for k in range(row + 1)]
        triangle.append(current_row)
    return triangle


def binomial_expansion(
    x_symbol: str = "x",
    y_symbol: str = "y",
    power_n: int = 4,
) -> Dict[str, Any]:
    """
    Generate symbolic and term-by-term Binomial Theorem expansion:
    (x + y)^n = sum_{k=0}^n C(n, k) * x^{n-k} * y^k
    """
    if not isinstance(power_n, int) or power_n < 0:
        raise ValueError("Power n must be a non-negative integer.")
    if power_n > 20:
        raise ValueError("Power n cannot exceed 20 for expansion clarity.")

    x_clean = x_symbol.strip() or "x"
    y_clean = y_symbol.strip() or "y"

    x_sym = sp.Symbol(x_clean)
    y_sym = sp.Symbol(y_clean)

    expr = (x_sym + y_sym) ** power_n
    expanded = sp.expand(expr)

    # Term breakdown
    terms = []
    latex_terms = []
    for k in range(power_n + 1):
        coeff = math.comb(power_n, k)
        p_x = power_n - k
        p_y = k
        term_desc = f"k={k}: C({power_n}, {k}) = {coeff}"
        term_latex = rf"\binom{{{power_n}}}{{{k}}} {x_clean}^{{{p_x}}} {y_clean}^{{{p_y}}} = {coeff} {x_clean}^{{{p_x}}} {y_clean}^{{{p_y}}}"
        terms.append({
            "k": k,
            "coeff": coeff,
            "x_power": p_x,
            "y_power": p_y,
            "desc": term_desc,
        })
        latex_terms.append(term_latex)

    return {
        "n": power_n,
        "x": x_clean,
        "y": y_clean,
        "symbolic_expansion": str(expanded),
        "latex_expression": sp.latex(expanded),
        "formula_latex": r"(x + y)^n = \sum_{k=0}^n \binom{n}{k} x^{n-k} y^k",
        "terms": terms,
        "coefficients": [t["coeff"] for t in terms],
    }


# ==============================================================================
# 6. PIGEONHOLE PRINCIPLE
# ==============================================================================

def pigeonhole_principle(
    num_pigeons: int,
    num_holes: int,
    item_name: str = "books",
    container_name: str = "racks",
) -> Dict[str, Any]:
    """
    Pigeonhole Principle & Generalized Pigeonhole Principle:
    If n items are placed into k containers, then at least one container
    must contain at least ceil(n / k) items.
    """
    if not isinstance(num_pigeons, int) or not isinstance(num_holes, int):
        raise TypeError("Number of items and containers must be integers.")
    if num_pigeons < 0:
        raise ValueError("Number of items (pigeons) cannot be negative.")
    if num_holes <= 0:
        raise ValueError("Number of containers (holes) must be strictly positive (>= 1).")

    min_max_items = math.ceil(num_pigeons / num_holes)
    has_guaranteed_collision = num_pigeons > num_holes

    basic_applies = num_pigeons > num_holes
    basic_statement = (
        f"Since {num_pigeons} {item_name} > {num_holes} {container_name}, "
        f"by the basic Pigeonhole Principle, at least ONE {container_name[:-1] if container_name.endswith('s') else container_name} "
        f"must contain MORE THAN 1 {item_name[:-1] if item_name.endswith('s') else item_name}."
        if basic_applies
        else f"Since {num_pigeons} <= {num_holes}, it is possible for each {container_name[:-1] if container_name.endswith('s') else container_name} to hold at most 1 item."
    )

    generalized_statement = (
        f"By the Generalized Pigeonhole Principle, at least one {container_name[:-1] if container_name.endswith('s') else container_name} "
        f"must contain at least ⌈{num_pigeons}/{num_holes}⌉ = {min_max_items} {item_name}."
    )

    return {
        "pigeons": num_pigeons,
        "holes": num_holes,
        "min_max_items": min_max_items,
        "has_guaranteed_collision": has_guaranteed_collision,
        "basic_statement": basic_statement,
        "generalized_statement": generalized_statement,
        "formula_latex": r"\text{Guaranteed minimum items in at least one container: } \left\lceil \frac{n}{k} \right\rceil",
    }


# ==============================================================================
# 7. MATHEMATICAL INDUCTION
# ==============================================================================

def verify_induction_identity(
    identity_key: str,
    max_n: int = 10,
) -> Dict[str, Any]:
    """
    Demonstrate Mathematical Induction for standard identities.
    Explains Base Case P(n0), Inductive Hypothesis P(k), and Inductive Step P(k) => P(k+1).
    Distinguishes computational verification from deductive mathematical proofs.
    """
    if max_n < 1:
        raise ValueError("max_n must be at least 1.")

    if identity_key == "sum_integers":
        # P(n): sum_{i=1}^n i = n(n+1)/2
        title = "Sum of First n Positive Integers"
        theorem_latex = r"P(n): \sum_{i=1}^n i = \frac{n(n+1)}{2}"
        base_n = 1
        base_lhs = 1
        base_rhs = 1 * (1 + 1) // 2

        hypothesis_text = r"Assume P(k) holds for an arbitrary integer k \ge 1: \quad 1 + 2 + \dots + k = \frac{k(k+1)}{2}"

        step_proof = [
            r"\text{We must prove } P(k+1): \quad 1 + 2 + \dots + k + (k+1) = \frac{(k+1)((k+1)+1)}{2} = \frac{(k+1)(k+2)}{2}",
            r"\text{Starting with the LHS of } P(k+1):",
            r"\text{LHS} = (1 + 2 + \dots + k) + (k+1)",
            r"\text{Substitute Inductive Hypothesis } P(k): \quad \text{LHS} = \frac{k(k+1)}{2} + (k+1)",
            r"\text{Factor out } (k+1): \quad \text{LHS} = (k+1)\left(\frac{k}{2} + 1\right) = (k+1)\left(\frac{k+2}{2}\right)",
            r"\text{LHS} = \frac{(k+1)(k+2)}{2} = \text{RHS}",
            r"\text{Since } P(1) \text{ is true and } P(k) \implies P(k+1), P(n) \text{ holds for all } n \ge 1 \quad \blacksquare",
        ]

        # Verification rows
        rows = []
        for n in range(1, max_n + 1):
            lhs = sum(range(1, n + 1))
            rhs = n * (n + 1) // 2
            rows.append({"n": n, "LHS": lhs, "RHS": rhs, "Matches": lhs == rhs})

    elif identity_key == "sum_squares":
        # P(n): sum_{i=1}^n i^2 = n(n+1)(2n+1)/6
        title = "Sum of First n Squares"
        theorem_latex = r"P(n): \sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}"
        base_n = 1
        base_lhs = 1**2
        base_rhs = 1 * (1 + 1) * (2 * 1 + 1) // 6

        hypothesis_text = r"Assume P(k) holds: \quad 1^2 + 2^2 + \dots + k^2 = \frac{k(k+1)(2k+1)}{6}"

        step_proof = [
            r"\text{Prove } P(k+1): \quad 1^2 + \dots + k^2 + (k+1)^2 = \frac{(k+1)(k+2)(2(k+1)+1)}{6} = \frac{(k+1)(k+2)(2k+3)}{6}",
            r"\text{LHS} = \frac{k(k+1)(2k+1)}{6} + (k+1)^2",
            r"\text{Factor out } \frac{k+1}{6}: \quad \text{LHS} = \frac{k+1}{6} [k(2k+1) + 6(k+1)]",
            r"\text{Expand inside brackets: } 2k^2 + k + 6k + 6 = 2k^2 + 7k + 6 = (k+2)(2k+3)",
            r"\text{LHS} = \frac{(k+1)(k+2)(2k+3)}{6} = \text{RHS} \quad \blacksquare",
        ]

        rows = []
        for n in range(1, max_n + 1):
            lhs = sum(i**2 for i in range(1, n + 1))
            rhs = n * (n + 1) * (2 * n + 1) // 6
            rows.append({"n": n, "LHS": lhs, "RHS": rhs, "Matches": lhs == rhs})

    elif identity_key == "powers_of_two":
        # P(n): sum_{i=0}^n 2^i = 2^{n+1} - 1
        title = "Sum of Powers of Two"
        theorem_latex = r"P(n): \sum_{i=0}^n 2^i = 2^{n+1} - 1"
        base_n = 0
        base_lhs = 2**0
        base_rhs = 2**(0 + 1) - 1

        hypothesis_text = r"Assume P(k) holds: \quad 1 + 2 + 4 + \dots + 2^k = 2^{k+1} - 1"

        step_proof = [
            r"\text{Prove } P(k+1): \quad \sum_{i=0}^{k+1} 2^i = 2^{(k+1)+1} - 1 = 2^{k+2} - 1",
            r"\text{LHS} = \left(\sum_{i=0}^k 2^i\right) + 2^{k+1} = (2^{k+1} - 1) + 2^{k+1}",
            r"\text{Combine like terms: } 2 \cdot 2^{k+1} - 1 = 2^{k+2} - 1 = \text{RHS} \quad \blacksquare",
        ]

        rows = []
        for n in range(0, max_n + 1):
            lhs = sum(2**i for i in range(n + 1))
            rhs = 2**(n + 1) - 1
            rows.append({"n": n, "LHS": lhs, "RHS": rhs, "Matches": lhs == rhs})

    else:
        raise ValueError(f"Unknown induction identity: {identity_key}")

    distinction_note = (
        "CRITICAL MATHEMATICAL DISTINCTION: "
        "The verification table demonstrates that the theorem holds for sample finite values of n, "
        "which confirms computational consistency. However, computational testing across finite values "
        "never constitutes a proof for all infinite integers. The three-step Principle of Mathematical Induction "
        "(Base Case + Inductive Hypothesis + Inductive Step) provides the rigorous, formal deductive proof "
        "establishing truth for all integers in the inductive domain."
    )

    return {
        "identity_key": identity_key,
        "title": title,
        "theorem_latex": theorem_latex,
        "base_n": base_n,
        "base_lhs": base_lhs,
        "base_rhs": base_rhs,
        "base_valid": base_lhs == base_rhs,
        "hypothesis_text": hypothesis_text,
        "step_proof": step_proof,
        "verification_table": rows,
        "distinction_note": distinction_note,
    }


# ==============================================================================
# 8. WELL ORDERING PRINCIPLE (WOP)
# ==============================================================================

def get_wop_library_presets() -> Dict[str, Dict[str, Any]]:
    """Return SmartLib scenarios demonstrating the Well Ordering Principle."""
    return {
        "Reservation Queue Priority Tokens": {
            "subset": [14, 7, 23, 3, 19, 11],
            "context": "Active reservation queue ticket numbers (subset of N). Next student served is the unique least ticket.",
        },
        "Days Remaining Until Book Return": {
            "subset": [12, 4, 9, 2, 14, 6],
            "context": "Remaining days across active loans (subset of Z>=0). Identifies earliest upcoming copy availability.",
        },
        "Available Physical Copy IDs": {
            "subset": [108, 102, 115, 105],
            "context": "Shelf copy identifiers currently on rack. Shelf-picking policy always selects the least copy ID.",
        },
    }


def demonstrate_well_ordering_principle(
    subset: List[int],
    context_label: str = "Non-empty Subset of Non-Negative Integers",
) -> Dict[str, Any]:
    """
    Demonstrate the Well Ordering Principle (WOP):
    Every non-empty subset S of non-negative integers (Z>=0, or N) contains a unique
    least element m in S such that m <= x for all x in S.
    """
    if not subset:
        raise ValueError("Well Ordering Principle requires a NON-EMPTY subset S (S != empty set).")

    validated: List[int] = []
    for item in subset:
        if isinstance(item, bool) or not isinstance(item, int):
            raise ValueError(f"All elements must be integers (not bool/float). Got {item!r}.")
        if item < 0:
            raise ValueError(
                f"Element {item} is negative. Standard WOP applies to non-negative integers Z>=0 "
                "(negative integer sets like all of Z have no least element)."
            )
        validated.append(item)

    unique_sorted = sorted(set(validated))
    least_element = unique_sorted[0]
    greatest_element = unique_sorted[-1]

    proof_steps = [
        rf"\text{{Given subset }} S = \{{{', '.join(str(x) for x in unique_sorted)}\}} \subseteq \mathbb{{Z}}_{{\ge 0}}, \quad S \neq \emptyset",
        rf"\text{{Unique Least Element }} m = \min(S) = {least_element} \in S",
        rf"\text{{Verification: }} \forall x \in S, \; {least_element} \le x",
        r"\text{Equivalence to Induction: WOP} \iff \text{Principle of Mathematical Induction (minimal counterexample method).}",
    ]

    return {
        "subset": unique_sorted,
        "cardinality": len(unique_sorted),
        "least_element": least_element,
        "greatest_element": greatest_element,
        "is_well_ordered": True,
        "context_label": context_label,
        "theorem_latex": r"\forall S \subseteq \mathbb{Z}_{\ge 0},\; S \neq \emptyset \implies \exists!\, m \in S \text{ s.t. } \forall x \in S,\; m \le x",
        "proof_steps": proof_steps,
        "non_example_note": (
            "Contrast: The full set of integers Z (negative numbers unbounded below) and the open real interval "
            "(0, 1) are NOT well-ordered under <= because neither contains a least element."
        ),
        "induction_link": (
            "Proof Technique (Minimal Counterexample): Suppose a property P(n) fails for some n >= 0. "
            "By WOP, the set of counterexamples C = {n in Z>=0 : ~P(n)} must have a least element m, "
            "which leads to a contradiction against the base case or inductive step."
        ),
    }


