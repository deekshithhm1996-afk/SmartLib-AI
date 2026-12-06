"""
SmartLib AI - Unit 3: Relations and Functions Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)

This module implements discrete relation and function engines:
1. Sets and Cartesian Products (A × B, ordered pairs, cardinality).
2. Binary Relations and 0-1 Boolean Relation Matrices (M_R).
3. Relation Property Verifiers:
   - Reflexive & Irreflexive
   - Symmetric & Antisymmetric
   - Transitive (via matrix and pair composition)
4. Equivalence Relations & Partition into Equivalence Classes.
5. Partial Orders (Posets): comparable and incomparable elements, extremal elements.
6. Hasse Diagrams: Transitive reduction and NetworkX/Matplotlib diagram generation.
7. Functions: Domain, Codomain, Range, Injective, Surjective, and Bijective verifiers,
   with bipartite mapping visualization.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional, Set, Tuple
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for server/Streamlit safety
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd


# ==============================================================================
# 1. SETS AND CARTESIAN PRODUCTS
# ==============================================================================

def compute_cartesian_product(
    set_a: List[str],
    set_b: List[str],
) -> Dict[str, Any]:
    """
    Compute Cartesian Product: A × B = {(a, b) | a ∈ A, b ∈ B}
    Cardinality: |A × B| = |A| × |B|
    """
    # Preserve unique ordered elements
    clean_a = list(dict.fromkeys(str(x).strip() for x in set_a if str(x).strip()))
    clean_b = list(dict.fromkeys(str(y).strip() for y in set_b if str(y).strip()))

    pairs = [(a, b) for a in clean_a for b in clean_b]
    cardinality = len(clean_a) * len(clean_b)

    return {
        "set_a": clean_a,
        "set_b": clean_b,
        "cardinality_a": len(clean_a),
        "cardinality_b": len(clean_b),
        "product_pairs": pairs,
        "total_pairs": len(pairs),
        "cardinality": cardinality,
        "formula_latex": r"A \times B = \{(a, b) \mid a \in A \land b \in B\}, \quad |A \times B| = |A| \cdot |B|",
    }


# ==============================================================================
# 2. BINARY RELATIONS & RELATION MATRICES
# ==============================================================================

def validate_relation(
    set_elements: List[str],
    relation_pairs: List[Any],
) -> Tuple[List[str], Set[Tuple[str, str]]]:
    """
    Validate that:
    1. Every relation pair is a 2-tuple (a, b).
    2. Every pair (a, b) belongs to the Cartesian product A × A of the supplied set.
    3. Rejects unknown elements not belonging to set A.
    4. Rejects malformed pairs (length != 2 or non-iterable).
    Returns cleaned elements list and validated set of (a, b) string tuples.
    """
    if set_elements is None:
        raise TypeError("Set elements cannot be None.")
    if not isinstance(set_elements, (list, tuple, set)):
        raise TypeError(f"Set elements must be a collection, got {type(set_elements).__name__}.")

    elements = list(dict.fromkeys(str(x).strip() for x in set_elements if str(x).strip()))
    elem_set = set(elements)

    if relation_pairs is None:
        raise TypeError("Relation pairs cannot be None.")
    if not isinstance(relation_pairs, (list, tuple, set)):
        raise TypeError(f"Relation pairs must be a collection of 2-tuples, got {type(relation_pairs).__name__}.")

    validated_pairs: Set[Tuple[str, str]] = set()
    for idx, pair in enumerate(relation_pairs):
        if not isinstance(pair, (tuple, list)) or len(pair) != 2:
            raise ValueError(
                f"Malformed relation pair at index {idx}: expected a 2-tuple (a, b), got {pair!r}."
            )
        a_str = str(pair[0]).strip()
        b_str = str(pair[1]).strip()

        if a_str not in elem_set:
            raise ValueError(
                f"Unknown element '{a_str}' in relation pair ({a_str}, {b_str}). "
                f"The first element does not belong to the underlying set A = {elements}."
            )
        if b_str not in elem_set:
            raise ValueError(
                f"Unknown element '{b_str}' in relation pair ({a_str}, {b_str}). "
                f"The second element does not belong to the underlying set A = {elements}."
            )

        validated_pairs.add((a_str, b_str))

    return elements, validated_pairs


def generate_relation_matrix(
    set_elements: List[str],
    relation_pairs: List[Tuple[str, str]],
) -> Tuple[np.ndarray, pd.DataFrame]:
    """
    Generate 0-1 Boolean Relation Matrix M_R for a relation on set A.
    M_R[i, j] = 1 if (a_i, a_j) ∈ R else 0.
    Validates that all pairs belong to A × A.
    """
    elements, r_set = validate_relation(set_elements, relation_pairs)
    n = len(elements)
    elem_to_idx = {elem: idx for idx, elem in enumerate(elements)}

    matrix = np.zeros((n, n), dtype=int)
    for a, b in r_set:
        matrix[elem_to_idx[a], elem_to_idx[b]] = 1

    df_matrix = pd.DataFrame(matrix, index=elements, columns=elements)
    return matrix, df_matrix


# ==============================================================================
# 3. PROPERTIES OF RELATIONS
# ==============================================================================

def analyze_relation_properties(
    set_elements: List[str],
    relation_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """
    Analyze all 5 fundamental mathematical properties of a relation R on set A:
    1. Reflexive: ∀x ∈ A, (x, x) ∈ R
    2. Irreflexive: ∀x ∈ A, (x, x) ∉ R
    3. Symmetric: ∀x, y ∈ A, (x, y) ∈ R ⟹ (y, x) ∈ R
    4. Antisymmetric: ∀x, y ∈ A, ((x, y) ∈ R ∧ (y, x) ∈ R) ⟹ x = y
    5. Transitive: ∀x, y, z ∈ A, ((x, y) ∈ R ∧ (y, z) ∈ R) ⟹ (x, z) ∈ R

    Validates that every pair in relation_pairs belongs to A × A.
    """
    elements, r_set = validate_relation(set_elements, relation_pairs)
    matrix, df_matrix = generate_relation_matrix(elements, list(r_set))

    n = len(elements)

    # 1. Reflexive & Irreflexive
    missing_reflexive = [x for x in elements if (x, x) not in r_set]
    is_reflexive = len(missing_reflexive) == 0

    present_self_loops = [x for x in elements if (x, x) in r_set]
    is_irreflexive = len(present_self_loops) == 0

    reflexive_desc = (
        "Reflexive: TRUE. Every element x ∈ A is related to itself (x, x) ∈ R."
        if is_reflexive
        else f"Reflexive: FALSE. Missing diagonal pair(s): {missing_reflexive}."
    )
    irreflexive_desc = (
        "Irreflexive: TRUE. No element x ∈ A is related to itself (diagonal is all 0s)."
        if is_irreflexive
        else f"Irreflexive: FALSE. Contains self-loop pair(s): {present_self_loops}."
    )

    # 2. Symmetric
    missing_symmetric = []
    for x, y in r_set:
        if (y, x) not in r_set:
            missing_symmetric.append(((x, y), (y, x)))
    is_symmetric = len(missing_symmetric) == 0
    symmetric_desc = (
        "Symmetric: TRUE. For all (x, y) ∈ R, the converse (y, x) ∈ R (M_R = M_R^T)."
        if is_symmetric
        else f"Symmetric: FALSE. Found pair without reverse: {missing_symmetric[0][0]} ∈ R but {missing_symmetric[0][1]} ∉ R."
    )

    # 3. Antisymmetric
    violating_antisymmetric = []
    for x, y in r_set:
        if x != y and (y, x) in r_set:
            if (y, x, x, y) not in [(b, a, a, b) for a, b, _, _ in violating_antisymmetric]:
                violating_antisymmetric.append((x, y, y, x))
    is_antisymmetric = len(violating_antisymmetric) == 0
    antisymmetric_desc = (
        "Antisymmetric: TRUE. No two distinct elements mutually relate to each other."
        if is_antisymmetric
        else f"Antisymmetric: FALSE. Distinct pairs relate both ways: ({violating_antisymmetric[0][0]}, {violating_antisymmetric[0][1]}) and ({violating_antisymmetric[0][2]}, {violating_antisymmetric[0][3]})."
    )

    # 4. Transitive
    missing_transitive = []
    for x, y in r_set:
        for y2, z in r_set:
            if y == y2 and (x, z) not in r_set:
                missing_transitive.append(((x, y), (y, z), (x, z)))
    is_transitive = len(missing_transitive) == 0
    transitive_desc = (
        "Transitive: TRUE. Whenever (x, y) ∈ R and (y, z) ∈ R, then (x, z) ∈ R."
        if is_transitive
        else f"Transitive: FALSE. Found ({missing_transitive[0][0][0]}, {missing_transitive[0][0][1]}) and ({missing_transitive[0][1][0]}, {missing_transitive[0][1][1]}), but missing shortcut ({missing_transitive[0][2][0]}, {missing_transitive[0][2][1]})."
    )

    # Equivalence & Partial Order classifications
    is_equivalence = is_reflexive and is_symmetric and is_transitive
    is_partial_order = is_reflexive and is_antisymmetric and is_transitive

    return {
        "elements": elements,
        "relation_pairs": list(r_set),
        "matrix": matrix,
        "df_matrix": df_matrix,
        "is_reflexive": is_reflexive,
        "reflexive_desc": reflexive_desc,
        "missing_reflexive": missing_reflexive,
        "is_irreflexive": is_irreflexive,
        "irreflexive_desc": irreflexive_desc,
        "is_symmetric": is_symmetric,
        "symmetric_desc": symmetric_desc,
        "missing_symmetric": missing_symmetric,
        "is_antisymmetric": is_antisymmetric,
        "antisymmetric_desc": antisymmetric_desc,
        "violating_antisymmetric": violating_antisymmetric,
        "is_transitive": is_transitive,
        "transitive_desc": transitive_desc,
        "missing_transitive": missing_transitive,
        "is_equivalence": is_equivalence,
        "is_partial_order": is_partial_order,
    }


# ==============================================================================
# 4. EQUIVALENCE RELATIONS & EQUIVALENCE CLASSES
# ==============================================================================

def compute_equivalence_classes(
    set_elements: List[str],
    relation_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """
    Verify Equivalence Relation (Reflexive + Symmetric + Transitive)
    and compute partition into Equivalence Classes: [a] = {x ∈ A | (a, x) ∈ R}.
    """
    analysis = analyze_relation_properties(set_elements, relation_pairs)
    elements = analysis["elements"]
    r_set = set(analysis["relation_pairs"])

    if not analysis["is_equivalence"]:
        reasons = []
        if not analysis["is_reflexive"]:
            reasons.append("Not Reflexive")
        if not analysis["is_symmetric"]:
            reasons.append("Not Symmetric")
        if not analysis["is_transitive"]:
            reasons.append("Not Transitive")

        return {
            "is_equivalence": False,
            "reasons": reasons,
            "classes": {},
            "partition": [],
            "explanation": f"Relation is NOT an equivalence relation because it is: {', '.join(reasons)}.",
        }

    # Compute equivalence classes [a]
    visited = set()
    classes: Dict[str, List[str]] = {}
    partition: List[List[str]] = []

    for elem in elements:
        equiv_set = sorted([x for x in elements if (elem, x) in r_set])
        classes[elem] = equiv_set
        if elem not in visited:
            partition.append(equiv_set)
            visited.update(equiv_set)

    explanation = (
        f"Relation is a valid EQUIVALENCE RELATION (Reflexive, Symmetric, and Transitive). "
        f"It partitions set A into {len(partition)} disjoint equivalence class(es)."
    )

    return {
        "is_equivalence": True,
        "classes": classes,
        "partition": partition,
        "explanation": explanation,
        "reasons": [],
    }


# ==============================================================================
# 5. PARTIAL ORDERS & HASSE DIAGRAMS
# ==============================================================================

def analyze_partial_order(
    set_elements: List[str],
    relation_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """
    Verify Partial Order (Reflexive + Antisymmetric + Transitive) on set A.
    Identifies comparable vs incomparable element pairs and extremal elements.
    """
    analysis = analyze_relation_properties(set_elements, relation_pairs)
    elements = analysis["elements"]
    r_set = set(analysis["relation_pairs"])

    if not analysis["is_partial_order"]:
        reasons = []
        if not analysis["is_reflexive"]:
            reasons.append("Not Reflexive")
        if not analysis["is_antisymmetric"]:
            reasons.append("Not Antisymmetric")
        if not analysis["is_transitive"]:
            reasons.append("Not Transitive")
        return {
            "is_partial_order": False,
            "reasons": reasons,
            "comparable_pairs": [],
            "incomparable_pairs": [],
            "minimal_elements": [],
            "maximal_elements": [],
            "least_element": None,
            "greatest_element": None,
            "explanation": f"Relation is NOT a partial order: {', '.join(reasons)}.",
        }

    # Comparable & Incomparable pairs (for distinct x, y)
    comparable = []
    incomparable = []
    for i in range(len(elements)):
        for j in range(i + 1, len(elements)):
            x, y = elements[i], elements[j]
            if (x, y) in r_set or (y, x) in r_set:
                direction = f"{x} ≤ {y}" if (x, y) in r_set else f"{y} ≤ {x}"
                comparable.append((x, y, direction))
            else:
                incomparable.append((x, y))

    # Extremal elements:
    # Minimal: no other y != x with (y, x) in r_set
    minimal = [x for x in elements if not any((y, x) in r_set and y != x for y in elements)]
    # Maximal: no other y != x with (x, y) in r_set
    maximal = [x for x in elements if not any((x, y) in r_set and y != x for y in elements)]

    # Least element (Minimum): relates to ALL elements: for all y, (x, y) in r_set
    least = next((x for x in minimal if all((x, y) in r_set for y in elements)), None)
    # Greatest element (Maximum): all relate to it: for all y, (y, x) in r_set
    greatest = next((x for x in maximal if all((y, x) in r_set for y in elements)), None)

    return {
        "is_partial_order": True,
        "reasons": [],
        "comparable_pairs": comparable,
        "incomparable_pairs": incomparable,
        "minimal_elements": minimal,
        "maximal_elements": maximal,
        "least_element": least,
        "greatest_element": greatest,
        "explanation": "Valid Partial Order (Poset). Satisfies Reflexivity, Antisymmetry, and Transitivity.",
    }


def generate_hasse_diagram_edges(
    set_elements: List[str],
    relation_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """
    Perform Transitive Reduction on a partial order (poset) to obtain Hasse Diagram edges:
    1. Eliminate all self-loops (x, x) (implied by reflexivity).
    2. Eliminate all redundant transitive shortcuts:
       Edge (x, z) is redundant if there exists an intermediate y != x, z
       such that (x, y) ∈ R and (y, z) ∈ R.
    """
    po_check = analyze_partial_order(set_elements, relation_pairs)
    if not po_check["is_partial_order"]:
        raise ValueError(f"Cannot construct Hasse diagram: {po_check['explanation']}")

    elements = set_elements
    r_set = set(relation_pairs)

    # 1. Non-reflexive edges
    strict_edges = [(x, y) for (x, y) in r_set if x != y]

    # 2. Transitive reduction (covering relation)
    hasse_edges = []
    for x, z in strict_edges:
        # Check if there exists an intermediate y
        has_intermediate = any(
            y != x and y != z and (x, y) in r_set and (y, z) in r_set
            for y in elements
        )
        if not has_intermediate:
            hasse_edges.append((x, z))

    return {
        "elements": elements,
        "all_edges_count": len(relation_pairs),
        "strict_edges_count": len(strict_edges),
        "hasse_edges": hasse_edges,
        "hasse_edges_count": len(hasse_edges),
        "po_data": po_check,
    }


def draw_hasse_diagram(
    set_elements: List[str],
    hasse_edges: List[Tuple[str, str]],
    title: str = "Hasse Diagram of Poset",
) -> plt.Figure:
    """
    Draw a clean, aesthetically styled Hasse Diagram using NetworkX and Matplotlib.
    Renders elements in hierarchical layers using topological sorting or multipartite layout.
    """
    G = nx.DiGraph()
    G.add_nodes_from(set_elements)
    G.add_edges_from(hasse_edges)

    fig, ax = plt.subplots(figsize=(7, 5), dpi=120)

    # Compute topological generations for clean upward stratification
    try:
        generations = list(nx.topological_generations(G))
        pos = {}
        for layer_idx, nodes in enumerate(generations):
            width = len(nodes)
            for node_idx, node in enumerate(nodes):
                # Spread nodes horizontally across layer
                x = (node_idx - (width - 1) / 2.0) * 1.5
                y = layer_idx * 1.8
                pos[node] = (x, y)
    except Exception:
        pos = nx.spring_layout(G, seed=42)

    # Draw nodes and labels
    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color="#1E3A8A",
        node_size=1600,
        edgecolors="#2563EB",
        linewidths=2.0,
    )
    nx.draw_networkx_labels(
        G, pos, ax=ax,
        font_color="#FFFFFF",
        font_size=10,
        font_weight="bold",
        font_family="sans-serif",
    )
    # Draw edges upward without arrows (standard Hasse convention: upward direction implies ≤)
    nx.draw_networkx_edges(
        G, pos, ax=ax,
        arrows=False,
        edge_color="#475569",
        width=2.2,
        style="solid",
    )

    ax.set_title(title, fontsize=12, fontweight="bold", pad=15, color="#0F172A")
    ax.axis("off")
    plt.tight_layout()
    return fig


# ==============================================================================
# 6. FUNCTIONS AND MAPPINGS
# ==============================================================================

def analyze_function_properties(
    domain: List[str],
    codomain: List[str],
    mapping_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """
    Verify whether a set of ordered pairs f ⊆ A × B constitutes a valid function f: A → B.
    If valid, evaluate:
    1. Injective (One-to-One): f(x1) = f(x2) ⟹ x1 = x2
    2. Surjective (Onto): Range f(A) = Codomain B
    3. Bijective: Both Injective and Surjective
    """
    clean_dom = list(dict.fromkeys(str(x).strip() for x in domain if str(x).strip()))
    clean_codom = list(dict.fromkeys(str(y).strip() for y in codomain if str(y).strip()))

    # Map each domain element to its target(s)
    dom_mapping: Dict[str, List[str]] = {x: [] for x in clean_dom}
    invalid_pairs = []

    for a, b in mapping_pairs:
        a_str, b_str = str(a).strip(), str(b).strip()
        if a_str not in dom_mapping:
            invalid_pairs.append((a_str, b_str, "Domain element not in Set A"))
        elif b_str not in clean_codom:
            invalid_pairs.append((a_str, b_str, "Codomain element not in Set B"))
        else:
            dom_mapping[a_str].append(b_str)

    # Function Validity Check
    unmapped_elements = [x for x, targets in dom_mapping.items() if len(targets) == 0]
    multi_mapped_elements = [x for x, targets in dom_mapping.items() if len(targets) > 1]

    is_function = len(unmapped_elements) == 0 and len(multi_mapped_elements) == 0 and len(invalid_pairs) == 0

    if not is_function:
        errors = []
        if unmapped_elements:
            errors.append(f"Elements in domain have no assigned image (not totally defined): {unmapped_elements}")
        if multi_mapped_elements:
            errors.append(f"Elements in domain have multiple outputs (not single-valued): {multi_mapped_elements}")
        if invalid_pairs:
            errors.append(f"Contains invalid pairs outside sets: {invalid_pairs}")

        return {
            "is_function": False,
            "errors": errors,
            "domain": clean_dom,
            "codomain": clean_codom,
            "range": [],
            "is_injective": False,
            "is_surjective": False,
            "is_bijective": False,
            "explanation": "Relation violates the formal definition of a function.",
        }

    # Range (Image)
    actual_mapping = {x: targets[0] for x, targets in dom_mapping.items()}
    range_set = sorted(list(set(actual_mapping.values())))

    # 1. Injective (One-to-One)
    # Check if any two distinct domain inputs yield the same output
    outputs_seen: Dict[str, List[str]] = {}
    for x, y in actual_mapping.items():
        outputs_seen.setdefault(y, []).append(x)
    collisions = {y: xs for y, xs in outputs_seen.items() if len(xs) > 1}
    is_injective = len(collisions) == 0

    injective_desc = (
        "Injective (One-to-One): TRUE. Distinct domain elements map to distinct codomain outputs."
        if is_injective
        else f"Injective: FALSE. Multiple inputs share the same output: {collisions}."
    )

    # 2. Surjective (Onto)
    # Check if Range covers entire Codomain
    uncovered_codomain = [y for y in clean_codom if y not in outputs_seen]
    is_surjective = len(uncovered_codomain) == 0

    surjective_desc = (
        "Surjective (Onto): TRUE. Range equals Codomain (|f(A)| = |B|). Every codomain element has a pre-image."
        if is_surjective
        else f"Surjective: FALSE. Codomain element(s) with no pre-image: {uncovered_codomain}."
    )

    # 3. Bijective
    is_bijective = is_injective and is_surjective
    bijective_desc = (
        "Bijective (One-to-One & Onto): TRUE. Function is a perfect one-to-one correspondence (Invertible)."
        if is_bijective
        else "Bijective: FALSE. Must be both Injective and Surjective."
    )

    return {
        "is_function": True,
        "errors": [],
        "domain": clean_dom,
        "codomain": clean_codom,
        "range": range_set,
        "mapping": actual_mapping,
        "is_injective": is_injective,
        "injective_desc": injective_desc,
        "is_surjective": is_surjective,
        "surjective_desc": surjective_desc,
        "is_bijective": is_bijective,
        "bijective_desc": bijective_desc,
        "explanation": "Valid Function: Every domain element maps to exactly one codomain element.",
    }


def draw_bipartite_function_mapping(
    domain: List[str],
    codomain: List[str],
    mapping: Dict[str, str],
    title: str = "Function Mapping: f: A → B",
) -> plt.Figure:
    """
    Draw a bipartite mapping diagram with domain A on the left,
    codomain B on the right, and directed arrows indicating assignments.
    """
    fig, ax = plt.subplots(figsize=(7, 4.5), dpi=120)

    y_dom = np.linspace(len(domain), 1, len(domain)) if len(domain) > 1 else [2.0]
    y_codom = np.linspace(len(codomain), 1, len(codomain)) if len(codomain) > 1 else [2.0]

    dom_pos = {elem: (1.0, y) for elem, y in zip(domain, y_dom)}
    codom_pos = {elem: (4.0, y) for elem, y in zip(codomain, y_codom)}

    # Draw domain nodes
    for elem, (x, y) in dom_pos.items():
        ax.scatter(x, y, s=800, color="#1E3A8A", edgecolors="#2563EB", linewidth=1.5, zorder=3)
        ax.text(x - 0.2, y, elem, ha="right", va="center", fontsize=9, fontweight="bold", color="#1E293B")

    # Draw codomain nodes
    for elem, (x, y) in codom_pos.items():
        ax.scatter(x, y, s=800, color="#10B981", edgecolors="#059669", linewidth=1.5, zorder=3)
        ax.text(x + 0.2, y, elem, ha="left", va="center", fontsize=9, fontweight="bold", color="#1E293B")

    # Draw directed arrows
    for src, dst in mapping.items():
        if src in dom_pos and dst in codom_pos:
            x1, y1 = dom_pos[src]
            x2, y2 = codom_pos[dst]
            ax.annotate(
                "",
                xy=(x2 - 0.15, y2),
                xytext=(x1 + 0.15, y1),
                arrowprops=dict(
                    arrowstyle="->",
                    color="#2563EB",
                    lw=2.0,
                    shrinkA=5,
                    shrinkB=5,
                ),
                zorder=2,
            )

    # Headers
    max_y = max(max(y_dom, default=1), max(y_codom, default=1)) + 0.8
    ax.text(1.0, max_y, "Domain A", ha="center", fontsize=11, fontweight="bold", color="#1E3A8A")
    ax.text(4.0, max_y, "Codomain B", ha="center", fontsize=11, fontweight="bold", color="#059669")

    ax.set_xlim(0, 5)
    ax.set_ylim(0, max_y + 0.6)
    ax.axis("off")
    ax.set_title(title, fontsize=12, fontweight="bold", pad=10, color="#0F172A")
    plt.tight_layout()
    return fig


def compute_inverse_function(
    domain: List[str],
    codomain: List[str],
    mapping_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """
    Analyze invertibility of f: A -> B and compute f^{-1}: B -> A if f is bijective.
    Also returns the formal inverse relation {(b, a) | (a, b) in f} and identity
    checks (f^{-1} o f = id_A, f o f^{-1} = id_B) when invertible.
    """
    f_info = analyze_function_properties(domain, codomain, mapping_pairs)
    if not f_info["is_function"]:
        return {
            "is_valid_function": False,
            "is_invertible": False,
            "errors": f_info["errors"],
            "inverse_mapping": {},
            "inverse_pairs": [],
            "explanation": "Input is not a valid function, so an inverse function cannot exist.",
        }

    f_map: Dict[str, str] = f_info["mapping"]
    inverse_relation_pairs = [(b, a) for a, b in f_map.items()]

    if not f_info["is_bijective"]:
        reasons = []
        if not f_info["is_injective"]:
            reasons.append("Not Injective: two distinct domain elements share the same image, making f^{-1} multi-valued.")
        if not f_info["is_surjective"]:
            reasons.append("Not Surjective: at least one codomain element has no pre-image, leaving f^{-1} undefined there.")
        return {
            "is_valid_function": True,
            "is_invertible": False,
            "errors": reasons,
            "inverse_mapping": {},
            "inverse_pairs": inverse_relation_pairs,
            "f_info": f_info,
            "explanation": "Function f is NOT bijective, therefore f^{-1} is only a relation, not a function. " + " ".join(reasons),
        }

    inv_map = {b: a for a, b in f_map.items()}
    identity_a_verified = all(inv_map[f_map[a]] == a for a in f_info["domain"])
    identity_b_verified = all(f_map[inv_map[b]] == b for b in f_info["codomain"])

    return {
        "is_valid_function": True,
        "is_invertible": True,
        "errors": [],
        "domain": f_info["codomain"],
        "codomain": f_info["domain"],
        "inverse_mapping": inv_map,
        "inverse_pairs": [(b, inv_map[b]) for b in f_info["codomain"]],
        "identity_a_verified": identity_a_verified,
        "identity_b_verified": identity_b_verified,
        "f_info": f_info,
        "explanation": "Bijective correspondence verified: f^{-1}: B -> A exists, is bijective, and satisfies (f^{-1} o f) = id_A and (f o f^{-1}) = id_B.",
    }


def compose_functions(
    domain_a: List[str],
    codomain_b: List[str],
    f_pairs: List[Tuple[str, str]],
    codomain_c: List[str],
    g_pairs: List[Tuple[str, str]],
) -> Dict[str, Any]:
    """
    Compute the composite function (g o f): A -> C defined by (g o f)(a) = g(f(a)),
    given f: A -> B and g: B -> C. Validates both constituent functions first.
    """
    f_res = analyze_function_properties(domain_a, codomain_b, f_pairs)
    g_res = analyze_function_properties(codomain_b, codomain_c, g_pairs)

    errors: List[str] = []
    if not f_res["is_function"]:
        errors.extend([f"Function f error: {e}" for e in f_res["errors"]])
    if not g_res["is_function"]:
        errors.extend([f"Function g error: {e}" for e in g_res["errors"]])

    if errors:
        return {
            "is_valid_composition": False,
            "errors": errors,
            "f_info": f_res,
            "g_info": g_res,
            "composite_pairs": [],
            "composite_mapping": {},
            "trace": [],
            "explanation": "Cannot compose g o f because one or both constituent mappings are not valid functions.",
        }

    f_map = f_res["mapping"]
    g_map = g_res["mapping"]
    composite_pairs: List[Tuple[str, str]] = []
    trace: List[Dict[str, str]] = []

    for a in f_res["domain"]:
        b = f_map[a]
        c = g_map[b]
        composite_pairs.append((a, c))
        trace.append({"a (in A)": a, "b = f(a) (in B)": b, "c = g(f(a)) (in C)": c, "Composition": f"(g o f)({a}) = g({b}) = {c}"})

    gof_res = analyze_function_properties(f_res["domain"], g_res["codomain"], composite_pairs)

    return {
        "is_valid_composition": True,
        "errors": [],
        "domain_a": f_res["domain"],
        "codomain_b": f_res["codomain"],
        "codomain_c": g_res["codomain"],
        "f_info": f_res,
        "g_info": g_res,
        "composite_pairs": composite_pairs,
        "composite_mapping": gof_res["mapping"],
        "composite_info": gof_res,
        "trace": trace,
        "is_injective": gof_res["is_injective"],
        "is_surjective": gof_res["is_surjective"],
        "is_bijective": gof_res["is_bijective"],
        "explanation": (
            f"Valid composite function (g o f): A -> C computed across {len(composite_pairs)} elements "
            f"(Injective: {gof_res['is_injective']}, Surjective: {gof_res['is_surjective']}, Bijective: {gof_res['is_bijective']})."
        ),
    }


def draw_function_composition(
    domain_a: List[str],
    codomain_b: List[str],
    codomain_c: List[str],
    f_map: Dict[str, str],
    g_map: Dict[str, str],
    title: str = "Function Composition: (g o f): A -> C",
) -> plt.Figure:
    """Draw a three-column tripartite mapping diagram A -> B -> C."""
    fig, ax = plt.subplots(figsize=(8.5, 4.6), dpi=120)

    y_a = np.linspace(len(domain_a), 1, len(domain_a)) if len(domain_a) > 1 else [2.0]
    y_b = np.linspace(len(codomain_b), 1, len(codomain_b)) if len(codomain_b) > 1 else [2.0]
    y_c = np.linspace(len(codomain_c), 1, len(codomain_c)) if len(codomain_c) > 1 else [2.0]

    pos_a = {el: (1.0, y) for el, y in zip(domain_a, y_a)}
    pos_b = {el: (3.5, y) for el, y in zip(codomain_b, y_b)}
    pos_c = {el: (6.0, y) for el, y in zip(codomain_c, y_c)}

    for el, (x, y) in pos_a.items():
        ax.scatter(x, y, s=700, color="#1E3A8A", edgecolors="#2563EB", linewidth=1.5, zorder=3)
        ax.text(x - 0.18, y, el, ha="right", va="center", fontsize=8.5, fontweight="bold", color="#1E293B")
    for el, (x, y) in pos_b.items():
        ax.scatter(x, y, s=700, color="#F59E0B", edgecolors="#D97706", linewidth=1.5, zorder=3)
        ax.text(x, y + 0.25, el, ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1E293B")
    for el, (x, y) in pos_c.items():
        ax.scatter(x, y, s=700, color="#10B981", edgecolors="#059669", linewidth=1.5, zorder=3)
        ax.text(x + 0.18, y, el, ha="left", va="center", fontsize=8.5, fontweight="bold", color="#1E293B")

    for a, b in f_map.items():
        if a in pos_a and b in pos_b:
            ax.annotate("", xy=(pos_b[b][0] - 0.15, pos_b[b][1]), xytext=(pos_a[a][0] + 0.15, pos_a[a][1]),
                        arrowprops=dict(arrowstyle="->", color="#2563EB", lw=1.8), zorder=2)
    for b, c in g_map.items():
        if b in pos_b and c in pos_c:
            ax.annotate("", xy=(pos_c[c][0] - 0.15, pos_c[c][1]), xytext=(pos_b[b][0] + 0.15, pos_b[b][1]),
                        arrowprops=dict(arrowstyle="->", color="#059669", lw=1.8), zorder=2)

    max_y = max(max(y_a, default=1), max(y_b, default=1), max(y_c, default=1)) + 0.85
    ax.text(1.0, max_y, "Set A", ha="center", fontsize=10.5, fontweight="bold", color="#1E3A8A")
    ax.text(3.5, max_y, "Set B (f ->)", ha="center", fontsize=10.5, fontweight="bold", color="#B45309")
    ax.text(6.0, max_y, "Set C (g ->)", ha="center", fontsize=10.5, fontweight="bold", color="#059669")

    ax.set_xlim(0, 7)
    ax.set_ylim(0, max_y + 0.6)
    ax.axis("off")
    ax.set_title(title, fontsize=12, fontweight="bold", pad=10, color="#0F172A")
    plt.tight_layout()
    return fig

