"""
SmartLib AI - Database Management Module
Institutuion: GM University, Davanagere
Course: Discrete Structures for Computing PBL

Handles SQLite persistence, schema definitions, transactions, and sample data.
"""

from __future__ import annotations
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, date, timedelta
from typing import Any, Dict, List, Optional, Tuple

DB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
DEFAULT_DB_PATH = os.path.join(DB_DIR, "smartlib.db")


def get_db_path(custom_path: Optional[str] = None) -> str:
    """Return database file path, ensuring parent directory exists."""
    path = custom_path or DEFAULT_DB_PATH
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    return path


@contextmanager
def get_connection(db_path: Optional[str] = None):
    """Context manager for SQLite database connection with row factory and FK enabled."""
    path = get_db_path(db_path)
    conn = sqlite3.connect(path, timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Optional[str] = None) -> None:
    """Initialize database tables and indexes."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()

        # Books Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                isbn TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                category TEXT NOT NULL,
                section TEXT NOT NULL,
                total_copies INTEGER NOT NULL CHECK (total_copies >= 0),
                available_copies INTEGER NOT NULL CHECK (available_copies >= 0 AND available_copies <= total_copies),
                rack_no TEXT,
                added_date TEXT NOT NULL
            );
        """)

        # Students Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usn TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                semester INTEGER NOT NULL CHECK (semester BETWEEN 1 AND 8),
                email TEXT,
                phone TEXT,
                status TEXT NOT NULL DEFAULT 'Active' CHECK (status IN ('Active', 'Suspended', 'Inactive')),
                fine_amount REAL NOT NULL DEFAULT 0.0 CHECK (fine_amount >= 0.0),
                max_allowed_books INTEGER NOT NULL DEFAULT 3 CHECK (max_allowed_books > 0)
            );
        """)

        # Circulation (Transactions) Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS circulation (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL REFERENCES books(id) ON DELETE RESTRICT,
                student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE RESTRICT,
                issue_date TEXT NOT NULL,
                due_date TEXT NOT NULL,
                return_date TEXT,
                status TEXT NOT NULL DEFAULT 'Issued' CHECK (status IN ('Issued', 'Returned', 'Overdue')),
                fine_paid REAL DEFAULT 0.0 CHECK (fine_paid >= 0.0)
            );
        """)

        # Reservations Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL REFERENCES books(id) ON DELETE CASCADE,
                student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
                reservation_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Active' CHECK (status IN ('Active', 'Fulfilled', 'Cancelled'))
            );
        """)

        # System Logs Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS system_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                action TEXT NOT NULL,
                details TEXT NOT NULL
            );
        """)

        # Performance Indexes
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_books_isbn ON books(isbn);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_books_category ON books(category);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_students_usn ON students(usn);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_circ_status ON circulation(status);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_circ_student ON circulation(student_id);")


# ==============================================================================
# SAMPLE DATA SEEDING
# ==============================================================================

