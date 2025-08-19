import unittest
from users.student import Student
from items.book import Book
from loans.loan import Loan
from loans.loan_report import LoanReport

class TestLoanReport(unittest.TestCase):
    def test_generate_report(self):
        user = Student("Jose", "jose@mail.com")
        book = Book("Don Quijote", "Cervantes")
        loan = Loan(user, book)
        report = LoanReport()
        result = report.generate([loan])
        self.assertIn("Jose -> Don Quijote", result[0])

if __name__ == "__main__":
    unittest.main()
