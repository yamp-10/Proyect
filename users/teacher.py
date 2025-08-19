from abstract.user import User

class Teacher(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.employee_id = None
