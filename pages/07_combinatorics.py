"""
SmartLib AI - Unit 2: Counting & Combinatorics Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

from __future__ import annotations
import math
import pandas as pd
import streamlit as st
import database as db
from modules.unit2_combinatorics import (
    addition_principle,
    multiplication_principle,
    calculate_factorial,
    calculate_permutations,
    calculate_combinations,
    generate_pascals_triangle,
    binomial_expansion,
    pigeonhole_principle,
    verify_induction_identity,
    get_wop_library_presets,
    demonstrate_well_ordering_principle,
)


def render_combinatorics_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">🔢 Unit 2: Counting & Combinatorics</div>
            <div class="gmu-subtitle">GM University • Discrete Structures for Computing (UE25CS2301)</div>
            <span class="gmu-tag">Complete Syllabus Edition • UE25CS2301</span>
        </div>
    """,
        unsafe_allow_html=True,
    )

    tab_principles, tab_fact, tab_perm_comb, tab_binomial, tab_pigeonhole, tab_induction, tab_wop = st.tabs(
        [
            "➕ Fundamental Principles",
            "❗ Factorials",
            "🔀 Permutations & Combinations",
            "📐 Binomial Theorem",
            "🕊️ Pigeonhole Principle",
            "🧩 Mathematical Induction",
            "📏 Well Ordering Principle",
        ]
    )

    # ==========================================================================
    # TAB 1: FUNDAMENTAL COUNTING PRINCIPLES
    # ==========================================================================
    with tab_principles:
        st.subheader("Fundamental Principles of Counting")
        st.markdown(
            """
            In computing and library resource design, counting problems dictate search space complexity,
            key generation possibilities, and inventory selection paths.
            """
        )

        col_add, col_mult = st.columns(2)

        with col_add:
            st.markdown("### 1. Addition Principle (Rule of Sum)")
            st.markdown(
                r"""
                If a set of events or category selections $A_1, A_2, \dots, A_k$ are **mutually exclusive (disjoint)**,
                the number of ways to choose **one** element from ANY of the categories is:
                """
            )
            st.latex(r"|A_1 \cup A_2 \cup \dots \cup A_k| = \sum_{i=1}^k |A_i|")

            st.info("📚 **Library Scenario**: A student wants to borrow 1 book from either the Computer Science rack OR the Mathematics rack OR the AI rack.")

            c1 = st.number_input("Books in Section A (Math)", min_value=0, max_value=500, value=12, key="add_c1")
            c2 = st.number_input("Books in Section B (Core CS)", min_value=0, max_value=500, value=15, key="add_c2")
            c3 = st.number_input("Books in Section C (AI/ML)", min_value=0, max_value=500, value=8, key="add_c3")

            res_add = addition_principle([int(c1), int(c2), int(c3)], ["Math", "Core CS", "AI/ML"])
            st.success(f"**Total Single-Choice Options**: `{res_add['total']}` distinct books.")
            st.caption(res_add["explanation"])

        with col_mult:
            st.markdown("### 2. Multiplication Principle (Rule of Product)")
            st.markdown(
                """
                If a procedure consists of a sequence of $k$ **independent stages**, where stage 1 has $n_1$ outcomes,
                stage 2 has $n_2$ outcomes, etc., the total number of distinct composite outcomes is:
                """
            )
            st.latex(r"|A_1 \times A_2 \times \dots \times A_k| = \prod_{i=1}^k |A_i|")

            st.info("📚 **Library Scenario**: A course pack requires choosing 1 Reference Book AND 1 Lab Manual AND 1 Project Guide.")

            s1 = st.number_input("Available Reference Books", min_value=1, max_value=50, value=5, key="mult_s1")
            s2 = st.number_input("Available Lab Manuals", min_value=1, max_value=50, value=4, key="mult_s2")
            s3 = st.number_input("Available Project Guides", min_value=1, max_value=50, value=3, key="mult_s3")

            res_mult = multiplication_principle([int(s1), int(s2), int(s3)], ["Ref Books", "Lab Manuals", "Guides"])
            st.success(f"**Total Distinct Curriculum Bundles**: `{res_mult['total']:,}` possible combinations.")
            st.caption(res_mult["explanation"])

    # ==========================================================================
    # TAB 2: FACTORIALS
    # ==========================================================================
    with tab_fact:
        st.subheader("Factorial Operations & Validated Calculator")
        st.markdown(
            """
            The factorial of a non-negative integer $n$, denoted $n!$, represents the product of all positive
            integers less than or equal to $n$.
            """
        )
        st.latex(r"n! = \prod_{i=1}^n i = n \times (n-1) \times \dots \times 2 \times 1 \quad \text{with } 0! = 1")

        f_col1, f_col2 = st.columns([1, 2])
        with f_col1:
            n_input = st.number_input("Enter integer n:", min_value=0, max_value=200, value=6, step=1, key="fact_input")
            calc_btn = st.button("Compute Factorial", type="primary", key="fact_btn")

        with f_col2:
            try:
                fact_res = calculate_factorial(int(n_input))
                st.markdown(f"#### Result: ${fact_res['n']}! = {fact_res['result']:,}$")
                st.caption(f"Number of decimal digits: **{fact_res['digits_count']}**")
                with st.expander("Show Arithmetic Expansion & Steps", expanded=True):
                    st.code(fact_res["expansion"], language="text")
                    if fact_res["n"] <= 12:
                        for s in fact_res["steps"]:
                            st.write(f"- `{s}`")
            except Exception as err:
                st.error(f"❌ Error: {err}")

        st.markdown("---")
        st.markdown("#### Educational Note: Why does $0! = 1$?")
        st.info(
            """
            1. **Combinatorial interpretation**: The number of ways to arrange zero objects in order is exactly $1$ (the empty arrangement).
            2. **Recurrence consistency**: Since $n! = \frac{(n+1)!}{n+1}$, setting $n = 0$ gives $0! = \frac{1!}{1} = 1$.
            3. **Empty product convention**: In algebra, the product of no factors is defined as the multiplicative identity, which is $1$.
            """
        )

    # ==========================================================================
    # TAB 3: PERMUTATIONS & COMBINATIONS
    # ==========================================================================
    with tab_perm_comb:
        st.subheader("Permutations vs. Combinations Comparator")
        st.markdown(
            """
            The core distinction between permutations and combinations is whether **order matters**:
            - **Permutations $P(n, r)$**: Order **matters** (arrangements, sequences, shelf positions).
            - **Combinations $C(n, r)$**: Order **does not matter** (selections, subsets, committees, reading bags).
            """
        )

        c_col1, c_col2 = st.columns(2)
        with c_col1:
            total_n = st.number_input("Total distinct books available (n):", min_value=1, max_value=60, value=7, key="pc_n")
        with c_col2:
            chosen_r = st.number_input("Number of books to choose/arrange (r):", min_value=0, max_value=int(total_n), value=3, key="pc_r")

        try:
            perm_data = calculate_permutations(int(total_n), int(chosen_r))
            comb_data = calculate_combinations(int(total_n), int(chosen_r))

            p_box, c_box = st.columns(2)
            with p_box:
                st.markdown("### 🔀 Permutations $P(n, r)$")
                st.latex(rf"P({total_n}, {chosen_r}) = \frac{{{total_n}!}}{{({total_n} - {chosen_r})!}} = {perm_data['result']:,}")
                st.success(f"**Ordered Arrangements**: `{perm_data['result']:,}` ways.")
                st.caption(f"📚 E.g., arranging {chosen_r} selected books onto {chosen_r} labeled display stands.")
                st.write(f"Arithmetic: `{perm_data['expansion_str']}`")

            with c_box:
                st.markdown("### 🎯 Combinations $C(n, r)$")
                st.latex(rf"C({total_n}, {chosen_r}) = \binom{{{total_n}}}{{{chosen_r}}} = \frac{{{total_n}!}}{{{chosen_r}!({total_n} - {chosen_r})!}} = {comb_data['result']:,}")
                st.success(f"**Unordered Selections**: `{comb_data['result']:,}` ways.")
                st.caption(f"📚 E.g., choosing a bundle of {chosen_r} books to take home for the weekend.")
                st.write(f"Symmetry: $C({total_n}, {chosen_r}) = C({total_n}, {total_n - chosen_r}) = {comb_data['symmetry_value']:,}$")

            st.markdown("---")
            st.markdown("#### Mathematical Bridge: Permutations = $r! \\times$ Combinations")
            st.info(
                f"""
                Every unordered combination of {chosen_r} books can be ordered in ${chosen_r}! = {comb_data['r_factorial']}$ ways.
                Therefore:
                $$P({total_n}, {chosen_r}) = {chosen_r}! \\times C({total_n}, {chosen_r}) = {comb_data['r_factorial']} \\times {comb_data['result']:,} = {perm_data['result']:,}$$
                """
            )

        except Exception as err:
            st.error(f"❌ Calculation Error: {err}")

    # ==========================================================================
    # TAB 4: BINOMIAL THEOREM
    # ==========================================================================
    with tab_binomial:
        st.subheader("Binomial Theorem & Pascal's Triangle")
        st.markdown(
            """
            The Binomial Theorem describes the algebraic expansion of powers of a binomial $(x + y)^n$.
            The coefficients are the combinations $\binom{n}{k}$, directly mirrored in Pascal's Triangle:
            """
        )
        st.latex(r"(x + y)^n = \sum_{k=0}^n \binom{n}{k} x^{n-k} y^k")

        b_in1, b_in2, b_in3 = st.columns([1, 1, 1])
        with b_in1:
            power_val = st.slider("Power n:", min_value=0, max_value=12, value=4, key="bin_pow")
        with b_in2:
            x_label = st.text_input("First variable (x):", value="x", key="bin_x")
        with b_in3:
            y_label = st.text_input("Second variable (y):", value="y", key="bin_y")

        try:
            b_res = binomial_expansion(x_label, y_label, int(power_val))
            st.markdown(f"#### Symbolic Expansion for $({x_label} + {y_label})^{power_val}$:")
            st.latex(rf"({x_label} + {y_label})^{{{power_val}}} = " + b_res["latex_expression"])

            with st.expander("Term-by-Term Combinatorial Breakdown", expanded=True):
                terms_df = pd.DataFrame(b_res["terms"])
                st.dataframe(terms_df, hide_index=True, width="stretch")

            st.markdown("#### Pascal's Triangle (Combinatorial Coefficients)")
            triangle = generate_pascals_triangle(int(power_val))
            for row_idx, row in enumerate(triangle):
                row_str = " &nbsp;&nbsp;&nbsp; ".join(str(val) for val in row)
                is_active = (row_idx == power_val)
                bg_color = "rgba(37, 99, 235, 0.15)" if is_active else "transparent"
                border = "2px solid #2563EB" if is_active else "1px solid #E2E8F0"
                st.markdown(
                    f"""
                    <div style="text-align: center; margin: 4px 0; padding: 4px; background: {bg_color}; border: {border}; border-radius: 6px;">
                        <span style="font-size: 0.8rem; color: #64748B; margin-right: 15px;">Row n={row_idx}:</span>
                        <strong style="color: #1E3A8A; font-family: monospace; font-size: 1rem;">{row_str}</strong>
                    </div>
                """,
                    unsafe_allow_html=True,
                )
        except Exception as err:
            st.error(f"❌ Error generating expansion: {err}")

    # ==========================================================================
    # TAB 5: PIGEONHOLE PRINCIPLE
    # ==========================================================================
    with tab_pigeonhole:
        st.subheader("The Pigeonhole Principle (Dirichlet's Box Principle)")
        st.markdown(
            """
            If $n$ items (pigeons) are placed into $k$ containers (pigeonholes), and $n > k$,
            then **at least one container must contain two or more items**.
            """
        )
        st.latex(r"\text{Generalized Formulation: At least one container contains } \left\lceil \frac{n}{k} \right\rceil \text{ items}")

        p_scenarios = {
            "Student Category Borrowing Collision": {
                "pigeons": 31,
                "holes": 7,
                "pigeon_label": "students borrowing books today",
                "hole_label": "library categories (CS, Math, AI, etc.)",
                "desc": "If 31 students borrow books today across 7 library categories, at least one category will be borrowed by at least ⌈31/7⌉ = 5 students.",
            },
            "Book Shelving Distribution": {
                "pigeons": 45,
                "holes": 10,
                "pigeon_label": "books to shelve",
                "hole_label": "available rack shelves",
                "desc": "When returning 45 books across 10 rack shelves, at least one shelf must hold at least ⌈45/10⌉ = 5 books.",
            },
            "Custom Simulator": {
                "pigeons": 15,
                "holes": 4,
                "pigeon_label": "items",
                "hole_label": "containers",
                "desc": "Custom simulator for arbitrary integers.",
            },
        }

        chosen_scen = st.selectbox("Select Scenario:", list(p_scenarios.keys()), key="pigeon_scen")
        s_data = p_scenarios[chosen_scen]

        c_p1, c_p2 = st.columns(2)
        with c_p1:
            p_val = st.number_input("Number of items / pigeons (n):", min_value=0, max_value=1000, value=s_data["pigeons"], key="p_val")
        with c_p2:
            h_val = st.number_input("Number of containers / holes (k):", min_value=1, max_value=200, value=s_data["holes"], key="h_val")

        try:
            p_res = pigeonhole_principle(int(p_val), int(h_val), s_data["pigeon_label"], s_data["hole_label"])

            col_res1, col_res2 = st.columns(2)
            with col_res1:
                st.metric("Guaranteed Min-Max Items in One Container", f"{p_res['min_max_items']}")
            with col_res2:
                status_icon = "⚠️ Collision Guaranteed" if p_res["has_guaranteed_collision"] else "ℹ️ No Collision Guaranteed"
                st.metric("Pigeonhole Condition (n > k)", status_icon)

            st.info(f"📌 **Formal Conclusion**: {p_res['generalized_statement']}")
            st.caption(p_res["basic_statement"])

        except Exception as err:
            st.error(f"❌ Error: {err}")

    # ==========================================================================
    # TAB 6: MATHEMATICAL INDUCTION
    # ==========================================================================
    with tab_induction:
        st.subheader("Principle of Mathematical Induction Studio")
        st.markdown(
            r"""
            Mathematical Induction is a deductive proof technique to establish that a statement $P(n)$
            is true for all natural numbers $n \ge n_0$.
            """
        )

        identities = {
            "sum_integers": "1. Sum of First n Positive Integers: 1 + 2 + ... + n = n(n+1)/2",
            "sum_squares": "2. Sum of First n Squares: 1² + 2² + ... + n² = n(n+1)(2n+1)/6",
            "powers_of_two": "3. Sum of Powers of Two: 1 + 2 + 4 + ... + 2ⁿ = 2ⁿ⁺¹ - 1",
        }

        chosen_id = st.selectbox("Select Theorem to Prove by Induction:", list(identities.keys()), format_func=lambda k: identities[k], key="ind_id")
        max_verify = st.slider("Computational Verification Limit (n):", min_value=5, max_value=25, value=10, key="ind_max")

        try:
            ind_data = verify_induction_identity(chosen_id, max_n=int(max_verify))

            st.markdown(f"### {ind_data['title']}")
            st.latex(ind_data["theorem_latex"])

            p1, p2, p3 = st.columns(3)
            with p1:
                st.markdown("#### Step 1: Base Case")
                st.markdown(f"Verify theorem for smallest integer $n = {ind_data['base_n']}$:")
                st.latex(rf"\text{{LHS}} = {ind_data['base_lhs']}, \quad \text{{RHS}} = {ind_data['base_rhs']}")
                st.success(f"✅ Base Case holds: $\\text{{LHS}} = \\text{{RHS}} = {ind_data['base_lhs']}$.")

            with p2:
                st.markdown("#### Step 2: Inductive Hypothesis")
                st.markdown(r"Assume $P(k)$ holds for an arbitrary integer $k \ge n_0$:")
                st.latex(ind_data["hypothesis_text"])

            with p3:
                st.markdown("#### Step 3: Inductive Step")
                st.markdown(r"Prove that $P(k) \implies P(k+1)$ holds algebraically.")
                st.success("✅ Inductive step algebraically verified.")

            with st.expander("🔎 View Full Algebraic Deduction of Inductive Step", expanded=True):
                for step in ind_data["step_proof"]:
                    st.latex(step)

            st.markdown("---")
            st.markdown("#### Computational Verification Table (Finite n)")
            df_ver = pd.DataFrame(ind_data["verification_table"])
            st.dataframe(df_ver, hide_index=True, width="stretch")

            st.warning(f"⚠️ **{ind_data['distinction_note']}**")

        except Exception as err:
            st.error(f"❌ Error in induction demonstration: {err}")

    # ==========================================================================
    # TAB 7: WELL ORDERING PRINCIPLE (WOP)
    # ==========================================================================
    with tab_wop:
        st.subheader("Well Ordering Principle (WOP) & Equivalence to Induction")
        st.latex(r"\forall S \subseteq \mathbb{Z}_{\ge 0},\; S \neq \emptyset \implies \exists!\, m \in S \text{ such that } \forall x \in S,\; m \le x")

        wop_presets = get_wop_library_presets()
        wop_choice = st.selectbox("Select Library Scenario or Custom Subset:", ["Custom Subset"] + list(wop_presets.keys()), key="wop_choice")

        if wop_choice != "Custom Subset":
            wop_cfg = wop_presets[wop_choice]
            default_sub = ", ".join(str(x) for x in wop_cfg["subset"])
            st.info(f"📚 **Library Context:** {wop_cfg['context']}")
        else:
            default_sub = "18, 5, 29, 5, 12, 9"

        sub_input = st.text_input("Non-negative integer subset S (comma-separated):", value=default_sub, key="wop_sub_input")

        try:
            tokens = [t.strip() for t in sub_input.split(",") if t.strip()]
            parsed_subset = [int(t) for t in tokens]
            wop_res = demonstrate_well_ordering_principle(parsed_subset, context_label=wop_choice)

            wc1, wc2, wc3 = st.columns(3)
            wc1.metric("Unique Elements |S|", wop_res["cardinality"])
            wc2.metric("Guaranteed Least Element min(S)", wop_res["least_element"])
            wc3.metric("Greatest Element max(S)", wop_res["greatest_element"])

            st.success(f"✅ **WOP Verified:** `{wop_res['least_element']}` is the unique minimum of $S = \\{{{', '.join(str(x) for x in wop_res['subset'])}\\}}$.")
            with st.expander("🔎 Formal WOP Deduction & Link to Mathematical Induction", expanded=True):
                for step in wop_res["proof_steps"]:
                    st.latex(step)
                st.info(f"🔗 **Equivalence to Induction:** {wop_res['induction_link']}")
                st.warning(f"⚠️ **{wop_res['non_example_note']}**")

        except Exception as err:
            st.error(f"❌ Well Ordering Error: {err}")
