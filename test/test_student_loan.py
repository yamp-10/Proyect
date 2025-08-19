import unittest
from users.student import Student
from items.book import Book
from loans.loan import Loan

class TestStudentLoan(unittest.TestCase):
    def test_student_can_borrow_book(self):
        student = Student("Ana", "ana@mail.com")
        book = Book("1984", "George Orwell")
        loan = Loan(student, book)
        self.assertTrue(book.is_borrowed)

if __name__ == "__main__":
    unittest.main()
