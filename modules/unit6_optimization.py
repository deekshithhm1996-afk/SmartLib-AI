r"""
SmartLib AI - Unit 6: Mathematics for AI & Optimization
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)

Features:
1. Multivariate Calculus & Gradients:
   - First partial derivatives (df/dx, df/dy) via SymPy.
   - Gradient vector \nabla f(x, y), magnitude, direction of steepest ascent/descent.
2. Second-Order Derivatives & Hessian Matrix:
   - Hessian matrix H(x, y), Schwarz's theorem verification (f_xy == f_yx).
   - Determinant D = det(H), trace, and Second Derivative Test classification
     (Local Min, Local Max, Saddle Point, Inconclusive).
3. Constrained Optimization & Lagrange Multipliers:
   - Objective f(x, y) subject to constraint g(x, y) = c.
   - System \nabla f = \lambda \nabla g and g(x, y) = c solved symbolically.
4. Gradient Descent Simulator:
   - Iterative 2D optimization: \theta_{k+1} = \theta_k - \eta \nabla f(\theta_k).
   - Trajectory recording, step sizes, convergence / divergence detection.
   - Matplotlib 2D contour map with overlaid descent trajectory.
5. Library & AI Optimization Scenarios:
   - Acquisition budget maximization, recommendation weight tuning.
"""

from __future__ import annotations
import ast
import math
from typing import Any, Dict, List, Optional, Tuple, Union
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sympy as sp


ALLOWED_MATH_FUNCS_SPEC = {
    "sin": (sp.sin, 1),
    "cos": (sp.cos, 1),
    "tan": (sp.tan, 1),
    "exp": (sp.exp, 1),
    "log": (sp.log, (1, 2)),
    "ln": (sp.log, 1),
    "sqrt": (sp.sqrt, 1),
    "abs": (sp.Abs, 1),
    "sinh": (sp.sinh, 1),
    "cosh": (sp.cosh, 1),
    "tanh": (sp.tanh, 1),
    "asin": (sp.asin, 1),
    "acos": (sp.acos, 1),
    "atan": (sp.atan, 1),
}

ALLOWED_MATH_FUNCS = {k: v[0] for k, v in ALLOWED_MATH_FUNCS_SPEC.items()}

ALLOWED_MATH_CONSTANTS = {
    "pi": sp.pi,
    "e": sp.E,
    "E": sp.E,
}

MAX_MATH_EXPR_LENGTH = 300
MAX_MATH_AST_NODES = 80
MAX_MATH_AST_DEPTH = 12
MAX_MATH_NUMERIC_LEN = 30
MAX_MATH_NUMERIC_MAGNITUDE = 1e12
MAX_EXPONENT_MAGNITUDE = 20.0


