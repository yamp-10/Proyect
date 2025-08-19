from interfaces.borrowable import Borrowable

class Item(Borrowable):
    def __init__(self, title):
        self.title = title
        self.is_borrowed = False

    def borrow(self, user):
        if not self.is_borrowed:
            self.is_borrowed = True
            return True
        return False

    def return_item(self):
        self.is_borrowed = False
