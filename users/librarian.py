from abstract.user import User

class Librarian(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.branch = None
