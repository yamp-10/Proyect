class Loan:
    def __init__(self, user, item):
        self.user = user
        self.item = item
        self.status = "active"
        self.item.borrow(user) 

    def close(self):
        self.status = "returned"
        self.item.return_item()
