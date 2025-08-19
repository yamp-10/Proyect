from interfaces.notifiable import Notifiable

class User(Notifiable):
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self._loans = []
    @property
    def name(self):
        return self.__name


    def notify(self, message):
        print(f"Email to {self.email}: {message}")
