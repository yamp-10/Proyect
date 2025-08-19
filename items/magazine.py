from abstract.item import Item

class Magazine(Item):
    def __init__(self, title, issue):
        super().__init__(title)
        self.issue = issue