def safe_parse_math_expression(
    expr_str: str,
    allowed_vars: Tuple[str, ...] = ("x", "y"),
) -> sp.Expr:
    """
    Safely validate and parse a mathematical expression using recursive AST-to-SymPy conversion.
    Eliminates secondary evaluation via sympify() or eval().
    Directly constructs SymPy Symbol, Integer, Float, Add, Mul, Pow, and approved mathematical objects.
    Rejects strings, booleans, complex numbers, NaN, infinity, excessive exponents, and unapproved syntax.
    """
    if not expr_str or not expr_str.strip():
        raise ValueError("Expression string cannot be empty.")

    clean_str = expr_str.strip()
    if len(clean_str) > MAX_MATH_EXPR_LENGTH:
        raise ValueError(
            f"Expression length ({len(clean_str)}) exceeds maximum allowed limit of {MAX_MATH_EXPR_LENGTH} characters."
        )

    # Pre-check forbidden tokens
    forbidden = ["__", "import", "exec", "eval", "open", "lambda", "class", "def", "globals", "locals"]
    for word in forbidden:
        if word in clean_str:
            raise ValueError(f"Security validation failed: Forbidden token '{word}' detected.")

    try:
        tree = ast.parse(clean_str, mode="eval")
    except SyntaxError as e:
        raise ValueError(f"Syntax error in mathematical expression '{clean_str}': {e.msg}")

    nodes = list(ast.walk(tree))
    if len(nodes) > MAX_MATH_AST_NODES:
        raise ValueError(
            f"Expression exceeds maximum complexity limit ({len(nodes)} nodes > {MAX_MATH_AST_NODES} allowed)."
        )

    def _convert(node: ast.AST, depth: int) -> sp.Expr:
        if depth > MAX_MATH_AST_DEPTH:
            raise ValueError(f"Expression exceeds maximum allowed nesting depth of {MAX_MATH_AST_DEPTH}.")

        if isinstance(node, ast.Expression):
            return _convert(node.body, depth + 1)

        elif isinstance(node, ast.Constant):
            val = node.value
            if isinstance(val, bool):
                raise ValueError("Boolean constants (True, False) are not permitted in mathematical expressions.")
            if not isinstance(val, (int, float)):
                raise ValueError(
                    f"Constant of type '{type(val).__name__}' is not permitted in mathematical expressions."
                )
            if math.isnan(val) or math.isinf(val):
                raise ValueError("NaN and Infinity are not permitted.")
            if len(str(val)) > MAX_MATH_NUMERIC_LEN:
                raise ValueError(f"Numeric literal length exceeds allowed limit of {MAX_MATH_NUMERIC_LEN} characters.")
            if abs(val) > MAX_MATH_NUMERIC_MAGNITUDE:
                raise ValueError(
                    f"Numeric literal magnitude {val} exceeds allowed limit of {MAX_MATH_NUMERIC_MAGNITUDE}."
                )
            return sp.Integer(val) if isinstance(val, int) else sp.Float(val)

        elif isinstance(node, ast.Name):
            if node.id.startswith("__"):
                raise ValueError(f"Security validation failed: Disallowed dunder identifier '{node.id}'.")
            if node.id in ALLOWED_MATH_CONSTANTS:
                return ALLOWED_MATH_CONSTANTS[node.id]
            if node.id in allowed_vars:
                return sp.Symbol(node.id, real=True)
            raise ValueError(
                f"Unknown identifier '{node.id}' in expression. Allowed variables: {list(allowed_vars)}."
            )

        elif isinstance(node, ast.UnaryOp):
            opnd = _convert(node.operand, depth + 1)
            if isinstance(node.op, ast.UAdd):
                return opnd
            elif isinstance(node.op, ast.USub):
                return sp.Mul(sp.Integer(-1), opnd)
            raise ValueError(f"Unsupported unary operator '{type(node.op).__name__}'.")

        elif isinstance(node, ast.BinOp):
            left = _convert(node.left, depth + 1)
            right = _convert(node.right, depth + 1)

            if isinstance(node.op, ast.Add):
                return sp.Add(left, right)
            elif isinstance(node.op, ast.Sub):
                return sp.Add(left, sp.Mul(sp.Integer(-1), right))
            elif isinstance(node.op, ast.Mult):
                return sp.Mul(left, right)
            elif isinstance(node.op, ast.Div):
                return sp.Mul(left, sp.Pow(right, sp.Integer(-1)))
            elif isinstance(node.op, ast.Pow):
                # Validate numeric exponent magnitude (literal or computed)
                if hasattr(right, "is_number") and right.is_number:
                    try:
                        num_val = float(right.evalf())
                    except OverflowError:
                        raise ValueError(
                            f"Exponent magnitude overflows and exceeds maximum allowed limit of {MAX_EXPONENT_MAGNITUDE}."
                        )
                    except (TypeError, ValueError, AttributeError) as conv_err:
                        raise ValueError(f"Failed to evaluate numeric exponent: {conv_err}")

                    if math.isnan(num_val) or math.isinf(num_val):
                        raise ValueError("Exponent evaluated to a non-finite value (NaN or Infinity).")

                    if abs(num_val) > MAX_EXPONENT_MAGNITUDE:
                        raise ValueError(
                            f"Exponent magnitude {num_val} exceeds maximum allowed limit of {MAX_EXPONENT_MAGNITUDE}."
                        )
                elif isinstance(node.right, ast.Constant) and isinstance(node.right.value, (int, float)):
                    if abs(node.right.value) > MAX_EXPONENT_MAGNITUDE:
                        raise ValueError(
                            f"Exponent magnitude {node.right.value} exceeds maximum allowed limit of {MAX_EXPONENT_MAGNITUDE}."
                        )
                return sp.Pow(left, right)
            elif isinstance(node.op, ast.Mod):
                return sp.Mod(left, right)
            raise ValueError(f"Unsupported binary operator '{type(node.op).__name__}'.")

        elif isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("Security validation failed: Complex function call expressions are prohibited.")
            func_name = node.func.id
            if func_name not in ALLOWED_MATH_FUNCS_SPEC:
                raise ValueError(
                    f"Security validation failed: Function '{func_name}' is not allowed. Approved functions: {sorted(ALLOWED_MATH_FUNCS_SPEC.keys())}."
                )
            if node.keywords:
                raise ValueError("Keyword arguments are prohibited in mathematical function calls.")
            fn, allowed_arities = ALLOWED_MATH_FUNCS_SPEC[func_name]
            if isinstance(allowed_arities, int):
                allowed_arities = (allowed_arities,)
            if len(node.args) not in allowed_arities:
                raise ValueError(
                    f"Function '{func_name}' expects {allowed_arities} argument(s), got {len(node.args)}."
                )
            args = [_convert(arg, depth + 1) for arg in node.args]
            return fn(*args)

        raise ValueError(f"Security validation failed: Disallowed syntax construct '{type(node).__name__}'.")

    return _convert(tree, 0)


