# GM UNIVERSITY, DAVANAGERE
## Department of Computer Science & Engineering
### Project-Based Learning (PBL) Technical Report — Milestone 2
**Course:** Discrete Structures for Computing (UE25CS2301)  
**Project Title:** SmartLib AI — Intelligent Library Management System  
**Units Covered:** Unit 2 (Counting & Combinatorics) and Unit 3 (Relations & Functions)  
**Status:** Completed, Verified, 48/48 Automated Tests Passing  
**Academic Year:** 2026-2027  

---

## 1. Implementation Summary

In **Milestone 2**, SmartLib AI was expanded to incorporate two foundational discrete mathematical units into the existing intelligent library platform:
- **Unit 2 – Counting and Combinatorics**: Integrated modular computational engines and an interactive Streamlit studio covering the Addition & Multiplication Principles, Factorials ($0! = 1$), Permutations ($P(n, r)$), Combinations ($C(n, r)$), Binomial Theorem with Pascal's Triangle, Dirichlet's Pigeonhole Principle (basic and generalized formulations), and a formal Mathematical Induction studio proving identities with clear educational separation between computational checking and deductive proofs.
- **Unit 3 – Relations and Functions**: Implemented finite set Cartesian products ($A \times B$), 0-1 Boolean Relation Matrices ($M_R$), verifiers for all 5 fundamental relation properties (Reflexive, Irreflexive, Symmetric, Antisymmetric, Transitive), Equivalence Relations and partition theorems, Partial Orders (Posets) with automated Transitive Reduction and Hasse Diagram visualization via NetworkX and Matplotlib, and Function analyzers (Domain, Codomain, Range, Injective, Surjective, Bijective) with bipartite mapping graphs.
- **Milestone 1 Preservation**: All existing Milestone 1 features (SQLite database, Book CRUD, Student Directory, Circulation Desk with Unit 1 Propositional Logic, and AI Recommender) were preserved with 100% data integrity and zero regressions.
- **Streamlit Modernization**: Cleaned up deprecated `use_container_width=True` calls to standard `width="stretch"` across all views.

---

## 2. Files Created and Modified

### A. New Modules Created:
| Path | Description |
| :--- | :--- |
| `modules/unit2_combinatorics.py` | Unit 2 mathematical engine: Addition & Multiplication principles, factorials, permutations, combinations, Pascal's triangle, binomial expansions, pigeonhole principle, and induction identities. |
| `modules/unit3_relations.py` | Unit 3 mathematical engine: Cartesian products, relation matrices, 5 relation property analyzers, equivalence classes, poset analysis, transitive reduction Hasse generator, and function mapping engine. |
| `pages/07_combinatorics.py` | Unit 2 Streamlit UI: Interactive calculator studio featuring 6 tabs (Principles, Factorials, Permutations/Combinations, Binomial Theorem, Pigeonhole, Induction). |
| `pages/08_relations.py` | Unit 3 Streamlit UI: Interactive relations laboratory with 5 tabs (Cartesian Products & Matrices, Property Verifier, Equivalence Classes, Posets & Hasse Diagrams, Functions & Bipartite Mapping). |
| `tests/test_unit2_combinatorics.py` | Unit 2 automated test suite: 18 unit tests covering all edge cases, formulas, bounds, and induction proofs. |
| `tests/test_unit3_relations.py` | Unit 3 automated test suite: 18 unit tests covering Cartesian products, matrices, properties, equivalence partitions, poset reductions, and function classifications. |

### B. Existing Files Modified & Preserved:
| Path | Modifications & Preservation Details |
| :--- | :--- |
| `app.py` | Integrated `pages/07_combinatorics.py` and `pages/08_relations.py` into `st.navigation`, updated sidebar milestone badge to Milestone 2. |
| `pages/dashboard.py` | Updated PBL curriculum roadmap to mark Unit 2 and Unit 3 as **Active & Functional**, modernized table rendering to `width="stretch"`. |
| `pages/books.py` | Replaced deprecated `use_container_width=True` with `width="stretch"`. |
| `pages/circulation.py` | Replaced deprecated `use_container_width=True` with `width="stretch"`. |
| `pages/mathematics_lab.py` | Modernized dataframe widths to `width="stretch"`. |
| `pages/recommendations.py` | Modernized dataframe widths to `width="stretch"`. |
| `pages/students.py` | Modernized dataframe widths to `width="stretch"`. |
| `README.md` | Comprehensive updates detailing Unit 2 and Unit 3 concepts, project architecture, 48 passing tests, and execution commands. |

