# Inheritance
# Definition:- Inheritance ia an oops concept in python which one class acquires properties and methods of another class

class Calc:
    def add(self):
        print(200 + 500)
    def sub(self):
        print(1000 - 270)
    def mul(self):
        print(123 * 2)
    def div(self):
        print(10 / 2)
c = Calc()
c.add()
c.sub()
c.mul()
c.div()

class Sci(Calc):
    def sin(self):
        print("this is sing")
    def cos(self):
        print("this is cos")
s1 = Sci()
s1.sin()
s1.cos()
s1.add()
s1.sub()
s1.mul()
s1.div()
# crate a class name person which have two methods
# speak
# walk
class Person:
    def speak(self):
        print("speaking")
    def walk(self):
        print("walking")
class Student(Person):
    def read(self):
        print("reading")
    def write(self):
        print("writing")
s1 = Student()
s1.read()
s1.write()
s1.walk()
s1.speak()
#  we can access methods only from child class to parent class
# we cannot  access from parent class to child class

class A:
    def parent_class(self):
        print("i belong to class")
class B(A):
    def intermediate(self):
        print("i belong to intermediate class")
class C(B):
    def child_class(self):
        print("i belong to child class")
c = C()
c.parent_class()
c.intermediate()
c.child_class()

b = B()
b.parent_class()
b.intermediate()

a = A()
a.parent_class() 