SAMPLE_BOOKS = [
    {
        "isbn": "978-0073383095",
        "title": "Discrete Mathematics and Its Applications",
        "author": "Kenneth H. Rosen",
        "category": "Discrete Mathematics",
        "section": "Section-A (Math)",
        "total_copies": 5,
        "available_copies": 4,
        "rack_no": "RACK-M1",
        "added_date": "2026-01-10",
    },
    {
        "isbn": "978-0262033848",
        "title": "Introduction to Algorithms (CLRS)",
        "author": "Thomas H. Cormen, Charles E. Leiserson",
        "category": "Computer Science",
        "section": "Section-B (Core CS)",
        "total_copies": 6,
        "available_copies": 3,
        "rack_no": "RACK-C1",
        "added_date": "2026-01-12",
    },
    {
        "isbn": "978-0136042594",
        "title": "Artificial Intelligence: A Modern Approach",
        "author": "Stuart Russell, Peter Norvig",
        "category": "Artificial Intelligence",
        "section": "Section-C (AI/ML)",
        "total_copies": 4,
        "available_copies": 2,
        "rack_no": "RACK-AI1",
        "added_date": "2026-01-15",
    },
    {
        "isbn": "978-0131103627",
        "title": "The C Programming Language",
        "author": "Brian W. Kernighan, Dennis M. Ritchie",
        "category": "Programming",
        "section": "Section-B (Core CS)",
        "total_copies": 4,
        "available_copies": 4,
        "rack_no": "RACK-C2",
        "added_date": "2026-01-20",
    },
    {
        "isbn": "978-0134685991",
        "title": "Effective Java",
        "author": "Joshua Bloch",
        "category": "Programming",
        "section": "Section-B (Core CS)",
        "total_copies": 3,
        "available_copies": 1,
        "rack_no": "RACK-C3",
        "added_date": "2026-02-01",
    },
    {
        "isbn": "978-0596517748",
        "title": "JavaScript: The Good Parts",
        "author": "Douglas Crockford",
        "category": "Web Development",
        "section": "Section-D (Software Eng)",
        "total_copies": 2,
        "available_copies": 0,
        "rack_no": "RACK-W1",
        "added_date": "2026-02-05",
    },
    {
        "isbn": "978-0321573513",
        "title": "Algorithms (4th Edition)",
        "author": "Robert Sedgewick, Kevin Wayne",
        "category": "Computer Science",
        "section": "Section-B (Core CS)",
        "total_copies": 4,
        "available_copies": 4,
        "rack_no": "RACK-C1",
        "added_date": "2026-02-10",
    },
    {
        "isbn": "978-1118879641",
        "title": "Discrete and Combinatorial Mathematics",
        "author": "Ralph P. Grimaldi",
        "category": "Discrete Mathematics",
        "section": "Section-A (Math)",
        "total_copies": 3,
        "available_copies": 2,
        "rack_no": "RACK-M2",
        "added_date": "2026-02-15",
    },
    {
        "isbn": "978-0262035613",
        "title": "Deep Learning",
        "author": "Ian Goodfellow, Yoshua Bengio, Aaron Courville",
        "category": "Artificial Intelligence",
        "section": "Section-C (AI/ML)",
        "total_copies": 3,
        "available_copies": 3,
        "rack_no": "RACK-AI2",
        "added_date": "2026-02-20",
    },
    {
        "isbn": "978-0132350884",
        "title": "Clean Code: A Handbook of Agile Software Craftsmanship",
        "author": "Robert C. Martin",
        "category": "Software Engineering",
        "section": "Section-D (Software Eng)",
        "total_copies": 5,
        "available_copies": 5,
        "rack_no": "RACK-SE1",
        "added_date": "2026-02-22",
    },
]

SAMPLE_STUDENTS = [
    {
        "usn": "4GM23CS001",
        "name": "Aarav Sharma",
        "department": "Computer Science & Engineering",
        "semester": 3,
        "email": "aarav.sharma@gmu.ac.in",
        "phone": "+91 9876543210",
        "status": "Active",
        "fine_amount": 0.0,
        "max_allowed_books": 3,
    },
    {
        "usn": "4GM23CS042",
        "name": "Bhavana Patel",
        "department": "Computer Science & Engineering",
        "semester": 3,
        "email": "bhavana.patel@gmu.ac.in",
        "phone": "+91 9876543211",
        "status": "Active",
        "fine_amount": 15.0,  # Has fine
        "max_allowed_books": 3,
    },
    {
        "usn": "4GM23AI015",
        "name": "Chirag Hegde",
        "department": "Artificial Intelligence & ML",
        "semester": 3,
        "email": "chirag.hegde@gmu.ac.in",
        "phone": "+91 9876543212",
        "status": "Suspended",  # Suspended account
        "fine_amount": 0.0,
        "max_allowed_books": 3,
    },
    {
        "usn": "4GM23IS028",
        "name": "Divya Kulkarni",
        "department": "Information Science & Engineering",
        "semester": 3,
        "email": "divya.kulkarni@gmu.ac.in",
        "phone": "+91 9876543213",
        "status": "Active",
        "fine_amount": 0.0,
        "max_allowed_books": 3,
    },
    {
        "usn": "4GM22CS089",
        "name": "Eshwar Prasad",
        "department": "Computer Science & Engineering",
        "semester": 5,
        "email": "eshwar.prasad@gmu.ac.in",
        "phone": "+91 9876543214",
        "status": "Active",
        "fine_amount": 0.0,
        "max_allowed_books": 4,
    },
]