### C. Backup Created:
- `backup_milestone1/`: Separate backup containing initial `app.py`, `database.py`, and `README.md`.

---

## 3. Mathematical Formulations & Library Applications

### 3.1 Unit 2: Counting and Combinatorics

#### A. Fundamental Counting Principles
- **Addition Principle (Rule of Sum)**:
  $$|A_1 \cup A_2 \cup \dots \cup A_k| = \sum_{i=1}^k |A_i| \quad \text{for mutually disjoint sets } A_i \cap A_j = \emptyset$$
  *Library Application*: Choosing 1 book from either Math ($n_1=12$), CS ($n_2=15$), or AI ($n_3=8$) rack $\implies 12 + 15 + 8 = 35$ choices.
- **Multiplication Principle (Rule of Product)**:
  $$|A_1 \times A_2 \times \dots \times A_k| = \prod_{i=1}^k |A_i| \quad \text{for independent sequential stages}$$
  *Library Application*: Creating a course bundle by choosing 1 Reference Book ($5$), 1 Lab Manual ($4$), and 1 Project Guide ($3$) $\implies 5 \times 4 \times 3 = 60$ distinct bundles.

#### B. Factorials
$$n! = \prod_{i=1}^n i = n \times (n-1) \times \dots \times 1 \quad \text{with } 0! = 1$$
*Input Validation*: Non-negative integers only; negative inputs raise `ValueError`; non-integers raise `TypeError`.

#### C. Permutations (Order Matters)
$$P(n, r) = \frac{n!}{(n-r)!} = n(n-1)\dots(n-r+1)$$
*Library Application*: Arranging $r$ chosen books onto $r$ labeled showcase display stands in the university entrance lobby.

#### D. Combinations (Order Does NOT Matter)
$$C(n, r) = \binom{n}{r} = \frac{n!}{r!(n-r)!} = \frac{P(n, r)}{r!}$$
*Symmetry Property*: $C(n, r) = C(n, n-r)$  
*Bridge Formula*: $P(n, r) = r! \times C(n, r)$  
*Library Application*: Selecting an unordered bundle of $r$ books for weekend study from $n$ available volumes.

#### E. Binomial Theorem & Pascal's Identity
$$(x + y)^n = \sum_{k=0}^n \binom{n}{k} x^{n-k} y^k \quad \text{with } \binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$$
*Implementation*: Utilizes SymPy's symbolic expansion engine for algebraic rendering and generates Pascal's triangle rows.

#### F. Pigeonhole Principle (Dirichlet's Box Principle)
- **Basic Principle**: If $n > k$, at least one container must contain $\ge 2$ items.
- **Generalized Principle**:
  $$\text{Guaranteed minimum items in at least one container} = \left\lceil \frac{n}{k} \right\rceil$$
*Library Application*: If 31 students borrow books across 7 library categories on a given morning, at least one category will be borrowed by at least $\lceil 31/7 \rceil = 5$ students.

#### G. Mathematical Induction Studio
1. **Base Case**: Verify $P(n_0)$ holds (e.g., $n = 1$).
2. **Inductive Hypothesis**: Assume $P(k)$ is true for an arbitrary integer $k \ge n_0$.
3. **Inductive Step**: Prove that $P(k) \implies P(k+1)$ holds algebraically.
*Identities Supported*:
- Sum of integers: $\sum_{i=1}^n i = \frac{n(n+1)}{2}$
- Sum of squares: $\sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}$
- Sum of powers of two: $\sum_{i=0}^n 2^i = 2^{n+1} - 1$
*Deductive vs. Computational Clarification*: Prominently warns that while finite testing across $n$ confirms computational consistency, formal mathematical induction alone provides the deductive proof for all infinite integers in the domain.

---

### 3.2 Unit 3: Relations and Functions

#### A. Sets & Cartesian Products
$$A \times B = \{(a, b) \mid a \in A \land b \in B\}, \quad |A \times B| = |A| \cdot |B|$$

#### B. 0-1 Boolean Relation Matrix ($M_R$)
For a relation $R \subseteq A \times A$, the $n \times n$ matrix $M_R = [m_{ij}]$ is defined as:
$$m_{ij} = \begin{cases} 1 & \text{if } (a_i, a_j) \in R \\ 0 & \text{otherwise} \end{cases}$$

