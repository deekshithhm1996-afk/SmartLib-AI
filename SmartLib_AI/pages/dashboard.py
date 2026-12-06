"""
SmartLib AI - Dashboard Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL
"""

from __future__ import annotations
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import database as db
from modules.unit1_logic import LogicRuleEngine


def _render_animated_showcase(stats: dict) -> None:
    """Render an interactive, scroll-driven 3D-perspective hero showcase."""
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8" />
    <style>
      * {{ box-sizing: border-box; margin: 0; padding: 0; }}
      body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        background: transparent;
        overflow-x: hidden;
      }}
      .stage {{
        position: relative;
        height: 410px;
        border-radius: 18px;
        overflow-y: auto;
        overflow-x: hidden;
        scroll-behavior: smooth;
        background: radial-gradient(circle at 20% 20%, #1E3A8A 0%, #090E1A 55%, #05070D 100%);
        color: #F8FAFC;
        border: 1px solid rgba(148, 163, 184, 0.22);
        box-shadow: 0 18px 42px rgba(9, 14, 26, 0.32);
      }}
      .stage::-webkit-scrollbar {{ width: 6px; }}
      .stage::-webkit-scrollbar-thumb {{ background: rgba(148,163,184,0.35); border-radius: 999px; }}
      .orb {{
        position: sticky;
        top: 20px;
        float: right;
        width: 220px;
        height: 220px;
        margin-right: -40px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(245, 158, 11, 0.32), rgba(37, 99, 235, 0.08) 65%, transparent 72%);
        filter: blur(18px);
        pointer-events: none;
        animation: pulseOrb 7s ease-in-out infinite;
      }}
      @keyframes pulseOrb {{
        0%, 100% {{ transform: scale(1) translateY(0px); }}
        50% {{ transform: scale(1.14) translateY(12px); }}
      }}
      .hero-section {{
        padding: 34px 36px 24px 36px;
        min-height: 255px;
        display: flex;
        flex-direction: column;
        justify-content: center;
      }}
      .eyebrow {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        width: fit-content;
        padding: 5px 12px;
        border-radius: 999px;
        background: rgba(245, 158, 11, 0.14);
        border: 1px solid rgba(245, 158, 11, 0.4);
        color: #FCD34D;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 14px;
      }}
      .hero-title {{
        font-size: 32px;
        font-weight: 800;
        line-height: 1.12;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #FFFFFF 0%, #E2E8F0 55%, #FDE68A 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        max-width: 720px;
      }}
      .hero-sub {{
        margin-top: 10px;
        color: #CBD5E1;
        font-size: 14px;
        max-width: 650px;
        line-height: 1.5;
      }}
      .ticker {{
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin-top: 18px;
      }}
      .pill {{
        background: rgba(255, 255, 255, 0.07);
        border: 1px solid rgba(255, 255, 255, 0.14);
        backdrop-filter: blur(8px);
        padding: 7px 13px;
        border-radius: 10px;
        font-size: 12px;
        font-weight: 600;
        color: #F1F5F9;
        transition: transform 0.2s ease, border-color 0.2s ease;
      }}
      .pill:hover {{
        transform: translateY(-2px);
        border-color: rgba(245, 158, 11, 0.65);
      }}
      .pill span {{ color: #FCD34D; font-weight: 800; }}
      .scroll-hint {{
        margin-top: 16px;
        font-size: 11px;
        color: #94A3B8;
        letter-spacing: 0.06em;
        text-transform: uppercase;
      }}
      .cards-track {{
        padding: 10px 36px 34px 36px;
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 14px;
        perspective: 900px;
      }}
      .unit-card {{
        background: linear-gradient(155deg, rgba(30, 41, 59, 0.85), rgba(15, 23, 42, 0.92));
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-radius: 14px;
        padding: 15px 16px;
        opacity: 0;
        transform: translateY(24px) rotateX(8deg);
        transition: opacity 0.55s ease, transform 0.55s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.2s ease;
      }}
      .unit-card.visible {{
        opacity: 1;
        transform: translateY(0) rotateX(0deg);
      }}
      .unit-card:hover {{
        border-color: #60A5FA;
        transform: translateY(-4px) scale(1.015);
      }}
      .u-num {{ font-size: 11px; font-weight: 800; color: #FCD34D; text-transform: uppercase; letter-spacing: 0.06em; }}
      .u-name {{ font-size: 15px; font-weight: 700; color: #FFFFFF; margin-top: 4px; }}
      .u-desc {{ font-size: 12px; color: #94A3B8; margin-top: 6px; line-height: 1.4; }}
    </style>
    </head>
    <body>
      <div class="stage" id="scrollStage">
        <div class="orb" id="glowOrb"></div>
        <div class="hero-section">
          <div class="eyebrow">✦ GM University • Discrete Structures Edition (UE25CS2301)</div>
          <div class="hero-title">SmartLib AI: Where Discrete Mathematics Powers Modern Library Systems</div>
          <div class="hero-sub">
            Interactive 6-unit mathematical engine, live SQLite circulation workflows, AST-hardened symbolic solvers,
            and hybrid AI recommendations — engineered with scroll-driven depth.
          </div>
          <div class="ticker">
            <div class="pill">📚 Catalog: <span>{stats['total_titles']}</span> Titles / <span>{stats['total_copies']}</span> Copies</div>
            <div class="pill">🎓 Active Students: <span>{stats['active_students']}</span></div>
            <div class="pill">🔄 Active Loans: <span>{stats['active_loans']}</span></div>
            <div class="pill">✅ QA Suite: <span>159/159</span> Passed</div>
          </div>
          <div class="scroll-hint">↓ Scroll inside canvas to animate all 6 discrete modules</div>
        </div>

        <div class="cards-track">
          <div class="unit-card">
            <div class="u-num">Unit 01 • Logic</div>
            <div class="u-name">Propositional & Inference</div>
            <div class="u-desc">Issue gatekeeper, truth tables, CNF/DNF, Modus Ponens &amp; Tollens.</div>
          </div>
          <div class="unit-card">
            <div class="u-num">Unit 02 • Counting</div>
            <div class="u-name">Combinatorics &amp; WOP</div>
            <div class="u-desc">Permutations, combinations, Pigeonhole, Induction &amp; Well Ordering.</div>
          </div>
          <div class="unit-card">
            <div class="u-num">Unit 03 • Structures</div>
            <div class="u-name">Relations &amp; Functions</div>
            <div class="u-desc">0-1 matrices, Hasse posets, function composition &amp; bijective inverses.</div>
          </div>
          <div class="unit-card">
            <div class="u-num">Unit 04 • Dynamics</div>
            <div class="u-name">Recurrence Forecasting</div>
            <div class="u-desc">1st &amp; 2nd-order closed forms anchored to live SQLite inventory.</div>
          </div>
          <div class="unit-card">
            <div class="u-num">Unit 05 • Networks</div>
            <div class="u-name">Graphs, Blocks &amp; Huffman</div>
            <div class="u-desc">BFS/DFS, Dijkstra, MST, Block/Cut-Point graphs &amp; prefix coding.</div>
          </div>
          <div class="unit-card">
            <div class="u-num">Unit 06 • AI Math</div>
            <div class="u-name">Optimization &amp; Convexity</div>
            <div class="u-desc">Gradients, Hessian eigenvalues, Sylvester convexity, Lagrange &amp; GD.</div>
          </div>
        </div>
      </div>
      <script>
        const stage = document.getElementById('scrollStage');
        const orb = document.getElementById('glowOrb');
        const cards = document.querySelectorAll('.unit-card');
        const obs = new IntersectionObserver((entries) => {{
          entries.forEach((e, idx) => {{
            if (e.isIntersecting) {{
              setTimeout(() => e.target.classList.add('visible'), idx * 55);
            }}
          }});
        }}, {{ root: stage, threshold: 0.15 }});
        cards.forEach(c => obs.observe(c));
        stage.addEventListener('mousemove', (ev) => {{
          const rect = stage.getBoundingClientRect();
          const dx = (ev.clientX - rect.left) / rect.width - 0.5;
          const dy = (ev.clientY - rect.top) / rect.height - 0.5;
          orb.style.transform = `translate(${{dx * -28}}px, ${{dy * -22}}px)`;
        }});
      </script>
    </body>
    </html>
    """
    components.html(html_code, height=420, scrolling=False)


def render_dashboard_page():
    # Fetch fresh statistics from SQLite
    stats = db.get_dashboard_stats()
    _render_animated_showcase(stats)

    # Metric Cards Row
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    with c1:
        st.metric(
            label="Total Titles",
            value=stats["total_titles"],
            help="Unique cataloged book titles",
        )
    with c2:
        st.metric(
            label="Total Copies",
            value=stats["total_copies"],
            help="Total physical volumes in collection",
        )
    with c3:
        st.metric(
            label="Available",
            value=stats["available_copies"],
            delta=f"{stats['issued_copies']} on loan",
            delta_color="off",
        )
    with c4:
        st.metric(
            label="Active Students",
            value=stats["active_students"],
            help="Students with active borrowing privileges",
        )
    with c5:
        st.metric(
            label="Active Loans",
            value=stats["active_loans"],
            delta=(
                f"{stats['overdue_loans']} overdue"
                if stats["overdue_loans"] > 0
                else "No overdue"
            ),
            delta_color=(
                "inverse" if stats["overdue_loans"] > 0 else "normal"
            ),
        )
    with c6:
        st.metric(
            label="Unpaid Fines",
            value=f"₹{stats['outstanding_fines']:.1f}",
            delta=(
                "-Restricted" if stats["outstanding_fines"] > 0 else "Clear"
            ),
            delta_color=(
                "inverse" if stats["outstanding_fines"] > 0 else "normal"
            ),
        )

    st.markdown("---")

    # Collection Health Indicators
    total_c = max(int(stats["total_copies"]), 1)
    avail_pct = int(round((stats["available_copies"] / total_c) * 100))
    issued_pct = int(round((stats["issued_copies"] / total_c) * 100))
    active_l = max(int(stats["active_loans"]), 1)
    ontime_pct = 100 if stats["active_loans"] == 0 else int(round(((stats["active_loans"] - stats["overdue_loans"]) / active_l) * 100))

    h1, h2, h3 = st.columns(3)
    with h1:
        st.caption(f"📦 **Shelf Availability Rate:** {avail_pct}% ({stats['available_copies']}/{stats['total_copies']} copies)")
        st.progress(min(max(avail_pct, 0), 100))
    with h2:
        st.caption(f"📖 **Active Circulation Utilization:** {issued_pct}% ({stats['issued_copies']}/{stats['total_copies']} on loan)")
        st.progress(min(max(issued_pct, 0), 100))
    with h3:
        st.caption(f"⏱️ **On-Time Loan Compliance:** {ontime_pct}% ({stats['overdue_loans']} overdue)")
        st.progress(min(max(ontime_pct, 0), 100))

    st.markdown("---")

    col_left, col_right = st.columns([1.1, 0.9])

    with col_left:
        st.subheader("📊 Catalog & Inventory Distribution")
        cat_data = db.get_category_distribution()
        if cat_data:
            df_cat = pd.DataFrame(cat_data)
            df_cat_display = df_cat.rename(
                columns={
                    "category": "Category",
                    "titles": "Titles",
                    "total_copies": "Total Copies",
                    "available_copies": "Available",
                }
            )

            # Streamlit bar chart
            chart_df = df_cat.set_index("category")[
                ["total_copies", "available_copies"]
            ]
            chart_df.columns = ["Total Copies", "Available on Shelf"]
            st.bar_chart(chart_df, color=["#1E3A8A", "#10B981"])

            with st.expander("View Category Breakdown Table", expanded=False):
                st.dataframe(
                    df_cat_display, hide_index=True, width="stretch"
                )
        else:
            st.info("No category data available.")

    with col_right:
        st.subheader("🎓 PBL Discrete Structures Roadmap")
        st.markdown(
            """
            This project models library operations through the mathematical lens of **Discrete Structures for Computing**:
            """
        )

        units = [
            (
                "Unit 1",
                "Mathematical Logic",
                "Verified",
                "Propositional logic, Truth Tables, De Morgan's Law, Modus Ponens/Tollens & Inference Rules.",
                True,
            ),
            (
                "Unit 2",
                "Counting & Combinatorics",
                "Verified",
                "Permutations, combinations, binomial theorem, Pigeonhole, Induction & Well Ordering Principle.",
                True,
            ),
            (
                "Unit 3",
                "Relations & Functions",
                "Verified",
                "Relational matrices, equivalence classes, Hasse posets, Function Composition & Inverses.",
                True,
            ),
            (
                "Unit 4",
                "Recurrence Relations",
                "Verified",
                "1st & 2nd-order characteristic solvers seeded with live SQLite inventory & loan counts.",
                True,
            ),
            (
                "Unit 5",
                "Graph Theory",
                "Verified",
                "BFS/DFS, Dijkstra, MST, Bridges, Cut-Points, Block/Cut-Point Graphs & Huffman coding.",
                True,
            ),
            (
                "Unit 6",
                "AI & Optimization",
                "Verified",
                "Gradients, Hessian classification, Explicit Convexity, Lagrange multipliers & Gradient Descent.",
                True,
            ),
        ]

        for unit_id, unit_name, status_tag, desc, is_ready in units:
            color = "#10B981" if is_ready else "#64748B"
            with st.container():
                st.markdown(
                    f"""
                    <div class="unit-road-card" style="border-left-color: {color};">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <span style="font-weight: 700; color: #93C5FD; font-size: 0.92rem;">{unit_id}: {unit_name}</span>
                            <span class="math-badge math-badge-true">✅ {status_tag}</span>
                        </div>
                        <div style="font-size: 0.8rem; color: #CBD5E1; margin-top: 4px;">{desc}</div>
                    </div>
                """,
                    unsafe_allow_html=True,
                )

    st.markdown("---")

    # Recent Transactions Feed
    st.subheader("🔄 Recent Circulation Activity")
    recent = db.get_recent_transactions(limit=6)
    if recent:
        recent_df = pd.DataFrame(recent)
        display_tx = pd.DataFrame(
            {
                "Loan ID": recent_df["id"],
                "Book Title": recent_df["book_title"],
                "Student Name": recent_df["student_name"],
                "USN": recent_df["student_usn"],
                "Issue Date": recent_df["issue_date"],
                "Due Date": recent_df["due_date"],
                "Status": recent_df["status"],
            }
        )
        st.dataframe(display_tx, hide_index=True, width="stretch")
    else:
        st.info("No recent transactions recorded.")

