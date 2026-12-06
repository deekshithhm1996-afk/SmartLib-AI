"""
SmartLib AI - Mathematics Laboratory
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL

Unit 1: Mathematical Logic & Interactive Formal Reasoner
Roadmap for Units 2-6.
"""

from __future__ import annotations
import streamlit as st
import pandas as pd
import sympy as sp
from modules.unit1_logic import (
    LogicRuleEngine,
    generate_truth_table_from_vars,
    get_preset_library_propositions,
    get_inference_rule_catalog,
    demonstrate_inference_rule,
    verify_argument_validity,
)
import database as db


def render_mathematics_lab_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">🧮 Discrete Structures Mathematics Lab</div>
            <div class="gmu-subtitle">GM University • Practical Application of Discrete Mathematics to Computing Systems</div>
            <span class="gmu-tag">Unit 1: Mathematical Logic & Inference • UE25CS2301</span>
        </div>
    """,
        unsafe_allow_html=True,
    )

    tab_u1, tab_u2_6 = st.tabs(
        [
            "🔬 Unit 1: Mathematical Logic & Truth Tables",
            "🗺️ Units 2–6 Curriculum Roadmap",
        ]
    )

    # ==========================================================================
    # UNIT 1: MATHEMATICAL LOGIC
    # ==========================================================================
    with tab_u1:
        st.subheader("Unit 1: Propositional Logic & Gatekeeper Reasoner")
        st.markdown(
            """
            In computing systems and smart library architecture, every security, access-control, and authorization
            decision is fundamentally a **propositional logic expression**.
            """
        )

        sub_tab1, sub_tab2, sub_tab3, sub_tab4 = st.tabs(
            [
                "📊 Interactive Truth Table Generator",
                "📚 Library Proposition Catalog",
                "⚖️ De Morgan & Equivalence Verifier",
                "🧠 Rules of Inference (Modus Ponens & Tollens)",
            ]
        )

        # ----------------------------------------------------------------------
        # SUB-TAB 1: TRUTH TABLE GENERATOR
        # ----------------------------------------------------------------------
        with sub_tab1:
            st.markdown("#### Dynamic Propositional Truth Table Engine")
            st.markdown(
                "Generate rigorous truth tables for standard library rules or custom logical formulas."
            )

            presets = get_preset_library_propositions()
            preset_choice = st.selectbox(
                "Select a Preset Rule or Choose 'Custom Formula':",
                ["Custom Formula"] + list(presets.keys()),
            )

            if preset_choice != "Custom Formula":
                preset_data = presets[preset_choice]
                default_vars = ", ".join(preset_data["vars"])
                default_expr = preset_data["expr"]
                st.latex(preset_data["latex"])
                st.info(f"💡 {preset_data['description']}")
            else:
                default_vars = "P, Q, R"
                default_expr = "(P & Q) >> R"

            col_in1, col_in2 = st.columns([1, 2])
            with col_in1:
                vars_input = st.text_input(
                    "Propositional Variables (comma-separated):",
                    value=default_vars,
                    help="e.g. P, Q, R, S",
                )
            with col_in2:
                expr_input = st.text_input(
                    "Logical Formula:",
                    value=default_expr,
                    help="Operators: & (AND), | (OR), ~ (NOT), >> (IMPLIES), == (EQUIVALENT), ^ (XOR)",
                )

            st.caption(
                "**Supported Syntax:** `&` (AND), `|` (OR), `~` (NOT), `>>` or `=>` (IMPLIES), `==` or `<=>` (EQUIVALENT), `^` (XOR)."
            )

            if st.button("Generate Truth Table", type="primary"):
                try:
                    var_list = [
                        v.strip() for v in vars_input.split(",") if v.strip()
                    ]
                    if not var_list:
                        st.error(
                            "Please enter at least one variable (e.g. P, Q)."
                        )
                    else:
                        df_table, meta = generate_truth_table_from_vars(
                            var_list, expr_input
                        )

                        # Classification banner
                        cl_text = meta["classification"]
                        if "Tautology" in cl_text:
                            st.success(f"📘 **Expression Classification**: {cl_text}")
                        elif "Contradiction" in cl_text:
                            st.error(f"📕 **Expression Classification**: {cl_text}")
                        else:
                            st.info(f"📙 **Expression Classification**: {cl_text}")

                        # Normal forms
                        n_col1, n_col2 = st.columns(2)
                        with n_col1:
                            st.markdown(
                                f"**Conjunctive Normal Form (CNF):**"
                            )
                            st.code(meta["cnf"], language="text")
                        with n_col2:
                            st.markdown(
                                f"**Disjunctive Normal Form (DNF):**"
                            )
                            st.code(meta["dnf"], language="text")

                        st.markdown(
                            f"**Truth Table Rows:** `{meta['total_rows']}` total assignments | `{meta['satisfying_rows']}` satisfying (TRUE) models."
                        )

                        # Render styled dataframe
                        def highlight_truth(val):
                            if val == "T":
                                return "background-color: #DCFCE7; color: #166534; font-weight: bold;"
                            elif val == "F":
                                return "background-color: #FEE2E2; color: #991B1B; font-weight: bold;"
                            return ""

                        styled_df = df_table.style.map(highlight_truth)
                        st.dataframe(
                            styled_df, hide_index=True, width="stretch"
                        )

                except Exception as err:
                    st.error(f"❌ Syntax or Parsing Error: {err}")
                    st.info(
                        "Example valid formulas: `(P & Q) >> R`, `~P | Q`, `(P & ~Q) == False`"
                    )

        # ----------------------------------------------------------------------
        # SUB-TAB 2: LIBRARY PROPOSITION CATALOG
        # ----------------------------------------------------------------------
        with sub_tab2:
            st.markdown("#### Library Access Control Proposition Definitions")
            st.markdown(
                "Each operation in SmartLib AI is formalized as atomic and composite propositions:"
            )

            p_data = [
                {
                    "Symbol": "P",
                    "Mathematical Meaning": "Student Status is Active in University Registry",
                    "Domain": "P ∈ {True, False}",
                    "Predicate": "status == 'Active'",
                },
                {
                    "Symbol": "Q",
                    "Mathematical Meaning": "Outstanding Library Fine is Cleared",
                    "Domain": "Q ∈ {True, False}",
                    "Predicate": "fine_amount ≤ 0.00",
                },
                {
                    "Symbol": "R",
                    "Mathematical Meaning": "Borrowing Quota Capacity Available",
                    "Domain": "R ∈ {True, False}",
                    "Predicate": "active_loans < max_allowed",
                },
                {
                    "Symbol": "S",
                    "Mathematical Meaning": "Physical Book Copy In Stock",
                    "Domain": "S ∈ {True, False}",
                    "Predicate": "available_copies > 0",
                },
                {
                    "Symbol": "T",
                    "Mathematical Meaning": "No Overdue Books Currently Held",
                    "Domain": "T ∈ {True, False}",
                    "Predicate": "overdue_loans == 0",
                },
                {
                    "Symbol": "U",
                    "Mathematical Meaning": "Book Not Already Borrowed by this Student",
                    "Domain": "U ∈ {True, False}",
                    "Predicate": "already_borrowed == False",
                },
            ]
            st.dataframe(pd.DataFrame(p_data), hide_index=True, width="stretch")

            st.markdown("---")
            st.markdown("#### Composite Library Formulas")
            st.markdown("**1. Standard Book Issue Rule:**")
            st.latex(r"E_{\text{issue}} = P \land Q \land R \land S \land T \land U")
            st.markdown(
                "A student is authorized to borrow a book *if and only if* all six conditions are satisfied."
            )

            st.markdown("**2. Reservation Rule (When Out of Stock):**")
            st.latex(r"E_{\text{reserve}} = P \land Q \land T \land (\neg S) \land V \land U")
            st.markdown(
                "Reservation is permitted only when active, zero fine, and the book is currently out of stock ($\neg S$)."
            )

            st.markdown("**3. Fine Penalty Implication:**")
            st.latex(r"(\neg Q) \implies \text{Restricted}")

        # ----------------------------------------------------------------------
        # SUB-TAB 3: DE MORGAN & EQUIVALENCE VERIFIER
        # ----------------------------------------------------------------------
        with sub_tab3:
            st.markdown("#### Formal Equivalence & De Morgan's Law Verification")
            st.markdown(
                """
                In Discrete Structures, **De Morgan's Laws** describe how negation distributes over conjunction and disjunction:
                """
            )
            st.latex(r"\neg (A \land B) \equiv \neg A \lor \neg B")
            st.latex(r"\neg (A \lor B) \equiv \neg A \land \neg B")

            st.markdown("##### Practical Library Interpretation:")
            st.info(
                r"""
                If **Issue Eligibility** is $E = P \land Q \land R \land S$, then by De Morgan's Law:
                $$\neg E \equiv \neg P \lor \neg Q \lor \neg R \lor \neg S$$
                **Insight**: A checkout is rejected if the student is **Inactive** OR **Has a Fine** OR **Exceeds Quota** OR **Book is Out of Stock**.
                """
            )

            st.markdown("##### Contrapositive Verification:")
            st.latex(r"(P \implies Q) \equiv (\neg Q \implies \neg P)")
            st.markdown(
                r"If *'Borrowing implies fines are zero'* ($B \implies Q$), then its logically equivalent contrapositive is *'If fines are not zero, borrowing is forbidden'* ($\neg Q \implies \neg B$)."
            )

        # ----------------------------------------------------------------------
        # SUB-TAB 4: RULES OF INFERENCE
        # ----------------------------------------------------------------------
        with sub_tab4:
            st.markdown("#### Formal Rules of Inference & Argument Validity Studio")
            st.markdown(
                "Verify valid deductive rules (**Modus Ponens**, **Modus Tollens**, **Hypothetical Syllogism**, **Disjunctive Syllogism**, **Resolution**) "
                "or test custom premise/conclusion arguments for formal fallacies."
            )

            inf_catalog = get_inference_rule_catalog()
            inf_choice = st.selectbox(
                "Select Inference Rule or Fallacy:",
                list(inf_catalog.keys()),
                key="inf_rule_select",
            )
            inf_cfg = inf_catalog[inf_choice]

            st.latex(inf_cfg["rule_latex"])
            st.latex(rf"\text{{Associated Conditional: }} {inf_cfg['tautology_latex']}")
            st.info(f"📚 **Library Context:** {inf_cfg['library_context']}")

            st.markdown("##### Interactive Truth Assignment Test")
            assign_cols = st.columns(len(inf_cfg["vars"]))
            user_assign = {}
            for idx, v_name in enumerate(inf_cfg["vars"]):
                with assign_cols[idx]:
                    default_t = False if ("Tollens" in inf_choice and v_name == "Q") else True
                    user_assign[v_name] = st.checkbox(f"{v_name} = True", value=default_t, key=f"inf_chk_{v_name}")

            inf_res = demonstrate_inference_rule(inf_choice, user_assign)
            if inf_res["is_valid"]:
                st.success(f"✅ **{inf_res['explanation']}**")
            else:
                st.error(f"❌ **{inf_res['explanation']}**")

            eval_cols = st.columns(2)
            with eval_cols[0]:
                st.markdown("**Concrete Premise Evaluation:**")
                for pe in inf_res["premise_evaluations"]:
                    st.write(f"- `{pe['formula']}` ➔ **{'True' if pe['value'] else 'False'}**")
            with eval_cols[1]:
                st.markdown("**Concrete Conclusion Evaluation:**")
                st.write(f"- `{inf_res['conclusion']}` ➔ **{'True' if inf_res['conclusion_value'] else 'False'}**")

            with st.expander("📋 View Full Validity Truth Table (Critical Rows)", expanded=False):
                st.dataframe(inf_res["truth_table"], hide_index=True, width="stretch")

            st.markdown("---")
            st.markdown("##### Custom Argument Validity Checker")
            c_arg1, c_arg2, c_arg3 = st.columns([1, 1.5, 1])
            with c_arg1:
                cust_vars = st.text_input("Variables:", value="P, Q", key="inf_cust_vars")
            with c_arg2:
                cust_premises = st.text_input("Premises (semicolon `;` separated):", value="P >> Q; P", key="inf_cust_prem")
            with c_arg3:
                cust_conc = st.text_input("Conclusion:", value="Q", key="inf_cust_conc")

            try:
                v_list = [v.strip() for v in cust_vars.split(",") if v.strip()]
                p_list = [p.strip() for p in cust_premises.split(";") if p.strip()]
                cust_res = verify_argument_validity(p_list, cust_conc, v_list)
                if cust_res["is_valid"]:
                    st.success(f"✅ {cust_res['explanation']}")
                else:
                    st.warning(f"⚠️ {cust_res['explanation']}")
            except Exception as err:
                st.error(f"❌ Argument Error: {err}")

    # ==========================================================================
    # UNITS 2-6 CURRICULUM ROADMAP
    # ==========================================================================
    with tab_u2_6:
        st.subheader("Discrete Structures for Computing - Complete PBL Units")
        st.markdown(
            """
            This laboratory covers the complete GM University Discrete Structures curriculum across all 6 active modules:
            """
        )

        curriculum = [
            {
                "Unit": "Unit 1: Mathematical Logic",
                "Status": "✅ Active & Verified",
                "Core Mathematical Concepts": "Propositions, Connectives, Truth Tables, CNF/DNF, De Morgan's Laws, Rules of Inference (Modus Ponens/Tollens).",
                "Real Library Application": "Eligibility gatekeeper, reservation rules, deductive access-control audit.",
            },
            {
                "Unit": "Unit 2: Counting & Combinatorics",
                "Status": "✅ Active & Verified",
                "Core Mathematical Concepts": "Permutations P(n, r), Combinations C(n, r), Binomial theorem, Pigeonhole principle, Induction, Well Ordering Principle.",
                "Real Library Application": "Book selection bundles, shelf combinatorics, minimum queue/copy guarantees.",
            },
            {
                "Unit": "Unit 3: Relations & Functions",
                "Status": "✅ Active & Verified",
                "Core Mathematical Concepts": "Binary relations, Matrices, Equivalence classes, Posets, Hasse diagrams, Injective/Surjective/Bijective, Composition & Inverses.",
                "Real Library Application": "Student-Book matrices, prerequisite posets, bijective seat-ID inversion & pipelines.",
            },
            {
                "Unit": "Unit 4: Recurrence Relations",
                "Status": "✅ Active & Verified",
                "Core Mathematical Concepts": "First- and second-order linear recurrences, Initial conditions, Characteristic roots.",
                "Real Library Application": "Live SQLite inventory decay, loan growth & reservation queue forecasting.",
            },
            {
                "Unit": "Unit 5: Graph Theory",
                "Status": "✅ Active & Verified",
                "Core Mathematical Concepts": "Graphs (NetworkX), BFS/DFS, Dijkstra, MST, Bridges, Articulation Points, Blocks, Block & Cut-Point Graphs, Huffman coding.",
                "Real Library Application": "Library rack navigation, fault-tolerant zones (blocks/cut-points), ISBN compression.",
            },
            {
                "Unit": "Unit 6: AI & Mathematical Optimization",
                "Status": "✅ Active & Verified",
                "Core Mathematical Concepts": "Vector spaces, Cosine similarity, Gradients & Hessians, Convexity analysis, Lagrange multipliers, Gradient descent.",
                "Real Library Application": "Book recommendation vectors, budget allocation, verified convex loss tuning.",
            },
        ]
        st.dataframe(pd.DataFrame(curriculum), hide_index=True, width="stretch")