#### C. Five Fundamental Relation Properties
1. **Reflexive**: $\forall x \in A, (x, x) \in R$ (main diagonal of $M_R$ consists entirely of 1s).
2. **Irreflexive**: $\forall x \in A, (x, x) \notin R$ (main diagonal of $M_R$ consists entirely of 0s).
3. **Symmetric**: $\forall x, y \in A, (x, y) \in R \implies (y, x) \in R$ ($M_R = M_R^T$).
4. **Antisymmetric**: $\forall x, y \in A, ((x, y) \in R \land (y, x) \in R) \implies x = y$.
5. **Transitive**: $\forall x, y, z \in A, ((x, y) \in R \land (y, z) \in R) \implies (x, z) \in R$.

#### D. Equivalence Relations & Partitioning
A relation $R$ is an **Equivalence Relation** if and only if it is Reflexive, Symmetric, and Transitive.
- **Equivalence Class**: $[a] = \{x \in A \mid (a, x) \in R\}$
- **Fundamental Partition Theorem**: The set of all equivalence classes forms a pairwise disjoint partition of set $A$:
  $$\bigcup_{a \in A} [a] = A \quad \text{and} \quad [a] \cap [b] = \emptyset \text{ whenever } [a] \ne [b]$$
*Library Application*: Grouping library books into disjoint categories (books related iff they share the same subject category).

#### E. Partial Orders (Posets) & Hasse Diagrams
A relation is a **Partial Order (Poset)** $(A, \le)$ if and only if it is Reflexive, Antisymmetric, and Transitive.
- **Transitive Reduction Algorithm**:
  1. Remove all self-loops $(x, x)$ (implied by reflexivity).
  2. For every non-reflexive edge $(x, z)$, remove it if there exists an intermediate element $y \ne x, z$ such that $(x, y) \in R$ and $(y, z) \in R$.
  3. The remaining edges constitute the minimal covering relation (Hasse edges).
- **Hasse Diagram Visualization**: Rendered using NetworkX and Matplotlib with hierarchical topological stratification (upward orientation implies $\le$, no arrowheads needed).

#### F. Functions and Bipartite Mapping
A relation $f \subseteq A \times B$ is a **Function** $f: A \to B$ if every element in domain $A$ is mapped to **exactly one** element in codomain $B$:
- **Injective (One-to-One)**: $f(x_1) = f(x_2) \implies x_1 = x_2$
- **Surjective (Onto)**: Range $f(A) = \text{Codomain } B$
- **Bijective**: Both Injective and Surjective (Invertible correspondence)
*Visualization*: Bipartite graph displaying Domain $A$ on the left and Codomain $B$ on the right with directed assignment arrows.

---

## 4. Test Verification & Results

The complete test suite was executed using Python's standard `unittest` framework:

```powershell
& .\venv\Scripts\python.exe -m unittest discover tests
```

### Actual Terminal Execution Output:
```text
................................................
----------------------------------------------------------------------
Ran 48 tests in 0.591s

OK
```

### Comprehensive Test Suite Breakdown:

| Test Suite File | Unit / Feature | Tests | Result |
| :--- | :--- | :---: | :---: |
| `tests/test_database.py` | Database CRUD, ISBN unique constraints, foreign keys, loans, returns | 6 | **PASS** |
| `tests/test_unit1_logic.py` | Unit 1 Propositional logic, De Morgan's laws, truth tables, CNF/DNF | 6 | **PASS** |
| `tests/test_unit2_combinatorics.py` | Addition/multiplication principles, factorials ($0!=1$, negatives), permutations, combinations & symmetry, Pascal's triangle, binomial theorem, basic/generalized pigeonhole principle, induction identities | 18 | **PASS** |
| `tests/test_unit3_relations.py` | Cartesian products, 0-1 matrices, 5 relation properties, equivalence relations & partitions, partial orders & extremal elements, Hasse transitive reduction, non-poset exception handling, injective/surjective/bijective functions | 18 | **PASS** |
| **Total** | **All 4 Modules** | **48** | **100% PASS** |

---

## 5. UI Walkthrough & Demonstration Guide

To demonstrate Milestone 2 during university PBL evaluations, follow these navigation steps:

### A. Dashboard (`pages/dashboard.py`)
1. Open the application at `http://localhost:8501`.
2. Observe the updated **PBL Discrete Structures Roadmap**:
   - Unit 1: Mathematical Logic $\to$ **Active & Functional**
   - Unit 2: Counting & Combinatorics $\to$ **Active & Functional**
   - Unit 3: Relations & Functions $\to$ **Active & Functional**