# ==============================================================================
# 1. PARTIAL DERIVATIVES & GRADIENTS
# ==============================================================================

def compute_partial_derivatives_and_gradient(
    expr_str: str,
    var_names: Tuple[str, str] = ("x", "y"),
    eval_point: Optional[Tuple[float, float]] = None,
) -> Dict[str, Any]:
    """
    Compute first-order partial derivatives and gradient vector for a 2D scalar field.
    Optionally evaluate gradient and norm at eval_point (x0, y0).
    """
    f_sym = safe_parse_math_expression(expr_str, var_names)
    x_sym = sp.Symbol(var_names[0], real=True)
    y_sym = sp.Symbol(var_names[1], real=True)

    # First partials
    df_dx = sp.diff(f_sym, x_sym)
    df_dy = sp.diff(f_sym, y_sym)

    grad_latex = rf"\nabla f({var_names[0]}, {var_names[1]}) = \begin{{bmatrix}} {sp.latex(df_dx)} \\ {sp.latex(df_dy)} \end{{bmatrix}}"

    result: Dict[str, Any] = {
        "expr_str": expr_str,
        "f_sym": f_sym,
        "x_sym": x_sym,
        "y_sym": y_sym,
        "df_dx": df_dx,
        "df_dy": df_dy,
        "latex_f": sp.latex(f_sym),
        "latex_df_dx": sp.latex(df_dx),
        "latex_df_dy": sp.latex(df_dy),
        "latex_grad": grad_latex,
    }

    if eval_point is not None:
        if len(eval_point) != 2:
            raise ValueError("eval_point must be a 2-tuple (x0, y0).")
        x0, y0 = float(eval_point[0]), float(eval_point[1])
        try:
            gx_val = float(df_dx.evalf(subs={x_sym: x0, y_sym: y0}))
            gy_val = float(df_dy.evalf(subs={x_sym: x0, y_sym: y0}))
            norm_val = math.hypot(gx_val, gy_val)
            f_val = float(f_sym.evalf(subs={x_sym: x0, y_sym: y0}))

            result["eval_point"] = (x0, y0)
            result["f_at_point"] = round(f_val, 6)
            result["grad_at_point"] = (round(gx_val, 6), round(gy_val, 6))
            result["grad_norm"] = round(norm_val, 6)
        except Exception as e:
            result["eval_error"] = str(e)

    return result


# ==============================================================================
# 2. HESSIAN MATRIX & CRITICAL POINT CLASSIFICATION
# ==============================================================================

