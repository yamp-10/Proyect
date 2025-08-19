from abstract.item import Item

class Journal(Item):
    def __init__(self, title, volume):
        super().__init__(title)
        self.volume = volume
