# 1. what is a condition statement?
# answer :- a conditional statement is used in python to  make decisions based on a condition.
# The program is checking  a condition  True or False.

age = int(input("Enter your age: "))

if age >= 18:
    print("you are eligible")
else:
    print("you are not eligible")
# 20 is greater than or equal to 18,so the condition is true

# 2. What are the type of conditional statement in python ?
# Answer :- python mainly provides the following conditional statement.
# * if statement,
# * if,else statement,
# * if,elif,else statement.

# 3. what is an if statement?
# answer :- if statement is used a block of code executive in the is true
age = 20
if age >= 18:
    print("adult")
else:
    print("minor")
# what is an if else statement?
#Answer :-
# if the condition is true -> if block code executes.
# else the condition is false -> else block code.

a = 30
b = 20
if a > b:
    print("A biggest")
else:
    print("B Biggest")
# 4 . what is elif statement?
# answer :- it is use elif condition check multiple condition.
marks =int(input("Enter your marks: "))
if marks >=90:
    print("grade","A")
elif marks >=60:
    print("grade","B")
elif marks >=40:
    print("grade","C")
else:
    print("fail")
# 5.What is a positive and negative number condition?
num =int(input("Enter a num:"))
if num > 0:
    print("positive")
elif num < 0:
    print("negative")
else:
    print("zero")
#6.  check whether a give number is EVEN OR ODD?
number = int(input("Enter a number:"))
number = 8
if number % 2 == 0:
    print("even")
else:
    print("odd")

# 7. what is nested
# A nested if statement is an if statement placed inside another if statement.
age = 20
if age >= 18:
    if age <= 60:
        print("Eligible")

marks = 40
attendance = 80
if marks >= 35:
    if attendance >= 75:
        print("student is a passed")
    else:
        print("attendance is low")
else:
    print("student is a failed")

age = 25
qualification = "degree"
if age >=18:
    if qualification == "degree":
        print("eligible for job")
    else:
        print("qualification is not degree")
else:
    print("age is blow 18")

# compound condition ?
# answer :- A compound condition is a condition that combine two more condition using logical operator and or not.

age = 25
salary = 30000
if age >=18 and salary >=25000:
    print("eligible")
else:
    print("not eligible")

day = "monday"
if day == "sunday" or day == "monday":
    print("weekend")
else:
    print("working day")