def compute_hessian_and_classify(
    expr_str: str,
    var_names: Tuple[str, str] = ("x", "y"),
) -> Dict[str, Any]:
    """
    Compute Hessian matrix H, verify Schwarz's theorem, solve for real critical
    points, and classify them using the Second Derivative Test.
    """
    base = compute_partial_derivatives_and_gradient(expr_str, var_names)
    x_sym, y_sym = base["x_sym"], base["y_sym"]
    f_sym = base["f_sym"]
    df_dx, df_dy = base["df_dx"], base["df_dy"]

    # Second partials
    f_xx = sp.diff(df_dx, x_sym)
    f_yy = sp.diff(df_dy, y_sym)
    f_xy = sp.diff(df_dx, y_sym)
    f_yx = sp.diff(df_dy, x_sym)

    # Schwarz's theorem verification
    schwarz_valid = bool(sp.simplify(f_xy - f_yx) == 0)

    # Hessian Determinant
    det_H = sp.simplify(f_xx * f_yy - (f_xy ** 2))

    hessian_latex = (
        rf"H({var_names[0]}, {var_names[1]}) = \begin{{bmatrix}} "
        rf"{sp.latex(f_xx)} & {sp.latex(f_xy)} \\ "
        rf"{sp.latex(f_yx)} & {sp.latex(f_yy)} \end{{bmatrix}}"
    )
    det_latex = rf"D = \det(H) = f_{{xx}}f_{{yy}} - (f_{{xy}})^2 = {sp.latex(det_H)}"

    # Find critical points by setting grad = (0, 0)
    critical_points: List[Dict[str, Any]] = []
    try:
        solutions = sp.solve([df_dx, df_dy], [x_sym, y_sym], dict=True)
        for sol in solutions:
            x_sol = sol.get(x_sym) if x_sym in sol else next((v for k, v in sol.items() if str(k) == var_names[0]), None)
            y_sol = sol.get(y_sym) if y_sym in sol else next((v for k, v in sol.items() if str(k) == var_names[1]), None)
            if x_sol is None or y_sol is None:
                continue

            # Filter for purely real solutions
            try:
                x_val = complex(x_sol.evalf())
                y_val = complex(y_sol.evalf())
                if abs(x_val.imag) > 1e-9 or abs(y_val.imag) > 1e-9:
                    continue  # Complex solution
                x_real = round(float(x_val.real), 5)
                y_real = round(float(y_val.real), 5)
            except Exception:
                continue

            # Evaluate D and f_xx at critical point
            d_val = float(det_H.evalf(subs={x_sym: x_real, y_sym: y_real}))
            fxx_val = float(f_xx.evalf(subs={x_sym: x_real, y_sym: y_real}))
            f_val = float(f_sym.evalf(subs={x_sym: x_real, y_sym: y_real}))

            # Second Derivative Test Classification
            if d_val > 1e-9:
                if fxx_val > 1e-9:
                    classification = "Local Minimum"
                elif fxx_val < -1e-9:
                    classification = "Local Maximum"
                else:
                    classification = "Inconclusive (f_xx = 0)"
            elif d_val < -1e-9:
                classification = "Saddle Point"
            else:
                classification = "Inconclusive (D = 0)"

            critical_points.append({
                "point": (x_real, y_real),
                "f_val": round(f_val, 5),
                "det_H": round(d_val, 5),
                "f_xx": round(fxx_val, 5),
                "classification": classification,
            })
    except Exception as e:
        critical_points = []

    return {
        "expr_str": expr_str,
        "f_sym": f_sym,
        "f_xx": f_xx,
        "f_yy": f_yy,
        "f_xy": f_xy,
        "f_yx": f_yx,
        "det_H": det_H,
        "schwarz_valid": schwarz_valid,
        "latex_hessian": hessian_latex,
        "latex_det_H": det_latex,
        "critical_points": critical_points,
    }


# ==============================================================================
# 3. CONSTRAINED OPTIMIZATION & LAGRANGE MULTIPLIERS
# ==============================================================================

def solve_lagrange_multipliers(
    f_str: str,
    g_str: str,
    constraint_val: float,
    var_names: Tuple[str, str] = ("x", "y"),
) -> Dict[str, Any]:
    """
    Solve constrained optimization problem:
    Optimize f(x, y) subject to g(x, y) = constraint_val.
    Uses Lagrange system: grad(f) = lambda * grad(g) and g(x, y) = constraint_val.
    """
    if not f_str.strip() or not g_str.strip():
        raise ValueError("Objective function and constraint function cannot be empty.")

    x = sp.Symbol(var_names[0], real=True)
    y = sp.Symbol(var_names[1], real=True)
    lam = sp.Symbol("lambda", real=True)

    f = safe_parse_math_expression(f_str, var_names)
    g = safe_parse_math_expression(g_str, var_names)

    # Partials
    df_dx = sp.diff(f, x)
    df_dy = sp.diff(f, y)
    dg_dx = sp.diff(g, x)
    dg_dy = sp.diff(g, y)

    eq1 = sp.Eq(df_dx, lam * dg_dx)
    eq2 = sp.Eq(df_dy, lam * dg_dy)
    eq3 = sp.Eq(g, constraint_val)

    stationary_points: List[Dict[str, Any]] = []
    try:
        solutions = sp.solve([eq1, eq2, eq3], [x, y, lam], dict=True)
        for sol in solutions:
            x_sol = sol.get(x) if x in sol else next((v for k, v in sol.items() if str(k) == var_names[0]), None)
            y_sol = sol.get(y) if y in sol else next((v for k, v in sol.items() if str(k) == var_names[1]), None)
            lam_sol = sol.get(lam) if lam in sol else next((v for k, v in sol.items() if "lambda" in str(k)), None)
            if x_sol is None or y_sol is None or lam_sol is None:
                continue

            try:
                x_val = complex(x_sol.evalf())
                y_val = complex(y_sol.evalf())
                lam_val = complex(lam_sol.evalf())
                if abs(x_val.imag) > 1e-9 or abs(y_val.imag) > 1e-9 or abs(lam_val.imag) > 1e-9:
                    continue
                xr = round(float(x_val.real), 5)
                yr = round(float(y_val.real), 5)
                lamr = round(float(lam_val.real), 5)
                fr = round(float(f.evalf(subs={x: xr, y: yr})), 5)

                stationary_points.append({
                    "x": xr,
                    "y": yr,
                    "lambda": lamr,
                    "f_val": fr,
                })
            except Exception:
                continue
    except Exception as e:
        pass

    return {
        "f_str": f_str,
        "g_str": g_str,
        "c_val": constraint_val,
        "latex_f": sp.latex(f),
        "latex_g": sp.latex(g),
        "latex_eq1": sp.latex(eq1),
        "latex_eq2": sp.latex(eq2),
        "latex_eq3": sp.latex(eq3),
        "stationary_points": stationary_points,
    }


