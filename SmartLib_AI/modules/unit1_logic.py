"""
SmartLib AI - Unit 1: Mathematical Logic Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL

This module implements formal propositional logic for library operations:
1. Proposition definition & atomic assignment.
2. Compound propositions (AND, OR, NOT, Implication, Equivalence, XOR).
3. Formal library issue and reservation eligibility checking.
4. Interactive truth table generator with SymPy logic.
5. Step-by-step logical reduction & proof explanation.
6. Normal form derivation (CNF, DNF) and expression classification (Tautology, Contradiction, Contingency).
"""

from __future__ import annotations
import ast
import itertools
from typing import Any, Dict, List, Optional, Tuple
import pandas as pd
import sympy as sp
from sympy.logic.boolalg import (
    And,
    Or,
    Not,
    Implies,
    Equivalent,
    Xor,
    to_cnf,
    to_dnf,
    truth_table,
)


class LogicRuleEngine:
    """Mathematical propositional logic engine for library decision rules."""

    # Proposition symbols and standardized definitions
    PROPOSITIONS = {
        "P": {
            "name": "Student Status Active",
            "desc": "The student is currently active in the university registry.",
            "predicate": "status == 'Active'",
        },
        "Q": {
            "name": "Zero Outstanding Fines",
            "desc": "The student has zero overdue fines or penalties.",
            "predicate": "fine_amount <= 0.0",
        },
        "R": {
            "name": "Quota Available",
            "desc": "Current borrowed books count is strictly below the allowed quota.",
            "predicate": "active_loans < max_allowed_books",
        },
        "S": {
            "name": "Book Copy Available",
            "desc": "At least one physical copy of the requested book is in the library.",
            "predicate": "available_copies > 0",
        },
        "T": {
            "name": "No Overdue Books",
            "desc": "The student has no books overdue past the due date.",
            "predicate": "overdue_loans == 0",
        },
        "U": {
            "name": "Not Already Borrowed",
            "desc": "The student has not already borrowed another copy of the same title.",
            "predicate": "already_borrowed == False",
        },
    }

    @staticmethod
    def evaluate_issue_eligibility(
        student: Dict[str, Any],
        book: Dict[str, Any],
        active_loans: int,
        overdue_loans: int,
        already_borrowed: bool,
    ) -> Dict[str, Any]:
        """
        Evaluate eligibility for issuing a book using propositional logic:
        Formula: E_issue = P ∧ Q ∧ R ∧ S ∧ T ∧ U
        """
        # 1. Atomic truth assignments
        p_val = student.get("status") == "Active"
        q_val = float(student.get("fine_amount", 0.0)) <= 0.0
        r_val = active_loans < int(student.get("max_allowed_books", 3))
        s_val = int(book.get("available_copies", 0)) > 0
        t_val = overdue_loans == 0
        u_val = not already_borrowed

        propositions = {
            "P": {
                "name": LogicRuleEngine.PROPOSITIONS["P"]["name"],
                "value": p_val,
                "fact": f"Status: '{student.get('status', 'Unknown')}'",
                "condition": "status == 'Active'",
            },
            "Q": {
                "name": LogicRuleEngine.PROPOSITIONS["Q"]["name"],
                "value": q_val,
                "fact": f"Fine: ₹{float(student.get('fine_amount', 0.0)):.2f}",
                "condition": "fine <= 0.0",
            },
            "R": {
                "name": LogicRuleEngine.PROPOSITIONS["R"]["name"],
                "value": r_val,
                "fact": f"Borrowed: {active_loans} / {student.get('max_allowed_books', 3)}",
                "condition": "active < max",
            },
            "S": {
                "name": LogicRuleEngine.PROPOSITIONS["S"]["name"],
                "value": s_val,
                "fact": f"Available: {book.get('available_copies', 0)} / {book.get('total_copies', 0)}",
                "condition": "available > 0",
            },
            "T": {
                "name": LogicRuleEngine.PROPOSITIONS["T"]["name"],
                "value": t_val,
                "fact": f"Overdue Count: {overdue_loans}",
                "condition": "overdue == 0",
            },
            "U": {
                "name": LogicRuleEngine.PROPOSITIONS["U"]["name"],
                "value": u_val,
                "fact": f"Already Borrowed: {'Yes' if already_borrowed else 'No'}",
                "condition": "already_borrowed == False",
            },
        }

        # 2. Composite truth evaluation (Logical Conjunction)
        eligible = p_val and q_val and r_val and s_val and t_val and u_val

        # 3. Step-by-step reduction
        sub_eval_1 = p_val and q_val
        sub_eval_2 = sub_eval_1 and r_val
        sub_eval_3 = sub_eval_2 and s_val
        sub_eval_4 = sub_eval_3 and t_val
        final_eval = sub_eval_4 and u_val

        reduction_steps = [
            f"E_{{issue}} = P \\land Q \\land R \\land S \\land T \\land U",
            f"E_{{issue}} = ({p_val}) \\land ({q_val}) \\land ({r_val}) \\land ({s_val}) \\land ({t_val}) \\land ({u_val})",
            f"Step 1: P \\land Q = ({p_val} \\land {q_val}) = {sub_eval_1}",
            f"Step 2: (P \\land Q) \\land R = ({sub_eval_1} \\land {r_val}) = {sub_eval_2}",
            f"Step 3: ... \\land S = ({sub_eval_2} \\land {s_val}) = {sub_eval_3}",
            f"Step 4: ... \\land T = ({sub_eval_3} \\land {t_val}) = {sub_eval_4}",
            f"Step 5: ... \\land U = ({sub_eval_4} \\land {u_val}) = {final_eval}",
            f"Final Logical Decision: {'APPROVED (TRUE)' if eligible else 'REJECTED (FALSE)'}",
        ]

        # 4. Failure breakdown (De Morgan's law interpretation)
        failed_propositions = [
            code for code, data in propositions.items() if not data["value"]
        ]
        reasons = []
        if not p_val:
            reasons.append(
                f"Proposition P is FALSE: Student status is {student.get('status')}."
            )
        if not q_val:
            reasons.append(
                f"Proposition Q is FALSE: Outstanding fine is ₹{float(student.get('fine_amount', 0.0)):.2f}."
            )
        if not r_val:
            reasons.append(
                f"Proposition R is FALSE: Borrow limit reached ({active_loans}/{student.get('max_allowed_books', 3)})."
            )
        if not s_val:
            reasons.append(
                f"Proposition S is FALSE: No copies available (0/{book.get('total_copies', 0)})."
            )
        if not t_val:
            reasons.append(
                f"Proposition T is FALSE: Student has {overdue_loans} overdue book(s)."
            )
        if not u_val:
            reasons.append(
                "Proposition U is FALSE: Student already holds an active copy of this title."
            )

        return {
            "eligible": eligible,
            "propositions": propositions,
            "reduction_steps": reduction_steps,
            "failed_propositions": failed_propositions,
            "reasons": reasons,
            "latex_formula": r"E_{\text{issue}} = P \land Q \land R \land S \land T \land U",
        }

    @staticmethod
    def evaluate_reservation_eligibility(
        student: Dict[str, Any],
        book: Dict[str, Any],
        active_reservations: int,
        already_borrowed: bool,
    ) -> Dict[str, Any]:
        """
        Evaluate eligibility for reserving a book using propositional logic:
        Formula: E_reserve = P ∧ Q ∧ (¬S) ∧ V ∧ U
        where:
          P = Status Active
          Q = Zero Fines
          ¬S = Book is Out of Stock (available_copies == 0)
          V = Reservations Under Limit (active_reservations < 2)
          U = Not already holding the book
        """
        p_val = student.get("status") == "Active"
        q_val = float(student.get("fine_amount", 0.0)) <= 0.0
        not_s_val = int(book.get("available_copies", 0)) == 0
        v_val = active_reservations < 2
        u_val = not already_borrowed

        eligible = p_val and q_val and not_s_val and v_val and u_val

        propositions = {
            "P": {
                "name": "Status Active",
                "value": p_val,
                "fact": f"Status: {student.get('status')}",
            },
            "Q": {
                "name": "Zero Fines",
                "value": q_val,
                "fact": f"Fine: ₹{float(student.get('fine_amount', 0.0)):.2f}",
            },
            "¬S": {
                "name": "Book Out of Stock",
                "value": not_s_val,
                "fact": f"Available copies: {book.get('available_copies', 0)} (Reservation only needed if 0)",
            },
            "V": {
                "name": "Reservations Under Limit",
                "value": v_val,
                "fact": f"Active reservations: {active_reservations} / 2",
            },
            "U": {
                "name": "Not Already Borrowed",
                "value": u_val,
                "fact": f"Already Borrowed: {'Yes' if already_borrowed else 'No'}",
            },
        }

        reasons = []
        if not p_val:
            reasons.append("Student status is not Active.")
        if not q_val:
            reasons.append("Student has outstanding fines.")
        if not not_s_val:
            reasons.append(
                "Book has available copies on the shelf! Issue it directly instead of reserving."
            )
        if not v_val:
            reasons.append(
                "Student has reached the maximum reservation limit (2 books)."
            )
        if not u_val:
            reasons.append(
                "Student currently has this title checked out already."
            )

        return {
            "eligible": eligible,
            "propositions": propositions,
            "reasons": reasons,
            "latex_formula": r"E_{\text{reserve}} = P \land Q \land (\neg S) \land V \land U",
        }


