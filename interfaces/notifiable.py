from abc import ABC, abstractmethod

class Notifiable(ABC):
    @abstractmethod
    def notify(self, message):
        pass
