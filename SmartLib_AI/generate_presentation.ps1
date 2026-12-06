# Complete PowerPoint presentation generator for SmartLib AI
Add-Type -AssemblyName System.IO.Compression.FileSystem

$templatePptx = "C:\Users\monis\.gemini\antigravity\brain\a7b131ff-a38b-4316-a4e2-c5bd72344e09\.user_uploaded\media_1795334844257_80e25377.pptx"
$sourceExtract = "C:\Users\monis\.gemini\antigravity\brain\a7b131ff-a38b-4316-a4e2-c5bd72344e09\scratch\template_extracted"
if (Test-Path $sourceExtract) { Remove-Item $sourceExtract -Recurse -Force }
[System.IO.Compression.ZipFile]::ExtractToDirectory($templatePptx, $sourceExtract)
$buildDir = "C:\Users\monis\.gemini\antigravity\brain\a7b131ff-a38b-4316-a4e2-c5bd72344e09\scratch\presentation_build"
$outputPptx = "C:\Users\monis\Documents\Smart_Library_PBL\SmartLib_AI_Presentation.pptx"
$outputPptxDoc = "C:\Users\monis\.gemini\antigravity\brain\a7b131ff-a38b-4316-a4e2-c5bd72344e09\SmartLib_AI_Presentation.pptx"

if (Test-Path $buildDir) { Remove-Item $buildDir -Recurse -Force }
Copy-Item $sourceExtract -Destination $buildDir -Recurse

# 1. Update Slide 1 (Title Slide)
$s1Path = "$buildDir\ppt\slides\slide1.xml"
$s1Content = Get-Content -LiteralPath $s1Path -Raw

# Replace title quotes and insert project title
$titleText = 'SMARTLIB AI: INTELLIGENT LIBRARY MANAGEMENT SYSTEM'
$subText = 'Practical Application of Discrete Structures for Computing (Course: UE25CS2301)'

$titleReplacement = @"
<a:r><a:rPr lang="en-US" sz="2600" b="1" kern="0" dirty="0"><a:solidFill><a:srgbClr val="632523"/></a:solidFill><a:latin typeface="Times New Roman"/></a:rPr><a:t>&quot;$titleText&quot;</a:t></a:r></a:p><a:p><a:pPr algn="l" rtl="0" eaLnBrk="0"><a:lnSpc><a:spcPct val="80000"/></a:lnSpc><a:spcBef><a:spcPts val="200"/></a:spcBef><a:spcAft><a:spcPts val="300"/></a:spcAft></a:pPr><a:r><a:rPr lang="en-US" sz="1500" b="1" i="1"><a:solidFill><a:srgbClr val="854D0E"/></a:solidFill><a:latin typeface="Arial"/></a:rPr><a:t>$subText</a:t></a:r>
"@

$patternQuote = '<a:r><a:rPr lang="en-US" sz="700" kern="0" spc="820" dirty="0"><a:solidFill><a:srgbClr val="FF0000"><a:alpha val="100000"/></a:srgbClr></a:solidFill><a:latin typeface="Times New Roman"/><a:ea typeface="Times New Roman"/><a:cs typeface="Times New Roman"/></a:rPr><a:t>[^<]*</a:t></a:r>'
if ($s1Content -match $patternQuote) {
    $s1Content = $s1Content -replace $patternQuote, $titleReplacement
}

# Update Guide name from " Dr. " to "Dr. Faculty Guide"
$s1Content = $s1Content.Replace("<a:t> Dr. </a:t>", "<a:t>Dr. Faculty Guide</a:t>")

Set-Content -LiteralPath $s1Path -Value $s1Content -Encoding UTF8

Write-Output "Slide 1 updated successfully."

