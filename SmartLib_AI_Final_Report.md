# SMARTLIB AI — FINAL PBL PROJECT REPORT
## Intelligent Library Management System Mapped to Discrete Structures for Computing (UE25CS2301)

**Institution:** GM University, Davanagere — Department of Computer Science & Engineering  
**Course:** Discrete Structures for Computing (`UE25CS2301`)  
**Submission Date:** December 6, 2026  
**Team Members:** Deekshith H M (`U25E01CC009`), Kottraiya S G (`U25E01CC017`), Kushu V P (`U25E01CC018`), Vinyas P V (`U25E01CC052`)  
**Faculty Mentors:** Dr. Faculty Guide (Guide) | Ms. Ramya M. S (PBL Coordinator) | Dr. Shankarayya Shastri (HOD)  

---

## 1. Executive Summary & System Overview

**SmartLib AI** bridges core relational library operations with interactive implementations of all **six units** of *Discrete Structures for Computing* (`UE25CS2301`). The system runs on a 3-tier modular architecture:

| Layer | Technology | Responsibility |
| :--- | :--- | :--- |
| **Presentation Tier** | Streamlit (`1.67.0`), Matplotlib | 11-page multi-tab workspace: Dashboard, Books CRUD, Students, Circulation Desk, Units 1–6 Labs, AI Recommender |
| **Computation Tier** | Python `3.14.3`, SymPy, NumPy, SciPy, NetworkX, Pandas | Six mathematical engines (`modules/unit1_logic.py`–`unit6_optimization.py`) + hybrid vector/set recommender |
| **Persistence & Security** | SQLite 3 (`data/smartlib.db`), Python `ast` | ACID transaction isolation, parameterized queries, guarded reset, AST-hardened symbolic expression parsers |

---

## 2. Core Library Operations & Hybrid AI Recommendation Engine

- **Book Catalog & Student Directory (`database.py`, `pages/books.py`, `pages/students.py`):** Full CRUD operations with ISBN uniqueness checks, soft-validated deletion guards, and student status/fine/quota tracking (`max_allowed_books = 3`).
- **Circulation & Issue/Return Workflow (`pages/circulation.py`):** Evaluates eligibility through Unit 1 propositional logic before committing issue/return transactions and updating copy availability atomically.
- **Hybrid AI Recommender (`modules/recommendation_engine.py`, `pages/recommendations.py`):** Combines Cosine Similarity on metadata feature vectors (`category`, `author`, `availability`) and Jaccard Similarity on tokenized keyword sets into a normalized $[0, 1]$ hybrid score.
- **Preserved Database Snapshot (Read-Only Audit, Dec 6, 2026):** `10` titles, `39` total copies (`28` available, `11` issued), `4` active students, `3` active loans (`0` overdue), `₹15.00` outstanding fines, `0` active reservations.

---

## 3. Six-Unit Curriculum Mapping & Mathematical Coverage

### Unit 1: Mathematical Logic (`modules/unit1_logic.py`, `pages/mathematics_lab.py`)
- **Eligibility Gatekeeper:** Checkout rule $E_{\text{issue}} = P \land Q \land R \land S \land T \land U$ (Active, Zero Fines, Under Quota, In Stock, No Overdues, Not Already Held) and reservation rule $E_{\text{reserve}} = P \land Q \land (\neg S) \land V \land U$.
- **Truth Tables & Normal Forms:** Dynamic $2^n$ truth-table evaluation, Tautology/Contradiction/Contingency classification, CNF/DNF derivation, and De Morgan's Law ($\neg E_{\text{issue}} \equiv \neg P \lor \dots \lor \neg U$).
- **Explicit Rules of Inference (`get_inference_rule_catalog`, `verify_argument_validity`, `demonstrate_inference_rule`):** Evaluates Modus Ponens, Modus Tollens, Hypothetical Syllogism, Disjunctive Syllogism, Simplification, Addition, Conjunction, Resolution, and detects formal fallacies (Affirming the Consequent, Denying the Antecedent) with counterexample rows.

