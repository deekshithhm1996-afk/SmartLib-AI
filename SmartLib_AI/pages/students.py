"""
SmartLib AI - Student Directory & Management Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL
"""

from __future__ import annotations
import streamlit as st
import pandas as pd
import database as db


def render_students_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">🎓 Student Directory & Accounts</div>
            <div class="gmu-subtitle">Manage Student Registrations, Borrowing Limits & Penalty Status</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

    tab_dir, tab_reg, tab_acc = st.tabs(
        [
            "📋 Student Directory",
            "➕ Register New Student",
            "💳 Account & Fines Management",
        ]
    )

    # --------------------------------------------------------------------------
    # TAB 1: STUDENT DIRECTORY
    # --------------------------------------------------------------------------
    with tab_dir:
        st.subheader("Registered University Students")

        c1, c2 = st.columns([2, 1])
        with c1:
            q = st.text_input(
                "Search Students",
                placeholder="Search by USN, Name or Department...",
                key="stud_search",
            )
        with c2:
            status_filter = st.selectbox(
                "Filter Status", ["All", "Active", "Suspended", "Inactive"]
            )

        students = db.get_all_students(search_query=q, status=status_filter)
        st.caption(f"Found **{len(students)}** student record(s).")

        if students:
            # Augment with live active loans count
            enriched = []
            for s in students:
                s_copy = dict(s)
                s_copy["active_loans"] = db.get_student_active_borrow_count(
                    s["id"]
                )
                s_copy["overdue_count"] = db.get_student_overdue_count(s["id"])
                enriched.append(s_copy)

            df = pd.DataFrame(enriched)
            cols = [
                "usn",
                "name",
                "department",
                "semester",
                "status",
                "fine_amount",
                "active_loans",
                "max_allowed_books",
                "overdue_count",
            ]
            df_disp = df[cols].rename(
                columns={
                    "usn": "USN",
                    "name": "Student Name",
                    "department": "Department",
                    "semester": "Sem",
                    "status": "Account Status",
                    "fine_amount": "Outstanding Fine (₹)",
                    "active_loans": "Books Held",
                    "max_allowed_books": "Quota",
                    "overdue_count": "Overdue",
                }
            )

            st.dataframe(df_disp, hide_index=True, width="stretch")
        else:
            st.info("No students found.")

    # --------------------------------------------------------------------------
    # TAB 2: REGISTER NEW STUDENT
    # --------------------------------------------------------------------------
    with tab_reg:
        st.subheader("New Student Enrolment")
        with st.form("reg_student_form", clear_on_submit=True):
            r1, r2 = st.columns(2)
            with r1:
                usn = st.text_input(
                    "University Seat Number (USN) *",
                    placeholder="e.g. 4GM23CS050",
                )
                name = st.text_input("Full Name *", placeholder="e.g. Rohan Rao")
                dept = st.selectbox(
                    "Academic Department *",
                    [
                        "Computer Science & Engineering",
                        "Artificial Intelligence & ML",
                        "Information Science & Engineering",
                        "Electronics & Communication",
                        "Mechanical Engineering",
                        "Civil Engineering",
                    ],
                )
                sem = st.slider("Current Semester *", min_value=1, max_value=8, value=3)
            with r2:
                email = st.text_input(
                    "Email Address", placeholder="e.g. rohan.rao@gmu.ac.in"
                )
                phone = st.text_input("Phone Number", placeholder="e.g. +91 9888877777")
                quota = st.number_input(
                    "Max Borrowing Quota", min_value=1, max_value=8, value=3
                )
                initial_status = st.selectbox("Status", ["Active", "Suspended"])

            reg_btn = st.form_submit_button(
                "Register Student", type="primary"
            )
            if reg_btn:
                if not usn.strip() or not name.strip():
                    st.error("USN and Student Name are mandatory.")
                else:
                    try:
                        s_id = db.add_student(
                            usn=usn,
                            name=name,
                            department=dept,
                            semester=int(sem),
                            email=email,
                            phone=phone,
                            status=initial_status,
                            fine_amount=0.0,
                            max_allowed_books=int(quota),
                        )
                        st.success(
                            f"✅ Registered student **{name}** ({usn}) successfully! ID: #{s_id}"
                        )
                        st.rerun()
                    except ValueError as err:
                        st.error(f"❌ Registration failed: {err}")
                    except Exception as ex:
                        st.error(f"❌ System error: {ex}")

    # --------------------------------------------------------------------------
    # TAB 3: ACCOUNT & FINES MANAGEMENT
    # --------------------------------------------------------------------------
    with tab_acc:
        st.subheader("Manage Fine Balance & Account Standing")
        all_s = db.get_all_students()
        if all_s:
            s_map = {
                f"{s['usn']} - {s['name']} (Status: {s['status']}, Fine: ₹{s['fine_amount']:.2f})": s[
                    "id"
                ]
                for s in all_s
            }
            chosen = st.selectbox("Select Student Account", list(s_map.keys()))
            target_id = s_map[chosen]
            student = db.get_student_by_id(target_id)

            if student:
                with st.form("update_student_form"):
                    u1, u2 = st.columns(2)
                    with u1:
                        u_name = st.text_input("Name", value=student["name"])
                        u_dept = st.text_input(
                            "Department", value=student["department"]
                        )
                        u_sem = st.slider(
                            "Semester", 1, 8, value=student["semester"]
                        )
                        u_email = st.text_input(
                            "Email", value=student.get("email") or ""
                        )
                        u_phone = st.text_input(
                            "Phone", value=student.get("phone") or ""
                        )
                    with u2:
                        status_opts = ["Active", "Suspended", "Inactive"]
                        s_idx = (
                            status_opts.index(student["status"])
                            if student["status"] in status_opts
                            else 0
                        )
                        u_status = st.selectbox(
                            "Account Status", status_opts, index=s_idx
                        )
                        u_fine = st.number_input(
                            "Fine Amount (₹)",
                            min_value=0.0,
                            max_value=10000.0,
                            value=float(student["fine_amount"]),
                            step=5.0,
                        )
                        u_quota = st.number_input(
                            "Max Allowed Books",
                            min_value=1,
                            max_value=10,
                            value=student["max_allowed_books"],
                        )

                    update_btn = st.form_submit_button(
                        "Save Account Updates", type="primary"
                    )
                    if update_btn:
                        try:
                            db.update_student(
                                student_id=target_id,
                                name=u_name,
                                department=u_dept,
                                semester=u_sem,
                                email=u_email,
                                phone=u_phone,
                                status=u_status,
                                fine_amount=float(u_fine),
                                max_allowed_books=int(u_quota),
                            )
                            st.success(
                                f"✅ Account updated for {student['usn']}."
                            )
                            st.rerun()
                        except Exception as ex:
                            st.error(f"❌ Error updating account: {ex}")