# 2. Content Slides Data (Slides 2 to 16)
$slidesData = @(
    @{
        Number = 2
        Title = "CONTENTS / PRESENTATION OUTLINE"
        Tag = "Curriculum & Engineering Agenda"
        LeftHeader = "FOUNDATIONS & DISCRETE UNITS 1 - 3"
        LeftBullets = @(
            "01. Problem Definition: Traditional library challenges & PBL motivation",
            "02. Architecture: 3-tier system design, toolchain & tech stack",
            "03. Unit 1 Logic: Propositional access rules & truth table engine",
            "04. Unit 2 Counting: Combinatorics, Pigeonhole & induction studio",
            "05. Unit 3 Relations: Boolean matrices, Posets & function mappings"
        )
        RightHeader = "ADVANCED UNITS 4 - 6, SECURITY & QA"
        RightBullets = @(
            "06. Unit 4 Recurrence: First & second-order inventory growth models",
            "07. Unit 5 Graph Theory: Campus routing & Dijkstra shortest path",
            "08. Unit 5 Huffman: Lossless prefix-free catalog index compression",
            "09. Unit 6 Optimization: Gradient descent, Hessian & Lagrange budget",
            "10. Security & Testing: AST-restricted parsing & 159/159 unit tests passed",
            "11. Conclusion: Engineering takeaways, project impact & future roadmap"
        )
    },
    @{
        Number = 3
        Title = "PROBLEM STATEMENT & PBL OBJECTIVES"
        Tag = "Project Motivation & Scope"
        LeftHeader = "TRADITIONAL LIBRARY CHALLENGES"
        LeftBullets = @(
            "Heuristic Loan Approvals: Lack of formal mathematical access logic causes inconsistent eligibility rules and overdue fine enforcement.",
            "Static Inventory Scaling: Inefficient shelving allocations and seating bottlenecks due to absence of combinatorial capacity planning.",
            "Suboptimal Book Routing: Manual book retrieval across library halls lacks algorithmic shortest-path guidance.",
            "Disconnected Theory: Discrete math courses are taught in isolation without demonstrating real-world software implementation."
        )
        RightHeader = "SMARTLIB AI SOLUTION & OBJECTIVES"
        RightBullets = @(
            "Curriculum Integration: Maps everyday library operations to all 6 discrete mathematics units of course UE25CS2301.",
            "Dual-Purpose System: Fully functional book/student circulation platform coupled with an interactive mathematical laboratory.",
            "Algorithmic Rigor: Proves that propositional logic, graph theory, combinatorics, and calculus form the functional engine of modern software.",
            "Security & Production Quality: Implements AST-hardened symbolic parsing and comprehensive automated unit testing."
        )
    },
    @{
        Number = 4
        Title = "SYSTEM ARCHITECTURE & TECH STACK"
        Tag = "Engineering Architecture & Frameworks"
        LeftHeader = "3-TIER MODULAR SYSTEM ARCHITECTURE"
        LeftBullets = @(
            "Presentation Tier (Streamlit 1.67.0): Responsive multi-page web interface with real-time analytics KPIs, interactive math parameter forms, and dynamic charts.",
            "Computation Tier (Python 3.14.3): 6 dedicated mathematical modules (unit1_logic through unit6_optimization) executing formal discrete algorithms.",
            "Persistence Tier (SQLite3): ACID-compliant relational database enforcing foreign key constraints, index lookups, and transaction safety.",
            "Security Gateway: Restricted AST parser intercepting and validating all user mathematical and logical formula inputs."
        )
        RightHeader = "MATHEMATICAL TOOLCHAIN & PACKAGES"
        RightBullets = @(
            "SymPy 1.13.3: Symbolic differentiation, Hessian determinant computation, truth table logic generation, and recurrence roots.",
            "NumPy & SciPy: Vector space computations, multivariable numerical grids, and high-performance mathematical operations.",
            "NetworkX 3.4.2: Topological network modeling, Dijkstra pathfinding, Hasse diagram transitive reduction, and graph properties.",
            "Matplotlib: High-resolution visual renderings of Hasse posets, 2D gradient descent contours, and recurrence sequence progressions."
        )
    },
    @{
        Number = 5
        Title = "UNIT 1 - MATHEMATICAL LOGIC & ACCESS RULES"
        Tag = "Propositional Calculus & Formal Proofs"
        LeftHeader = "LIBRARY ELIGIBILITY PROPOSITIONS"
        LeftBullets = @(
            "Atomic Propositions: P (Active Student), Q (Fine Cleared: Rs. 0), R (Under Borrow Quota: < 3), S (Copy In Stock: > 0), T (No Overdues), U (Not Held).",
            "Conjunctive Loan Rule: E_issue = P and Q and R and S and T and U.",
            "De Morgan Ineligibility Proof: not(E_issue) = not(P) or not(Q) or not(R) or not(S) or not(T) or not(U).",
            "Root Cause Explanation: Automatically isolates and displays the precise failing preconditions to students upon loan denial."
        )
        RightHeader = "TRUTH TABLES & RULES OF INFERENCE"
        RightBullets = @(
            "Automated Truth Table: Evaluates 2^n truth assignments across any custom or preset library proposition formula.",
            "Semantic Classification & Normal Forms: Classifies Tautology / Contradiction / Contingency and synthesizes CNF / DNF.",
            "Explicit Rules of Inference: Verifies Modus Ponens, Modus Tollens, Hypothetical & Disjunctive Syllogism, and Resolution.",
            "Formal Fallacy Detection: Custom argument checker isolates counterexamples for Affirming the Consequent & Denying the Antecedent."
        )
    },
    @{
        Number = 6
        Title = "UNIT 2 - COMBINATORICS & MATHEMATICAL INDUCTION"
        Tag = "Counting Principles, Pigeonhole & PMI"
        LeftHeader = "COUNTING PRINCIPLES & SHELVING"
        LeftBullets = @(
            "Rule of Sum: Disjoint category collections |A union B| = |A| + |B| for multi-department book acquisitions.",
            "Rule of Product: Multi-tier shelf arrangements |A1 x A2 x ... x Ak| = Product |Ai| for section catalog organization.",
            "Permutations P(n, r): Ordered arrangement of r featured titles on prime library display racks: P(n, r) = n! / (n-r)!.",
            "Combinations C(n, r): Curating unordered book kits and selecting peer study committees: C(n, r) = n! / (r!(n-r)!).",
            "Binomial Expansion: Pascal triangle coefficient generation for catalog borrowing distribution models."
        )
        RightHeader = "PIGEONHOLE, INDUCTION & WELL ORDERING"
        RightBullets = @(
            "Generalized Pigeonhole Principle (GHP): If n students utilize k study zones, at least one zone holds >= ceil(n/k) students.",
            "Mathematical Induction Studio: Three-step deductive proof verification (Base Case, Inductive Hypothesis, Inductive Step).",
            "Well Ordering Principle (WOP): Proves every non-empty subset S of Z>=0 contains a unique least element m = min(S).",
            "Library & Proof Equivalence: Selects earliest reservation priority/due-day offsets and demonstrates WOP <=> Induction."
        )
    },
    @{
        Number = 7
        Title = "UNIT 3 - RELATIONS, POSETS & FUNCTIONS"
        Tag = "Relational Matrices, Hasse Diagrams & Mappings"
        LeftHeader = "RELATIONS & 0-1 MATRIX PROPERTIES"
        LeftBullets = @(
            "Boolean Matrix M_R: 0-1 matrix encoding binary relations across library catalog classifications and student cohorts.",
            "5 Core Properties Verified:",
            "  * Reflexive: (x, x) in R for all x (main diagonal all 1s).",
            "  * Irreflexive: (x, x) not in R for all x (main diagonal all 0s).",
            "  * Symmetric: (x, y) in R => (y, x) in R (M_R = M_R^T).",
            "  * Antisymmetric: (x, y) in R and (y, x) in R => x = y.",
            "  * Transitive: (x, y) in R and (y, z) in R => (x, z) in R.",
            "Equivalence Partitions: Partitions student population into disjoint equivalence classes [a]."
        )
        RightHeader = "POSETS, COMPOSITION & INVERSE FUNCTIONS"
        RightBullets = @(
            "Partial Orders & Hasse Diagrams: Transitive reduction via NetworkX renders prerequisite reading hierarchies cleanly.",
            "Function Mapping Analysis (f: A -> B): Evaluates Injective (1-to-1), Surjective (Onto), and Bijective properties.",
            "Function Composition (g o f): Computes chained mappings A -> B -> C with step-by-step evaluation traces and tripartite plots.",
            "Inverse Functions (f^-1): Verifies bijectivity criterion and validates (f^-1 o f) = id_A and (f o f^-1) = id_B."
        )
    },
    @{
        Number = 8
        Title = "UNIT 4 - RECURRENCE RELATIONS & FORECASTING"
        Tag = "Discrete Dynamical Models & Sequence Solvers"
        LeftHeader = "FIRST-ORDER LINEAR RECURRENCES"
        LeftBullets = @(
            "Mathematical Form: a_n = c * a_{n-1} + d with initial inventory condition a_0.",
            "Closed-Form Analytic Solution:",
            "  * If c = 1: a_n = a_0 + n*d (Arithmetic Progression - constant monthly restock).",
            "  * If c != 1, d = 0: a_n = a_0 * c^n (Geometric Progression - pure growth).",
            "  * If c != 1, d != 0: a_n = c^n*(a_0 - d/(1-c)) + d/(1-c) (Restocking under depreciation).",
            "Live SQLite Workflow Integration: Seeds a_0 and a_1 directly from live total copies (39), active loans (3), and reservation holds."
        )
        RightHeader = "SECOND-ORDER CHARACTERISTIC ROOTS"
        RightBullets = @(
            "Homogeneous Form: a_n = c1*a_{n-1} + c2*a_{n-2} with equation r^2 - c1*r - c2 = 0.",
            "3 Fundamental Solution Regimes:",
            "  * Distinct Real Roots (r1 != r2): a_n = A*r1^n + B*r2^n (Fibonacci circulation growth).",
            "  * Repeated Real Root (r1 = r2 = r): a_n = (A + B*n)*r^n (Critically damped loan patterns).",
            "  * Complex Conjugate Roots: a_n = rho^n * [A*cos(n*theta) + B*sin(n*theta)] (Periodic exam demand cycles).",
            "Interactive Simulation: Generates step progression tables and trajectory curves."
        )
    },
    @{
        Number = 9
        Title = "UNIT 5 - GRAPH THEORY: TOPOLOGY & ROUTING"
        Tag = "Campus Navigation & Minimum Spanning Trees"
        LeftHeader = "CAMPUS FLOOR PLAN TOPOLOGY"
        LeftBullets = @(
            "Topological Modeling: Graph G = (V, E, w) where vertices represent Entrance, Circulation Desk, Stacks, Reading Hall, and Digital Lab.",
            "Handshaking Lemma Verification: Formally proves sum(deg(v)) = 2|E| (undirected) and sum(in-deg) = sum(out-deg) = |E| (directed).",
            "Structural Connectivity & Block Decomposition:",
            "  * Bridges & Cut-Points: Identifies critical corridors and articulation hubs.",
            "  * Blocks & Graphs: Extracts biconnected blocks, Block Graph B(G), Cut-Point Graph C(G), and Block-Cutpoint Tree BC(G)."
        )
        RightHeader = "PATHFINDING & SPANNING TREES"
        RightBullets = @(
            "Breadth-First Search (BFS): Queue-based O(|V|+|E|) exploration for shortest hop path and emergency evacuation routing.",
            "Depth-First Search (DFS): Stack-based deep branch search for inventory audit sweeps.",
            "Dijkstra Shortest Path: Computes time-optimal book transit corridors with validated non-negative edge weights.",
            "Minimum Spanning Tree (MST): Computes cycle-free tree connecting all library service desks with minimum total wiring cost using Kruskal/Prim."
        )
    },
    @{
        Number = 10
        Title = "UNIT 5 - LOSSLESS COMPRESSION: HUFFMAN CODING"
        Tag = "Information Theory & Optimal Prefix Trees"
        LeftHeader = "OPTIMAL PREFIX-FREE CODING"
        LeftBullets = @(
            "Information Theoretic Motivation: High-density indexing and rapid transmission of massive library bibliographic records.",
            "Prefix-Free Property: No assigned codeword is a prefix of any other codeword, ensuring instantaneous deterministic decoding without delimiters.",
            "Min-Heap Tree Construction: Iteratively pairs characters by empirical frequency, building an optimal bottom-up binary trie.",
            "Bit Allocation: High-frequency letters receive short 1-3 bit codes, while rare symbols receive longer codes."
        )
        RightHeader = "COMPRESSION METRICS & RECOVERY"
        RightBullets = @(
            "Guaranteed Lossless Inversion: Perfect round-trip verification: Decode(Encode(Message)) = Message with zero information loss.",
            "Empirical Compression Ratio: Achieves 40% to 55% reduction in index storage footprint compared to fixed 8-bit ASCII representations.",
            "Formula: Compression % = [1 - (Bits_Huffman / Bits_Fixed)] * 100%.",
            "Interactive Studio: Dynamically displays character frequency tables, binary codeword mappings, and encoded bitstreams."
        )
    },
    @{
        Number = 11
        Title = "UNIT 6 - OPTIMIZATION & GRADIENT DESCENT"
        Tag = "First-Order Calculus & Loss Minimization"
        LeftHeader = "MULTIVARIATE CALCULUS & GRADIENTS"
        LeftBullets = @(
            "Multivariable Objective f(x, y): Models catalog error loss landscapes, student query latency, or resource allocation costs.",
            "Symbolic Partial Derivatives: Computes df/dx and df/dy to determine coordinate-axis rates of change.",
            "Gradient Vector grad(f): Formulates steepest ascent vector [df/dx, df/dy]^T with magnitude norm(grad(f)).",
            "Steepest Descent Law: Moving in direction -grad(f) guarantees the fastest local error loss reduction."
        )
        RightHeader = "2D GRADIENT DESCENT SIMULATION"
        RightBullets = @(
            "Iterative Update Equation: x_{k+1} = x_k - alpha * grad(f)(x_k) with configurable learning rate alpha.",
            "Adaptive Convergence Checks:",
            "  * Converged: norm(grad(f)) < tol (reaches optimal loss basin).",
            "  * Diverged: Catches exploding cost values when learning rate is excessively large.",
            "  * Max Iterations: Safe termination boundary.",
            "Contour Trajectory Mapping: Overlays the descent trajectory path directly onto 2D contour equipotential curves."
        )
    },
    @{
        Number = 12
        Title = "UNIT 6 - HESSIAN ANALYSIS & LAGRANGE MULTIPLIERS"
        Tag = "Second-Order Curvature & Constrained Optimization"
        LeftHeader = "2x2 HESSIAN MATRIX & CRITICAL POINTS"
        LeftBullets = @(
            "Hessian Matrix H: [f_xx, f_xy; f_yx, f_yy] encoding second-order surface curvature.",
            "Schwarz Theorem: Proves mixed partial equality f_xy = f_yx for all smooth surfaces.",
            "Second Derivative & Explicit Convexity Analysis:",
            "  * D > 0, f_xx > 0 => Local Min; D > 0, f_xx < 0 => Local Max; D < 0 => Saddle.",
            "  * Sylvester Criterion & Eigenvalues: Proves Strictly Convex (H > 0), Convex (H >= 0), Concave, or Non-Convex globally."
        )
        RightHeader = "CONSTRAINED LAGRANGE OPTIMIZATION"
        RightBullets = @(
            "Lagrangian System: Solves grad(f) = lambda * grad(g) subject to constraint g(x, y) = c.",
            "Library Budget Allocation Problem:",
            "  * Maximize Utility: U(x, y) = 100 * x^0.5 * y^0.5 (Hardcovers x, Paperbacks y).",
            "  * Subject to Grant Budget: 50*x + 25*y = Rs. 5,000.",
            "  * Analytic Stationary Solution: x = 50 hardcovers, y = 100 paperbacks.",
            "Delivers mathematically proven optimal book acquisition allocations."
        )
    },
    @{
        Number = 13
        Title = "SECURITY ARCHITECTURE & AST HARDENING"
        Tag = "Code Injection Defense & Safe Expression Parsing"
        LeftHeader = "ELIMINATING SECOND-STAGE EVALUATION"
        LeftBullets = @(
            "Vulnerability Eliminated: Removed unrestricted sp.sympify() and eval() calls that previously risked code injection via string evaluation.",
            "Direct AST-to-SymPy Synthesis: Recursively inspects python AST and directly constructs genuine SymPy Symbol, Integer, Float, Add, Mul, Pow, and function objects.",
            "Strict Delimiter Precedence: Corrected parser evaluation so bidirectional <-> edge delimiters are checked before directed ->.",
            "Zero Code Execution: User strings are never passed to python eval(), exec(), or unrestricted parsers."
        )
        RightHeader = "STRICT VALIDATION & RESOURCE LIMITS"
        RightBullets = @(
            "Strict Constant Checking: Rejects strings, booleans in math, complex numbers, NaN, and infinity.",
            "Function Arity Enforcement: Strictly enforces exact argument counts (e.g. Not: 1, Implies: 2, Equivalent: 2, sin/cos/exp: 1, log: 1-2).",
            "Resource Limits & Denial-of-Service Defense:",
            "  * String length <= 300 characters.",
            "  * AST node count <= 60 (logic) / <= 80 (math).",
            "  * Nesting depth <= 12 levels.",
            "  * Exponent magnitude <= 20.0 (both literal and computed exponents)."
        )
    },
    @{
        Number = 14
        Title = "QUALITY ASSURANCE & TESTING VERIFICATION"
        Tag = "159/159 Automated Tests & Database Safety"
        LeftHeader = "159 AUTOMATED UNIT TESTS (100% PASS)"
        LeftBullets = @(
            "Windows Python 3.14.3 Verification: 159/159 unit tests pass in 1.74s (0 errors, 0 failures).",
            "Test Distribution Across All Modules:",
            "  * Database & Core CRUD Operations: 9 tests",
            "  * Recommendation Engine (Cosine & Jaccard): 12 tests",
            "  * Unit 1 Logic & Inference Rules: 18 tests",
            "  * Unit 2 Counting, Induction & Well Ordering: 29 tests",
            "  * Unit 3 Relations, Composition & Inverses: 25 tests",
            "  * Unit 4 Recurrence Relations & Live DB: 13 tests",
            "  * Unit 5 Graphs, Blocks/Cut-Points & Huffman: 23 tests",
            "  * Unit 6 Optimization, Convexity & AST Security: 30 tests"
        )
        RightHeader = "DATABASE PRESERVATION & INTEGRITY AUDIT"
        RightBullets = @(
            "Relational SQLite3 Safety: Atomic transaction isolation, cascade constraints, and zero data corruption.",
            "Verified State Audit:",
            "  * Total Titles: 10 books (100% preserved)",
            "  * Total Copies: 39 physical copies (28 available, 11 issued)",
            "  * Registered Active Students: 4 students",
            "  * Active Borrow Loans: 3 loans (0 overdue)",
            "  * Outstanding Fines: Rs. 15.00",
            "  * Active Reservations: 0"
        )
    },
    @{
        Number = 15
        Title = "CONCLUSION, IMPACT & FUTURE ENHANCEMENTS"
        Tag = "Project Outcomes & Future Roadmap"
        LeftHeader = "KEY ACHIEVEMENTS & DELIVERABLES"
        LeftBullets = @(
            "Complete Functional System: Successfully unifies core library management workflows with all 6 units of Discrete Structures for Computing.",
            "Interactive Mathematics Lab: Translates abstract discrete theorems into live visual simulators and interactive calculators.",
            "Production-Ready Security: AST-restricted mathematical expression parser completely prevents code injection and DoS attacks.",
            "Rigorous Documentation: Comprehensive milestone reports, mathematical formulations, and audit logs."
        )
        RightHeader = "FUTURE ROADMAP & EXTENSIONS"
        RightBullets = @(
            "IoT & RFID Shelf Integration: Real-time automated physical shelf scanning connected with Graph Theory Dijkstra pathfinding.",
            "Deep Neural Recommendations: Scaling bivariate calculus to high-dimensional neural vector embeddings for personalized book discovery.",
            "University ERP Synchronization: Direct single sign-on (SSO) integration with GM University student information systems.",
            "Smart Kiosk Hardware: Interactive touchscreen kiosk deployment for library entrance lobbies."
        )
    },
    @{
        Number = 16
        Title = "THANK YOU / QUESTIONS & DISCUSSION"
        Tag = "GM University - Discrete Structures for Computing PBL"
        LeftHeader = "PROJECT SUMMARY"
        LeftBullets = @(
            "Project: SmartLib AI - Intelligent Library Management System",
            "Course: Discrete Structures for Computing (UE25CS2301)",
            "Institution: GM University, Davanagere",
            "Department: Computer Science and Engineering",
            "Verified Status: All 6 Discrete Units Completed & 159/159 Tests Passing"
        )
        RightHeader = "PRESENTATION TEAM & MENTORS"
        RightBullets = @(
            "Student Presenters:",
            "  * Deekshith H M (U25E01CC009)",
            "  * Kottraiya S G (U25E01CC017)",
            "  * Kushu V P (U25E01CC018)",
            "  * Vinyas P V (U25E01CC052)",
            "Faculty Mentors:",
            "  * Faculty Guide: Dr. Faculty Guide",
            "  * PBL Coordinator: Ms. Ramya M. S",
            "  * Head of Department: Dr. Shankarayya Shastri"
        )
    }
)