def reset_and_reseed_database(confirm: bool = False, db_path: Optional[str] = None) -> None:
    """
    Safely reset and reseed the library database with sample records.
    Requires explicit confirmation (confirm=True) to prevent accidental data destruction.
    """
    if not confirm:
        raise ValueError(
            "Destructive database reset aborted: explicit confirmation (confirm=True) is required."
        )
    seed_sample_data(db_path=db_path, force=True)


def seed_sample_data(db_path: Optional[str] = None, force: bool = False) -> None:
    """Populate database with sample books, students, and circulation records."""
    init_db(db_path)
    with get_connection(db_path) as conn:
        cursor = conn.cursor()

        # Check existing count
        cursor.execute("SELECT COUNT(*) FROM books")
        books_count = cursor.fetchone()[0]

        if books_count > 0 and not force:
            return  # Already populated

        if force:
            cursor.execute("DELETE FROM circulation")
            cursor.execute("DELETE FROM reservations")
            cursor.execute("DELETE FROM books")
            cursor.execute("DELETE FROM students")
            cursor.execute("DELETE FROM system_logs")

        # Insert books
        for book in SAMPLE_BOOKS:
            cursor.execute(
                """
                INSERT OR IGNORE INTO books (isbn, title, author, category, section, total_copies, available_copies, rack_no, added_date)
                VALUES (:isbn, :title, :author, :category, :section, :total_copies, :available_copies, :rack_no, :added_date)
            """,
                book,
            )

        # Insert students
        for student in SAMPLE_STUDENTS:
            cursor.execute(
                """
                INSERT OR IGNORE INTO students (usn, name, department, semester, email, phone, status, fine_amount, max_allowed_books)
                VALUES (:usn, :name, :department, :semester, :email, :phone, :status, :fine_amount, :max_allowed_books)
            """,
                student,
            )

        # Create realistic sample transactions
        today = date.today()
        # Transaction 1: Active issue for Aarav (Introduction to Algorithms)
        cursor.execute("SELECT id FROM books WHERE isbn = '978-0262033848'")
        book_clrs = cursor.fetchone()[0]
        cursor.execute("SELECT id FROM students WHERE usn = '4GM23CS001'")
        student_aarav = cursor.fetchone()[0]

        cursor.execute(
            """
            INSERT INTO circulation (book_id, student_id, issue_date, due_date, return_date, status, fine_paid)
            VALUES (?, ?, ?, ?, NULL, 'Issued', 0.0)
        """,
            (
                book_clrs,
                student_aarav,
                (today - timedelta(days=5)).isoformat(),
                (today + timedelta(days=9)).isoformat(),
            ),
        )

        # Transaction 2: Active issue for Divya (Artificial Intelligence)
        cursor.execute("SELECT id FROM books WHERE isbn = '978-0136042594'")
        book_ai = cursor.fetchone()[0]
        cursor.execute("SELECT id FROM students WHERE usn = '4GM23IS028'")
        student_divya = cursor.fetchone()[0]

        cursor.execute(
            """
            INSERT INTO circulation (book_id, student_id, issue_date, due_date, return_date, status, fine_paid)
            VALUES (?, ?, ?, ?, NULL, 'Issued', 0.0)
        """,
            (
                book_ai,
                student_divya,
                (today - timedelta(days=3)).isoformat(),
                (today + timedelta(days=11)).isoformat(),
            ),
        )

        # Transaction 3: Overdue issue for Bhavana (Effective Java)
        cursor.execute("SELECT id FROM books WHERE isbn = '978-0134685991'")
        book_java = cursor.fetchone()[0]
        cursor.execute("SELECT id FROM students WHERE usn = '4GM23CS042'")
        student_bhavana = cursor.fetchone()[0]

        cursor.execute(
            """
            INSERT INTO circulation (book_id, student_id, issue_date, due_date, return_date, status, fine_paid)
            VALUES (?, ?, ?, ?, NULL, 'Overdue', 0.0)
        """,
            (
                book_java,
                student_bhavana,
                (today - timedelta(days=20)).isoformat(),
                (today - timedelta(days=6)).isoformat(),
            ),
        )

        # Log system event
        cursor.execute(
            """
            INSERT INTO system_logs (timestamp, action, details)
            VALUES (?, 'DATABASE_INIT', 'Seeded initial sample books, students, and active loans.')
        """,
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"),),
        )


