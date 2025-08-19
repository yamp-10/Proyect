from abstract.user import User

class AdminUser(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.admin_level = 1
