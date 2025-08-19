class Library:
    def __init__(self):
        self.users = []
        self.items = []
        self.categories = []

    def add_user(self, user):
        self.users.append(user)

    def add_item(self, item):
        self.items.append(item)

    def add_category(self, category):
        self.categories.append(category)
