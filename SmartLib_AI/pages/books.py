"""
SmartLib AI - Book Management Page
Institution: GM University, Davanagere
Course: Discrete Structures for Computing PBL
"""

from __future__ import annotations
import streamlit as st
import pandas as pd
import database as db


def render_books_page():
    st.markdown(
        """
        <div class="gmu-header">
            <div class="gmu-title">📚 Book Catalog & Management</div>
            <div class="gmu-subtitle">Search, Catalog, Update and Manage Library Volumes</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

    tab_view, tab_add, tab_edit, tab_delete = st.tabs(
        [
            "🔍 Search & Catalog",
            "➕ Add New Book",
            "✏️ Edit Book Details",
            "🗑️ Delete Book",
        ]
    )

    # --------------------------------------------------------------------------
    # TAB 1: SEARCH & CATALOG
    # --------------------------------------------------------------------------
    with tab_view:
        st.subheader("Library Catalog Directory")

        # Search and filters
        f_col1, f_col2, f_col3 = st.columns([2, 1, 1])
        with f_col1:
            search_query = st.text_input(
                "Search Catalog",
                placeholder="Search by Title, Author, ISBN, or Rack...",
                key="catalog_search",
            )
        with f_col2:
            categories = ["All"] + db.get_categories()
            selected_cat = st.selectbox(
                "Filter by Category", categories, key="catalog_cat"
            )
        with f_col3:
            available_only = st.checkbox(
                "In-Stock Only (Copies > 0)", value=False, key="catalog_avail"
            )

        books = db.get_all_books(
            search_query=search_query,
            category=selected_cat,
            available_only=available_only,
        )

        st.caption(f"Showing **{len(books)}** cataloged book(s).")

        if books:
            df = pd.DataFrame(books)
            # Reorder and format display
            display_cols = [
                "id",
                "isbn",
                "title",
                "author",
                "category",
                "section",
                "total_copies",
                "available_copies",
                "rack_no",
                "added_date",
            ]
            df_display = df[display_cols].rename(
                columns={
                    "id": "ID",
                    "isbn": "ISBN",
                    "title": "Title",
                    "author": "Author(s)",
                    "category": "Category",
                    "section": "Library Section",
                    "total_copies": "Total",
                    "available_copies": "Available",
                    "rack_no": "Rack Location",
                    "added_date": "Date Added",
                }
            )

            st.dataframe(
                df_display,
                hide_index=True,
                width="stretch",
                column_config={
                    "Available": st.column_config.ProgressColumn(
                        "Available",
                        help="Available copies vs Total",
                        format="%d",
                        min_value=0,
                        max_value=int(df["total_copies"].max() or 1),
                    )
                },
            )
        else:
            st.info("No books matched the filter criteria.")

    # --------------------------------------------------------------------------
    # TAB 2: ADD NEW BOOK
    # --------------------------------------------------------------------------
    with tab_add:
        st.subheader("Register New Title into Library Database")
        with st.form("add_book_form", clear_on_submit=True):
            a_col1, a_col2 = st.columns(2)
            with a_col1:
                title = st.text_input(
                    "Book Title *", placeholder="e.g. Graph Theory with Applications"
                )
                author = st.text_input(
                    "Author(s) *", placeholder="e.g. J.A. Bondy and U.S.R. Murty"
                )
                isbn = st.text_input(
                    "ISBN Identifier *", placeholder="e.g. 978-0333177914"
                )
            with a_col2:
                category = st.selectbox(
                    "Academic Category *",
                    [
                        "Discrete Mathematics",
                        "Computer Science",
                        "Artificial Intelligence",
                        "Programming",
                        "Software Engineering",
                        "Web Development",
                        "Data Science",
                        "General Engineering",
                    ],
                )
                section = st.selectbox(
                    "Library Section *",
                    [
                        "Section-A (Math)",
                        "Section-B (Core CS)",
                        "Section-C (AI/ML)",
                        "Section-D (Software Eng)",
                        "Reference Section",
                    ],
                )
                sub_c1, sub_c2 = st.columns(2)
                with sub_c1:
                    total_copies = st.number_input(
                        "Total Copies *", min_value=1, max_value=100, value=3
                    )
                with sub_c2:
                    rack_no = st.text_input(
                        "Rack Code", placeholder="e.g. RACK-M3"
                    )

            submitted = st.form_submit_button(
                "Save Book to Catalog", type="primary"
            )
            if submitted:
                if not title.strip() or not author.strip() or not isbn.strip():
                    st.error("Please fill in all mandatory fields (*).")
                else:
                    try:
                        new_id = db.add_book(
                            isbn=isbn,
                            title=title,
                            author=author,
                            category=category,
                            section=section,
                            total_copies=int(total_copies),
                            rack_no=rack_no,
                        )
                        st.success(
                            f"✅ Successfully cataloged **'{title}'** (Catalog ID: #{new_id})."
                        )
                        st.rerun()
                    except ValueError as err:
                        st.error(f"❌ Error adding book: {err}")
                    except Exception as ex:
                        st.error(f"❌ System error: {ex}")

    # --------------------------------------------------------------------------
    # TAB 3: EDIT BOOK DETAILS
    # --------------------------------------------------------------------------
    with tab_edit:
        st.subheader("Modify Existing Book Metadata")
        all_books = db.get_all_books()
        if not all_books:
            st.info("No books available to edit.")
        else:
            book_options = {
                f"#{b['id']} - {b['title']} (ISBN: {b['isbn']})": b["id"]
                for b in all_books
            }
            selected_label = st.selectbox(
                "Select Book to Edit", list(book_options.keys())
            )
            book_id = book_options[selected_label]
            target_book = db.get_book_by_id(book_id)

            if target_book:
                with st.form("edit_book_form"):
                    e_col1, e_col2 = st.columns(2)
                    with e_col1:
                        e_title = st.text_input(
                            "Title", value=target_book["title"]
                        )
                        e_author = st.text_input(
                            "Author", value=target_book["author"]
                        )
                        e_isbn = st.text_input(
                            "ISBN", value=target_book["isbn"]
                        )
                    with e_col2:
                        categories_list = [
                            "Discrete Mathematics",
                            "Computer Science",
                            "Artificial Intelligence",
                            "Programming",
                            "Software Engineering",
                            "Web Development",
                            "Data Science",
                            "General Engineering",
                        ]
                        cat_idx = (
                            categories_list.index(target_book["category"])
                            if target_book["category"] in categories_list
                            else 0
                        )
                        e_category = st.selectbox(
                            "Category", categories_list, index=cat_idx
                        )
                        sections_list = [
                            "Section-A (Math)",
                            "Section-B (Core CS)",
                            "Section-C (AI/ML)",
                            "Section-D (Software Eng)",
                            "Reference Section",
                        ]
                        sec_idx = (
                            sections_list.index(target_book["section"])
                            if target_book["section"] in sections_list
                            else 0
                        )
                        e_section = st.selectbox(
                            "Section", sections_list, index=sec_idx
                        )

                        currently_issued = (
                            target_book["total_copies"]
                            - target_book["available_copies"]
                        )
                        st.info(
                            f"ℹ️ Currently issued copies: **{currently_issued}** (Total cannot be set below this)."
                        )

                        sub_e1, sub_e2 = st.columns(2)
                        with sub_e1:
                            e_total = st.number_input(
                                "Total Copies",
                                min_value=max(1, currently_issued),
                                max_value=200,
                                value=target_book["total_copies"],
                            )
                        with sub_e2:
                            e_rack = st.text_input(
                                "Rack Code",
                                value=target_book.get("rack_no") or "",
                            )

                    save_edit = st.form_submit_button(
                        "Update Book Record", type="primary"
                    )
                    if save_edit:
                        try:
                            db.update_book(
                                book_id=book_id,
                                isbn=e_isbn,
                                title=e_title,
                                author=e_author,
                                category=e_category,
                                section=e_section,
                                total_copies=int(e_total),
                                rack_no=e_rack,
                            )
                            st.success(
                                f"✅ Updated book **'{e_title}'** successfully!"
                            )
                            st.rerun()
                        except ValueError as err:
                            st.error(f"❌ Update validation error: {err}")
                        except Exception as ex:
                            st.error(f"❌ System error: {ex}")

    # --------------------------------------------------------------------------
    # TAB 4: DELETE BOOK
    # --------------------------------------------------------------------------
    with tab_delete:
        st.subheader("Remove Book from Catalog")
        st.warning(
            "⚠️ Deleting a book is permanent. A book cannot be deleted if copies are currently checked out."
        )

        all_books_del = db.get_all_books()
        if not all_books_del:
            st.info("No books to delete.")
        else:
            del_options = {
                f"#{b['id']} - {b['title']} (Available: {b['available_copies']}/{b['total_copies']})": b[
                    "id"
                ]
                for b in all_books_del
            }
            del_label = st.selectbox(
                "Select Book to Remove",
                list(del_options.keys()),
                key="del_select",
            )
            del_id = del_options[del_label]

            col_d1, col_d2 = st.columns([1, 3])
            with col_d1:
                confirm = st.checkbox(
                    "I understand this action is irreversible", key="del_confirm"
                )
            with col_d2:
                if st.button("Delete Selected Book", type="primary", disabled=not confirm):
                    try:
                        db.delete_book(del_id)
                        st.success(f"✅ Book #{del_id} deleted successfully.")
                        st.rerun()
                    except ValueError as err:
                        st.error(f"❌ Deletion blocked: {err}")
                    except Exception as ex:
                        st.error(f"❌ System error: {ex}")

