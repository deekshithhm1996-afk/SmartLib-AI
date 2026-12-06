"""
SmartLib AI - Unit 6: Mathematics for AI & Optimization
Interactive Multivariable Calculus, Optimization & Machine Learning Studio
Institution: GM University, Davanagere | Course: Discrete Structures for Computing (UE25CS2301)
"""

from __future__ import annotations
import streamlit as st
import pandas as pd
from modules.unit6_optimization import (
    compute_partial_derivatives_and_gradient,
    compute_hessian_and_classify,
    solve_lagrange_multipliers,
    run_gradient_descent_2d,
    plot_gradient_descent_contour,
    get_optimization_presets,
    analyze_convexity,
)


def render_optimization_page():
    # Page Header
    st.markdown("""
    <div style="background: linear-gradient(135deg, #064E3B 0%, #047857 100%); padding: 1.6rem 2rem; border-radius: 12px; margin-bottom: 1.5rem; color: white;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
            <div>
                <span style="background: #10B981; color: white; padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; text-transform: uppercase;">Unit 6</span>
                <span style="background: rgba(255,255,255,0.2); color: white; padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; margin-left: 6px;">UE25CS2301</span>
                <h1 style="margin: 0.5rem 0 0.2rem 0; font-size: 2rem; font-weight: 800; color: white;">Mathematics for AI & Optimization</h1>
                <p style="margin: 0; opacity: 0.85; font-size: 0.95rem;">Gradients, Hessian matrices, Lagrange multipliers, and 2D Gradient Descent for AI model tuning</p>
            </div>
            <div style="text-align: right; margin-top: 0.5rem;">
                <div style="font-size: 0.8rem; opacity: 0.75;">GM University, Davanagere</div>
                <div style="font-weight: 700; color: #A7F3D0;">Discrete Structures for Computing</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab_theory, tab_gradients, tab_hessian, tab_lagrange, tab_descent, tab_convexity = st.tabs([
        "📖 1. Theory & Mathematical Foundations",
        "📐 2. Partial Derivatives & Gradients",
        "🔲 3. Hessian & Critical Points",
        "⛓️ 4. Constrained Optimization (Lagrange)",
        "📉 5. Gradient Descent Simulator",
        "⚖️ 6. Convexity Analysis",
    ])

    # ==============================================================================
    # TAB 1: THEORY & MATHEMATICAL FOUNDATIONS
    # ==============================================================================
    with tab_theory:
        st.markdown("### 📚 Theoretical Framework of Optimization for AI")
        st.markdown("""
    Continuous optimization is the mathematical bedrock of Artificial Intelligence, Machine Learning loss minimization,
    and modern library operations research. This module bridges discrete structural thinking with multivariable calculus.
    """)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(r"""
    #### 1. First-Order Calculus & Gradient Vectors
    For a multivariable objective function $f(x, y)$:
    - **Partial Derivatives:** Rate of change along coordinate axes:
      $$\frac{\partial f}{\partial x} = \lim_{h \to 0} \frac{f(x+h, y) - f(x, y)}{h}, \quad \frac{\partial f}{\partial y} = \lim_{h \to 0} \frac{f(x, y+h) - f(x, y)}{h}$$
    - **Gradient Vector:** Direction of steepest ascent:
      $$\nabla f(x, y) = \begin{bmatrix} \frac{\partial f}{\partial x} \\ \frac{\partial f}{\partial y} \end{bmatrix}, \quad \|\nabla f\| = \sqrt{\left(\frac{\partial f}{\partial x}\right)^2 + \left(\frac{\partial f}{\partial y}\right)^2}$$
    - **Steepest Descent:** $-\nabla f(x, y)$ points directly toward the fastest local loss reduction.
    """)

        with c2:
            st.markdown(r"""
    #### 2. Second-Order Calculus & The Hessian Matrix
    The Hessian matrix encodes second-order surface curvature:
    $$H(x, y) = \begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix}, \quad D = \det(H) = f_{xx}f_{yy} - (f_{xy})^2$$

    **Second Derivative Classification Table:**
    | Determinant $D$ | Second Derivative $f_{xx}$ | Classification | Geometric Meaning |
    | :--- | :--- | :--- | :--- |
    | $D > 0$ | $f_{xx} > 0$ | **Local Minimum** | Valley bottom (optimal loss) |
    | $D > 0$ | $f_{xx} < 0$ | **Local Maximum** | Hill peak (maximum utility) |
    | $D < 0$ | Any | **Saddle Point** | Min in one axis, max in another |
    | $D = 0$ | Any | **Inconclusive** | Flatter curvature / higher tests |
    """)

    # ==============================================================================
    # TAB 2: PARTIAL DERIVATIVES & GRADIENTS
    # ==============================================================================
    with tab_gradients:
        st.markdown("### 📐 Symbolic Partial Derivatives & Gradient Evaluator")
        st.caption("Compute symbolic partial derivatives, formulate the gradient vector, and calculate steepness at any evaluation coordinate.")

        cg_in, cg_out = st.columns([1, 1.2])

        with cg_in:
            expr_input = st.text_input("Objective Function $f(x, y)$:", value="x**2 + 3*y**2 - 4*x*y + 2*x", key="grad_expr")
            col_x0, col_y0 = st.columns(2)
            with col_x0:
                x0 = st.number_input("Evaluate $x_0$:", value=2.0, step=0.5, key="grad_x0")
            with col_y0:
                y0 = st.number_input("Evaluate $y_0$:", value=1.0, step=0.5, key="grad_y0")

            st.caption("Supports standard Python math: `x**2`, `3*x*y`, `sin(x)`, `exp(y)`, etc.")

        try:
            grad_res = compute_partial_derivatives_and_gradient(expr_input, eval_point=(x0, y0))

            with cg_out:
                st.markdown("#### Symbolic Derivations")
                st.latex(rf"f(x, y) = {grad_res['latex_f']}")
                st.latex(rf"\frac{{\partial f}}{{\partial x}} = {grad_res['latex_df_dx']}")
                st.latex(rf"\frac{{\partial f}}{{\partial y}} = {grad_res['latex_df_dy']}")
                st.latex(grad_res["latex_grad"])

            st.markdown("---")
            st.markdown(f"#### 📍 Numerical Evaluation at Point $({x0:g}, {y0:g})$")
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Function Value $f(x_0, y_0)$", f"{grad_res['f_at_point']:g}")
            m2.metric(r"$\partial f / \partial x$", f"{grad_res['grad_at_point'][0]:g}")
            m3.metric(r"$\partial f / \partial y$", f"{grad_res['grad_at_point'][1]:g}")
            m4.metric(r"Gradient Norm $\|\nabla f\|$", f"{grad_res['grad_norm']:g}")

            st.info(f"🧭 **Ascent Direction:** Move along vector `({grad_res['grad_at_point'][0]:g}, {grad_res['grad_at_point'][1]:g})` to maximize $f$. Move along `({-grad_res['grad_at_point'][0]:g}, {-grad_res['grad_at_point'][1]:g})` to minimize $f$.")

        except Exception as ex:
            st.error(f"Computation Error: {ex}")

    # ==============================================================================
    # TAB 3: HESSIAN & CRITICAL POINTS
    # ==============================================================================
    with tab_hessian:
        st.markdown("### 🔲 Hessian Matrix & Critical Point Classifier")
        st.caption("Construct the 2x2 Hessian matrix, verify Schwarz's symmetry theorem, and classify stationary points into Minima, Maxima, or Saddles.")

        hess_expr = st.text_input("Surface Function $f(x, y)$:", value="x**3 - 3*x + y**2", key="hess_expr")

        try:
            h_res = compute_hessian_and_classify(hess_expr)

            ch1, ch2 = st.columns(2)
            with ch1:
                st.markdown("#### 🧮 Hessian Matrix Formulation")
                st.latex(h_res["latex_hessian"])
                st.latex(h_res["latex_det_H"])
                if h_res["schwarz_valid"]:
                    st.success(r"✅ **Schwarz's Theorem Verified:** $f_{xy} \equiv f_{yx}$ (Mixed partial derivatives are identical).")

            with ch2:
                st.markdown("#### 📍 Stationary Points & Second Derivative Test")
                if h_res["critical_points"]:
                    df_cp = pd.DataFrame([
                        {
                            "Critical Point (x, y)": f"({p['point'][0]:g}, {p['point'][1]:g})",
                            "f(x, y)": p["f_val"],
                            "det(H) [D]": p["det_H"],
                            "f_xx": p["f_xx"],
                            "Classification": p["classification"],
                        }
                        for p in h_res["critical_points"]
                    ])
                    st.dataframe(df_cp, width="stretch")
                else:
                    st.warning("No real algebraic critical points found via analytical solver.")

        except Exception as ex:
            st.error(f"Hessian Computation Error: {ex}")

    # ==============================================================================
    # TAB 4: CONSTRAINED OPTIMIZATION (LAGRANGE)
    # ==============================================================================
    with tab_lagrange:
        st.markdown("### ⛓️ Constrained Optimization & Lagrange Multipliers")
        st.caption(r"Solve constrained resource problems: optimize $f(x, y)$ subject to equality constraint $g(x, y) = c$.")

        cl_in, cl_out = st.columns([1, 1.2])

        with cl_in:
            f_obj = st.text_input("Objective Function $f(x, y)$:", value="x * y", key="lag_f")
            g_con = st.text_input("Constraint Function $g(x, y)$:", value="x + y", key="lag_g")
            c_val = st.number_input("Constraint Constant $c$:", value=10.0, step=1.0, key="lag_c")

            st.info(r"💡 **Library Budget Example:** Maximize book utility $f(x,y) = x \cdot y$ where $x$=hardcovers and $y$=paperbacks subject to cost constraint $x + y = 10$.")

        try:
            lag_res = solve_lagrange_multipliers(f_obj, g_con, c_val)

            with cl_out:
                st.markdown("#### 📐 Lagrange System of Equations")
                st.latex(rf"\nabla f = \lambda \nabla g \implies")
                st.latex(rf"(1)\; {lag_res['latex_eq1']}")
                st.latex(rf"(2)\; {lag_res['latex_eq2']}")
                st.latex(rf"(3)\; {lag_res['latex_eq3']}")

            st.markdown("---")
            st.markdown("#### 🎯 Solved Stationary Points")
            if lag_res["stationary_points"]:
                df_lag = pd.DataFrame([
                    {
                        "Optimal x*": p["x"],
                        "Optimal y*": p["y"],
                        "Multiplier lambda*": p["lambda"],
                        "Optimized Objective f*": p["f_val"],
                    }
                    for p in lag_res["stationary_points"]
                ])
                st.dataframe(df_lag, width="stretch")
                opt = lag_res["stationary_points"][0]
                st.success(f"🏆 **Optimal Allocation:** $x^* = {opt['x']:g}$, $y^* = {opt['y']:g}$ with Multiplier $\\lambda^* = {opt['lambda']:g}$ yielding maximum objective value $f^* = {opt['f_val']:g}$.")
            else:
                st.warning("No real solutions found for the current system.")

        except Exception as ex:
            st.error(f"Lagrange Solver Error: {ex}")

    # ==============================================================================
    # TAB 5: GRADIENT DESCENT SIMULATOR
    # ==============================================================================
    with tab_descent:
        st.markdown("### 📉 2D Gradient Descent Simulator & Loss Visualizer")
        st.caption("Interactively simulate iterative machine learning parameter updates and observe convergence behavior.")

        cd_ctrl, cd_plot = st.columns([1, 1.3])

        with cd_ctrl:
            sim_expr = st.text_input("Loss Function $L(x, y)$:", value="(x - 2)**2 + 3*(y + 1)**2 + 2", key="sim_expr")
            
            c_sx, c_sy = st.columns(2)
            with c_sx:
                start_x = st.number_input("Start $x_0$:", value=5.0, step=0.5, key="sim_sx")
            with c_sy:
                start_y = st.number_input("Start $y_0$:", value=4.0, step=0.5, key="sim_sy")

            lr = st.slider(r"Learning Rate $\eta$:", min_value=0.01, max_value=1.0, value=0.15, step=0.01, key="sim_lr")
            max_steps = st.slider("Max Iterations:", min_value=5, max_value=150, value=40, step=5, key="sim_steps")

            run_btn = st.button("Simulate Gradient Descent", type="primary", key="btn_sim_descent")

        try:
            sim_res = run_gradient_descent_2d(
                expr_str=sim_expr,
                start_point=(start_x, start_y),
                learning_rate=lr,
                max_iter=max_steps,
            )

            with cd_plot:
                fig_contour = plot_gradient_descent_contour(sim_expr, sim_res["trajectory"])
                st.pyplot(fig_contour)

            st.markdown("---")
            sm1, sm2, sm3, sm4 = st.columns(4)
            sm1.metric("Status", sim_res["status"].upper())
            sm2.metric("Iterations Completed", sim_res["iterations_taken"])
            sm3.metric("Final Point (x*, y*)", f"({sim_res['final_point'][0]:.4f}, {sim_res['final_point'][1]:.4f})")
            sm4.metric("Final Loss L*", f"{sim_res['final_cost']:.4f}")

            if sim_res["status"] == "converged":
                st.success(f"✅ **Convergence Achieved:** The algorithm converged to optimal parameters in {sim_res['iterations_taken']} iterations.")
            elif sim_res["status"] == "diverged":
                st.error("❌ **Divergence Detected:** Learning rate is too large; parameter updates exploded into instability.")
            else:
                st.warning("⚠️ **Iteration Limit Reached:** Increase max iterations or adjust learning rate for complete convergence.")

            with st.expander("🔍 View Step-by-Step Trajectory Log"):
                st.dataframe(sim_res["df_trajectory"], width="stretch")

        except Exception as ex:
            st.error(f"Simulator Error: {ex}")

    # ==============================================================================
    # TAB 6: EXPLICIT CONVEXITY & DEFINITENESS ANALYSIS
    # ==============================================================================
    with tab_convexity:
        st.markdown("### ⚖️ Convexity, Definiteness & Mathematical Justification")
        st.caption("Evaluate Hessian positive/negative semidefiniteness via Sylvester's Criterion and eigenvalue signs to prove convexity.")

        cv_col1, cv_col2, cv_col3 = st.columns([2, 1, 1])
        with cv_col1:
            cv_expr = st.text_input("Objective / Loss Function $f(x, y)$:", value="(x - 2)**2 + 3*(y + 1)**2 + 4", key="conv_expr")
        with cv_col2:
            cv_x = st.number_input("Inspect Point $x_0$:", value=0.0, step=0.5, key="conv_x")
        with cv_col3:
            cv_y = st.number_input("Inspect Point $y_0$:", value=0.0, step=0.5, key="conv_y")

        try:
            cv_res = analyze_convexity(cv_expr, eval_point=(float(cv_x), float(cv_y)))
            st.success(f"📌 **Global / Domain Classification:** `{cv_res['classification']}`")

            cm1, cm2, cm3, cm4 = st.columns(4)
            cm1.metric("Convex?", "YES" if cv_res["is_convex"] else "NO")
            cm2.metric("Strictly Convex?", "YES" if cv_res["is_strictly_convex"] else "NO")
            cm3.metric("Concave?", "YES" if cv_res["is_concave"] else "NO")
            cm4.metric("Constant Hessian?", "YES" if cv_res["hessian_constant"] else "NO")

            st.markdown(f"**Local Definiteness at `({cv_x:g}, {cv_y:g})`:** `{cv_res['local_definiteness']}`")
            if cv_res["local_eigenvalues"]:
                st.write(rf"- **Hessian Eigenvalues ($\lambda_1, \lambda_2$):** `{cv_res['local_eigenvalues']}` | **$\det(H)$:** `{cv_res['local_det_H']}` | **$f_{{xx}}$:** `{cv_res['local_fxx']}`")

            with st.expander("🔎 Step-by-Step Mathematical Justification (Sylvester's Criterion)", expanded=True):
                for step in cv_res["justification_steps"]:
                    st.latex(step)

        except Exception as ex:
            st.error(f"Convexity Analysis Error: {ex}")


if __name__ == "__main__":
    render_optimization_page()
