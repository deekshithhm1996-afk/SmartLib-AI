"""
SmartLib AI - Circulation & Issue Desk Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL
"""

from __future__ import annotations
from datetime import date, datetime, timedelta
import streamlit as st
import pandas as pd
import database as db
from modules.unit1_logic import LogicRuleEngine


def render_circulation_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">🔄 Circulation Desk & Issue Engine</div>
            <div class="gmu-subtitle">Powered by Unit 1 Propositional Logic Verification</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

    tab_issue, tab_return, tab_active = st.tabs(
        [
            "⚡ Issue Book (Logical Gatekeeper)",
            "📥 Return Book Desk",
            "📖 Active & Overdue Loans",
        ]
    )

    # --------------------------------------------------------------------------
    # TAB 1: ISSUE BOOK WITH FORMAL LOGICAL VERIFICATION
    # --------------------------------------------------------------------------
    with tab_issue:
        st.subheader("Issue Book with Formal Mathematical Logic Gatekeeper")
        st.markdown(
            """
            In SmartLib AI, checkout authorization is evaluated through a formal propositional formula:
            """
        )
        st.latex(r"E_{\text{issue}} = P \land Q \land R \land S \land T \land U")

        students = db.get_all_students()
        books = db.get_all_books()

        if not students or not books:
            st.warning(
                "Please ensure both students and books exist in the database."
            )
            return

        c1, c2 = st.columns(2)
        with c1:
            student_map = {
                f"{s['usn']} - {s['name']} (Status: {s['status']})": s["id"]
                for s in students
            }
            sel_student_label = st.selectbox(
                "1. Select Student (USN - Name)", list(student_map.keys())
            )
            student_id = student_map[sel_student_label]
            selected_student = db.get_student_by_id(student_id)

        with c2:
            book_map = {
                f"#{b['id']} - {b['title']} (Avail: {b['available_copies']}/{b['total_copies']})": b[
                    "id"
                ]
                for b in books
            }
            sel_book_label = st.selectbox(
                "2. Select Book Title", list(book_map.keys())
            )
            book_id = book_map[sel_book_label]
            selected_book = db.get_book_by_id(book_id)

        loan_days = st.slider("Loan Period (Days)", 7, 30, 14)

        st.markdown("---")
        st.subheader("🧮 Formal Logical Proposition Breakdown")

        if selected_student and selected_book:
            active_loans = db.get_student_active_borrow_count(student_id)
            overdue_loans = db.get_student_overdue_count(student_id)

            # Check if this student already holds this book
            with db.get_connection() as conn:
                cur = conn.cursor()
                cur.execute(
                    """
                    SELECT COUNT(*) FROM circulation
                    WHERE student_id = ? AND book_id = ? AND status IN ('Issued', 'Overdue')
                """,
                    (student_id, book_id),
                )
                already_borrowed = cur.fetchone()[0] > 0

            # Run formal mathematical logic verification
            eval_result = LogicRuleEngine.evaluate_issue_eligibility(
                student=selected_student,
                book=selected_book,
                active_loans=active_loans,
                overdue_loans=overdue_loans,
                already_borrowed=already_borrowed,
            )

            # Visual proposition cards
            cols = st.columns(3)
            props = eval_result["propositions"]

            for idx, (code, pinfo) in enumerate(props.items()):
                target_col = cols[idx % 3]
                with target_col:
                    is_true = pinfo["value"]
                    card_border = "#10B981" if is_true else "#EF4444"
                    badge_bg = (
                        "rgba(16, 185, 129, 0.15)"
                        if is_true
                        else "rgba(239, 68, 68, 0.15)"
                    )
                    badge_color = "#10B981" if is_true else "#EF4444"
                    icon = "✅ TRUE" if is_true else "❌ FALSE"

                    st.markdown(
                        f"""
                        <div class="prop-card" style="border: 1px solid {card_border}; border-left: 5px solid {card_border};">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <span style="font-weight: 800; font-size: 1.1rem; color: #93C5FD;">Proposition {code}</span>
                                <span style="background: {badge_bg}; color: {badge_color}; font-weight: 700; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem;">{icon}</span>
                            </div>
                            <div style="font-size: 0.85rem; font-weight: 600; color: #F8FAFC; margin-top: 4px;">{pinfo['name']}</div>
                            <div style="font-size: 0.8rem; color: #94A3B8; margin-top: 4px;">Condition: <code>{pinfo['condition']}</code></div>
                            <div style="font-size: 0.8rem; font-weight: 500; color: #CBD5E1; margin-top: 2px;">Fact: {pinfo['fact']}</div>
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

            # Mathematical reduction trace
            with st.expander(
                "🔎 Step-by-Step Formal Reduction Proof", expanded=True
            ):
                for step in eval_result["reduction_steps"][:-1]:
                    st.latex(step)
                st.markdown(
                    f"**Result**: `{eval_result['reduction_steps'][-1]}`"
                )

            # Final decision and action button
            if eval_result["eligible"]:
                st.success(
                    "🎉 **MATHEMATICAL ELIGIBILITY VERIFIED (E_issue = TRUE)**: All atomic propositions hold. Book issue authorized!"
                )
                if st.button(
                    f"Confirm Issue '{selected_book['title']}' to {selected_student['name']}",
                    type="primary",
                ):
                    try:
                        circ_id = db.issue_book(
                            book_id=book_id,
                            student_id=student_id,
                            due_days=loan_days,
                        )
                        st.success(
                            f"✅ Book issued successfully! Transaction Reference: #{circ_id}"
                        )
                        st.balloons()
                        st.rerun()
                    except Exception as ex:
                        st.error(f"❌ Issue failed: {ex}")
            else:
                st.error(
                    "🚫 **ELIGIBILITY DENIED (E_issue = FALSE)**: By Conjunction rule, at least one proposition is FALSE."
                )
                st.markdown("**Violated Conditions (Failure Reasons):**")
                for r in eval_result["reasons"]:
                    st.markdown(f"- ⚠️ {r}")

    # --------------------------------------------------------------------------
    # TAB 2: RETURN BOOK DESK
    # --------------------------------------------------------------------------
    with tab_return:
        st.subheader("Process Book Return & Fine Settlement")
        with db.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT c.id, c.book_id, c.student_id, c.issue_date, c.due_date, c.status,
                       b.title, b.isbn, s.name, s.usn, s.fine_amount
                FROM circulation c
                JOIN books b ON c.book_id = b.id
                JOIN students s ON c.student_id = s.id
                WHERE c.status IN ('Issued', 'Overdue')
                ORDER BY c.due_date ASC
            """)
            active_circs = [dict(r) for r in cur.fetchall()]

        if not active_circs:
            st.info("No active loans outstanding to return.")
        else:
            circ_options = {
                f"Loan #{c['id']}: '{c['title']}' borrowed by {c['name']} ({c['usn']}) [Due: {c['due_date']}]": c[
                    "id"
                ]
                for c in active_circs
            }
            selected_loan_label = st.selectbox(
                "Select Loan Record to Return", list(circ_options.keys())
            )
            circ_id_val = circ_options[selected_loan_label]

            selected_record = next(
                c for c in active_circs if c["id"] == circ_id_val
            )

            due_d = datetime.fromisoformat(selected_record["due_date"]).date()
            today_d = date.today()
            overdue_days = max(0, (today_d - due_d).days)
            fine_rate_per_day = 2.0  # ₹2 per overdue day
            suggested_fine = overdue_days * fine_rate_per_day

            ret_c1, ret_c2, ret_c3 = st.columns(3)
            with ret_c1:
                st.metric("Due Date", str(due_d))
            with ret_c2:
                st.metric(
                    "Overdue Days",
                    f"{overdue_days} days",
                    delta="-Late" if overdue_days > 0 else "On time",
                    delta_color="inverse" if overdue_days > 0 else "normal",
                )
            with ret_c3:
                st.metric("Computed Late Penalty", f"₹{suggested_fine:.2f}")

            fine_collected = st.number_input(
                "Fine Collected at Desk (₹)",
                min_value=0.0,
                value=float(suggested_fine),
                step=1.0,
            )

            if st.button("Confirm Return & Restore Inventory", type="primary"):
                try:
                    db.return_book(
                        circ_id=circ_id_val,
                        fine_collected=fine_collected,
                    )
                    st.success(
                        f"✅ Book '{selected_record['title']}' returned and inventory restored to shelf!"
                    )
                    st.rerun()
                except Exception as ex:
                    st.error(f"❌ Return processing failed: {ex}")

    # --------------------------------------------------------------------------
    # TAB 3: ACTIVE & OVERDUE LOANS
    # --------------------------------------------------------------------------
    with tab_active:
        st.subheader("Master Circulation Records")
        with db.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT c.id as loan_id, b.title, b.isbn, s.name as student_name, s.usn,
                       c.issue_date, c.due_date, c.return_date, c.status, c.fine_paid
                FROM circulation c
                JOIN books b ON c.book_id = b.id
                JOIN students s ON c.student_id = s.id
                ORDER BY c.id DESC
            """)
            all_circ = [dict(r) for r in cur.fetchall()]

        if all_circ:
            df_circ = pd.DataFrame(all_circ)
            st.dataframe(df_circ, hide_index=True, width="stretch")
        else:
            st.info("No circulation records found.")