### Unit 2: Counting, Combinatorics & Well Ordering (`modules/unit2_combinatorics.py`, `pages/07_combinatorics.py`)
- **Counting & Binomial Models:** Addition/Multiplication principles, factorials, permutations $P(n, r)$, combinations $C(n, r)$, Pascal's Triangle, and Binomial expansion.
- **Pigeonhole & Induction:** Generalized Pigeonhole collision guarantees ($\lceil n/k \rceil$) and three-step Mathematical Induction (Base Case, Inductive Hypothesis, Inductive Step) distinguishing finite checks from deductive proof.
- **Well Ordering Principle (`demonstrate_well_ordering_principle`):** Proves every non-empty $S \subseteq \mathbb{Z}_{\ge 0}$ has a unique least element $m = \min(S)$ (applied to queue priority tokens, earliest due-day offsets, and copy IDs) and establishes equivalence $\text{WOP} \iff \text{Induction}$.

### Unit 3: Relations, Posets & Functions (`modules/unit3_relations.py`, `pages/08_relations.py`)
- **Relations & Posets:** Cartesian products, 0–1 Boolean matrices, Reflexive/Irreflexive/Symmetric/Antisymmetric/Transitive classification, Equivalence Classes, Partial Orders, and NetworkX transitive-reduction Hasse Diagrams.
- **Functions, Composition & Inverses (`analyze_function_properties`, `compose_functions`, `compute_inverse_function`):** Evaluates Injective, Surjective, and Bijective mappings; computes composite functions $(g \circ f): A \to C$ with tripartite mapping plots; verifies bijectivity criterion for $f^{-1}: B \to A$ and identity laws $(f^{-1} \circ f) = \text{id}_A$.

### Unit 4: Recurrence Relations & Live Workflow Forecasting (`modules/unit4_recurrence.py`, `pages/09_recurrence.py`)
- **Analytical Solvers:** First-order linear solver $a_n = c\,a_{n-1} + d$ (arithmetic, geometric, non-homogeneous) and second-order homogeneous solver $a_n = c_1 a_{n-1} + c_2 a_{n-2}$ across distinct real, repeated real, and complex conjugate characteristic roots.
- **Live SQLite Workflow Integration (`build_live_library_recurrence_scenarios`):** Seeds $a_0$ and $a_1$ directly from `database.get_dashboard_stats()` (`total_copies`, `available_copies`, `active_loans`, `active_reservations`, `active_students`) to forecast real inventory weeding/acquisition, hold-queue backlog, and circulation momentum.

### Unit 5: Graph Theory, Blocks & Information Coding (`modules/unit5_graph_theory.py`, `pages/10_graph_theory.py`)
- **Graph Analysis & Pathfinding:** Directed/undirected weighted graph studio (`<->`, `->`, `--`), adjacency matrices, Handshaking Lemma ($\sum \deg(v) = 2|E|$), BFS, DFS, Dijkstra shortest path (rejecting negative weights), Minimum Spanning Tree, bridges, and articulation points.
- **Blocks, Block Graphs & Cut-Point Graphs (`analyze_blocks_and_cutpoints`):** Extracts maximal biconnected blocks $\{B_i\}$, constructs the Block Graph $B(G)$ (blocks adjacent iff sharing a cut-point), Cut-Point Graph $C(G)$ (cut-points adjacent iff co-occurring in a block), and bipartite Block-Cutpoint Graph $BC(G)$.
- **Huffman Coding (`generate_huffman_coding`):** Prefix-free binary tree construction with lossless round-trip verification and edge-case support for empty and single-character strings.

