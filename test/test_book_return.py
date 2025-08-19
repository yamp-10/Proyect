import unittest
from users.student import Student
from items.book import Book
from loans.loan import Loan

class TestBookReturn(unittest.TestCase):
    def test_book_return(self):
        student = Student("Luis", "luis@mail.com")
        book = Book("Cien años de soledad", "G. García Márquez")
        loan = Loan(student, book)
        loan.close()
        self.assertFalse(book.is_borrowed)

if __name__ == "__main__":
    unittest.main()
