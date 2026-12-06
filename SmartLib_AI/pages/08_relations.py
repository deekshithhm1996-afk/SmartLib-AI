"""
SmartLib AI - Unit 3: Relations & Functions Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

from __future__ import annotations
import pandas as pd
import streamlit as st
import database as db
from modules.unit3_relations import (
    compute_cartesian_product,
    generate_relation_matrix,
    analyze_relation_properties,
    compute_equivalence_classes,
    analyze_partial_order,
    generate_hasse_diagram_edges,
    draw_hasse_diagram,
    analyze_function_properties,
    draw_bipartite_function_mapping,
    compute_inverse_function,
    compose_functions,
    draw_function_composition,
)


def render_relations_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">🔗 Unit 3: Relations & Functions</div>
            <div class="gmu-subtitle">GM University • Discrete Structures for Computing (UE25CS2301)</div>
            <span class="gmu-tag">Complete Syllabus Edition • UE25CS2301</span>
        </div>
    """,
        unsafe_allow_html=True,
    )

    tab_cartesian, tab_props, tab_equiv, tab_hasse, tab_func = st.tabs(
        [
            "📦 Cartesian Products & Matrices",
            "⚖️ Relation Properties",
            "🧩 Equivalence Classes",
            "🪜 Posets & Hasse Diagrams",
            "🎯 Functions & Mappings",
        ]
    )

    # ==========================================================================
    # TAB 1: CARTESIAN PRODUCTS & RELATION MATRIX
    # ==========================================================================
    with tab_cartesian:
        st.subheader("Sets, Cartesian Products & Relation Matrices")
        st.markdown(
            """
            In database engineering, relational algebra and schema joins are grounded in the **Cartesian Product**:
            """
        )
        st.latex(r"A \times B = \{(a, b) \mid a \in A \land b \in B\}, \quad |A \times B| = |A| \cdot |B|")

        cp_col1, cp_col2 = st.columns(2)
        with cp_col1:
            set_a_str = st.text_input("Set A Elements (comma-separated):", value="CS, Math, AI", key="cp_a")
        with cp_col2:
            set_b_str = st.text_input("Set B Elements (comma-separated):", value="Sem1, Sem2, Sem3", key="cp_b")

        set_a = [x.strip() for x in set_a_str.split(",") if x.strip()]
        set_b = [y.strip() for y in set_b_str.split(",") if y.strip()]

        if set_a and set_b:
            cp_res = compute_cartesian_product(set_a, set_b)
            st.success(f"**Cardinality**: $|A \\times B| = {cp_res['cardinality_a']} \\times {cp_res['cardinality_b']} = {cp_res['cardinality']}$ ordered pairs.")

            with st.expander("Show Generated Ordered Pairs in A × B", expanded=True):
                pairs_str = ", ".join(f"({a}, {b})" for a, b in cp_res["product_pairs"])
                st.code(f"A × B = {{{pairs_str}}}", language="text")

        st.markdown("---")
        st.subheader("Binary Relation Matrix (M_R) Generator")
        st.markdown(
            r"""
            A binary relation $R \subseteq A \times A$ can be represented as a 0-1 Boolean matrix $M_R = [m_{ij}]$,
            where $m_{ij} = 1$ if $(a_i, a_j) \in R$, and $0$ otherwise.
            """
        )

        rm_elems_str = st.text_input("Set Elements for Matrix (A):", value="1, 2, 3, 4", key="rm_elems")
        rm_pairs_str = st.text_area(
            "Relation Pairs R (format: a,b on each line or comma-separated pairs (a,b)):",
            value="(1,1), (1,2), (2,3), (3,4), (4,4)",
            key="rm_pairs",
            help="e.g. (1,1), (1,2), (2,2)",
        )

        # Parse pairs
        elems = [x.strip() for x in rm_elems_str.split(",") if x.strip()]
        raw_pairs = rm_pairs_str.replace("(", "").replace(")", "").split(",")
        pairs = []
        clean_tokens = [t.strip() for t in raw_pairs if t.strip()]
        for i in range(0, len(clean_tokens) - 1, 2):
            pairs.append((clean_tokens[i], clean_tokens[i+1]))

        if elems:
            try:
                _, df_mat = generate_relation_matrix(elems, pairs)
                st.markdown("#### Boolean Relation Matrix $M_R$:")
                st.dataframe(df_mat, width="stretch")
            except ValueError as err:
                st.error(f"❌ Relation Error: {err}")

    # ==========================================================================
    # TAB 2: RELATION PROPERTIES VERIFIER
    # ==========================================================================
    with tab_props:
        st.subheader("Formal Relation Properties Verifier on Set A")
        st.markdown("Test any finite relation for all five core discrete mathematical properties:")

        presets_props = {
            "Divisibility Relation on {1, 2, 3, 6} (Partial Order)": {
                "elems": "1, 2, 3, 6",
                "pairs": "(1,1), (2,2), (3,3), (6,6), (1,2), (1,3), (1,6), (2,6), (3,6)",
            },
            "Library Category Equivalence (Partitions into Groups)": {
                "elems": "Book1, Book2, Book3, Book4",
                "pairs": "(Book1, Book1), (Book2, Book2), (Book3, Book3), (Book4, Book4), (Book1, Book2), (Book2, Book1), (Book3, Book4), (Book4, Book3)",
            },
            "Strict Shelf Ordering (Irreflexive, Antisymmetric, Transitive)": {
                "elems": "RackA, RackB, RackC",
                "pairs": "(RackA, RackB), (RackB, RackC), (RackA, RackC)",
            },
            "Custom Relation": {
                "elems": "a, b, c",
                "pairs": "(a, a), (b, b), (a, b)",
            },
        }

        prop_choice = st.selectbox("Select Preset or Custom Relation:", list(presets_props.keys()), key="prop_choice")
        p_cfg = presets_props[prop_choice]

        p_col1, p_col2 = st.columns([1, 2])
        with p_col1:
            u_elems_str = st.text_input("Set A Elements:", value=p_cfg["elems"], key="u_elems")
        with p_col2:
            u_pairs_str = st.text_input("Relation Pairs R:", value=p_cfg["pairs"], key="u_pairs")

        u_elems = [x.strip() for x in u_elems_str.split(",") if x.strip()]
        u_raw = u_pairs_str.replace("(", "").replace(")", "").split(",")
        u_tokens = [t.strip() for t in u_raw if t.strip()]
        u_pairs = [(u_tokens[i], u_tokens[i+1]) for i in range(0, len(u_tokens) - 1, 2)]

        if u_elems:
            try:
                analysis = analyze_relation_properties(u_elems, u_pairs)

                st.markdown("### Property Evaluation Diagnostic Cards")
                prop_cols = st.columns(3)

                # Reflexive
                with prop_cols[0]:
                    is_t = analysis["is_reflexive"]
                    color = "#10B981" if is_t else "#EF4444"
                    st.markdown(
                        f"""
                        <div style="border-left: 4px solid {color}; padding: 10px; background: #FFFFFF; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); margin-bottom: 10px;">
                            <span style="font-weight: 700; color: #1E3A8A;">1. Reflexive</span> &nbsp;
                            <span style="font-weight: 800; color: {color};">{'✅ TRUE' if is_t else '❌ FALSE'}</span>
                            <div style="font-size: 0.8rem; color: #475569; margin-top: 4px;">{analysis['reflexive_desc']}</div>
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

                # Irreflexive
                with prop_cols[1]:
                    is_t = analysis["is_irreflexive"]
                    color = "#10B981" if is_t else "#EF4444"
                    st.markdown(
                        f"""
                        <div style="border-left: 4px solid {color}; padding: 10px; background: #FFFFFF; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); margin-bottom: 10px;">
                            <span style="font-weight: 700; color: #1E3A8A;">2. Irreflexive</span> &nbsp;
                            <span style="font-weight: 800; color: {color};">{'✅ TRUE' if is_t else '❌ FALSE'}</span>
                            <div style="font-size: 0.8rem; color: #475569; margin-top: 4px;">{analysis['irreflexive_desc']}</div>
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

                # Symmetric
                with prop_cols[2]:
                    is_t = analysis["is_symmetric"]
                    color = "#10B981" if is_t else "#EF4444"
                    st.markdown(
                        f"""
                        <div style="border-left: 4px solid {color}; padding: 10px; background: #FFFFFF; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); margin-bottom: 10px;">
                            <span style="font-weight: 700; color: #1E3A8A;">3. Symmetric</span> &nbsp;
                            <span style="font-weight: 800; color: {color};">{'✅ TRUE' if is_t else '❌ FALSE'}</span>
                            <div style="font-size: 0.8rem; color: #475569; margin-top: 4px;">{analysis['symmetric_desc']}</div>
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

                prop_cols2 = st.columns(2)
                # Antisymmetric
                with prop_cols2[0]:
                    is_t = analysis["is_antisymmetric"]
                    color = "#10B981" if is_t else "#EF4444"
                    st.markdown(
                        f"""
                        <div style="border-left: 4px solid {color}; padding: 10px; background: #FFFFFF; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); margin-bottom: 10px;">
                            <span style="font-weight: 700; color: #1E3A8A;">4. Antisymmetric</span> &nbsp;
                            <span style="font-weight: 800; color: {color};">{'✅ TRUE' if is_t else '❌ FALSE'}</span>
                            <div style="font-size: 0.8rem; color: #475569; margin-top: 4px;">{analysis['antisymmetric_desc']}</div>
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

                # Transitive
                with prop_cols2[1]:
                    is_t = analysis["is_transitive"]
                    color = "#10B981" if is_t else "#EF4444"
                    st.markdown(
                        f"""
                        <div style="border-left: 4px solid {color}; padding: 10px; background: #FFFFFF; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); margin-bottom: 10px;">
                            <span style="font-weight: 700; color: #1E3A8A;">5. Transitive</span> &nbsp;
                            <span style="font-weight: 800; color: {color};">{'✅ TRUE' if is_t else '❌ FALSE'}</span>
                            <div style="font-size: 0.8rem; color: #475569; margin-top: 4px;">{analysis['transitive_desc']}</div>
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

                st.markdown("---")
                st.markdown("#### High-Level Mathematical Classification")
                status_e = "✅ YES" if analysis["is_equivalence"] else "❌ NO"
                status_p = "✅ YES" if analysis["is_partial_order"] else "❌ NO"
                st.info(f"🏆 **Equivalence Relation (Reflexive + Symmetric + Transitive)**: **{status_e}** | 🪜 **Partial Order (Reflexive + Antisymmetric + Transitive)**: **{status_p}**")
            except ValueError as err:
                st.error(f"❌ Relation Error: {err}")

    # ==========================================================================
    # TAB 3: EQUIVALENCE RELATIONS & EQUIVALENCE CLASSES
    # ==========================================================================
    with tab_equiv:
        st.subheader("Equivalence Relations & Fundamental Partition Theorem")
        st.markdown(
            """
            A relation $R$ on set $A$ is an **Equivalence Relation** if and only if it is:
            1. **Reflexive**: $\\forall x \\in A, (x, x) \\in R$
            2. **Symmetric**: $\\forall x, y \\in A, (x, y) \\in R \\implies (y, x) \\in R$
            3. **Transitive**: $\\forall x, y, z \\in A, ((x, y) \\in R \\land (y, z) \\in R) \\implies (x, z) \\in R$

            **Equivalence Class of $a$**: $[a] = \\{x \\in A \\mid (a, x) \\in R\\}$.
            **Fundamental Theorem**: The equivalence classes form a disjoint partition of set $A$.
            """
        )

        st.info("📚 **Library Example**: Partitioning books into equivalence classes based on having the same Subject Category.")

        eq_elems_str = st.text_input("Set of Books / Elements:", value="CS1, CS2, Math1, Math2, AI1", key="eq_elems")
        eq_pairs_str = st.text_area(
            "Equivalence Relation Pairs (Books related iff same category):",
            value="(CS1, CS1), (CS2, CS2), (Math1, Math1), (Math2, Math2), (AI1, AI1), (CS1, CS2), (CS2, CS1), (Math1, Math2), (Math2, Math1)",
            key="eq_pairs",
        )

        eq_elems = [x.strip() for x in eq_elems_str.split(",") if x.strip()]
        raw_eq = eq_pairs_str.replace("(", "").replace(")", "").split(",")
        eq_tokens = [t.strip() for t in raw_eq if t.strip()]
        eq_pairs = [(eq_tokens[i], eq_tokens[i+1]) for i in range(0, len(eq_tokens) - 1, 2)]

        if eq_elems:
            try:
                eq_res = compute_equivalence_classes(eq_elems, eq_pairs)
                if eq_res["is_equivalence"]:
                    st.success(f"🎉 **{eq_res['explanation']}**")
                    st.markdown("#### Distinct Equivalence Classes (Partition):")
                    for idx, cls in enumerate(eq_res["partition"], 1):
                        st.write(f"- **Class {idx}** $[{cls[0]}]$ = `{{{', '.join(cls)}}}`")
                else:
                    st.error(f"❌ **{eq_res['explanation']}**")
            except ValueError as err:
                st.error(f"❌ Relation Error: {err}")

    # ==========================================================================
    # TAB 4: PARTIAL ORDERS & HASSE DIAGRAMS
    # ==========================================================================
    with tab_hasse:
        st.subheader("Partial Orders (Posets) & Hasse Diagram Visualizer")
        st.markdown(
            r"""
            A **Partially Ordered Set (Poset)** $(A, \le)$ satisfies:
            1. **Reflexivity**, 2. **Antisymmetry**, 3. **Transitivity**.

            **Hasse Diagram Construction**:
            1. Drop all self-loops (reflexivity is implied).
            2. Drop all redundant transitive shortcuts (if $x \le y$ and $y \le z$, omit edge $(x, z)$).
            3. Draw covering edges upwards without arrows.
            """
        )

        poset_presets = {
            "Divisibility Poset: Divisors of 12 {1, 2, 3, 4, 6, 12}": {
                "elems": "1, 2, 3, 4, 6, 12",
                "pairs": "(1,1), (2,2), (3,3), (4,4), (6,6), (12,12), (1,2), (1,3), (1,4), (1,6), (1,12), (2,4), (2,6), (2,12), (3,6), (3,12), (4,12), (6,12)",
                "title": "Hasse Diagram: Divisors of 12 Poset",
            },
            "Library Permission Hierarchy (Guest ≤ Student ≤ Faculty ≤ Admin)": {
                "elems": "Guest, Student, Faculty, Admin",
                "pairs": "(Guest, Guest), (Student, Student), (Faculty, Faculty), (Admin, Admin), (Guest, Student), (Student, Faculty), (Faculty, Admin), (Guest, Faculty), (Guest, Admin), (Student, Admin)",
                "title": "Hasse Diagram: Library Authorization Hierarchy",
            },
            "Subject Prerequisite Chain (Math ≤ DiscreteMath ≤ Algorithms)": {
                "elems": "Math, DiscreteMath, Algorithms",
                "pairs": "(Math, Math), (DiscreteMath, DiscreteMath), (Algorithms, Algorithms), (Math, DiscreteMath), (DiscreteMath, Algorithms), (Math, Algorithms)",
                "title": "Hasse Diagram: Course Prerequisite Poset",
            },
        }

        h_choice = st.selectbox("Select Poset Scenario:", list(poset_presets.keys()), key="h_choice")
        h_cfg = poset_presets[h_choice]

        h_col1, h_col2 = st.columns([1, 2])
        with h_col1:
            h_elems_str = st.text_input("Poset Elements:", value=h_cfg["elems"], key="h_elems")
        with h_col2:
            h_pairs_str = st.text_area("Poset Pairs:", value=h_cfg["pairs"], key="h_pairs")

        h_elems = [x.strip() for x in h_elems_str.split(",") if x.strip()]
        h_raw = h_pairs_str.replace("(", "").replace(")", "").split(",")
        h_tokens = [t.strip() for t in h_raw if t.strip()]
        h_pairs = [(h_tokens[i], h_tokens[i+1]) for i in range(0, len(h_tokens) - 1, 2)]

        if h_elems:
            try:
                hasse_data = generate_hasse_diagram_edges(h_elems, h_pairs)
                po_info = hasse_data["po_data"]

                st.success("✅ Relation is a VALID PARTIAL ORDER (Poset).")

                m_c1, m_c2, m_c3, m_c4 = st.columns(4)
                with m_c1:
                    st.metric("Total Relations (R)", hasse_data["all_edges_count"])
                with m_c2:
                    st.metric("Hasse Covering Edges", hasse_data["hasse_edges_count"])
                with m_c3:
                    st.metric("Least Element (Min)", str(po_info["least_element"]))
                with m_c4:
                    st.metric("Greatest Element (Max)", str(po_info["greatest_element"]))

                # Draw Hasse Diagram
                fig = draw_hasse_diagram(hasse_data["elements"], hasse_data["hasse_edges"], title=h_cfg["title"])
                st.pyplot(fig)

                with st.expander("Show Comparable vs. Incomparable Pairs", expanded=False):
                    st.markdown("**Comparable Pairs (x ≤ y or y ≤ x):**")
                    st.write(", ".join(f"{c[0]} and {c[1]} ({c[2]})" for c in po_info["comparable_pairs"]))
                    if po_info["incomparable_pairs"]:
                        st.markdown("**Incomparable Pairs (neither relates to other):**")
                        st.write(", ".join(f"{{{p[0]}, {p[1]}}}" for p in po_info["incomparable_pairs"]))
                    else:
                        st.write("All pairs are comparable (This is a **Totally Ordered Set / Chain**).")

            except Exception as err:
                st.error(f"❌ Cannot generate Hasse Diagram: {err}")

    # ==========================================================================
    # TAB 5: FUNCTIONS & MAPPINGS
    # ==========================================================================
    with tab_func:
        st.subheader("Functions & Bipartite Mapping Studio")
        st.markdown(
            r"""
            A **Function** $f: A \to B$ is a relation that assigns to each element $x \in A$ **exactly one** element $y \in B$:
            - **Injective (One-to-One)**: Distinct inputs map to distinct outputs ($\forall x_1, x_2, f(x_1) = f(x_2) \implies x_1 = x_2$).
            - **Surjective (Onto)**: Range equals Codomain ($f(A) = B$).
            - **Bijective**: Both Injective and Surjective (Invertible correspondence).
            """
        )

        func_presets = {
            "Bijective Function: Student Seat Numbering": {
                "dom": "Aarav, Bhavana, Chirag",
                "codom": "Desk-1, Desk-2, Desk-3",
                "pairs": "(Aarav, Desk-1), (Bhavana, Desk-2), (Chirag, Desk-3)",
            },
            "Injective but NOT Surjective: Catalog ISBN to Book Title": {
                "dom": "ISBN-01, ISBN-02",
                "codom": "Discrete Math, Algorithms, AI",
                "pairs": "(ISBN-01, Discrete Math), (ISBN-02, Algorithms)",
            },
            "Surjective but NOT Injective: Students to Degree Departments": {
                "dom": "Student1, Student2, Student3",
                "codom": "CSE, AIML",
                "pairs": "(Student1, CSE), (Student2, CSE), (Student3, AIML)",
            },
            "INVALID Function (One element has multiple outputs)": {
                "dom": "Student1, Student2",
                "codom": "BookA, BookB",
                "pairs": "(Student1, BookA), (Student1, BookB), (Student2, BookA)",
            },
        }

        fn_choice = st.selectbox("Select Function Example:", list(func_presets.keys()), key="fn_choice")
        fn_cfg = func_presets[fn_choice]

        fn_c1, fn_c2 = st.columns(2)
        with fn_c1:
            dom_str = st.text_input("Domain A (Inputs):", value=fn_cfg["dom"], key="fn_dom")
        with fn_c2:
            codom_str = st.text_input("Codomain B (Potential Outputs):", value=fn_cfg["codom"], key="fn_codom")

        fn_pairs_str = st.text_area("Function Mappings (a, b):", value=fn_cfg["pairs"], key="fn_pairs")

        dom_elems = [x.strip() for x in dom_str.split(",") if x.strip()]
        codom_elems = [y.strip() for y in codom_str.split(",") if y.strip()]
        fn_raw = fn_pairs_str.replace("(", "").replace(")", "").split(",")
        fn_tokens = [t.strip() for t in fn_raw if t.strip()]
        fn_pairs = [(fn_tokens[i], fn_tokens[i+1]) for i in range(0, len(fn_tokens) - 1, 2)]

        if dom_elems and codom_elems:
            fn_res = analyze_function_properties(dom_elems, codom_elems, fn_pairs)

            if fn_res["is_function"]:
                st.success("✅ **VALID FUNCTION**: Every domain element has exactly one mapped codomain element.")

                f_c1, f_c2, f_c3 = st.columns(3)
                with f_c1:
                    is_t = fn_res["is_injective"]
                    st.metric("Injective (One-to-One)", "✅ YES" if is_t else "❌ NO")
                    st.caption(fn_res["injective_desc"])
                with f_c2:
                    is_t = fn_res["is_surjective"]
                    st.metric("Surjective (Onto)", "✅ YES" if is_t else "❌ NO")
                    st.caption(fn_res["surjective_desc"])
                with f_c3:
                    is_t = fn_res["is_bijective"]
                    st.metric("Bijective (One-to-One & Onto)", "✅ YES" if is_t else "❌ NO")
                    st.caption(fn_res["bijective_desc"])

                # Draw Bipartite Graph
                fig_fn = draw_bipartite_function_mapping(
                    fn_res["domain"], fn_res["codomain"], fn_res["mapping"], title=f"Mapping Diagram ({fn_choice})"
                )
                st.pyplot(fig_fn)

                # Inverse Function Check
                st.markdown("---")
                st.markdown("#### 🔄 Inverse Function $f^{-1}: B \\to A$ Analysis")
                inv_res = compute_inverse_function(dom_elems, codom_elems, fn_pairs)
                if inv_res["is_invertible"]:
                    st.success(f"✅ {inv_res['explanation']}")
                    inv_pairs_str = ", ".join(f"({b}, {a})" for b, a in inv_res["inverse_pairs"])
                    st.code(f"f^-1 = {{{inv_pairs_str}}}", language="text")
                else:
                    st.warning(f"⚠️ {inv_res['explanation']}")

            else:
                st.error("🚫 **NOT A FUNCTION**: Violates single-valued or total definition.")
                for err in fn_res["errors"]:
                    st.write(f"- ⚠️ {err}")

        st.markdown("---")
        st.subheader("🔗 Function Composition $(g \\circ f): A \\to C$")
        st.latex(r"(g \circ f)(x) = g(f(x)) \quad \text{where } f: A \to B,\; g: B \to C")

        comp_c1, comp_c2, comp_c3 = st.columns(3)
        with comp_c1:
            comp_a_str = st.text_input("Set A (Students):", value="Aarav, Bhavana, Chirag", key="comp_a")
        with comp_c2:
            comp_b_str = st.text_input("Set B (Borrowed Books):", value="DiscreteMath, Algorithms, AI", key="comp_b")
        with comp_c3:
            comp_c_str = st.text_input("Set C (Library Racks):", value="Rack-A1, Rack-B2", key="comp_c")

        comp_f_str = st.text_input("f: A -> B pairs:", value="(Aarav, DiscreteMath), (Bhavana, Algorithms), (Chirag, AI)", key="comp_f")
        comp_g_str = st.text_input("g: B -> C pairs:", value="(DiscreteMath, Rack-A1), (Algorithms, Rack-A1), (AI, Rack-B2)", key="comp_g")

        def _parse_pairs_str(raw: str):
            toks = [t.strip() for t in raw.replace("(", "").replace(")", "").split(",") if t.strip()]
            return [(toks[i], toks[i + 1]) for i in range(0, len(toks) - 1, 2)]

        ca = [x.strip() for x in comp_a_str.split(",") if x.strip()]
        cb = [x.strip() for x in comp_b_str.split(",") if x.strip()]
        cc = [x.strip() for x in comp_c_str.split(",") if x.strip()]
        cf_pairs = _parse_pairs_str(comp_f_str)
        cg_pairs = _parse_pairs_str(comp_g_str)

        if ca and cb and cc:
            comp_res = compose_functions(ca, cb, cf_pairs, cc, cg_pairs)
            if comp_res["is_valid_composition"]:
                st.success(f"✅ {comp_res['explanation']}")
                st.dataframe(pd.DataFrame(comp_res["trace"]), hide_index=True, width="stretch")
                fig_comp = draw_function_composition(
                    comp_res["domain_a"],
                    comp_res["codomain_b"],
                    comp_res["codomain_c"],
                    comp_res["f_info"]["mapping"],
                    comp_res["g_info"]["mapping"],
                )
                st.pyplot(fig_comp)
            else:
                for err in comp_res["errors"]:
                    st.error(f"⚠️ {err}")
