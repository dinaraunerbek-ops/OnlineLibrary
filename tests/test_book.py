import unittest
from book import Book

class TestBook(unittest.TestCase):
    def test_book_creation(self):
        book = Book("1", "Abai Zholy", "M. Auezov", 1942)
        self.assertEqual(book.book_id, "1")
        self.assertEqual(book.title, "Abai Zholy")
        self.assertEqual(book.author, "M. Auezov")
        self.assertEqual(book.year, 1942)
        self.assertTrue(book.is_available)

    def test_book_display(self):
        book = Book("2", "Python Basics", "Smith", 2020)
        result = book.display()
        self.assertIn("Python Basics", result)
        self.assertIn("Smith", result)

if __name__ == "__main__":
    unittest.main()