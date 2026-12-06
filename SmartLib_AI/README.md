# SmartLib AI — Intelligent Library Management System
### GM University, Davanagere — Discrete Structures for Computing PBL (UE25CS2301)

![Python 3.14](https://img.shields.io/badge/Python-3.14.3-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67.0-red.svg)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey.svg)
![Tests](https://img.shields.io/badge/Unit%20Tests-145%20Passed-success.svg)
![Curriculum](https://img.shields.io/badge/Discrete%20Units-All%206%20Active-brightgreen.svg)
![License](https://img.shields.io/badge/Academic-PBL%20Demonstration-success.svg)

---

## 🏛️ Project Overview

**SmartLib AI** is an intelligent library management platform designed for engineering students and faculty at **GM University, Davanagere**. It bridges fundamental core library operations (cataloging, circulation, inventory, students) with rigorous discrete mathematics, establishing that everyday software access control, data modeling, search complexity, graph traversal, and AI optimization are direct implementations of discrete structures.

### Milestone 3 Status: Completed & Verified (All 6 Units Active)
- ✅ **Core Library Operations**: Full Book CRUD (Add, View, Search, Filter, Edit, Delete), Student Directory, and Circulation Desk.
- ✅ **Unit 1: Mathematical Logic**: Formal proposition models ($P, Q, R, S, T, U$), composite formulas, gatekeeper reduction proofs, and dynamic Truth Table Generator with SymPy.
- ✅ **Unit 2: Counting & Combinatorics**: Addition and Multiplication principles, factorials ($n!$ with $0! = 1$), permutations ($P(n, r)$), combinations ($C(n, r)$), Binomial Theorem with Pascal's Triangle, Pigeonhole Principle (basic and generalized), and Principle of Mathematical Induction studio with formal proofs vs computational checking.
- ✅ **Unit 3: Relations & Functions**: Sets and Cartesian Products ($A \times B$), 0-1 Boolean Relation Matrices ($M_R$), 5 core relation properties (Reflexive, Irreflexive, Symmetric, Antisymmetric, Transitive), Equivalence Relations and disjoint class partitions, Partial Orders (Posets) with Hasse Diagrams (transitive reduction via NetworkX/Matplotlib), and Functions (Injective, Surjective, Bijective with bipartite mapping graphs).
- ✅ **Unit 4: Recurrence Relations**: First-order linear recurrence relations (homogeneous geometric, non-homogeneous arithmetic & constant-coefficient), second-order linear recurrence relations with characteristic roots (distinct real, repeated real, complex conjugate), analytical closed-form derivation, and library inventory/demand dynamic models.
- ✅ **Unit 5: Graph Theory**: NetworkX graph representations, Adjacency matrices, Handshaking Lemma verification ($\sum \deg(v) = 2|E|$), connectivity analysis (bridges and articulation points), BFS and DFS traversals, Dijkstra's single-source shortest path with non-negative edge validation, Minimum Spanning Tree (MST), and Prefix-free Huffman Coding studio with lossless compression metrics.
- ✅ **Unit 6: Mathematics for AI & Optimization**: Symbolic partial derivatives and gradient vectors ($\nabla f$), 2x2 Hessian matrix with Schwarz's symmetry theorem ($f_{xy} = f_{yx}$), determinant $D$ and Second Derivative Test classification (Local Min, Local Max, Saddle Point, Inconclusive), Constrained Optimization via Lagrange Multipliers ($\nabla f = \lambda \nabla g$), and 2D Gradient Descent iterative simulation with trajectory visualization.
- ✅ **Database**: SQLite persistence with transaction safety, foreign key constraints, indexes, and seeded academic dataset.
- ✅ **AI Recommendation Preview**: Vector Space Model with Cosine Similarity ($S_C$) and Jaccard Set Similarity.
- ✅ **Automated Unit Testing**: 145/145 unit tests passing with 100% success rate across all modules.

---

## 📐 Mathematical Formulations

### 1. Unit 1: Mathematical Logic
Book checkout authorization is formalized as a propositional calculus expression:
$$E_{\text{issue}} = P \land Q \land R \land S \land T \land U$$
Where:
- $P$: Student Status is Active
- $Q$: Fine Amount is Zero
- $R$: Active Loans $<$ Max Quota
- $S$: Book Copies Available $> 0$
- $T$: No Overdue Loans
- $U$: Title Not Already Held

By **De Morgan’s Laws**, rejection reasons are systematically isolated:
$$\neg E_{\text{issue}} \equiv \neg P \lor \neg Q \lor \neg R \lor \neg S \lor \neg T \lor \neg U$$

### 2. Unit 2: Counting & Combinatorics
- **Rule of Sum (Disjoint Events)**: $|A_1 \cup A_2 \cup \dots \cup A_k| = \sum_{i=1}^k |A_i|$
- **Rule of Product (Independent Stages)**: $|A_1 \times A_2 \times \dots \times A_k| = \prod_{i=1}^k |A_i|$ (empty product = 1)
- **Factorials**: $n! = n \times (n-1) \times \dots \times 1 \quad (0! = 1)$
- **Permutations (Order Matters)**: $P(n, r) = \frac{n!}{(n-r)!}$
- **Combinations (Order Does NOT Matter)**: $C(n, r) = \binom{n}{r} = \frac{n!}{r!(n-r)!}$
- **Permutation-Combination Bridge**: $P(n, r) = r! \cdot C(n, r)$
- **Binomial Theorem**: $(x + y)^n = \sum_{k=0}^n \binom{n}{k} x^{n-k} y^k$
- **Generalized Pigeonhole Principle**: If $n$ items are placed into $k$ containers, at least one container must contain at least $\left\lceil \frac{n}{k} \right\rceil$ items.
- **Mathematical Induction**: Base Case $P(n_0)$ + Inductive Hypothesis $P(k)$ + Inductive Step $P(k) \implies P(k+1) \implies \forall n \ge n_0, P(n)$.

### 3. Unit 3: Relations & Functions
- **Cartesian Product**: $A \times B = \{(a, b) \mid a \in A \land b \in B\}, \quad |A \times B| = |A| \cdot |B|$
- **Boolean Relation Matrix**: $M_R = [m_{ij}]$, where $m_{ij} = 1$ if $(a_i, a_j) \in R$, else $0$.
- **Properties of Relations**:
  - Reflexive: $\forall x \in A, (x, x) \in R$ (diagonal all 1s).
  - Irreflexive: $\forall x \in A, (x, x) \notin R$ (diagonal all 0s).
  - Symmetric: $\forall x, y \in A, (x, y) \in R \implies (y, x) \in R$ ($M_R = M_R^T$).
  - Antisymmetric: $\forall x, y \in A, ((x, y) \in R \land (y, x) \in R) \implies x = y$.
  - Transitive: $\forall x, y, z \in A, ((x, y) \in R \land (y, z) \in R) \implies (x, z) \in R$.
- **Equivalence Relations & Classes**: Reflexive + Symmetric + Transitive. $[a] = \{x \in A \mid (a, x) \in R\}$ partitions $A$.
- **Partial Orders (Posets) & Hasse Diagrams**: Reflexive + Antisymmetric + Transitive. Transitive reduction eliminates redundant shortcuts $(x, z)$ when intermediate $y$ exists.
- **Functions $f: A \to B$**: Injective (One-to-One), Surjective (Onto), Bijective (One-to-One and Onto).

### 4. Unit 4: Recurrence Relations
- **First-Order Linear Recurrence**: $a_n = c \cdot a_{n-1} + d$
  - If $c = 1$: Arithmetic Progression $a_n = a_0 + n \cdot d$
  - If $c \ne 1$ and $d = 0$: Geometric Progression $a_n = a_0 \cdot c^n$
  - If $c \ne 1$ and $d \ne 0$: $a_n = c^n \left(a_0 - \frac{d}{1 - c}\right) + \frac{d}{1 - c}$
- **Second-Order Linear Homogeneous Recurrence**: $a_n = c_1 a_{n-1} + c_2 a_{n-2}$
  - Characteristic Equation: $r^2 - c_1 r - c_2 = 0$ with Discriminant $\Delta = c_1^2 + 4c_2$
  - Distinct Real Roots ($r_1 \ne r_2$): $a_n = A r_1^n + B r_2^n$
  - Repeated Real Root ($r_1 = r_2 = r$): $a_n = (A + B n) r^n$
  - Complex Conjugate Roots ($r = \rho e^{\pm i \theta}$): $a_n = \rho^n [A \cos(n\theta) + B \sin(n\theta)]$

### 5. Unit 5: Graph Theory
- **The Handshaking Lemma**: $\sum_{v \in V} \deg(v) = 2|E|$ (undirected) and $\sum \deg^-(v) = \sum \deg^+(v) = |E|$ (directed).
- **Adjacency Matrix**: $A = [a_{uv}]$, where $a_{uv} = w(u, v)$ if edge exists, else $0$.
- **Traversals**:
  - Breadth-First Search (BFS): Queue-based layer exploration ($O(|V| + |E|)$).
  - Depth-First Search (DFS): Stack-based deep branch exploration ($O(|V| + |E|)$).
- **Dijkstra's Algorithm**: Min-priority shortest path algorithm requiring $w(e) \ge 0$.
- **Minimum Spanning Tree (MST)**: Cycle-free subgraph connecting all $|V|$ vertices with $|V|-1$ edges minimizing $\sum w(e)$.
- **Huffman Coding**: Min-heap binary tree creating optimal prefix-free codes where no codeword is a prefix of another, optimizing compression ratio $\left(1 - \frac{\text{Bits}_{\text{Huffman}}}{\text{Bits}_{\text{Fixed}}}\right) \times 100\%$.

### 6. Unit 6: Mathematics for AI & Optimization
- **Gradient Vector**: $\nabla f(x, y) = \begin{bmatrix} \frac{\partial f}{\partial x} \\ \frac{\partial f}{\partial y} \end{bmatrix}$, pointing in the direction of steepest ascent with magnitude $\|\nabla f\|$.
- **Hessian Curvature Matrix**: $H(x, y) = \begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix}$ with $f_{xy} \equiv f_{yx}$ by Schwarz's Theorem.
- **Second Derivative Test**:
  - $D = \det(H) > 0 \land f_{xx} > 0 \implies$ Local Minimum
  - $D > 0 \land f_{xx} < 0 \implies$ Local Maximum
  - $D < 0 \implies$ Saddle Point
  - $D = 0 \implies$ Inconclusive
- **Lagrange Multipliers**: Constrained optimization $\nabla f = \lambda \nabla g$ subject to $g(x, y) = c$.
- **Gradient Descent**: Iterative parameter update rule $\mathbf{\theta}_{k+1} = \mathbf{\theta}_k - \eta \nabla f(\mathbf{\theta}_k)$ converging when $\|\nabla f\| < \epsilon$.

---

## 📁 Project Architecture

```
Smart_Library_PBL/
├── app.py                            # Main Streamlit application entrypoint & navigation
├── database.py                       # SQLite schema, transactions, CRUD & sample data seeding
├── requirements.txt                  # Environment dependencies
├── README.md                         # System documentation & execution guide
├── SmartLib_AI_Milestone1_Report.md  # Milestone 1 verification report
├── SmartLib_AI_Milestone2_Report.md  # Milestone 2 verification report
├── SmartLib_AI_Milestone3_Report.md  # Milestone 3 verification report
│
├── pages/                            # Application navigation views
│   ├── dashboard.py                  # Metrics, inventory distribution, 6-unit PBL roadmap
│   ├── books.py                      # Book management (Add, Search, Edit, Delete)
│   ├── students.py                   # Student directory, account standing, fines
│   ├── circulation.py                # Gatekeeper issue desk & book returns
│   ├── mathematics_lab.py            # Unit 1: Truth Table generator & logic proofs
│   ├── 07_combinatorics.py           # Unit 2: Counting, Combinatorics, & Induction Studio
│   ├── 08_relations.py               # Unit 3: Relations, Posets, Hasse Diagrams & Functions
│   ├── 09_recurrence.py              # Unit 4: Recurrence Relations & Inventory Trajectories
│   ├── 10_graph_theory.py            # Unit 5: Graph Topologies, Traversals & Huffman Codes
│   ├── 11_optimization.py            # Unit 6: Multivariable Gradients, Hessian & Descent
│   └── recommendations.py            # Vector Space cosine similarity engine
│
├── modules/                          # Discrete Mathematics computing engines
│   ├── __init__.py
│   ├── unit1_logic.py                # Unit 1: Propositional logic, SymPy truth tables
│   ├── unit2_combinatorics.py        # Unit 2: Combinatorics, Binomial, Induction
│   ├── unit3_relations.py            # Unit 3: Relations, Matrices, Hasse, Functions
│   ├── unit4_recurrence.py           # Unit 4: Recurrence solvers & trajectory visualizer
│   ├── unit5_graph_theory.py         # Unit 5: NetworkX graphs, Dijkstra, MST, Huffman
│   ├── unit6_optimization.py         # Unit 6: Symbolic Gradients, Hessian, Lagrange, Descent
│   └── recommendation_engine.py      # Reusable Vector Space & Jaccard engine
│
├── tests/                            # Automated Unit Testing Suite (121 tests)
│   ├── test_database.py              # Database integrity & CRUD test cases
│   ├── test_unit1_logic.py           # Logic propositions & truth table tests
│   ├── test_unit2_combinatorics.py   # Permutations, combinations, induction tests
│   ├── test_unit3_relations.py       # Relation properties, Hasse, functions tests
│   ├── test_unit4_recurrence.py      # Recurrence solvers & root classification tests
│   ├── test_unit5_graph_theory.py    # Graphs, Dijkstra, MST, Huffman coding tests
│   ├── test_unit6_optimization.py    # Gradients, Hessian, Lagrange, Descent tests
│   └── test_recommendations.py       # Recommendation engine mathematical tests
│
├── data/                             # Persistent SQLite storage
│   └── smartlib.db                   # Auto-generated SQLite database
│
└── assets/                           # Styling and presentation
    └── style.css                     # Custom university UI design stylesheet
```

---

## 🚀 Installation & Launch Guide

### 1. Prerequisites
- Windows 10/11
- Python 3.10+ (Tested on Python 3.14.3)
- PowerShell

### 2. Launch the Application
```powershell
& .\venv\Scripts\python.exe -m streamlit run app.py
```

### 3. Run Automated Tests
```powershell
& .\venv\Scripts\python.exe -m unittest discover tests -v
```

All 145 unit tests will execute and report passing status in ~1.4 seconds.