# ==============================================================================
# BOOK CRUD OPERATIONS
# ==============================================================================


def add_book(
    isbn: str,
    title: str,
    author: str,
    category: str,
    section: str,
    total_copies: int,
    rack_no: str = "",
    db_path: Optional[str] = None,
) -> int:
    """Add a new book into the library catalog."""
    isbn = isbn.strip()
    title = title.strip()
    author = author.strip()
    category = category.strip()
    section = section.strip()
    rack_no = rack_no.strip()

    if not isbn or not title or not author:
        raise ValueError("ISBN, Title, and Author are mandatory fields.")
    if total_copies < 1:
        raise ValueError("Total copies must be at least 1.")

    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM books WHERE isbn = ?", (isbn,))
        if cursor.fetchone():
            raise ValueError(f"A book with ISBN '{isbn}' already exists.")

        added_date = date.today().isoformat()
        cursor.execute(
            """
            INSERT INTO books (isbn, title, author, category, section, total_copies, available_copies, rack_no, added_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                isbn,
                title,
                author,
                category,
                section,
                total_copies,
                total_copies,
                rack_no,
                added_date,
            ),
        )

        book_id = cursor.lastrowid
        cursor.execute(
            """
            INSERT INTO system_logs (timestamp, action, details)
            VALUES (?, 'ADD_BOOK', ?)
        """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                f"Added '{title}' (ISBN: {isbn}) with {total_copies} copies.",
            ),
        )
        return book_id


def get_all_books(
    search_query: Optional[str] = None,
    category: Optional[str] = None,
    available_only: bool = False,
    db_path: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Retrieve books with optional filtering and search."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        query = "SELECT * FROM books WHERE 1=1"
        params: List[Any] = []

        if search_query:
            q = f"%{search_query.strip()}%"
            query += " AND (title LIKE ? OR author LIKE ? OR isbn LIKE ? OR rack_no LIKE ?)"
            params.extend([q, q, q, q])

        if category and category != "All":
            query += " AND category = ?"
            params.append(category)

        if available_only:
            query += " AND available_copies > 0"

        query += " ORDER BY id DESC"
        cursor.execute(query, params)
        return [dict(row) for row in cursor.fetchall()]


def get_book_by_id(
    book_id: int, db_path: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    """Retrieve single book by ID."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        row = cursor.fetchone()
        return dict(row) if row else None


def get_book_by_isbn(
    isbn: str, db_path: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    """Retrieve single book by ISBN."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books WHERE isbn = ?", (isbn.strip(),))
        row = cursor.fetchone()
        return dict(row) if row else None


def update_book(
    book_id: int,
    isbn: str,
    title: str,
    author: str,
    category: str,
    section: str,
    total_copies: int,
    rack_no: str,
    db_path: Optional[str] = None,
) -> None:
    """Update details of an existing book."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        current = cursor.fetchone()
        if not current:
            raise ValueError(f"Book with ID {book_id} not found.")

        # Check ISBN uniqueness if changed
        if isbn != current["isbn"]:
            cursor.execute(
                "SELECT id FROM books WHERE isbn = ? AND id != ?", (isbn, book_id)
            )
            if cursor.fetchone():
                raise ValueError(
                    f"Another book with ISBN '{isbn}' already exists."
                )

        issued_copies = current["total_copies"] - current["available_copies"]
        if total_copies < issued_copies:
            raise ValueError(
                f"Total copies cannot be less than currently issued copies ({issued_copies})."
            )

        new_available = total_copies - issued_copies
        cursor.execute(
            """
            UPDATE books
            SET isbn = ?, title = ?, author = ?, category = ?, section = ?,
                total_copies = ?, available_copies = ?, rack_no = ?
            WHERE id = ?
        """,
            (
                isbn,
                title,
                author,
                category,
                section,
                total_copies,
                new_available,
                rack_no,
                book_id,
            ),
        )

        cursor.execute(
            """
            INSERT INTO system_logs (timestamp, action, details)
            VALUES (?, 'UPDATE_BOOK', ?)
        """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                f"Updated book ID {book_id}: '{title}'",
            ),
        )


def delete_book(book_id: int, db_path: Optional[str] = None) -> None:
    """Delete book if no active loans exist."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        book = cursor.fetchone()
        if not book:
            raise ValueError(f"Book with ID {book_id} not found.")

        # Check active circulation
        cursor.execute(
            """
            SELECT COUNT(*) FROM circulation
            WHERE book_id = ? AND status IN ('Issued', 'Overdue')
        """,
            (book_id,),
        )
        active_loans = cursor.fetchone()[0]
        if active_loans > 0:
            raise ValueError(
                f"Cannot delete book '{book['title']}'. There are {active_loans} active/overdue loans outstanding."
            )

        cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
        cursor.execute(
            """
            INSERT INTO system_logs (timestamp, action, details)
            VALUES (?, 'DELETE_BOOK', ?)
        """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                f"Deleted book ID {book_id}: '{book['title']}'",
            ),
        )


def get_categories(db_path: Optional[str] = None) -> List[str]:
    """Retrieve distinct book categories."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT DISTINCT category FROM books ORDER BY category ASC"
        )
        return [row[0] for row in cursor.fetchall() if row[0]]