# ==============================================================================
# INTERACTIVE TRUTH TABLE & FORMAL SYMBOLIC LOGIC TOOLS
# ==============================================================================


ALLOWED_LOGIC_FUNCS_SPEC = {
    "And": (And, None),
    "Or": (Or, None),
    "Xor": (Xor, None),
    "Not": (Not, 1),
    "Implies": (Implies, 2),
    "Equivalent": (Equivalent, 2),
}

ALLOWED_LOGIC_FUNCS = {
    "And": And,
    "Or": Or,
    "Not": Not,
    "Implies": Implies,
    "Equivalent": Equivalent,
    "Xor": Xor,
}

MAX_LOGIC_EXPR_LENGTH = 300
MAX_LOGIC_AST_NODES = 60
MAX_LOGIC_AST_DEPTH = 12


def safe_parse_logic_expression(
    expression_str: str,
    var_names: List[str],
) -> sp.Expr:
    """
    Safely validate and parse a propositional logic expression string using restricted,
    recursive AST-to-SymPy conversion. Eliminates secondary evaluation via sympify().
    Rejects code execution, attributes, non-boolean operators, and unapproved identifiers.
    """
    if not expression_str or not expression_str.strip():
        raise ValueError("Logic expression cannot be empty.")

    clean_expr = expression_str.strip()
    if len(clean_expr) > MAX_LOGIC_EXPR_LENGTH:
        raise ValueError(
            f"Expression length ({len(clean_expr)}) exceeds maximum allowed limit of {MAX_LOGIC_EXPR_LENGTH} characters."
        )

    # 1. Sanitize operator aliases for Python AST
    clean_expr = clean_expr.replace("∧", " & ").replace("·", " & ")
    clean_expr = clean_expr.replace("∨", " | ").replace("+", " | ")
    clean_expr = clean_expr.replace("¬", " ~ ").replace("!", " ~ ")
    clean_expr = clean_expr.replace("⟺", " == ").replace("<=>", " == ")
    clean_expr = clean_expr.replace("<->", " == ")
    clean_expr = clean_expr.replace("⟹", " >> ").replace("=>", " >> ")
    clean_expr = clean_expr.replace("->", " >> ")
    clean_expr = clean_expr.strip()

    # Pre-check forbidden substrings
    forbidden = ["__", "import", "exec", "eval", "open", "lambda", "class", "def", "globals", "locals"]
    for word in forbidden:
        if word in clean_expr:
            raise ValueError(f"Security validation failed: Forbidden token '{word}' detected.")

    try:
        tree = ast.parse(clean_expr, mode="eval")
    except SyntaxError as e:
        raise ValueError(f"Syntax error in logic expression '{clean_expr}': {e.msg}")

    nodes = list(ast.walk(tree))
    if len(nodes) > MAX_LOGIC_AST_NODES:
        raise ValueError(
            f"Expression exceeds maximum complexity limit ({len(nodes)} nodes > {MAX_LOGIC_AST_NODES} allowed)."
        )

    def _convert(node: ast.AST, depth: int) -> sp.Expr:
        if depth > MAX_LOGIC_AST_DEPTH:
            raise ValueError(f"Expression exceeds maximum allowed nesting depth of {MAX_LOGIC_AST_DEPTH}.")

        if isinstance(node, ast.Expression):
            return _convert(node.body, depth + 1)

        elif isinstance(node, ast.Constant):
            if not isinstance(node.value, bool):
                raise ValueError(
                    f"Only Boolean constants (True, False) are permitted in logic formulas, got '{type(node.value).__name__}'."
                )
            return sp.true if node.value else sp.false

        elif isinstance(node, ast.Name):
            if node.id.startswith("__"):
                raise ValueError(f"Security validation failed: Disallowed dunder identifier '{node.id}'.")
            if node.id == "True":
                return sp.true
            elif node.id == "False":
                return sp.false
            elif node.id in var_names:
                return sp.Symbol(node.id)
            else:
                raise ValueError(
                    f"Unknown proposition variable '{node.id}'. Allowed variables for this table: {var_names}."
                )

        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                return Not(_convert(node.operand, depth + 1))
            raise ValueError(f"Unsupported unary operator '{type(node.op).__name__}' in logic formula.")

        elif isinstance(node, ast.BinOp):
            left = _convert(node.left, depth + 1)
            right = _convert(node.right, depth + 1)
            if isinstance(node.op, ast.BitAnd):
                return And(left, right)
            elif isinstance(node.op, ast.BitOr):
                return Or(left, right)
            elif isinstance(node.op, ast.BitXor):
                return Xor(left, right)
            elif isinstance(node.op, ast.RShift):
                return Implies(left, right)
            raise ValueError(f"Unsupported binary operator '{type(node.op).__name__}' in logic formula.")

        elif isinstance(node, ast.Compare):
            if len(node.ops) != 1 or not isinstance(node.ops[0], ast.Eq) or len(node.comparators) != 1:
                raise ValueError("Only simple binary equivalence comparisons ('==' or '<=>') are supported in logic formulas.")
            left = _convert(node.left, depth + 1)
            right = _convert(node.comparators[0], depth + 1)
            return Equivalent(left, right)

        elif isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("Security validation failed: Complex function call expressions are prohibited.")
            func_name = node.func.id
            if func_name not in ALLOWED_LOGIC_FUNCS_SPEC:
                raise ValueError(
                    f"Security validation failed: Function '{func_name}' is not allowed in logic formulas. Approved functions: {sorted(ALLOWED_LOGIC_FUNCS_SPEC.keys())}."
                )
            if node.keywords:
                raise ValueError("Keyword arguments are prohibited in logic formulas.")
            fn, req_arity = ALLOWED_LOGIC_FUNCS_SPEC[func_name]
            if req_arity is not None and len(node.args) != req_arity:
                raise ValueError(f"Function '{func_name}' expects exactly {req_arity} argument(s), got {len(node.args)}.")
            elif req_arity is None and len(node.args) < 1:
                raise ValueError(f"Function '{func_name}' expects at least 1 argument, got {len(node.args)}.")
            args = [_convert(arg, depth + 1) for arg in node.args]
            return fn(*args)

        raise ValueError(f"Security validation failed: Disallowed logic syntax '{type(node).__name__}'.")

    return _convert(tree, 0)


