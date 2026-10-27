class Animal:
    def eat(self):
        print("Dog is eating...")

class Dog(Animal):
    pass

d = Dog()
d.eat()

#The Dog inherits the eat() method from the Animal class. This allows the dog to use the parent's behavior without rewriting the code.
