"""
SmartLib AI - Unit 4: Recurrence Relations Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

from __future__ import annotations
import pandas as pd
import streamlit as st
import database as db
from modules.unit4_recurrence import (
    solve_first_order_recurrence,
    solve_second_order_recurrence,
    get_library_recurrence_presets,
    build_live_library_recurrence_scenarios,
    plot_recurrence_sequence,
)


def render_recurrence_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">📈 Unit 4: Recurrence Relations</div>
            <div class="gmu-subtitle">GM University • Discrete Structures for Computing (UE25CS2301)</div>
            <span class="gmu-tag">Complete Syllabus + Live DB Forecasting • UE25CS2301</span>
        </div>
    """,
        unsafe_allow_html=True,
    )

    tab_intro, tab_first, tab_second, tab_library = st.tabs(
        [
            "📘 Introduction & Principles",
            "⚡ First-Order Recurrence",
            "🔢 Second-Order Solver",
            "📚 Library Application Scenarios",
        ]
    )

    # ==========================================================================
    # TAB 1: INTRODUCTION & PRINCIPLES
    # ==========================================================================
    with tab_intro:
        st.subheader("Foundations of Recurrence Relations")
        st.markdown(
            r"""
            A **Recurrence Relation** for a sequence $\{a_n\}$ is an equation that expresses $a_n$
            in terms of one or more of the previous terms of the sequence:
            $$a_n = f(a_{n-1}, a_{n-2}, \dots, a_{n-k}, n)$$
            - **Order**: The difference between the highest and lowest subscript ($k$ terms backward).
            - **Linearity**: The terms $a_{n-i}$ appear only to the first power with constant or $n$-dependent coefficients.
            - **Homogeneity**: The relation contains no non-zero driver term independent of sequence values ($f(n) = 0$).
            - **Initial Conditions**: Boundary values (e.g., $a_0, a_1$) required to uniquely determine the sequence.
            """
        )

        st.markdown("---")
        st.subheader("Core Classification Matrix")
        class_data = [
            {
                "Type": "First-Order Homogeneous",
                "General Form": "a_n = c · a_{n-1}",
                "Closed-Form Solution": "a_n = a_0 · c^n",
                "Nature": "Geometric Progression",
            },
            {
                "Type": "First-Order Non-Homogeneous",
                "General Form": "a_n = c · a_{n-1} + d",
                "Closed-Form Solution": "a_n = c^n a_0 + d(c^n - 1)/(c - 1)",
                "Nature": "Compound Growth / Decay",
            },
            {
                "Type": "Second-Order Homogeneous (Distinct Real)",
                "General Form": "a_n = c_1 a_{n-1} + c_2 a_{n-2}",
                "Closed-Form Solution": "a_n = A r_1^n + B r_2^n",
                "Nature": "Dual-Root Exponential",
            },
            {
                "Type": "Second-Order Homogeneous (Repeated Root)",
                "General Form": "a_n = c_1 a_{n-1} + c_2 a_{n-2}",
                "Closed-Form Solution": "a_n = (A + B n) r^n",
                "Nature": "Polynomial-Weighted Exponential",
            },
            {
                "Type": "Second-Order Homogeneous (Complex Roots)",
                "General Form": "a_n = c_1 a_{n-1} + c_2 a_{n-2}",
                "Closed-Form Solution": "a_n = ρ^n [A cos(nθ) + B sin(nθ)]",
                "Nature": "Oscillatory Exponential",
            },
        ]
        st.dataframe(pd.DataFrame(class_data), hide_index=True, width="stretch")

    # ==========================================================================
    # TAB 2: FIRST-ORDER RECURRENCE SOLVER
    # ==========================================================================
    with tab_first:
        st.subheader("First-Order Linear Recurrence Solver")
        st.latex(r"a_n = c \cdot a_{n-1} + d, \quad \text{with initial condition } a_0")

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            in_c = st.number_input("Coefficient c:", value=1.05, step=0.05, key="fo_c")
        with c2:
            in_d = st.number_input("Driver term d (0 for homogeneous):", value=10.0, step=1.0, key="fo_d")
        with c3:
            in_a0 = st.number_input("Initial condition a₀:", value=100.0, step=10.0, key="fo_a0")
        with c4:
            in_n = st.slider("Number of terms to generate (N):", min_value=3, max_value=40, value=15, key="fo_n")

        try:
            res_fo = solve_first_order_recurrence(float(in_c), float(in_d), float(in_a0), num_terms=int(in_n))

            st.markdown(f"#### Classification: `{res_fo['solution_type']}`")
            st.latex(res_fo["closed_form_latex"])

            col_plot, col_table = st.columns([1.2, 0.8])
            with col_plot:
                fig_fo = plot_recurrence_sequence(
                    res_fo["terms"],
                    title=f"First-Order Trajectory (c={in_c}, d={in_d})",
                    y_label="Sequence Value a_n",
                )
                st.pyplot(fig_fo)

            with col_table:
                df_terms = pd.DataFrame({
                    "Step (n)": list(range(len(res_fo["terms"]))),
                    "Term a_n": res_fo["terms"],
                })
                st.dataframe(df_terms, hide_index=True, width="stretch")

            with st.expander("🔎 View Step-by-Step Analytical Derivation", expanded=True):
                for s in res_fo["steps"]:
                    st.latex(s)

        except Exception as err:
            st.error(f"❌ Calculation Error: {err}")

    # ==========================================================================
    # TAB 3: SECOND-ORDER RECURRENCE SOLVER
    # ==========================================================================
    with tab_second:
        st.subheader("Second-Order Linear Homogeneous Recurrence Solver")
        st.latex(r"a_n = c_1 \cdot a_{n-1} + c_2 \cdot a_{n-2}, \quad \text{with initial conditions } a_0, a_1")
        st.markdown(r"**Characteristic Equation:** $r^2 - c_1 r - c_2 = 0 \quad (\Delta = c_1^2 + 4c_2)$")

        so1, so2, so3, so4, so5 = st.columns(5)
        with so1:
            in_c1 = st.number_input("Coefficient c₁:", value=1.0, step=0.5, key="so_c1")
        with so2:
            in_c2 = st.number_input("Coefficient c₂:", value=1.0, step=0.5, key="so_c2")
        with so3:
            in_so_a0 = st.number_input("Condition a₀:", value=1.0, step=1.0, key="so_a0")
        with so4:
            in_so_a1 = st.number_input("Condition a₁:", value=1.0, step=1.0, key="so_a1")
        with so5:
            in_so_n = st.slider("Terms (N):", min_value=3, max_value=35, value=12, key="so_n")

        try:
            res_so = solve_second_order_recurrence(
                float(in_c1), float(in_c2), float(in_so_a0), float(in_so_a1), num_terms=int(in_so_n)
            )

            m1, m2, m3 = st.columns(3)
            with m1:
                st.metric("Discriminant (Δ)", f"{res_so['discriminant']}")
            with m2:
                st.metric("Root Classification", res_so["root_case"].split(":")[1].strip())
            with m3:
                st.metric("Sequence Horizon", f"N = {res_so['num_terms']} terms")

            st.markdown(f"#### Closed-Form Analytical Solution:")
            st.latex(res_so["closed_form_latex"])

            col_so_plot, col_so_table = st.columns([1.2, 0.8])
            with col_so_plot:
                fig_so = plot_recurrence_sequence(
                    res_so["terms"],
                    title=f"Second-Order Trajectory (c1={in_c1}, c2={in_c2})",
                    y_label="Sequence Value a_n",
                )
                st.pyplot(fig_so)

            with col_so_table:
                df_so_terms = pd.DataFrame({
                    "Step (n)": list(range(len(res_so["terms"]))),
                    "Term a_n": res_so["terms"],
                })
                st.dataframe(df_so_terms, hide_index=True, width="stretch")

            with st.expander("🔎 View Characteristic Equation & Algebraic Steps", expanded=True):
                for s in res_so["steps"]:
                    st.latex(s)

        except Exception as err:
            st.error(f"❌ Calculation Error: {err}")

    # ==========================================================================
    # TAB 4: LIBRARY APPLICATION SCENARIOS
    # ==========================================================================
    with tab_library:
        st.subheader("Practical Library Systems Modeling with Recurrences")
        st.markdown(
            """
            Recurrence equations forecast collection maintenance, borrowing volume trends,
            and reservation queues—either from **live SQLite library records** or preset academic models:
            """
        )

        source_mode = st.radio(
            "Scenario Data Source:",
            ["Live SmartLib Database Snapshot", "Standard Curriculum Presets"],
            horizontal=True,
            key="rec_source_mode",
        )

        if source_mode == "Live SmartLib Database Snapshot":
            live_stats = db.get_dashboard_stats()
            lm1, lm2, lm3, lm4 = st.columns(4)
            lm1.metric("Live Total Copies", live_stats["total_copies"])
            lm2.metric("Live Available Copies", live_stats["available_copies"])
            lm3.metric("Live Active Loans", live_stats["active_loans"])
            lm4.metric("Live Active Reservations", live_stats["active_reservations"])

            lc1, lc2, lc3 = st.columns(3)
            with lc1:
                weed_rate = st.slider("Periodic Weeding / Loss Rate:", 0.0, 0.30, 0.05, 0.01, key="live_weed")
            with lc2:
                acq_rate = st.number_input("New Copies Acquired / Period:", min_value=0.0, max_value=100.0, value=12.0, step=1.0, key="live_acq")
            with lc3:
                res_inflow = st.number_input("New Holds / Period:", min_value=0.0, max_value=50.0, value=2.0, step=1.0, key="live_res_in")

            presets = build_live_library_recurrence_scenarios(
                live_stats,
                weeding_rate=float(weed_rate),
                new_acquisitions_per_period=float(acq_rate),
                new_reservations_per_period=float(res_inflow),
            )
            choice = st.selectbox("Select Live Workflow Forecast:", list(presets.keys()), key="live_rec_choice")
            p_data = presets[choice]
            st.caption(f"🗄️ **Database Anchor:** `{p_data['source_metric']}`")
        else:
            presets = get_library_recurrence_presets()
            choice = st.selectbox("Select Library Operations Scenario:", list(presets.keys()), key="lib_rec_choice")
            p_data = presets[choice]

        st.info(f"💡 **Scenario Context**: {p_data['description']}")

        if p_data["order"] == 1:
            res = solve_first_order_recurrence(p_data["c"], p_data["d"], p_data["a0"], num_terms=15)
        else:
            res = solve_second_order_recurrence(p_data["c1"], p_data["c2"], p_data["a0"], p_data["a1"], num_terms=15)

        st.latex(res["closed_form_latex"])

        p_col1, p_col2 = st.columns([1.3, 0.7])
        with p_col1:
            fig_p = plot_recurrence_sequence(res["terms"], title=choice, y_label=p_data["label_y"])
            st.pyplot(fig_p)
        with p_col2:
            st.dataframe(pd.DataFrame({
                "Period (n)": list(range(len(res["terms"]))),
                p_data["label_y"]: res["terms"],
            }), hide_index=True, width="stretch")


if __name__ == "__main__":
    render_recurrence_page()