# ==============================================================================
# STUDENT OPERATIONS
# ==============================================================================


def add_student(
    usn: str,
    name: str,
    department: str,
    semester: int,
    email: str = "",
    phone: str = "",
    status: str = "Active",
    fine_amount: float = 0.0,
    max_allowed_books: int = 3,
    db_path: Optional[str] = None,
) -> int:
    """Register a new student."""
    usn = usn.strip().upper()
    name = name.strip()
    if not usn or not name:
        raise ValueError("USN and Name are required fields.")

    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM students WHERE usn = ?", (usn,))
        if cursor.fetchone():
            raise ValueError(f"Student with USN '{usn}' is already registered.")

        cursor.execute(
            """
            INSERT INTO students (usn, name, department, semester, email, phone, status, fine_amount, max_allowed_books)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                usn,
                name,
                department,
                semester,
                email,
                phone,
                status,
                fine_amount,
                max_allowed_books,
            ),
        )
        student_id = cursor.lastrowid
        cursor.execute(
            """
            INSERT INTO system_logs (timestamp, action, details)
            VALUES (?, 'ADD_STUDENT', ?)
        """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                f"Registered student {name} ({usn}).",
            ),
        )
        return student_id


def get_all_students(
    search_query: Optional[str] = None,
    status: Optional[str] = None,
    db_path: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Retrieve list of students with filtering."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        query = "SELECT * FROM students WHERE 1=1"
        params: List[Any] = []

        if search_query:
            q = f"%{search_query.strip()}%"
            query += " AND (name LIKE ? OR usn LIKE ? OR department LIKE ?)"
            params.extend([q, q, q])

        if status and status != "All":
            query += " AND status = ?"
            params.append(status)

        query += " ORDER BY usn ASC"
        cursor.execute(query, params)
        return [dict(row) for row in cursor.fetchall()]


def get_student_by_id(
    student_id: int, db_path: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    """Retrieve student by ID."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        row = cursor.fetchone()
        return dict(row) if row else None


def get_student_by_usn(
    usn: str, db_path: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    """Retrieve student by USN."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM students WHERE usn = ?", (usn.strip().upper(),)
        )
        row = cursor.fetchone()
        return dict(row) if row else None


def update_student(
    student_id: int,
    name: str,
    department: str,
    semester: int,
    email: str,
    phone: str,
    status: str,
    fine_amount: float,
    max_allowed_books: int,
    db_path: Optional[str] = None,
) -> None:
    """Update student details."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE students
            SET name = ?, department = ?, semester = ?, email = ?, phone = ?,
                status = ?, fine_amount = ?, max_allowed_books = ?
            WHERE id = ?
        """,
            (
                name,
                department,
                semester,
                email,
                phone,
                status,
                fine_amount,
                max_allowed_books,
                student_id,
            ),
        )


# ==============================================================================
# CIRCULATION & LOGICAL ELIGIBILITY HELPERS
# ==============================================================================


def get_student_active_borrow_count(
    student_id: int, db_path: Optional[str] = None
) -> int:
    """Count how many books a student currently has checked out."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT COUNT(*) FROM circulation
            WHERE student_id = ? AND status IN ('Issued', 'Overdue')
        """,
            (student_id,),
        )
        return cursor.fetchone()[0]


def get_student_overdue_count(
    student_id: int, db_path: Optional[str] = None
) -> int:
    """Count how many books are overdue for a student."""
    today = date.today().isoformat()
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT COUNT(*) FROM circulation
            WHERE student_id = ? AND status IN ('Issued', 'Overdue') AND due_date < ?
        """,
            (student_id, today),
        )
        return cursor.fetchone()[0]


def get_student_reservation_count(
    student_id: int, db_path: Optional[str] = None
) -> int:
    """Count active reservations for a student."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT COUNT(*) FROM reservations
            WHERE student_id = ? AND status = 'Active'
        """,
            (student_id,),
        )
        return cursor.fetchone()[0]


