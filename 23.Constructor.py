#  Constructor is special method in oops
# Constructor Available for every class
# whenever object created Constructor will be automatically called
# Constructor defining by --init--method

class Bank:
    def __init__(self,name,balance):
        self.Name = name
        self.Balance = balance
    def  deposite(self,amount):
        self.Balance += amount
        print("Deposited:",amount)
    def withdraw(self,amount):
        if amount <= self.Balance:
            self.Balance -= amount
            print("Withdrad:",amount)
        else:
            print("Insufficient balance")
    def display(self):
        print("Name:",self.Name)
        print("Balance:",self.Balance)

b1 = Bank("Ravindra",30000)
b1.deposite(1000)
b1.withdraw(2000)
b1.display()


class Student:
    def __init__(self,name,age,course,marks):
        print("Student Details")
        print("name:",name)
        print("age:",age)
        print("course:",course)
        print("marks:",marks)
    def m1(self):
        print("place:","bangalore")
s1 = Student("Ravindra",24,"python",90)
s1.m1()


class Bank:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance
    def m1(self):
        print("Account Holder:",self.name)
        print("Balance:",self.balance)
b = Bank("Ravindra",50000)
b.m1()
b2 = Bank("Pradeep",100000)
b2.m1()
b3 = Bank("Santhosh",125000)
b3.m1()

class Father:
    def __init__(self,name,age,city,state):
        self.name = name
        self.age = age
        self.city = city
        self.state = state
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("City:",self.city)
        print("State:",self.state)
F = Father("Venkateswarlu",47,"Kurukunda","Andhra Pradesh")
F.display()

class ReadRod:
    def __init__(self,name,age,city,job,salary):
        print("ReadRod Details")
        print("name:",name)
        print("age:",age)
        print("city:",city)
        print("job:",job)
        print("salary:",salary)
    def display(self):
        print("phone no:",7386242824)
r = ReadRod("Vinod kumar",23,"Kurnool","medical coder",35000)
r.display()



class Doctor:
    def __init__(self,x,y,z):
      print("x:",x,"Y:",y,"z:",z)
d = Doctor(10,20,30)


class Text:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        print(a + b)
        print(a - b)
        print(a * b)
        print(a / b)
        print(a // b)
t1 = Text(10,30)
print(t1.a)
print(t1.b)
t2 = Text(20,30)
print(t2.a + t2.b)