### Unit 6: Mathematics for AI & Optimization (`modules/unit6_optimization.py`, `pages/11_optimization.py`)
- **Multivariable Optimization:** Symbolic partial derivatives & gradient vector $\nabla f(x,y)$, $2\times 2$ Hessian matrix with Schwarz symmetry verification ($f_{xy} = f_{yx}$), critical point classification ($D = f_{xx}f_{yy} - f_{xy}^2$), Lagrange multipliers ($\nabla f = \lambda \nabla g$), and 2D Gradient Descent contour visualization.
- **Explicit Convexity Analysis (`analyze_convexity`):** Evaluates Hessian definiteness via Sylvester's Criterion ($\Delta_1 = f_{xx}$, $\Delta_2 = \det(H)$) and eigenvalues ($\lambda_1, \lambda_2$) to classify Strictly Convex, Convex ($H \succeq 0$), Strictly Concave, Concave ($H \preceq 0$), Affine, or Non-Convex surfaces with mathematical justification.

---

## 4. Security Hardening & Resource Safety

- **Zero Arbitrary Code Execution:** Replaced direct `sp.sympify()` evaluation of user strings in both `unit1_logic.py` and `unit6_optimization.py` with recursive **AST-to-SymPy converters** (`safe_parse_logic_expression`, `safe_parse_math_expression`) permitting only approved operators, constants, declared variables, and arity-checked functions.
- **Resource & DoS Caps:** Length $\le 300$ chars, AST nodes $\le 60$ (logic) / $\le 80$ (math), depth $\le 12$, numeric magnitude $\le 10^{12}$, and literal/computed exponent magnitude $\le 20.0$.

---

## 5. Final Windows Release Verification (December 6, 2026)

| Check Command | Observed Result |
| :--- | :--- |
| `.\venv\Scripts\python.exe --version` | `Python 3.14.3` |
| `.\venv\Scripts\python.exe -m compileall -q app.py database.py modules pages tests` | Exit code `0` (zero errors/warnings) |
| `.\venv\Scripts\python.exe -m unittest discover tests -v` | **`Ran 159 tests in 1.744s — OK`** (`0` failures, `0` errors) |
| `.\venv\Scripts\python.exe -m streamlit run app.py --server.headless true` | Live server HTTP `200` (`7863` bytes served) |

**Automated Test Breakdown (`159` Total):** Database (`9`), Recommendation Engine (`12`), Unit 1 (`18`), Unit 2 (`29`), Unit 3 (`25`), Unit 4 (`13`), Unit 5 (`23`), Unit 6 (`30`).

---

## 6. Individual Contribution Declaration

We, the undersigned students of the Department of Computer Science & Engineering, GM University, Davanagere, declare that the **SmartLib AI** project for *Discrete Structures for Computing (`UE25CS2301`)* was collaboratively designed, implemented, tested, and documented by the team members below:

| Team Member | USN | Primary Modules & Deliverables Owned | Signature |
| :--- | :--- | :--- | :--- |
| **Deekshith H M** | `U25E01CC009` | System architecture (`app.py`), SQLite persistence (`database.py`), Unit 1 Logic & Inference Rules (`unit1_logic.py`), AST security hardening & integration testing | ________________ |
| **Kottraiya S G** | `U25E01CC017` | Unit 2 Combinatorics, Induction & Well Ordering (`unit2_combinatorics.py`), Unit 3 Relations, Posets, Composition & Inverses (`unit3_relations.py`), UI studios | ________________ |
| **Kushu V P** | `U25E01CC018` | Unit 4 Recurrence Solvers & Live DB Forecasting (`unit4_recurrence.py`), Unit 5 Graph Theory, Blocks/Cut-Point Graphs & Huffman Coding (`unit5_graph_theory.py`) | ________________ |
| **Vinyas P V** | `U25E01CC052` | Hybrid Recommendation Engine (`recommendation_engine.py`), Unit 6 Gradients, Hessian, Convexity, Lagrange & Gradient Descent (`unit6_optimization.py`), Presentation & QA verification | ________________ |

**Faculty Sign-Off:**  
Guide: Dr. Faculty Guide (`____________`) | Coordinator: Ms. Ramya M. S (`____________`) | HOD: Dr. Shankarayya Shastri (`____________`)
