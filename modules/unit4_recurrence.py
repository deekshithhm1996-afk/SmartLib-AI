"""
SmartLib AI - Unit 4: Recurrence Relations Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)

Mathematical formulation:
1. First-Order Linear Recurrence Relations:
   - Homogeneous: a_n = c * a_{n-1}  =>  a_n = a_0 * c^n
   - Non-Homogeneous: a_n = c * a_{n-1} + d
2. Second-Order Linear Homogeneous Recurrence Relations:
   - Form: a_n = c_1 * a_{n-1} + c_2 * a_{n-2}
   - Characteristic Equation: r^2 - c_1 * r - c_2 = 0
   - Case 1 (Distinct Real Roots): a_n = A * r_1^n + B * r_2^n
   - Case 2 (Repeated Real Roots): a_n = (A + B * n) * r^n
   - Case 3 (Complex Conjugate Roots): a_n = rho^n * [A * cos(n * theta) + B * sin(n * theta)]
3. Sequence Generation & Step Verification
4. Real-world Library Scenarios: Circulation Growth, Book Depreciation & Restocking.
"""

from __future__ import annotations
import cmath
import math
from typing import Any, Dict, List, Optional, Tuple, Union
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp


# ==============================================================================
# 1. FIRST-ORDER RECURRENCE RELATIONS
# ==============================================================================

def solve_first_order_recurrence(
    c: float,
    d: float,
    a0: float,
    num_terms: int = 10,
) -> Dict[str, Any]:
    """
    Solve first-order linear recurrence relation:
    a_n = c * a_{n-1} + d  with initial condition a_0.

    Closed form:
    - If c == 1: a_n = a_0 + n * d  (Arithmetic progression)
    - If c != 1: a_n = c^n * a_0 + d * (c^n - 1) / (c - 1)  (Geometric + constant driver)
    """
    if num_terms < 1:
        raise ValueError("num_terms must be at least 1.")
    if num_terms > 100:
        raise ValueError("num_terms cannot exceed 100 for numerical stability.")

    is_homogeneous = math.isclose(d, 0.0, abs_tol=1e-9)

    # Compute sequence iteratively
    terms: List[float] = [float(a0)]
    for n in range(1, num_terms):
        next_term = c * terms[-1] + d
        terms.append(float(next_term))

    # Analytical closed-form expression
    n_sym = sp.Symbol('n', integer=True, non_negative=True)
    if math.isclose(c, 1.0, abs_tol=1e-9):
        # a_n = a0 + n * d
        closed_form_expr = a0 + n_sym * d
        closed_form_latex = rf"a_n = {a0} + {d}n" if not is_homogeneous else rf"a_n = {a0}"
        solution_type = "Arithmetic Progression (c = 1)"
    else:
        # a_n = c^n * a0 + d * (c^n - 1) / (c - 1)
        if is_homogeneous:
            closed_form_expr = a0 * (c ** n_sym)
            closed_form_latex = rf"a_n = {a0} \cdot ({c})^n"
            solution_type = "Homogeneous Geometric Progression (d = 0)"
        else:
            particular = d / (1.0 - c)
            k_const = a0 - particular
            closed_form_expr = k_const * (c ** n_sym) + particular
            closed_form_latex = rf"a_n = {round(k_const, 4)} \cdot ({c})^n + {round(particular, 4)}"
            solution_type = "Non-Homogeneous Linear Recurrence (c != 1, d != 0)"

    # Step-by-step reduction explanation
    steps = [
        rf"\text{{Given Recurrence: }} a_n = {c} a_{{n-1}} + {d}, \quad a_0 = {a0}",
        rf"\text{{Recurrence Order: }} 1 \quad \text{{({'Homogeneous' if is_homogeneous else 'Non-Homogeneous'})}}",
    ]
    if math.isclose(c, 1.0, abs_tol=1e-9):
        steps.append(rf"\text{{Since }} c = 1, \text{{ common difference }} d = {d} \implies a_n = a_0 + n \cdot d")
    else:
        if is_homogeneous:
            steps.append(rf"\text{{Homogeneous solution: }} a_n = a_0 \cdot c^n = {a0} \cdot ({c})^n")
        else:
            steps.append(rf"\text{{Homogeneous part: }} a_n^{{(h)}} = A \cdot ({c})^n")
            steps.append(rf"\text{{Particular constant solution: }} a^* = \frac{{d}}{{1 - c}} = \frac{{{d}}}{{1 - {c}}} = {round(d / (1.0 - c), 4)}")
            steps.append(rf"\text{{Total solution: }} a_n = A \cdot ({c})^n + a^* \implies a_0 = A + a^* \implies A = {round(a0 - d / (1.0 - c), 4)}")

    return {
        "order": 1,
        "c": c,
        "d": d,
        "a0": a0,
        "is_homogeneous": is_homogeneous,
        "solution_type": solution_type,
        "closed_form_latex": closed_form_latex,
        "closed_form_sympy": str(closed_form_expr),
        "steps": steps,
        "terms": [round(t, 4) for t in terms],
        "num_terms": num_terms,
    }


