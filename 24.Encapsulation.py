# Encapsulation is an oops concept in pythion that combines (variables) or (methods) and (functions) into in a sigle class
#control access to that data

class Bank:
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
    def show_balance(self):
        print("your balance is:",self.balance)
b = Bank(1000)
b.deposit(7000)
b.show_balance()

class Student:
    def __init__(self,name,telugu,english,hindi):
        self.name = name
        self.telugu = telugu
        self.english = english
        self.hindi = hindi
    def show_marks(self):
        print("name:",self.name)
        print("telugu:",self.telugu)
        print("english:",self.english)
        print("hindi:",self.hindi)
s = Student("Ravi",75,80,55)
s.show_marks()
s2 = Student("munna",50,76,54)
s2.show_marks()
print(s.telugu)
print(s.english)
print(s.hindi)
print(s.name)
print(s2.telugu)
print(s2.english)
print(s2.hindi)
print(s2.name)

class Student:
    Father_name = "Venkateswarlu"
    Mother_Name = "Jayamma"
    Elder_Brother_name = "Ravindra"
    middle_Brother_name = "Vinod Kumar"
    def __init__(self,name):
        self.name = name
s1 = Student("Sreenad")
print(s1.name)
print(s1.Father_name)
print(s1.Mother_Name)
print(s1.Elder_Brother_name)
print(s1.middle_Brother_name)

year = 2026
class Institute:
    institute_name = "Palle Technology"
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course
    def m2(self):
        print("name:",self.name)
        print("age:",self.age)
        print("course:",self.course)
        print("Institute_Name:",self.institute_name)


I1 = Institute("Ravi",24,"python")
I1.m2()
I2 = Institute("Pradeep",23,"Sql")
I2.m2()
I3 = Institute("santhosh",22,"mission learning")
I3.m2()
print(I1.__dict__)
print(I2.__dict__)
print(I3.__dict__)

class A:
    @ classmethod
    def m1(cls,x,y):
        print(x,y)
a1 = A()
a1.m1(10,20)
print(a1.__dict__)

class A:
    z = 50
    a = 30
    @classmethod
    def m1(cls,x,y):
        cls.x = x
        cls.y = y
a = A()
a.m1(10,20)
print(a.z)
print(a.a)

class A:
    a = 500
    b = 300
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def m1(self,x,y):
        print(x)
        print(y)
        print(self.x)
        print(self.y)
        print(A.a)
        print(A.b)
a1 = A(50,70)
a1.m1(10,20)

class A:
    name = "Ravindra"
    age = 24
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def m1(self,a,b):
        print(a)
        print(b)
        print(self.x)
        print(self.y)
        print(A.name)
        print(A.age)
a = A(50,70)
a.m1(5000,6000)

class Ravi:
    def __init__(self):
        print("this is Constructor")
    def m1(self):
        print("this is instance of method")
    @ classmethod
    def m2(cls):
        print("this is class of method")
    @ staticmethod
    def m3():
        print("this is static method")
R = Ravi()
R.m1()
R.m2()
R.m3()

class Assignment:
    def __init__(self,x,y):
        print(x)
        print(y)
    def simple(self,name):
        print("name:",name)
    def simple_two(cls,a,b,c):
        print(a + b + c)
    def simple_three(self,h):
        print("h:",h)
A = Assignment(10,20)
A.simple("Ravindra")
A.simple_two(10,20,30)
A.simple_three(1000)



