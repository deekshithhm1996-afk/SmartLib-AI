"""
Unit Tests for SmartLib AI - Database Module
Institution: GM University, Davanagere
"""

import os
import tempfile
import unittest
import database as db


class TestDatabaseModule(unittest.TestCase):
    def setUp(self):
        # Create a unique temporary database file for isolation
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.temp_dir.name, "test_smartlib.db")
        db.init_db(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_seed_sample_data(self):
        db.seed_sample_data(self.db_path, force=True)
        books = db.get_all_books(db_path=self.db_path)
        students = db.get_all_students(db_path=self.db_path)
        self.assertGreaterEqual(len(books), 5)
        self.assertGreaterEqual(len(students), 3)

    def test_add_and_get_book(self):
        book_id = db.add_book(
            isbn="978-1234567890",
            title="Test Discrete Structures",
            author="GMU Faculty",
            category="Discrete Mathematics",
            section="Section-A",
            total_copies=5,
            rack_no="TEST-01",
            db_path=self.db_path,
        )
        self.assertIsInstance(book_id, int)
        book = db.get_book_by_id(book_id, db_path=self.db_path)
        self.assertIsNotNone(book)
        self.assertEqual(book["title"], "Test Discrete Structures")
        self.assertEqual(book["available_copies"], 5)

    def test_add_duplicate_isbn_raises(self):
        db.add_book(
            isbn="978-1111111111",
            title="Book One",
            author="Author One",
            category="CS",
            section="Sec-1",
            total_copies=2,
            db_path=self.db_path,
        )
        with self.assertRaises(ValueError):
            db.add_book(
                isbn="978-1111111111",
                title="Book Two",
                author="Author Two",
                category="CS",
                section="Sec-1",
                total_copies=3,
                db_path=self.db_path,
            )

    def test_update_book(self):
        book_id = db.add_book(
            isbn="978-2222222222",
            title="Original Title",
            author="Author",
            category="CS",
            section="Sec-1",
            total_copies=3,
            db_path=self.db_path,
        )
        db.update_book(
            book_id=book_id,
            isbn="978-2222222222",
            title="Updated Title",
            author="Author Updated",
            category="AI",
            section="Sec-AI",
            total_copies=4,
            rack_no="AI-09",
            db_path=self.db_path,
        )
        updated = db.get_book_by_id(book_id, db_path=self.db_path)
        self.assertEqual(updated["title"], "Updated Title")
        self.assertEqual(updated["category"], "AI")
        self.assertEqual(updated["total_copies"], 4)
        self.assertEqual(updated["available_copies"], 4)

    def test_delete_book(self):
        book_id = db.add_book(
            isbn="978-3333333333",
            title="Delete Me",
            author="Author",
            category="CS",
            section="Sec-1",
            total_copies=1,
            db_path=self.db_path,
        )
        db.delete_book(book_id, db_path=self.db_path)
        self.assertIsNone(db.get_book_by_id(book_id, db_path=self.db_path))

    def test_issue_and_return_book(self):
        book_id = db.add_book(
            isbn="978-4444444444",
            title="Circulation Test",
            author="Author",
            category="CS",
            section="Sec-1",
            total_copies=2,
            db_path=self.db_path,
        )
        student_id = db.add_student(
            usn="4GM23CS999",
            name="Test Student",
            department="CSE",
            semester=3,
            db_path=self.db_path,
        )

        circ_id = db.issue_book(
            book_id, student_id, due_days=14, db_path=self.db_path
        )
        self.assertIsInstance(circ_id, int)

        book_after_issue = db.get_book_by_id(book_id, db_path=self.db_path)
        self.assertEqual(book_after_issue["available_copies"], 1)

        # Cannot delete book with active loan
        with self.assertRaises(ValueError):
            db.delete_book(book_id, db_path=self.db_path)

        # Return book
        db.return_book(circ_id, db_path=self.db_path)
        book_after_return = db.get_book_by_id(book_id, db_path=self.db_path)
        self.assertEqual(book_after_return["available_copies"], 2)

    def test_reset_and_reseed_without_confirmation_raises(self):
        # Adding a custom book
        book_id = db.add_book(
            isbn="978-9999999999",
            title="Safe Book Never Deleted",
            author="Author Safe",
            category="CS",
            section="Sec-1",
            total_copies=1,
            db_path=self.db_path,
        )
        # Attempt reset with confirm=False must raise ValueError
        with self.assertRaises(ValueError):
            db.reset_and_reseed_database(confirm=False, db_path=self.db_path)

        # Verify custom book was NOT deleted
        book = db.get_book_by_id(book_id, db_path=self.db_path)
        self.assertIsNotNone(book)
        self.assertEqual(book["title"], "Safe Book Never Deleted")

    def test_reset_and_reseed_with_confirmation_succeeds(self):
        # Reset with explicit confirmation
        db.reset_and_reseed_database(confirm=True, db_path=self.db_path)
        books = db.get_all_books(db_path=self.db_path)
        self.assertGreaterEqual(len(books), 5)

    def test_normal_seeding_preserves_existing_data(self):
        # Add custom book
        db.add_book(
            isbn="978-8888888888",
            title="Preserved Custom Book",
            author="Author",
            category="CS",
            section="Sec-1",
            total_copies=1,
            db_path=self.db_path,
        )
        # Calling seed_sample_data without force should not overwrite
        db.seed_sample_data(db_path=self.db_path, force=False)
        book = db.get_book_by_isbn("978-8888888888", db_path=self.db_path)
        self.assertIsNotNone(book)


if __name__ == "__main__":
    unittest.main()

