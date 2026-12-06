"""
SmartLib AI - Intelligent Book Recommendations Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL
"""

from __future__ import annotations
import math
import numpy as np
import pandas as pd
import streamlit as st
import database as db
from modules.recommendation_engine import compute_recommendations


def compute_catalog_similarity(target_book_id: int, alpha: float = 0.7):
    """
    Delegate similarity computation to modular recommendation engine.
    Fetches catalog from SQLite database and returns ranked recommendations.
    """
    all_books = db.get_all_books()
    target = db.get_book_by_id(target_book_id)
    if not target or not all_books:
        return []

    return compute_recommendations(target, all_books, alpha=alpha)


def render_recommendations_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">💡 Intelligent Book Recommendations</div>
            <div class="gmu-subtitle">Hybrid Vector Space (Cosine) & Set Overlap (Jaccard) Similarity Engine</div>
            <span class="gmu-tag">Discrete Structures & AI Integration • UE25CS2301</span>
        </div>
    """,
        unsafe_allow_html=True,
    )

    with st.expander("📐 Mathematical Formulation (Cosine + Jaccard Hybrid)", expanded=False):
        st.markdown(
            "Books are mapped into feature vectors $\\mathbf{u}, \\mathbf{v} \\in \\mathbb{R}^n$ combined with token sets $T_u, T_v$:"
        )
        st.latex(
            r"\text{Score} = \alpha \cdot \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \|\mathbf{v}\|} + (1 - \alpha) \cdot \frac{|T_u \cap T_v|}{|T_u \cup T_v|}"
        )

    all_books = db.get_all_books()
    if not all_books:
        st.info("No books found in catalog.")
        return

    c_sel, c_alpha, c_top = st.columns([2, 1.2, 0.8])
    with c_sel:
        book_map = {
            f"#{b['id']} - {b['title']} [{b['category']}]": b["id"]
            for b in all_books
        }
        selected_label = st.selectbox(
            "Select a Seed Book to Find Related Titles:", list(book_map.keys())
        )
    with c_alpha:
        alpha = st.slider(
            "Vector Weight (α Cosine vs 1-α Jaccard):",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.05,
            key="rec_alpha",
        )
    with c_top:
        top_k = st.selectbox("Show Top:", [3, 5, 8], index=1, key="rec_topk")

    selected_id = book_map[selected_label]
    target_book = db.get_book_by_id(selected_id)

    st.info(
        f"📘 **Seed Book:** *{target_book['title']}* by **{target_book['author']}** • Category: `{target_book['category']}` • Rack: `{target_book.get('rack_no', 'N/A')}`"
    )

    recs = compute_catalog_similarity(selected_id, alpha=float(alpha))

    if recs:
        st.subheader("🏆 Top Semantic Matches")
        top_cards = recs[:3]
        card_cols = st.columns(len(top_cards))
        for idx, (col, r) in enumerate(zip(card_cols, top_cards), start=1):
            in_stock = r["available_copies"] > 0
            stock_badge = (
                f'<span class="math-badge math-badge-true">In Stock ({r["available_copies"]}/{r["total_copies"]})</span>'
                if in_stock
                else '<span class="math-badge math-badge-false">Out of Stock</span>'
            )
            score_pct = r["hybrid_score"] * 100
            with col:
                st.markdown(
                    f"""
                    <div class="rec-card">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                            <span style="font-weight:800; color:#93C5FD; font-size:0.95rem;">#{idx} Match</span>
                            {stock_badge}
                        </div>
                        <div style="font-weight:700; color:#F8FAFC; font-size:1rem; line-height:1.25;">{r['title']}</div>
                        <div style="color:#94A3B8; font-size:0.8rem; margin-top:3px;">{r['author']} • {r['category']}</div>
                        <div style="margin-top:10px; font-size:0.85rem; font-weight:700; color:#60A5FA;">Affinity: {score_pct:.1f}% (θ = {r['vector_angle']:.1f}°)</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.markdown("---")
        st.subheader(f"Top {min(top_k, len(recs))} Related Recommendations Breakdown")
        rec_display = []
        for r in recs[:top_k]:
            rec_display.append(
                {
                    "Rank": len(rec_display) + 1,
                    "Title": r["title"],
                    "Author": r["author"],
                    "Category": r["category"],
                    "Cosine Sim": f"{r['cosine_sim']:.3f}",
                    "Vector Angle (θ)": f"{r['vector_angle']:.1f}°",
                    "Affinity Score": f"{r['hybrid_score']*100:.1f}%",
                    "Availability": f"{r['available_copies']}/{r['total_copies']} on shelf",
                }
            )

        st.dataframe(
            pd.DataFrame(rec_display), hide_index=True, width="stretch"
        )
    else:
        st.info("Catalog needs more titles to compute comparative vectors.")

