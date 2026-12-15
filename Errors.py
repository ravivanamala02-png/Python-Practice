'''# in python two types of errors
# 1) compiler Error
# 2) Run time Error
# types of compiler errors
# Syntax Error:- Incorrect code syntax
# IndentationError:- Incorrect Indentation Error
# Example :- SyntaxError

try:
    exec('print("Hello World"')
except SyntaxError:
    print("Syntax Error occurred")
try:
    exec('print("Ravindra"')
except SyntaxError:
    print("Syntax Error missing close bracket")
except:
    print("Syntax Error")


try:
    x =int(input("Enter a number:"))
    print(x)
    y = [10,20,30,40]
    print(y[0])
    print(y[2])
    print(y[3])
    print(y[4])
except ValueError:
    print("Please enter only integer")
except IndexError:
    print("Element is not Available")
except:
    print("Something went wrong")
try:
    x = int(input("Enter first number:"))
    y = int(input("Enter second number:"))
    print(x / y)

except ZeroDivisionError:
    print("not divisible by zero")
except:
    print("Something went wrong")
from operator import truediv

try:
   name = "Ravindra"
   print(a)
except NameError:
    print("a is not defined")
except:
    print("something went wrong")


try:
   x = int(input("Enter first number:"))
except ValueError:
    print("Please enter only integer")
except:
    print("something went wrong")'''

try:
    a = 1
    result = 1 / 0
except ZeroDivisionError:
    print("not divisible by zero")
try:

    r = [10,20,30,40]
    print(r[0])
    print(r[1])
    print(r[2])
    print(r[3])
    print(r[4])
except IndexError:
    print("element is not available in the list")
except ValueError:
    print("Please enter only integer")
except:
    print("Vanamala Ravindra")


