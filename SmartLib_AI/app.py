
"""
SmartLib AI - Intelligent Library Management System
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL (UE25CS2301)
Team: Deekshith H M (U25E01CC009), Kottraiya S G (U25E01CC017), Kushu V P (U25E01CC018), Vinyas P V (U25E01CC052)

Main Application Entrypoint
"""

from __future__ import annotations
import base64
import os
import streamlit as st
import database as db
from pages.dashboard import render_dashboard_page
from pages.books import render_books_page
from pages.students import render_students_page
from pages.circulation import render_circulation_page
from pages.mathematics_lab import render_mathematics_lab_page
from pages.recommendations import render_recommendations_page
import importlib
render_combinatorics_page = importlib.import_module("pages.07_combinatorics").render_combinatorics_page
render_relations_page = importlib.import_module("pages.08_relations").render_relations_page
render_recurrence_page = importlib.import_module("pages.09_recurrence").render_recurrence_page
render_graph_theory_page = importlib.import_module("pages.10_graph_theory").render_graph_theory_page
render_optimization_page = importlib.import_module("pages.11_optimization").render_optimization_page

# Set application layout and metadata
st.set_page_config(
    page_title="SmartLib AI - GM University",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Load CSS Styles
css_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "assets", "style.css"
)
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Ensure database and sample data exist
db.seed_sample_data()

# ------------------------------------------------------------------------------
# SIDEBAR BRANDING & PBL INFORMATION
# ------------------------------------------------------------------------------
with st.sidebar:
    campus_img_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "assets", "gmu_campus.jpg"
    )
    campus_img_html = '<div style="font-size: 2.3rem; line-height: 1.1;">🏛️</div>'
    if os.path.exists(campus_img_path):
        with open(campus_img_path, "rb") as img_f:
            b64_img = base64.b64encode(img_f.read()).decode("ascii")
        campus_img_html = (
            f'<img src="data:image/jpeg;base64,{b64_img}" alt="GM University Campus" '
            'style="width: 100%; height: 112px; object-fit: cover; border-radius: 10px; '
            'border: 1px solid rgba(148,163,184,0.28); margin-bottom: 8px;" />'
        )

    st.markdown(
        f"""
        <div style="text-align: center; padding: 10px; background: linear-gradient(155deg, #0F172A 0%, #090D16 100%); border: 1px solid rgba(148, 163, 184, 0.24); border-radius: 14px; box-shadow: 0 6px 18px rgba(0,0,0,0.45);">
            {campus_img_html}
            <div style="font-size: 1.08rem; font-weight: 800; color: #F8FAFC; letter-spacing: 0.01em; margin-top: 2px;">GM UNIVERSITY</div>
            <div style="font-size: 0.76rem; font-weight: 600; color: #94A3B8;">Davanagere, Karnataka</div>
            <div style="margin-top: 8px;">
                <span style="background: rgba(59, 130, 246, 0.2); color: #93C5FD; border: 1px solid rgba(96, 165, 250, 0.35); padding: 2px 10px; border-radius: 9999px; font-size: 0.7rem; font-weight: 700;">UE25CS2301 • PBL</span>
            </div>
        </div>
    """,
        unsafe_allow_html=True,
    )
    st.markdown("---")

    st.markdown(
        """
        **Project:** SmartLib AI  
        **Status:** ✅ 6/6 Units Complete  
        **QA:** 159/159 Tests Verified  
    """
    )

    with st.expander("👥 Project Team", expanded=False):
        st.markdown(
            """
            - **Deekshith H M** (`U25E01CC009`)
            - **Kottraiya S G** (`U25E01CC017`)
            - **Kushu V P** (`U25E01CC018`)
            - **Vinyas P V** (`U25E01CC052`)
            """
        )

    st.markdown("---")

    # Guarded Database Reset / Reseed utility with safety confirmation
    with st.expander("⚙️ System Utilities (Protected)", expanded=False):
        st.warning(
            "⚠️ **Destructive Action**: Resetting will erase all active loans, "
            "reservations, custom student accounts, and newly cataloged books, "
            "restoring only initial sample records."
        )
        confirm_reset = st.checkbox(
            "I understand this will overwrite current library records",
            value=False,
            key="confirm_db_reset",
        )
        if st.button("🔄 Execute Reset & Reseed", disabled=not confirm_reset, type="primary"):
            try:
                db.reset_and_reseed_database(confirm=confirm_reset)
                st.success("✅ Database re-initialized with fresh sample dataset!")
                st.rerun()
            except ValueError as err:
                st.error(f"❌ Reset blocked: {err}")

    st.caption("SmartLib AI v1.0 • GMU PBL Project")

# ------------------------------------------------------------------------------
# MULTI-PAGE NAVIGATION ROUTER
# ------------------------------------------------------------------------------
pages = {
    "📚 Library Operations": [
        st.Page(
            render_dashboard_page,
            title="Dashboard",
            icon="📊",
            default=True,
        ),
        st.Page(
            render_books_page,
            title="Book Catalog & CRUD",
            icon="📚",
        ),
        st.Page(
            render_students_page,
            title="Student Directory",
            icon="🎓",
        ),
        st.Page(
            render_circulation_page,
            title="Circulation & Issue Desk",
            icon="🔄",
        ),
        st.Page(
            render_recommendations_page,
            title="AI Recommendations",
            icon="💡",
        ),
    ],
    "🧮 Discrete Structures Lab": [
        st.Page(
            render_mathematics_lab_page,
            title="Unit 1: Mathematical Logic",
            icon="🧮",
        ),
        st.Page(
            render_combinatorics_page,
            title="Unit 2: Counting & WOP",
            icon="🔢",
        ),
        st.Page(
            render_relations_page,
            title="Unit 3: Relations & Functions",
            icon="🔗",
        ),
        st.Page(
            render_recurrence_page,
            title="Unit 4: Recurrence Relations",
            icon="📈",
        ),
        st.Page(
            render_graph_theory_page,
            title="Unit 5: Graph Theory",
            icon="🕸️",
        ),
        st.Page(
            render_optimization_page,
            title="Unit 6: AI & Optimization",
            icon="📉",
        ),
    ],
}

nav = st.navigation(pages)
nav.run()