# Helper function to generate clean XML paragraphs for card bullets
function Generate-BulletParagraphs($bullets) {
    $sb = New-Object System.Text.StringBuilder
    foreach ($b in $bullets) {
        $cleanB = [System.Security.SecurityElement]::Escape($b)
        
        # Check if line has a bold prefix before a colon
        $colonIdx = $cleanB.IndexOf(":")
        if ($colonIdx -gt 0 -and $colonIdx -lt 40) {
            $prefix = $cleanB.Substring(0, $colonIdx + 1)
            $rest = $cleanB.Substring($colonIdx + 1)
            [void]$sb.Append(@"
<a:p><a:pPr marL="220000" lvl="0"><a:lnSpc><a:spcPct val="105000"/></a:lnSpc><a:spcBef><a:spcPts val="250"/></a:spcBef><a:spcAft><a:spcPts val="250"/></a:spcAft><a:buFont typeface="Arial"/><a:buChar char="•"/></a:pPr><a:r><a:rPr lang="en-US" sz="1150" b="1"><a:solidFill><a:srgbClr val="632523"/></a:solidFill><a:latin typeface="Arial"/></a:rPr><a:t>$prefix</a:t></a:r><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="1E293B"/></a:solidFill><a:latin typeface="Arial"/></a:rPr><a:t>$rest</a:t></a:r></a:p>
"@)
        } else {
            [void]$sb.Append(@"
<a:p><a:pPr marL="220000" lvl="0"><a:lnSpc><a:spcPct val="105000"/></a:lnSpc><a:spcBef><a:spcPts val="250"/></a:spcBef><a:spcAft><a:spcPts val="250"/></a:spcAft><a:buFont typeface="Arial"/><a:buChar char="•"/></a:pPr><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="1E293B"/></a:solidFill><a:latin typeface="Arial"/></a:rPr><a:t>$cleanB</a:t></a:r></a:p>
"@)
        }
    }
    return $sb.ToString()
}

# 3. Generate Slides 2 to 16 XML and .rels
$slideRelTemplate = @"
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout12.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/image3.png"/>
</Relationships>
"@

foreach ($sd in $slidesData) {
    $num = $sd.Number
    $titleEsc = [System.Security.SecurityElement]::Escape($sd.Title)
    $tagEsc = [System.Security.SecurityElement]::Escape($sd.Tag)
    $lhEsc = [System.Security.SecurityElement]::Escape($sd.LeftHeader)
    $rhEsc = [System.Security.SecurityElement]::Escape($sd.RightHeader)
    
    $leftBulletsXml = Generate-BulletParagraphs $sd.LeftBullets
    $rightBulletsXml = Generate-BulletParagraphs $sd.RightBullets
    
    $slideXml = @"
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      
      <!-- Slide Background (Cream EDEBE0) -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="101" name="Background"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr>
          <a:xfrm><a:off x="0" y="0"/><a:ext cx="12192000" cy="6858000"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          <a:solidFill><a:srgbClr val="EDEBE0"/></a:solidFill>
          <a:ln w="0"><a:noFill/></a:ln>
        </p:spPr>
      </p:sp>

      <!-- Left Vertical Accent Bar (Maroon 632523) -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="102" name="LeftAccentBar"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr>
          <a:xfrm><a:off x="0" y="0"/><a:ext cx="483869" cy="6858000"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          <a:solidFill><a:srgbClr val="632523"/></a:solidFill>
          <a:ln w="0"><a:noFill/></a:ln>
        </p:spPr>
      </p:sp>

      <!-- Top-Right GM University Logo (Corner Triangle Emblem image3.png) -->
      <p:pic>
        <p:nvPicPr><p:cNvPr id="103" name="GMULogoCorner"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>
        <p:blipFill><a:blip r:embed="rId2"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
        <p:spPr>
          <a:xfrm rot="21600000"><a:off x="9806819" y="0"/><a:ext cx="2385180" cy="2280973"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
        </p:spPr>
      </p:pic>

      <!-- Slide Title Header Box -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="104" name="SlideHeader"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr>
          <a:xfrm><a:off x="720000" y="280000"/><a:ext cx="8800000" cy="950000"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          <a:noFill/>
          <a:ln w="0"><a:noFill/></a:ln>
        </p:spPr>
        <p:txBody>
          <a:bodyPr vert="horz" wrap="square" lIns="0" tIns="0" rIns="0" bIns="0"/>
          <a:lstStyle/>
          <a:p>
            <a:pPr algn="l"><a:spcAft><a:spcPts val="100"/></a:spcAft></a:pPr>
            <a:r>
              <a:rPr lang="en-US" sz="1100" b="1">
                <a:solidFill><a:srgbClr val="854D0E"/></a:solidFill>
                <a:latin typeface="Arial"/>
              </a:rPr>
              <a:t>GM UNIVERSITY PBL  •  $tagEsc</a:t>
            </a:r>
          </a:p>
          <a:p>
            <a:pPr algn="l"/>
            <a:r>
              <a:rPr lang="en-US" sz="2600" b="1" kern="0">
                <a:solidFill><a:srgbClr val="632523"/></a:solidFill>
                <a:latin typeface="Times New Roman"/>
              </a:rPr>
              <a:t>$titleEsc</a:t>
            </a:r>
          </a:p>
        </p:txBody>
      </p:sp>

      <!-- Left Card Container -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="105" name="LeftCard"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr>
          <a:xfrm><a:off x="720000" y="1320000"/><a:ext cx="5280000" cy="5180000"/></a:xfrm>
          <a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 2000"/></a:avLst></a:prstGeom>
          <a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>
          <a:ln w="12700"><a:solidFill><a:srgbClr val="CBD5E1"/></a:solidFill></a:ln>
        </p:spPr>
        <p:txBody>
          <a:bodyPr vert="horz" wrap="square" lIns="200000" tIns="200000" rIns="200000" bIns="150000"/>
          <a:lstStyle/>
          <!-- Card Header -->
          <a:p>
            <a:pPr algn="l"><a:spcBef><a:spcPts val="0"/></a:spcBef><a:spcAft><a:spcPts val="350"/></a:spcAft></a:pPr>
            <a:r>
              <a:rPr lang="en-US" sz="1400" b="1">
                <a:solidFill><a:srgbClr val="632523"/></a:solidFill>
                <a:latin typeface="Times New Roman"/>
              </a:rPr>
              <a:t>$lhEsc</a:t>
            </a:r>
          </a:p>
          <!-- Bullets -->
          $leftBulletsXml
        </p:txBody>
      </p:sp>

      <!-- Right Card Container -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="106" name="RightCard"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr>
          <a:xfrm><a:off x="6180000" y="1320000"/><a:ext cx="5280000" cy="5180000"/></a:xfrm>
          <a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 2000"/></a:avLst></a:prstGeom>
          <a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>
          <a:ln w="12700"><a:solidFill><a:srgbClr val="CBD5E1"/></a:solidFill></a:ln>
        </p:spPr>
        <p:txBody>
          <a:bodyPr vert="horz" wrap="square" lIns="200000" tIns="200000" rIns="200000" bIns="150000"/>
          <a:lstStyle/>
          <!-- Card Header -->
          <a:p>
            <a:pPr algn="l"><a:spcBef><a:spcPts val="0"/></a:spcBef><a:spcAft><a:spcPts val="350"/></a:spcAft></a:pPr>
            <a:r>
              <a:rPr lang="en-US" sz="1400" b="1">
                <a:solidFill><a:srgbClr val="632523"/></a:solidFill>
                <a:latin typeface="Times New Roman"/>
              </a:rPr>
              <a:t>$rhEsc</a:t>
            </a:r>
          </a:p>
          <!-- Bullets -->
          $rightBulletsXml
        </p:txBody>
      </p:sp>

    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>
"@
    
    $slideFilePath = "$buildDir\ppt\slides\slide$num.xml"
    $slideRelPath = "$buildDir\ppt\slides\_rels\slide$num.xml.rels"
    
    Set-Content -LiteralPath $slideFilePath -Value $slideXml -Encoding UTF8
    Set-Content -LiteralPath $slideRelPath -Value $slideRelTemplate -Encoding UTF8
    Write-Output "Generated slide $num."
}

# 4. Update presentation.xml with 16 slides
$presPath = "$buildDir\ppt\presentation.xml"
$presXml = New-Object System.Text.StringBuilder
[void]$presXml.Append('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
[void]$presXml.Append('<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" saveSubsetFonts="1">')
[void]$presXml.Append('<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>')
[void]$presXml.Append('<p:sldIdLst>')
for ($i = 1; $i -le 16; $i++) {
    $sldId = 255 + $i
    $relId = "rId" + ($i + 1)
    [void]$presXml.Append("<p:sldId id=`"$sldId`" r:id=`"$relId`"/>")
}
[void]$presXml.Append('</p:sldIdLst>')
[void]$presXml.Append('<p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/>')
[void]$presXml.Append('<p:defaultTextStyle><a:defPPr><a:defRPr lang="en-US"/></a:defPPr></p:defaultTextStyle>')
[void]$presXml.Append('</p:presentation>')
Set-Content -LiteralPath $presPath -Value $presXml.ToString() -Encoding UTF8

# 5. Update presentation.xml.rels
$presRelsPath = "$buildDir\ppt\_rels\presentation.xml.rels"
$presRelsXml = New-Object System.Text.StringBuilder
[void]$presRelsXml.Append('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
[void]$presRelsXml.Append('<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">')
[void]$presRelsXml.Append('<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>')

for ($i = 1; $i -le 16; $i++) {
    $relId = "rId" + ($i + 1)
    $target = "slides/slide$i.xml"
    [void]$presRelsXml.Append("<Relationship Id=`"$relId`" Type=`"http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide`" Target=`"$target`"/>")
}
# TableStyles, presProps, viewProps, theme
[void]$presRelsXml.Append('<Relationship Id="rId18" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/presProps" Target="presProps.xml"/>')
[void]$presRelsXml.Append('<Relationship Id="rId19" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/viewProps" Target="viewProps.xml"/>')
[void]$presRelsXml.Append('<Relationship Id="rId20" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>')
[void]$presRelsXml.Append('<Relationship Id="rId21" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/tableStyles" Target="tableStyles.xml"/>')
[void]$presRelsXml.Append('</Relationships>')
Set-Content -LiteralPath $presRelsPath -Value $presRelsXml.ToString() -Encoding UTF8

# 6. Update [Content_Types].xml
$ctPath = "$buildDir\[Content_Types].xml"
$ctXml = New-Object System.Text.StringBuilder
[void]$ctXml.Append('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
[void]$ctXml.Append('<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">')
[void]$ctXml.Append('<Default Extension="jpeg" ContentType="image/jpeg"/>')
[void]$ctXml.Append('<Default Extension="png" ContentType="image/png"/>')
[void]$ctXml.Append('<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>')
[void]$ctXml.Append('<Default Extension="xml" ContentType="application/xml"/>')
[void]$ctXml.Append('<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>')
[void]$ctXml.Append('<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>')

for ($i = 1; $i -le 16; $i++) {
    [void]$ctXml.Append("<Override PartName=`"/ppt/slides/slide$i.xml`" ContentType=`"application/vnd.openxmlformats-officedocument.presentationml.slide+xml`"/>")
}

# Add layouts
for ($l = 1; $l -le 12; $l++) {
    [void]$ctXml.Append("<Override PartName=`"/ppt/slideLayouts/slideLayout$l.xml`" ContentType=`"application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml`"/>")
}

[void]$ctXml.Append('<Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>')
[void]$ctXml.Append('<Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>')
[void]$ctXml.Append('<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>')
[void]$ctXml.Append('<Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>')
[void]$ctXml.Append('<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>')
[void]$ctXml.Append('<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>')
[void]$ctXml.Append('</Types>')
Set-Content -LiteralPath $ctPath -Value $ctXml.ToString() -Encoding UTF8

Write-Output "Manifests and Content Types updated."

# 7. Package into final PPTX files with OpenXML forward-slash ZIP entries
if (Test-Path $outputPptx) { Remove-Item $outputPptx -Force }
if (Test-Path $outputPptxDoc) { Remove-Item $outputPptxDoc -Force }

$zipStream = [System.IO.File]::Open($outputPptx, [System.IO.FileMode]::Create)
$archive = New-Object System.IO.Compression.ZipArchive($zipStream, [System.IO.Compression.ZipArchiveMode]::Create)
Get-ChildItem -Path $buildDir -Recurse -File | ForEach-Object {
    $relPath = $_.FullName.Substring($buildDir.Length + 1).Replace('\', '/')
    $entry = $archive.CreateEntry($relPath, [System.IO.Compression.CompressionLevel]::Optimal)
    $entryStream = $entry.Open()
    $fileStream = [System.IO.File]::OpenRead($_.FullName)
    $fileStream.CopyTo($entryStream)
    $fileStream.Dispose()
    $entryStream.Dispose()
}
$archive.Dispose()
$zipStream.Dispose()

Copy-Item $outputPptx -Destination $outputPptxDoc -Force
if (Test-Path $buildDir) { Remove-Item $buildDir -Recurse -Force }
if (Test-Path $sourceExtract) { Remove-Item $sourceExtract -Recurse -Force }

Write-Output "Presentation created at:"
Write-Output "  $outputPptx"
Write-Output "  $outputPptxDoc"

Get-Item $outputPptx | Select-Object FullName, Length, LastWriteTime
