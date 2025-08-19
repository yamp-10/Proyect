import unittest
from users.student import Student

class TestUserNotification(unittest.TestCase):
    def test_notify_user(self):
        student = Student("Maria", "maria@mail.com")
        # En vez de validar print, se usa simple mensaje para simular
        try:
            student.notify("You have a loan")
            notified = True
        except:
            notified = False
        self.assertTrue(notified)

if __name__ == "__main__":
    unittest.main()