# ==============================================================================
# 4. GRADIENT DESCENT SIMULATOR (2D)
# ==============================================================================

def run_gradient_descent_2d(
    expr_str: str,
    start_point: Tuple[float, float],
    learning_rate: float = 0.1,
    max_iter: int = 50,
    tol: float = 1e-5,
    var_names: Tuple[str, str] = ("x", "y"),
) -> Dict[str, Any]:
    """
    Simulate step-by-step 2D Gradient Descent on f(x, y).
    Records iteration trajectory: (k, x, y, f(x, y), ||grad||).
    Checks for convergence, divergence, and oscillation.
    """
    if learning_rate <= 0:
        raise ValueError(f"Learning rate must be positive, got {learning_rate}.")
    if max_iter < 1:
        raise ValueError(f"Max iterations must be at least 1, got {max_iter}.")

    base = compute_partial_derivatives_and_gradient(expr_str, var_names)
    x_sym, y_sym = base["x_sym"], base["y_sym"]
    f_sym = base["f_sym"]
    df_dx = base["df_dx"]
    df_dy = base["df_dy"]

    # Lambdify for fast numeric evaluation
    f_func = sp.lambdify((x_sym, y_sym), f_sym, "numpy")
    gx_func = sp.lambdify((x_sym, y_sym), df_dx, "numpy")
    gy_func = sp.lambdify((x_sym, y_sym), df_dy, "numpy")

    cur_x, cur_y = float(start_point[0]), float(start_point[1])
    trajectory: List[Dict[str, Any]] = []
    status = "max_iter_reached"

    for k in range(max_iter + 1):
        try:
            fk = float(f_func(cur_x, cur_y))
            gx = float(gx_func(cur_x, cur_y))
            gy = float(gy_func(cur_x, cur_y))
        except (OverflowError, ZeroDivisionError, ValueError):
            status = "diverged"
            break

        grad_norm = math.hypot(gx, gy)

        if math.isnan(fk) or math.isnan(grad_norm) or math.isinf(fk) or math.isinf(grad_norm) or abs(fk) > 1e9:
            status = "diverged"
            break

        trajectory.append({
            "iteration": k,
            "x": round(cur_x, 6),
            "y": round(cur_y, 6),
            "f_val": round(fk, 6),
            "grad_norm": round(grad_norm, 6),
        })

        if grad_norm < tol:
            status = "converged"
            break

        if k < max_iter:
            cur_x -= learning_rate * gx
            cur_y -= learning_rate * gy

    df_traj = pd.DataFrame(trajectory)
    final_x = trajectory[-1]["x"] if trajectory else cur_x
    final_y = trajectory[-1]["y"] if trajectory else cur_y
    final_cost = trajectory[-1]["f_val"] if trajectory else None

    return {
        "expr_str": expr_str,
        "start_point": start_point,
        "learning_rate": learning_rate,
        "max_iter": max_iter,
        "tolerance": tol,
        "iterations_taken": len(trajectory) - 1 if trajectory else 0,
        "status": status,
        "final_point": (final_x, final_y),
        "final_cost": final_cost,
        "trajectory": trajectory,
        "df_trajectory": df_traj,
    }