def issue_book(
    book_id: int,
    student_id: int,
    issue_date_val: Optional[str] = None,
    due_days: int = 14,
    db_path: Optional[str] = None,
) -> int:
    """Issue a book to a student with atomic availability reduction."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()

        # Check book availability
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        book = cursor.fetchone()
        if not book:
            raise ValueError(f"Book with ID {book_id} does not exist.")
        if book["available_copies"] <= 0:
            raise ValueError(
                f"No copies of '{book['title']}' are currently available."
            )

        # Check student eligibility
        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = cursor.fetchone()
        if not student:
            raise ValueError(f"Student with ID {student_id} does not exist.")
        if student["status"] != "Active":
            raise ValueError(
                f"Student status is '{student['status']}'. Only Active students may borrow books."
            )
        if student["fine_amount"] > 0:
            raise ValueError(
                f"Student has an outstanding fine of ₹{student['fine_amount']:.2f}. Clear fine first."
            )

        # Check borrow limit
        cursor.execute(
            """
            SELECT COUNT(*) FROM circulation
            WHERE student_id = ? AND status IN ('Issued', 'Overdue')
        """,
            (student_id,),
        )
        active_count = cursor.fetchone()[0]
        if active_count >= student["max_allowed_books"]:
            raise ValueError(
                f"Borrowing limit reached ({active_count}/{student['max_allowed_books']} books)."
            )

        # Check if student already holds a copy of this book
        cursor.execute(
            """
            SELECT COUNT(*) FROM circulation
            WHERE student_id = ? AND book_id = ? AND status IN ('Issued', 'Overdue')
        """,
            (student_id, book_id),
        )
        if cursor.fetchone()[0] > 0:
            raise ValueError(
                f"Student already has an active loan for '{book['title']}'."
            )

        start_date = (
            datetime.fromisoformat(issue_date_val).date()
            if issue_date_val
            else date.today()
        )
        due = start_date + timedelta(days=due_days)

        cursor.execute(
            """
            INSERT INTO circulation (book_id, student_id, issue_date, due_date, return_date, status, fine_paid)
            VALUES (?, ?, ?, ?, NULL, 'Issued', 0.0)
        """,
            (book_id, student_id, start_date.isoformat(), due.isoformat()),
        )
        circ_id = cursor.lastrowid

        # Decrement available copies
        cursor.execute(
            """
            UPDATE books
            SET available_copies = available_copies - 1
            WHERE id = ?
        """,
            (book_id,),
        )

        cursor.execute(
            """
            INSERT INTO system_logs (timestamp, action, details)
            VALUES (?, 'ISSUE_BOOK', ?)
        """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                f"Issued book '{book['title']}' to {student['name']} ({student['usn']}).",
            ),
        )

        return circ_id


def return_book(
    circ_id: int,
    return_date_val: Optional[str] = None,
    fine_collected: float = 0.0,
    db_path: Optional[str] = None,
) -> None:
    """Process book return, update inventory, and log fine."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM circulation WHERE id = ?", (circ_id,))
        circ = cursor.fetchone()
        if not circ:
            raise ValueError(f"Circulation record ID {circ_id} not found.")
        if circ["status"] == "Returned":
            raise ValueError("This book has already been returned.")

        ret_date = return_date_val or date.today().isoformat()

        cursor.execute(
            """
            UPDATE circulation
            SET return_date = ?, status = 'Returned', fine_paid = ?
            WHERE id = ?
        """,
            (ret_date, fine_collected, circ_id),
        )

        # Increment available copies
        cursor.execute(
            """
            UPDATE books
            SET available_copies = available_copies + 1
            WHERE id = ?
        """,
            (circ["book_id"],),
        )

        cursor.execute(
            """
            INSERT INTO system_logs (timestamp, action, details)
            VALUES (?, 'RETURN_BOOK', ?)
        """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                f"Returned loan ID {circ_id} on {ret_date}.",
            ),
        )


