from abstract.item import Item

class Book(Item):
    def __init__(self, title, author):
        super().__init__(title)
        self.author = author