def generate_truth_table_from_vars(
    var_names: List[str], expression_str: str
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Generate a full truth table for any propositional logic formula using SymPy.
    Supports symbols: P, Q, R, S, T, etc.
    Supports operators:
      &, and, ^, ∧  -> AND
      |, or, ∨       -> OR
      ~, not, ¬      -> NOT
      >> , ->, =>, ⟹ -> IMPLIES
      <=>, ==, <->, ⟺ -> EQUIVALENT
    """
    parsed_expr = safe_parse_logic_expression(expression_str, var_names)
    symbols = [sp.Symbol(name) for name in var_names]

    # 2. Compute truth table rows
    num_vars = len(var_names)
    rows = []
    # Cartesian product of {True, False}^num_vars
    for combination in itertools.product([True, False], repeat=num_vars):
        val_map = dict(zip(symbols, combination))
        str_val_map = {name: val for name, val in zip(var_names, combination)}
        eval_res = bool(parsed_expr.subs(val_map))

        row_dict = {name: ("T" if val else "F") for name, val in str_val_map.items()}
        row_dict[f"Result: {expression_str}"] = "T" if eval_res else "F"
        row_dict["_raw_res"] = eval_res
        rows.append(row_dict)

    df = pd.DataFrame(rows)

    # 3. Analyze mathematical classification
    results = [r["_raw_res"] for r in rows]
    all_true = all(results)
    all_false = not any(results)

    if all_true:
        classification = "Tautology (Logically Valid: True under every assignment)"
    elif all_false:
        classification = "Contradiction (Unsatisfiable: False under every assignment)"
    else:
        classification = "Contingency (Satisfiable: True under some assignments, False under others)"

    # Compute CNF and DNF representations
    cnf_form = str(to_cnf(parsed_expr, simplify=True))
    dnf_form = str(to_dnf(parsed_expr, simplify=True))

    meta = {
        "classification": classification,
        "cnf": cnf_form,
        "dnf": dnf_form,
        "sympy_repr": str(parsed_expr),
        "total_rows": len(rows),
        "satisfying_rows": sum(1 for r in results if r),
    }

    # Drop internal helper column
    df = df.drop(columns=["_raw_res"])
    return df, meta


def get_preset_library_propositions() -> Dict[str, Dict[str, Any]]:
    """Return catalog of standardized library discrete logic formulas."""
    return {
        "Book Issue Eligibility (Conjunction)": {
            "vars": ["P", "Q", "R", "S"],
            "expr": "P & Q & R & S",
            "latex": r"E = P \land Q \land R \land S",
            "description": "Student is Active (P), Fine Cleared (Q), Under Quota (R), and Book In Stock (S).",
        },
        "Ineligibility Condition (De Morgan's Law)": {
            "vars": ["P", "Q", "R", "S"],
            "expr": "~P | ~Q | ~R | ~S",
            "latex": r"\neg E = \neg P \lor \neg Q \lor \neg R \lor \neg S",
            "description": "Student is denied if Inactive OR Has Fine OR Limit Exceeded OR Out of Stock.",
        },
        "Fine Implication Rule": {
            "vars": ["Q", "B"],
            "expr": "Implies(~Q, ~B)",
            "latex": r"\neg Q \implies \neg B",
            "description": "If student has outstanding fines (¬Q), then borrowing is denied (¬B).",
        },
        "Contrapositive of Fine Rule": {
            "vars": ["B", "Q"],
            "expr": "Implies(B, Q)",
            "latex": r"B \implies Q",
            "description": "Borrowing permitted implies fines are fully cleared.",
        },
        "Equivalence: (P => Q) <=> (~P or Q)": {
            "vars": ["P", "Q"],
            "expr": "Equivalent(Implies(P, Q), ~P | Q)",
            "latex": r"(P \implies Q) \iff (\neg P \lor Q)",
            "description": "Fundamental logical equivalence: Material implication rewritten as disjunction.",
        },
        "De Morgan's Law: ~(P and Q) <=> (~P or ~Q)": {
            "vars": ["P", "Q"],
            "expr": "Equivalent(~(P & Q), ~P | ~Q)",
            "latex": r"\neg (P \land Q) \iff (\neg P \lor \neg Q)",
            "description": "Dual nature of conjunction and disjunction under negation.",
        },
    }


# ==============================================================================
# RULES OF INFERENCE & FORMAL ARGUMENT VALIDITY
# ==============================================================================

def get_inference_rule_catalog() -> Dict[str, Dict[str, Any]]:
    """
    Return standard Discrete Structures rules of inference (and common fallacies
    for contrast) with formal symbolic representations and library scenarios.
    """
    return {
        "Modus Ponens (Law of Detachment)": {
            "vars": ["P", "Q"],
            "premises": ["P >> Q", "P"],
            "conclusion": "Q",
            "tautology_latex": r"((P \implies Q) \land P) \implies Q",
            "rule_latex": r"\frac{P \implies Q, \quad P}{\therefore Q}",
            "expected_valid": True,
            "library_context": (
                "If a student has unpaid library fines (P), borrowing is blocked (Q). "
                "Student A has unpaid fines (P). Therefore, Student A's borrowing is blocked (Q)."
            ),
        },
        "Modus Tollens (Law of Contraposition)": {
            "vars": ["P", "Q"],
            "premises": ["P >> Q", "~Q"],
            "conclusion": "~P",
            "tautology_latex": r"((P \implies Q) \land \neg Q) \implies \neg P",
            "rule_latex": r"\frac{P \implies Q, \quad \neg Q}{\therefore \neg P}",
            "expected_valid": True,
            "library_context": (
                "If a student can check out a book (P), then all fines are cleared (Q). "
                "Student B's fines are NOT cleared (~Q). Therefore, Student B cannot check out a book (~P)."
            ),
        },
        "Hypothetical Syllogism (Chain Rule)": {
            "vars": ["P", "Q", "R"],
            "premises": ["P >> Q", "Q >> R"],
            "conclusion": "P >> R",
            "tautology_latex": r"((P \implies Q) \land (Q \implies R)) \implies (P \implies R)",
            "rule_latex": r"\frac{P \implies Q, \quad Q \implies R}{\therefore P \implies R}",
            "expected_valid": True,
            "library_context": (
                "If a book is overdue (P), a late fee is added (Q). "
                "If a late fee is added (Q), borrowing privileges are suspended (R). "
                "Therefore, if a book is overdue (P), borrowing privileges are suspended (R)."
            ),
        },
        "Disjunctive Syllogism": {
            "vars": ["P", "Q"],
            "premises": ["P | Q", "~P"],
            "conclusion": "Q",
            "tautology_latex": r"((P \lor Q) \land \neg P) \implies Q",
            "rule_latex": r"\frac{P \lor Q, \quad \neg P}{\therefore Q}",
            "expected_valid": True,
            "library_context": (
                "A book copy is either on the Reference Rack (P) or Checked Out (Q). "
                "It is not on the Reference Rack (~P). Therefore, it is Checked Out (Q)."
            ),
        },
        "Simplification (Conjunctive Elimination)": {
            "vars": ["P", "Q"],
            "premises": ["P & Q"],
            "conclusion": "P",
            "tautology_latex": r"(P \land Q) \implies P",
            "rule_latex": r"\frac{P \land Q}{\therefore P}",
            "expected_valid": True,
            "library_context": (
                "The student is Active (P) AND has Zero Fines (Q). Therefore, the student is Active (P)."
            ),
        },
        "Addition (Disjunctive Introduction)": {
            "vars": ["P", "Q"],
            "premises": ["P"],
            "conclusion": "P | Q",
            "tautology_latex": r"P \implies (P \lor Q)",
            "rule_latex": r"\frac{P}{\therefore P \lor Q}",
            "expected_valid": True,
            "library_context": (
                "A student exceeds the book quota (P). Therefore, the student exceeds the quota OR has fines (P ∨ Q), triggering review."
            ),
        },
        "Conjunction (Adjunction)": {
            "vars": ["P", "Q"],
            "premises": ["P", "Q"],
            "conclusion": "P & Q",
            "tautology_latex": r"(P \land Q) \implies (P \land Q)",
            "rule_latex": r"\frac{P, \quad Q}{\therefore P \land Q}",
            "expected_valid": True,
            "library_context": (
                "Book is in stock (P), and Student is eligible (Q). Therefore, Book is in stock AND Student is eligible (P ∧ Q)."
            ),
        },
        "Resolution": {
            "vars": ["P", "Q", "R"],
            "premises": ["P | Q", "~P | R"],
            "conclusion": "Q | R",
            "tautology_latex": r"((P \lor Q) \land (\neg P \lor R)) \implies (Q \lor R)",
            "rule_latex": r"\frac{P \lor Q, \quad \neg P \lor R}{\therefore Q \lor R}",
            "expected_valid": True,
            "library_context": (
                "Either copy is in Main Stack (P) or Digital PDF (Q); and either not in Main Stack (~P) or in Reserve Desk (R). "
                "Therefore, accessible via Digital PDF (Q) or Reserve Desk (R)."
            ),
        },
        "Fallacy: Affirming the Consequent (Invalid)": {
            "vars": ["P", "Q"],
            "premises": ["P >> Q", "Q"],
            "conclusion": "P",
            "tautology_latex": r"((P \implies Q) \land Q) \not\implies P",
            "rule_latex": r"\frac{P \implies Q, \quad Q}{\therefore P \text{ (INVALID)}}",
            "expected_valid": False,
            "library_context": (
                "If a student is suspended (P), borrowing is denied (Q). Borrowing is denied (Q). "
                "Invalid inference: concluding the student is suspended (P), ignoring out-of-stock or quota causes."
            ),
        },
        "Fallacy: Denying the Antecedent (Invalid)": {
            "vars": ["P", "Q"],
            "premises": ["P >> Q", "~P"],
            "conclusion": "~Q",
            "tautology_latex": r"((P \implies Q) \land \neg P) \not\implies \neg Q",
            "rule_latex": r"\frac{P \implies Q, \quad \neg P}{\therefore \neg Q \text{ (INVALID)}}",
            "expected_valid": False,
            "library_context": (
                "If a student has fines (P), borrowing is blocked (Q). Student has no fines (~P). "
                "Invalid inference: concluding borrowing is allowed (~Q) without checking quota or book stock."
            ),
        },
    }


def verify_argument_validity(
    premises: List[str],
    conclusion: str,
    var_names: List[str],
) -> Dict[str, Any]:
    """
    Verify formal deductive validity of an argument:
        (P_1 ∧ P_2 ∧ ... ∧ P_k) ⟹ C
    An argument is valid iff every truth assignment making all premises True
    also makes the conclusion True (equivalently, the implication is a Tautology).
    """
    if not premises or not any(p.strip() for p in premises):
        raise ValueError("At least one non-empty premise is required.")
    if not conclusion or not conclusion.strip():
        raise ValueError("Conclusion formula cannot be empty.")
    if not var_names:
        raise ValueError("At least one propositional variable is required.")

    clean_vars = [v.strip() for v in var_names if v.strip()]
    if not clean_vars:
        raise ValueError("At least one valid propositional variable is required.")
    if len(clean_vars) > 6:
        raise ValueError("At most 6 propositional variables are supported for full truth-table verification.")

    parsed_premises = [safe_parse_logic_expression(p, clean_vars) for p in premises if p.strip()]
    parsed_conclusion = safe_parse_logic_expression(conclusion, clean_vars)
    symbols = [sp.Symbol(name) for name in clean_vars]

    rows: List[Dict[str, Any]] = []
    counterexamples: List[Dict[str, str]] = []
    critical_rows_count = 0

    for combo in itertools.product([True, False], repeat=len(clean_vars)):
        val_map = dict(zip(symbols, combo))
        premise_vals = [bool(p_expr.subs(val_map)) for p_expr in parsed_premises]
        conc_val = bool(parsed_conclusion.subs(val_map))
        all_premises_true = all(premise_vals)
        implication_holds = (not all_premises_true) or conc_val

        if all_premises_true:
            critical_rows_count += 1
            if not conc_val:
                counterexamples.append(
                    {name: ("T" if val else "F") for name, val in zip(clean_vars, combo)}
                )

        row: Dict[str, Any] = {name: ("T" if val else "F") for name, val in zip(clean_vars, combo)}
        for idx, pv in enumerate(premise_vals, start=1):
            row[f"Premise {idx}"] = "T" if pv else "F"
        row["All Premises True"] = "T" if all_premises_true else "F"
        row["Conclusion"] = "T" if conc_val else "F"
        row["Critical Row"] = "YES" if all_premises_true else "no"
        row["Valid Here"] = "T" if implication_holds else "F (Counterexample)"
        rows.append(row)

    is_valid = len(counterexamples) == 0
    df = pd.DataFrame(rows)

    if is_valid:
        explanation = (
            f"VALID ARGUMENT (Tautology): Across all {critical_rows_count} critical row(s) "
            f"where all premises hold True, the conclusion is guaranteed True."
        )
    else:
        explanation = (
            f"INVALID ARGUMENT (Fallacy): Found {len(counterexamples)} counterexample(s) "
            f"where all premises are True yet the conclusion is False (e.g., {counterexamples[0]})."
        )

    return {
        "is_valid": is_valid,
        "premises": [p.strip() for p in premises if p.strip()],
        "conclusion": conclusion.strip(),
        "vars": clean_vars,
        "total_rows": len(rows),
        "critical_rows_count": critical_rows_count,
        "counterexamples": counterexamples,
        "truth_table": df,
        "explanation": explanation,
    }


def demonstrate_inference_rule(
    rule_name: str,
    assignments: Optional[Dict[str, bool]] = None,
) -> Dict[str, Any]:
    """
    Demonstrate a named rule of inference from the catalog, verifying its formal
    validity via truth-table tautology and evaluating concrete truth assignments.
    """
    catalog = get_inference_rule_catalog()
    if rule_name not in catalog:
        raise ValueError(f"Unknown inference rule '{rule_name}'. Choose from: {list(catalog.keys())}")

    cfg = catalog[rule_name]
    validity = verify_argument_validity(cfg["premises"], cfg["conclusion"], cfg["vars"])

    # Concrete truth-value evaluation
    concrete_map = {v: True for v in cfg["vars"]}
    if assignments:
        for k, val in assignments.items():
            if k in concrete_map:
                concrete_map[k] = bool(val)

    sym_map = {sp.Symbol(k): v for k, v in concrete_map.items()}
    premise_evals = [
        {"formula": p, "value": bool(safe_parse_logic_expression(p, cfg["vars"]).subs(sym_map))}
        for p in cfg["premises"]
    ]
    conc_eval = bool(safe_parse_logic_expression(cfg["conclusion"], cfg["vars"]).subs(sym_map))

    return {
        "rule_name": rule_name,
        "vars": cfg["vars"],
        "rule_latex": cfg["rule_latex"],
        "tautology_latex": cfg["tautology_latex"],
        "library_context": cfg["library_context"],
        "assignments": concrete_map,
        "premise_evaluations": premise_evals,
        "all_premises_satisfied": all(p["value"] for p in premise_evals),
        "conclusion_value": conc_eval,
        **validity,
    }