def get_dashboard_stats(db_path: Optional[str] = None) -> Dict[str, Any]:
    """Calculate aggregated metrics for the dashboard."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT COUNT(*), COALESCE(SUM(total_copies), 0), COALESCE(SUM(available_copies), 0) FROM books"
        )
        b_row = cursor.fetchone()
        total_titles = b_row[0]
        total_copies = b_row[1]
        available_copies = b_row[2]

        cursor.execute("SELECT COUNT(*) FROM students WHERE status = 'Active'")
        active_students = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM circulation WHERE status IN ('Issued', 'Overdue')"
        )
        active_loans = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM circulation WHERE status = 'Overdue'"
        )
        overdue_loans = cursor.fetchone()[0]

        cursor.execute("SELECT COALESCE(SUM(fine_amount), 0.0) FROM students")
        outstanding_fines = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM reservations WHERE status = 'Active'")
        active_reservations = cursor.fetchone()[0]

        return {
            "total_titles": total_titles,
            "total_copies": total_copies,
            "available_copies": available_copies,
            "issued_copies": total_copies - available_copies,
            "active_students": active_students,
            "active_loans": active_loans,
            "overdue_loans": overdue_loans,
            "outstanding_fines": outstanding_fines,
            "active_reservations": active_reservations,
        }


def get_category_distribution(
    db_path: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Get count of books and copies per category."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT category, COUNT(*) as titles, SUM(total_copies) as total_copies, SUM(available_copies) as available_copies
            FROM books
            GROUP BY category
            ORDER BY total_copies DESC
        """)
        return [dict(row) for row in cursor.fetchall()]


def get_recent_transactions(
    limit: int = 8, db_path: Optional[str] = None
) -> List[Dict[str, Any]]:
    """Get most recent circulation transactions with joined student and book info."""
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT c.id, c.issue_date, c.due_date, c.return_date, c.status, c.fine_paid,
                   b.title as book_title, b.isbn, s.name as student_name, s.usn as student_usn
            FROM circulation c
            JOIN books b ON c.book_id = b.id
            JOIN students s ON c.student_id = s.id
            ORDER BY c.id DESC
            LIMIT ?
        """,
            (limit,),
        )
        return [dict(row) for row in cursor.fetchall()]

