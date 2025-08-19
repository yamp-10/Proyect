import unittest
from library.category import Category
from items.book import Book
from utils.recursive_finder import find_item_by_title

class TestRecursiveSearch(unittest.TestCase):
    def test_recursive_book_search(self):
        root = Category("Root")
        sub = Category("Fiction")
        book = Book("El Principito", "Saint-Exupéry")
        sub.book = book
        root.add_subcategory(sub)
        found = find_item_by_title(root, "El Principito")
        self.assertEqual(found.title, "El Principito")

if __name__ == "__main__":
    unittest.main()