def plot_gradient_descent_contour(
    expr_str: str,
    trajectory: List[Dict[str, Any]],
    var_names: Tuple[str, str] = ("x", "y"),
    title: str = "Gradient Descent Optimization Trajectory",
) -> plt.Figure:
    """
    Generate 2D contour plot of f(x, y) with overlaid gradient descent trajectory.
    """
    x_sym = sp.Symbol(var_names[0], real=True)
    y_sym = sp.Symbol(var_names[1], real=True)
    f_sym = safe_parse_math_expression(expr_str, var_names)
    f_func = sp.lambdify((x_sym, y_sym), f_sym, "numpy")

    pts_x = [pt["x"] for pt in trajectory]
    pts_y = [pt["y"] for pt in trajectory]

    min_x, max_x = min(pts_x), max(pts_x)
    min_y, max_y = min(pts_y), max(pts_y)

    pad_x = max(1.5, (max_x - min_x) * 0.4)
    pad_y = max(1.5, (max_y - min_y) * 0.4)

    grid_x = np.linspace(min_x - pad_x, max_x + pad_x, 150)
    grid_y = np.linspace(min_y - pad_y, max_y + pad_y, 150)
    X, Y = np.meshgrid(grid_x, grid_y)

    try:
        Z = f_func(X, Y)
        if isinstance(Z, (int, float)):
            Z = np.full_like(X, Z)
    except Exception:
        Z = np.zeros_like(X)

    fig, ax = plt.subplots(figsize=(7.5, 5.0), dpi=120)

    # Contour levels
    contours = ax.contour(X, Y, Z, levels=25, cmap="viridis", alpha=0.75)
    ax.clabel(contours, inline=True, fontsize=7.5, fmt="%1.1f")

    # Plot trajectory path
    ax.plot(pts_x, pts_y, color="#DC2626", linestyle="--", linewidth=1.8, marker="o", markersize=4, label="Descent Path")

    # Highlight Start (Green) and End (Yellow/Gold)
    ax.scatter([pts_x[0]], [pts_y[0]], color="#16A34A", s=90, zorder=5, label=f"Start ({pts_x[0]:.2f}, {pts_y[0]:.2f})")
    ax.scatter([pts_x[-1]], [pts_y[-1]], color="#F59E0B", s=110, marker="*", zorder=6, label=f"Final ({pts_x[-1]:.2f}, {pts_y[-1]:.2f})")

    ax.set_title(title, fontsize=11, fontweight="bold", pad=10, color="#0F172A")
    ax.set_xlabel(var_names[0], fontweight="bold")
    ax.set_ylabel(var_names[1], fontweight="bold")
    ax.legend(loc="upper right", framealpha=0.9, fontsize=8.5)
    ax.grid(True, linestyle=":", alpha=0.5)

    plt.tight_layout()
    return fig


# ==============================================================================
# 5. PRESETS & SCENARIOS
# ==============================================================================

def get_optimization_presets() -> Dict[str, Dict[str, Any]]:
    """Return catalog of standardized library optimization scenarios."""
    return {
        "Library Book Acquisition Budget Allocation (Lagrange)": {
            "type": "lagrange",
            "objective": "100 * x**0.5 * y**0.5",
            "constraint": "50*x + 25*y",
            "target": 5000.0,
            "description": "Maximize book utility U(x, y) where x=Hardcover copies ($50), y=Paperback copies ($25), within a $5000 grant budget.",
        },
        "Recommendation Algorithm MSE Loss Minimization (Descent)": {
            "type": "descent",
            "objective": "(x - 2)**2 + 3*(y + 1)**2 + 4",
            "start_point": (5.0, 4.0),
            "learning_rate": 0.15,
            "description": "Quadratic error loss landscape for matching student borrow profiles to book genres.",
        },
        "Multi-modal Library Catalog Demand Landscape (Hessian Analysis)": {
            "type": "hessian",
            "objective": "x**3 - 3*x + y**2",
            "description": "Non-convex catalog borrowing demand model with local minima and saddle point.",
        },
    }


# ==============================================================================
# 6. EXPLICIT CONVEXITY & DEFINITENESS ANALYSIS
# ==============================================================================

def _is_sympy_nonnegative_everywhere(expr: sp.Expr, x_sym: sp.Symbol, y_sym: sp.Symbol) -> Optional[bool]:
    """Check simple global non-negativity/non-positivity using SymPy real assumptions."""
    real_x = sp.Symbol(x_sym.name, real=True)
    real_y = sp.Symbol(y_sym.name, real=True)
    sub_expr = sp.simplify(expr.subs({x_sym: real_x, y_sym: real_y}))
    if sp.ask(sp.Q.nonnegative(sub_expr)):
        return True
    if sp.ask(sp.Q.nonpositive(sub_expr)):
        return False
    return None