### B. Unit 2: Counting & Combinatorics (`pages/07_combinatorics.py`)
1. **Fundamental Principles**: Adjust book counts across sections to observe the Rule of Sum and Rule of Product in action.
2. **Factorials**: Enter $0$ to observe the $0! = 1$ justification; enter $6$ or $12$ to inspect arithmetic expansion steps.
3. **Permutations & Combinations**: Select $n = 7, r = 3$ to view side-by-side comparison:
   - Permutations: $P(7, 3) = 210$ (order matters on display shelf).
   - Combinations: $C(7, 3) = 35$ (unordered bag selection).
   - Bridge equation: $P(7, 3) = 3! \times C(7, 3) = 6 \times 35 = 210$.
4. **Binomial Theorem**: Adjust slider to $n = 4$ to view $(x + y)^4 = x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + y^4$, the term table, and highlighted Pascal's triangle row.
5. **Pigeonhole Principle**: Choose the "Student Category Borrowing Collision" scenario ($n=31$ students, $k=7$ categories) to observe $\lceil 31/7 \rceil = 5$ guaranteed collisions.
6. **Mathematical Induction**: Select the "Sum of First n Squares" theorem, inspect the 3-step proof in LaTeX, and review the verification table.

### C. Unit 3: Relations & Functions (`pages/08_relations.py`)
1. **Cartesian Products**: Generate $A \times B$ for sets of categories and academic semesters; inspect the 0-1 Boolean Relation Matrix $M_R$.
2. **Relation Properties**: Choose the preset "Divisibility Relation on {1, 2, 3, 6}" to see property cards (Reflexive: True, Irreflexive: False, Symmetric: False, Antisymmetric: True, Transitive: True $\implies$ Partial Order: Yes).
3. **Equivalence Classes**: Inspect the Library Category Equivalence preset to view how the relation partitions books into disjoint classes $[CS] = \{CS1, CS2\}$ and $[Math] = \{Math1, Math2\}$.
4. **Posets & Hasse Diagrams**: Select "Divisors of 12" or "Library Permission Hierarchy"; click to generate the clean upward Hasse Diagram graph with transitive shortcuts automatically removed.
5. **Functions & Mappings**: Select the "Catalog ISBN to Book Title" preset; observe injective vs surjective metrics and view the bipartite directed mapping graph.

---

## 6. Execution Commands (Windows PowerShell)

```powershell
# 1. Navigate to project root
cd C:\Users\monis\Documents\Smart_Library_PBL

# 2. Execute the full 48-test automated suite
& .\venv\Scripts\python.exe -m unittest discover tests

# 3. Launch the Streamlit application
& .\venv\Scripts\python.exe -m streamlit run app.py
```

---

## 7. Known Limitations & Edge Cases Handled

1. **Large Inputs Bounds**:
   - Factorials are bounded at $n \le 500$ to prevent terminal formatting slowdowns.
   - Pascal's triangle is visually bounded at $n \le 20$ rows for clean layout.
2. **Poset Validation**:
   - The Hasse diagram generator strictly validates that the relation is a partial order. If a user supplies a non-transitive or non-antisymmetric relation, it catches the condition gracefully and displays a helpful error message explaining which property was violated.
3. **Function Validation**:
   - If an input pair specifies multiple outputs for a single domain element, or leaves a domain element unassigned, the function engine flags the violation clearly.

---

## 8. Confirmation of Milestone 1 Preservation

- **Database**: `data/smartlib.db` retains all 10 academic titles, 5 student records, and active/overdue circulation transactions intact.
- **Milestone 1 Tests**: All 12 Milestone 1 tests (`test_database.py` and `test_unit1_logic.py`) continue to pass without modification.
- **Existing Pages**: Dashboard, Book Catalog (CRUD), Student Directory, Circulation Desk, Discrete Math Lab, and Recommendations continue to operate normally.

---

## 9. Recommended Next Milestone (Milestone 3)

With Units 1, 2, and 3 complete, the recommended scope for **Milestone 3** is:
1. **Unit 4: Recurrence Relations**:
   - Model library book wear-and-tear and annual inventory turnover using linear homogeneous recurrence relations:
     $$a_n = c_1 a_{n-1} + c_2 a_{n-2}$$
   - Characteristic equation root solver and inventory decay/demand forecasting.
2. **Unit 5: Graph Theory (NetworkX)**:
   - Represent library racks and sections as an undirected/directed graph.
   - Traversal algorithms: Breadth-First Search (BFS) and Depth-First Search (DFS).
   - Shortest path calculations (Dijkstra) for physical shelf navigation.
   - Bridges, articulation points, and Huffman coding tree for ISBN compression.