# ==============================================================================
# 2. SECOND-ORDER LINEAR HOMOGENEOUS RECURRENCE RELATIONS
# ==============================================================================

def solve_second_order_recurrence(
    c1: float,
    c2: float,
    a0: float,
    a1: float,
    num_terms: int = 12,
) -> Dict[str, Any]:
    """
    Solve second-order linear homogeneous recurrence relation:
    a_n = c_1 * a_{n-1} + c_2 * a_{n-2}  with initial conditions a_0, a_1.

    Characteristic Equation:
    r^2 - c_1 * r - c_2 = 0
    Discriminant: Delta = c_1^2 + 4 * c_2
    """
    if num_terms < 2:
        raise ValueError("num_terms must be at least 2.")
    if num_terms > 100:
        raise ValueError("num_terms cannot exceed 100.")

    # Characteristic equation coefficients: 1 * r^2 - c1 * r - c2 = 0
    # Delta = (-c1)^2 - 4 * 1 * (-c2) = c1^2 + 4*c2
    discriminant = (c1 ** 2) + (4.0 * c2)

    char_eq_latex = rf"r^2 - ({c1})r - ({c2}) = 0"
    disc_latex = rf"\Delta = ({c1})^2 - 4(1)(-{c2}) = {round(discriminant, 4)}"

    # Generate terms iteratively
    terms: List[float] = [float(a0), float(a1)]
    for n in range(2, num_terms):
        next_term = (c1 * terms[-1]) + (c2 * terms[-2])
        terms.append(float(next_term))

    steps = [
        rf"\text{{Second-Order Recurrence: }} a_n = {c1} a_{{n-1}} + {c2} a_{{n-2}}",
        rf"\text{{Initial Conditions: }} a_0 = {a0}, \quad a_1 = {a1}",
        rf"\text{{Characteristic Equation: }} {char_eq_latex}",
        rf"\text{{Discriminant: }} {disc_latex}",
    ]

    # Case 1: Distinct Real Roots (Delta > 0)
    if discriminant > 1e-9:
        root_case = "Case 1: Distinct Real Roots (Delta > 0)"
        r1 = (c1 + math.sqrt(discriminant)) / 2.0
        r2 = (c1 - math.sqrt(discriminant)) / 2.0
        roots_latex = rf"r_1 = {round(r1, 4)}, \quad r_2 = {round(r2, 4)}"

        # General solution: a_n = A * r1^n + B * r2^n
        # Initial conditions:
        # A + B = a0  => B = a0 - A
        # A * r1 + B * r2 = a1  => A * (r1 - r2) + a0 * r2 = a1  => A = (a1 - a0 * r2) / (r1 - r2)
        if math.isclose(r1, r2, abs_tol=1e-9):
            A = a0
            B = 0.0
        else:
            A = (a1 - a0 * r2) / (r1 - r2)
            B = a0 - A

        A_round = round(A, 4)
        B_round = round(B, 4)
        r1_round = round(r1, 4)
        r2_round = round(r2, 4)

        closed_form_latex = rf"a_n = ({A_round}) \cdot ({r1_round})^n + ({B_round}) \cdot ({r2_round})^n"
        steps.append(rf"\text{{Roots: }} {roots_latex}")
        steps.append(r"\text{General Solution Form: } a_n = A r_1^n + B r_2^n")
        steps.append(rf"\text{{System of Initial Conditions: }} \begin{{cases}} A + B = {a0} \\ A({r1_round}) + B({r2_round}) = {a1} \end{{cases}}")
        steps.append(rf"\text{{Constants: }} A = {A_round}, \quad B = {B_round}")
        steps.append(rf"\text{{Final Closed-Form: }} {closed_form_latex}")

        roots_info = [{"root": r1_round, "type": "real"}, {"root": r2_round, "type": "real"}]

    # Case 2: Repeated Real Root (Delta == 0)
    elif math.isclose(discriminant, 0.0, abs_tol=1e-9):
        root_case = "Case 2: Repeated Real Root (Delta = 0)"
        r = c1 / 2.0
        r_round = round(r, 4)
        roots_latex = rf"r_1 = r_2 = r = {r_round}"

        # General solution: a_n = (A + B * n) * r^n
        # n = 0 => A = a0
        # n = 1 => (A + B) * r = a1 => B = (a1 / r) - a0 (if r != 0)
        A = a0
        if not math.isclose(r, 0.0, abs_tol=1e-9):
            B = (a1 / r) - A
        else:
            B = 0.0

        A_round = round(A, 4)
        B_round = round(B, 4)
        closed_form_latex = rf"a_n = ({A_round} + {B_round}n) \cdot ({r_round})^n"
        steps.append(rf"\text{{Repeated Root: }} {roots_latex}")
        steps.append(r"\text{General Solution Form: } a_n = (A + B n) r^n")
        steps.append(rf"\text{{Initial Conditions: }} A = {a0}, \quad (A + B)({r_round}) = {a1} \implies B = {B_round}")
        steps.append(rf"\text{{Final Closed-Form: }} {closed_form_latex}")

        roots_info = [{"root": r_round, "type": "repeated_real"}]

    # Case 3: Complex Conjugate Roots (Delta < 0)
    else:
        root_case = "Case 3: Complex Conjugate Roots (Delta < 0)"
        real_part = c1 / 2.0
        imag_part = math.sqrt(-discriminant) / 2.0

        # Polar form: r = rho * e^(i * theta)
        rho = math.sqrt(real_part**2 + imag_part**2)
        theta = math.atan2(imag_part, real_part)

        roots_latex = rf"r_{{1,2}} = {round(real_part, 4)} \pm {round(imag_part, 4)}i = {round(rho, 4)} e^{{\pm {round(theta, 4)}i}}"

        # General solution: a_n = rho^n * [A * cos(n * theta) + B * sin(n * theta)]
        # n = 0: a0 = A
        A = a0
        # n = 1: a1 = rho * [A * cos(theta) + B * sin(theta)] => B = (a1 / rho - A * cos(theta)) / sin(theta)
        sin_th = math.sin(theta)
        if not math.isclose(sin_th, 0.0, abs_tol=1e-9):
            B = ((a1 / rho) - (A * math.cos(theta))) / sin_th
        else:
            B = 0.0

        A_round = round(A, 4)
        B_round = round(B, 4)
        rho_round = round(rho, 4)
        th_round = round(theta, 4)

        closed_form_latex = rf"a_n = ({rho_round})^n \left[ {A_round} \cos({th_round}n) + {B_round} \sin({th_round}n) \right]"
        steps.append(rf"\text{{Complex Roots: }} {roots_latex}")
        steps.append(r"\text{Polar Representation: } \rho = \sqrt{\alpha^2 + \beta^2}, \quad \theta = \arctan(\beta/\alpha)")
        steps.append(r"\text{General Solution Form: } a_n = \rho^n [A \cos(n\theta) + B \sin(n\theta)]")
        steps.append(rf"\text{{Constants: }} A = {A_round}, \quad B = {B_round}")
        steps.append(rf"\text{{Final Closed-Form: }} {closed_form_latex}")

        roots_info = [
            {"root": f"{round(real_part, 4)} + {round(imag_part, 4)}i", "type": "complex"},
            {"root": f"{round(real_part, 4)} - {round(imag_part, 4)}i", "type": "complex"},
        ]

    return {
        "order": 2,
        "c1": c1,
        "c2": c2,
        "a0": a0,
        "a1": a1,
        "discriminant": round(discriminant, 4),
        "char_eq_latex": char_eq_latex,
        "root_case": root_case,
        "roots_latex": roots_latex,
        "roots_info": roots_info,
        "closed_form_latex": closed_form_latex,
        "steps": steps,
        "terms": [round(t, 4) for t in terms],
        "num_terms": num_terms,
    }


