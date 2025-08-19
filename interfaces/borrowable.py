from abc import ABC, abstractmethod

class Borrowable(ABC):
    @abstractmethod
    def borrow(self, user):
        pass

    @abstractmethod
    def return_item(self):
        pass
