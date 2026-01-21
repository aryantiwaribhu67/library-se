import unittest
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):

    def setUp(self):
        self.lib = Library()

    def test_add_book_success(self):
        self.lib.add_book("B001", "Python", "Guido")
        self.assertIn("B001", self.lib.books)

    def test_duplicate_book_error(self):
        self.lib.add_book("B001", "Python", "Guido")
        with self.assertRaises(ValueError):
            self.lib.add_book("B001", "Java", "James")

if __name__ == "__main__":
    unittest.main()
class TestLibrarySprint2(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        self.lib.add_book("B001", "Python", "Guido")

    def test_borrow_book(self):
        self.lib.borrow_book("B001")
        self.assertTrue(self.lib.books["B001"]["borrowed"])

    def test_borrow_unavailable_book(self):
        self.lib.borrow_book("B001")
        with self.assertRaises(ValueError):
            self.lib.borrow_book("B001")

    def test_return_book(self):
        self.lib.borrow_book("B001")
        self.lib.return_book("B001")
        self.assertFalse(self.lib.books["B001"]["borrowed"])
class TestLibrarySprint3(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        self.lib.add_book("B001", "Python", "Guido")

    def test_report_header(self):
        report = self.lib.generate_report()
        self.assertIn("Book ID | Title | Author | Status", report)

    def test_report_contains_book(self):
        report = self.lib.generate_report()
        self.assertIn("B001", report)