# ==============================================================================
# 3. LIBRARY PRACTICAL APPLICATIONS
# ==============================================================================

def get_library_recurrence_presets() -> Dict[str, Dict[str, Any]]:
    """Return catalog of standardized library operations recurrence scenarios."""
    return {
        "Daily Circulation Growth": {
            "order": 1,
            "c": 1.05,
            "d": 12.0,
            "a0": 150.0,
            "label_y": "Daily Book Circulations",
            "description": "Library checkouts grow by 5% per period plus a steady acquisition of 12 baseline users: a_n = 1.05 * a_{n-1} + 12.",
        },
        "Inventory Depreciation & Acquisition": {
            "order": 1,
            "c": 0.90,
            "d": 25.0,
            "a0": 200.0,
            "label_y": "Active Shelf Copies",
            "description": "10% of physical collection undergoes wear-and-tear weeding per period while 25 new volumes are cataloged: a_n = 0.90 * a_{n-1} + 25.",
        },
        "Fibonacci Book Reservation Backlog": {
            "order": 2,
            "c1": 1.0,
            "c2": 1.0,
            "a0": 1.0,
            "a1": 1.0,
            "label_y": "Reservation Sequence",
            "description": "Classic second-order Fibonacci model where demand backlog compounds from preceding two periods: a_n = a_{n-1} + a_{n-2}.",
        },
        "Library Membership Compound Growth": {
            "order": 2,
            "c1": 1.5,
            "c2": -0.5,
            "a0": 50.0,
            "a1": 70.0,
            "label_y": "Registered Students",
            "description": "Second-order trend modeling campus enrollment momentum: a_n = 1.5 * a_{n-1} - 0.5 * a_{n-2}.",
        },
    }


