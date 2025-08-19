from abstract.user import User

class Student(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.student_id = None
