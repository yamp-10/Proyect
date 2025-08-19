class Category:
    def __init__(self, name):
        self.name = name
        self.book = None
        self.subcategories = []

    def add_subcategory(self, sub):
        self.subcategories.append(sub)
