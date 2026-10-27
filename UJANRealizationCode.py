from abc import ABC, abstractmethod

class Flyable(ABC):
    @abstractmethod
    def fly(self):
        pass

class Bird(Flyable):
    def fly(self):
        print("Bird is flying.")

Bird().fly()

#The Bird implements the fly() method required by the Flyable abstract class. This means the bird provides its own implementation of the required behavior.
