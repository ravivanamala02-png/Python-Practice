# 1.  what is conditional statement?
# answer : - a conditional statement is used to make decision in a python
# programing based on whether a condition is True or false

# what is if condition?
# The if statement executes a black of code only when the condition is "TRUE"
age = 20
if age >=18:
    print("eligible")

# what is if else?
# is else is used when  we have two passible outcomes?
#  condition True -> if block
# condition false -> else block
name =input("Enter yuo are name:")
if name == "ravi":
    print("yes you are","ravi")
else:
    print("you are not a ","ravi")

password =eval(input("Enter you are password:"))
if password == 8074:
    print("this correct password")
else:
    print("this incorrect password")

age = 16
if age >= 18:
    print("adult")
else:
    print("minor")


# it is used when we have multiple condition
# "if" ,"elif","else"

marks =int(input("Enter your marks:"))
if marks >=90:
    print("A")
elif marks >=60:
    print("B")
elif marks >=40:
    print("C")
elif marks >=35:
    print("PASS")
else:
    print("FAIL")

# what is Nested if ?
# An IF statement inside another IF statement is called
age = 20
citizen = True
if age >= 18:
    if citizen:
        print("eligible to vote")

age =int(input("Enter your age:"))
citizen =input("Are you a citizen:")

if age >=18:
      if citizen == "yes":
          print("Eligible to vote")
      else:
          print("Not Eligible : Not citizen")
else:
      print("Not Eligible : under 18")
#4. check username and password using nested if.

username =input("Enter username:")
password =input("Enter password:")

if username == "Ravindra":
    if password == "8074":
        print("login successful")
    else:
        print("wrong password")
else:
    print("wrong user name")
#5. find the largest number using nested if
a =int(input("Enter first number:"))
b =int(input("Enter second number:"))
c =int(input("Enter third number:"))
if a > b:
    if a > c:
        print("A is largest")
    else:
        print("C is largest")
else :
    if b > c:
        print("B is largest")
    else:
        print("C is largest")

#6. CHECK  ATM withdrawal using nested if?

balance = 10000
amount=int(input("Enter amount:"))
if amount <= balance:
    if amount > 0:
        print("withdrawal successful")
    else:
        print("Invaild amount")
else:
    print("Insufficient balance")
from operator import truediv

# 7. What is a compound condition?
#combining two or more condition using logical operator such as
# 'and' ,'or','not' is called a condition compound condition
# and condition used to two condition true executed block of code

job = "IT"
salary = 50000

if job == "IT" and salary >= 40000:
    print("you are a software Employee")
#8.What is and?
# answer :- and returns true only both conditions are true
age = 24
salary =30000
if age >=18 and salary >=20000:
    print("you are eligible")
# 9. what is or ?
#Answer :- return true when at least one condition is true
age = 17
student = True
if age >= 18 or student :
    print("Allowed")

 #10. WHAT IS NOT?
#Answer :- reverses the boolean result
is_raining = False
if not is_raining:
    print("Go outside")
vamsi = False
if not vamsi:
    print(" he is vamsi")
