from abc import ABC,abstractmethod

class Vehicle(ABC):
    @abstractmethod
    class start(ABC):
        pass
class Car(Vehicle):
    def start(self):
        print("car starts with a key")
class Bike(Vehicle):
    def start(self):
        print("bike starts with a button")
c = Car()
c.start()
b = Bike()
b.start()


from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("Dod is borking")





