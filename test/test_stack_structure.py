import unittest
from structures.stack import Stack

class TestStackStructure(unittest.TestCase):
    def test_stack_push_pop(self):
        stack = Stack()
        stack.push("Loan1")
        stack.push("Loan2")
        self.assertEqual(stack.pop(), "Loan2")

if __name__ == "__main__":
    unittest.main()