def analyze_convexity(
    expr_str: str,
    var_names: Tuple[str, str] = ("x", "y"),
    eval_point: Tuple[float, float] = (0.0, 0.0),
) -> Dict[str, Any]:
    """
    Perform explicit convexity and concavity analysis of f(x, y) using the Hessian matrix,
    Sylvester's criterion (principal minors f_xx and det(H)), and eigenvalue signs.
    """
    hess = compute_hessian_and_classify(expr_str, var_names)
    f_sym = hess["f_sym"]
    f_xx, f_yy, f_xy = hess["f_xx"], hess["f_yy"], hess["f_xy"]
    det_H = hess["det_H"]

    x_sym = sp.Symbol(var_names[0], real=True)
    y_sym = sp.Symbol(var_names[1], real=True)

    hessian_is_constant = not (
        f_xx.free_symbols or f_yy.free_symbols or f_xy.free_symbols
    )

    def _eval_hessian_at(px: float, py: float) -> Optional[Tuple[float, float, float, float, List[float]]]:
        try:
            subs = {x_sym: px, y_sym: py}
            h11_c = complex(f_xx.evalf(subs=subs))
            h22_c = complex(f_yy.evalf(subs=subs))
            h12_c = complex(f_xy.evalf(subs=subs))
            if any(abs(v.imag) > 1e-9 or not np.isfinite(v.real) for v in (h11_c, h22_c, h12_c)):
                return None
            h11, h22, h12 = float(h11_c.real), float(h22_c.real), float(h12_c.real)
            det_val = h11 * h22 - (h12 ** 2)
            eigs = sorted([float(ev) for ev in np.linalg.eigvalsh(np.array([[h11, h12], [h12, h22]]))])
            return h11, h22, det_val, h11 + h22, eigs
        except Exception:
            return None

    local_eval = _eval_hessian_at(float(eval_point[0]), float(eval_point[1]))
    if local_eval is not None:
        loc_fxx, loc_fyy, loc_det, _, loc_eigs = local_eval
        if loc_eigs[0] > 1e-9:
            local_definiteness = "Positive Definite (H > 0: Locally Strictly Convex)"
        elif loc_eigs[0] >= -1e-9 and loc_eigs[1] >= -1e-9:
            local_definiteness = "Positive Semidefinite (H >= 0: Locally Convex)"
        elif loc_eigs[1] < -1e-9:
            local_definiteness = "Negative Definite (H < 0: Locally Strictly Concave)"
        elif loc_eigs[1] <= 1e-9 and loc_eigs[0] <= 1e-9:
            local_definiteness = "Negative Semidefinite (H <= 0: Locally Concave)"
        else:
            local_definiteness = "Indefinite (Mixed Eigenvalue Signs: Saddle Curvature)"
    else:
        loc_fxx, loc_fyy, loc_det, loc_eigs = None, None, None, []
        local_definiteness = "Undefined / Non-Real at evaluation point"

    is_convex = False
    is_strictly_convex = False
    is_concave = False
    is_strictly_concave = False
    justification_steps: List[str] = [
        hess["latex_hessian"],
        hess["latex_det_H"],
    ]

    if hessian_is_constant:
        h11, h22, det_val, _, eigs = _eval_hessian_at(0.0, 0.0)  # type: ignore
        justification_steps.append(
            rf"\text{{Constant Hessian across }} \mathbb{{R}}^2: \lambda_1 = {round(eigs[0], 5)}, \; \lambda_2 = {round(eigs[1], 5)}"
        )
        if eigs[0] > 1e-9:
            classification = "Strictly Convex"
            is_convex = True
            is_strictly_convex = True
            justification_steps.append(
                r"\Delta_1 = f_{xx} > 0 \text{ and } \Delta_2 = \det(H) > 0 \implies H \succ 0 \text{ everywhere (Unique global minimum guaranteed).}"
            )
        elif eigs[0] >= -1e-9 and eigs[1] >= -1e-9:
            classification = "Convex (Positive Semidefinite)"
            is_convex = True
            if abs(eigs[0]) <= 1e-9 and abs(eigs[1]) <= 1e-9:
                is_concave = True
                classification = "Affine (Both Convex & Concave, H = 0)"
                justification_steps.append(
                    r"H = 0 \implies \text{Function is affine (both } H \succeq 0 \text{ and } H \preceq 0\text{).}"
                )
            else:
                justification_steps.append(
                    r"\lambda_1 \ge 0, \lambda_2 \ge 0 \implies H \succeq 0 \text{ everywhere (Convex, though not strictly convex).}"
                )
        elif eigs[1] < -1e-9:
            classification = "Strictly Concave"
            is_concave = True
            is_strictly_concave = True
            justification_steps.append(
                r"\Delta_1 = f_{xx} < 0 \text{ and } \Delta_2 = \det(H) > 0 \implies H \prec 0 \text{ everywhere (Unique global maximum guaranteed).}"
            )
        elif eigs[1] <= 1e-9 and eigs[0] <= 1e-9:
            classification = "Concave (Negative Semidefinite)"
            is_concave = True
            justification_steps.append(
                r"\lambda_1 \le 0, \lambda_2 \le 0 \implies H \preceq 0 \text{ everywhere (Concave, though not strictly concave).}"
            )
        else:
            classification = "Non-Convex & Non-Concave (Indefinite Hessian)"
            justification_steps.append(
                r"\det(H) < 0 \implies \lambda_1 < 0 < \lambda_2 \text{ everywhere (Indefinite saddle surface; neither convex nor concave).}"
            )
    else:
        # Non-constant Hessian: combine SymPy sign check + multi-point domain sampling
        sample_coords = [-3.0, -1.5, -0.5, 0.5, 1.5, 3.0]
        pos_def_pts = []
        neg_def_pts = []
        indef_pts = []
        for sx in sample_coords:
            for sy in sample_coords:
                ev = _eval_hessian_at(sx, sy)
                if ev is None:
                    continue
                _, _, _, _, eigs = ev
                if eigs[0] < -1e-9 and eigs[1] > 1e-9:
                    indef_pts.append((sx, sy))
                elif eigs[0] < -1e-9:
                    neg_def_pts.append((sx, sy))
                elif eigs[1] > 1e-9:
                    pos_def_pts.append((sx, sy))

        fxx_sign = _is_sympy_nonnegative_everywhere(f_xx, x_sym, y_sym)
        fyy_sign = _is_sympy_nonnegative_everywhere(f_yy, x_sym, y_sym)
        det_sign = _is_sympy_nonnegative_everywhere(det_H, x_sym, y_sym)

        if indef_pts or (pos_def_pts and neg_def_pts):
            classification = "Non-Convex & Non-Concave"
            counter_pt = indef_pts[0] if indef_pts else neg_def_pts[0]
            justification_steps.append(
                rf"\text{{Non-constant Hessian fails positive/negative semidefiniteness (counterexample near }} {counter_pt}\text{{).}}"
            )
        elif fxx_sign is True and fyy_sign is True and det_sign is True:
            classification = "Convex (Globally Verified via Symbolic PSD)"
            is_convex = True
            justification_steps.append(
                r"f_{xx} \ge 0,\; f_{yy} \ge 0,\; \det(H) \ge 0 \;\forall (x, y) \in \mathbb{R}^2 \implies H(x,y) \succeq 0 \text{ (Globally Convex).}"
            )
        elif fxx_sign is False and fyy_sign is False and det_sign is True:
            classification = "Concave (Globally Verified via Symbolic NSD)"
            is_concave = True
            justification_steps.append(
                r"f_{xx} \le 0,\; f_{yy} \le 0,\; \det(H) \ge 0 \;\forall (x, y) \in \mathbb{R}^2 \implies H(x,y) \preceq 0 \text{ (Globally Concave).}"
            )
        elif pos_def_pts and not neg_def_pts and not indef_pts:
            classification = "Convex on Sampled Real Domain (Verify Domain Restrictions)"
            is_convex = True
            justification_steps.append(
                r"\text{Sampled real domain satisfies } H(x,y) \succeq 0 \text{ (e.g., restricted to } x,y > 0\text{ or smooth convex growth).}"
            )
        elif neg_def_pts and not pos_def_pts and not indef_pts:
            classification = "Concave on Sampled Real Domain (Verify Domain Restrictions)"
            is_concave = True
            justification_steps.append(
                r"\text{Sampled real domain satisfies } H(x,y) \preceq 0 \text{ (e.g., diminishing marginal utility on } x,y > 0\text{).}"
            )
        else:
            classification = "Indeterminate / Degenerate Curvature"
            justification_steps.append(r"\text{Hessian curvature requires domain-specific inspection.}")

    return {
        "expr_str": expr_str,
        "f_sym": f_sym,
        "hessian_constant": hessian_is_constant,
        "classification": classification,
        "is_convex": is_convex,
        "is_strictly_convex": is_strictly_convex,
        "is_concave": is_concave,
        "is_strictly_concave": is_strictly_concave,
        "eval_point": (float(eval_point[0]), float(eval_point[1])),
        "local_definiteness": local_definiteness,
        "local_fxx": round(loc_fxx, 5) if loc_fxx is not None else None,
        "local_fyy": round(loc_fyy, 5) if loc_fyy is not None else None,
        "local_det_H": round(loc_det, 5) if loc_det is not None else None,
        "local_eigenvalues": [round(ev, 5) for ev in loc_eigs],
        "latex_hessian": hess["latex_hessian"],
        "latex_det_H": hess["latex_det_H"],
        "justification_steps": justification_steps,
    }