def build_live_library_recurrence_scenarios(
    stats: Dict[str, Any],
    weeding_rate: float = 0.05,
    new_acquisitions_per_period: float = 12.0,
    new_reservations_per_period: float = 2.0,
) -> Dict[str, Dict[str, Any]]:
    """
    Build recurrence forecasting scenarios seeded directly from live SmartLib SQLite
    inventory, circulation, and reservation workflow statistics.
    """
    if not isinstance(stats, dict):
        raise ValueError("stats must be a dictionary from database.get_dashboard_stats().")
    if not (0.0 <= weeding_rate < 1.0):
        raise ValueError("weeding_rate must be in [0.0, 1.0).")

    total_copies = float(stats.get("total_copies", 0))
    available_copies = float(stats.get("available_copies", 0))
    active_loans = float(stats.get("active_loans", 0))
    active_reservations = float(stats.get("active_reservations", 0))
    active_students = float(stats.get("active_students", 0))

    retention_factor = round(1.0 - weeding_rate, 4)

    return {
        "Live Inventory Capacity & Weeding Forecast": {
            "order": 1,
            "c": retention_factor,
            "d": float(new_acquisitions_per_period),
            "a0": total_copies,
            "label_y": "Projected Total Book Copies",
            "source_metric": f"Live DB total_copies = {int(total_copies)}",
            "description": (
                f"Seeded from live catalog ({int(total_copies)} total copies, {int(available_copies)} on shelf). "
                f"Models {int(weeding_rate * 100)}% periodic wear/weeding plus {new_acquisitions_per_period:g} new acquisitions per period."
            ),
        },
        "Live Reservation Backlog & Hold Queue": {
            "order": 1,
            "c": 0.85,
            "d": float(new_reservations_per_period),
            "a0": active_reservations,
            "label_y": "Projected Active Reservations",
            "source_metric": f"Live DB active_reservations = {int(active_reservations)}",
            "description": (
                f"Seeded from live reservation queue ({int(active_reservations)} active holds). "
                f"Assumes 15% of pending reservations are fulfilled each period while {new_reservations_per_period:g} new holds arrive."
            ),
        },
        "Live Active Circulation Momentum (2nd Order)": {
            "order": 2,
            "c1": 1.2,
            "c2": -0.25,
            "a0": active_loans,
            "a1": active_loans + max(1.0, active_reservations),
            "label_y": "Projected Active Loans",
            "source_metric": f"Live DB active_loans = {int(active_loans)}, active_students = {int(active_students)}",
            "description": (
                f"Seeded from live circulation desk ({int(active_loans)} active loans across {int(active_students)} active students). "
                f"Uses 2nd-order damped momentum incorporating current reservation pressure."
            ),
        },
    }


def plot_recurrence_sequence(
    terms: List[float],
    title: str = "Recurrence Relation Sequence Growth",
    y_label: str = "Term Value (a_n)",
) -> plt.Figure:
    """Plot sequence trajectory using Matplotlib."""
    fig, ax = plt.subplots(figsize=(7, 4), dpi=120)
    n_indices = list(range(len(terms)))

    ax.plot(
        n_indices, terms,
        marker="o", markersize=6,
        color="#1E3A8A", linewidth=2.2,
        label=r"$a_n$ trajectory",
    )
    ax.fill_between(n_indices, terms, color="#2563EB", alpha=0.1)

    ax.set_title(title, fontsize=12, fontweight="bold", color="#0F172A", pad=12)
    ax.set_xlabel("Time Step (n)", fontsize=10, fontweight="bold", color="#334155")
    ax.set_ylabel(y_label, fontsize=10, fontweight="bold", color="#334155")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="best", frameon=True)
    plt.tight_layout()
    return fig
