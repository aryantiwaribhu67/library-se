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

