# function" :- "python function a  block of code used to performance a specific task",
# "def" :- "function keyword",
# "findSum" :- "function name",
# " write code this ":- function body",
# " findSum()" :- "function calling.
# " PVM : - python virtual machine "
# parameter less function ?
def findSum():
    a = 10
    b = 20
    s = a + b
    print(s)
findSum()


# function second method " parameters " parameter rise function ?
def findSum(a,b,c):
    sum = a + b + c
    sub = a - b - c
    mul = a * b * c
    print(sum)
    print(sub)
    print(mul)
findSum(8,5,6)
findSum(3,4,6)
findSum(2,9,6)

def findSub(x,y,z):
    sub = x - y + z
    mul = x * y + z
    print(sub)
    print(mul)
findSub(3,5,9)

# function 3rd method return ?

def findSI(p,t,r):
    si = p * t * r // 100
    print("The simple intrest is",si)
findSI(10000,36,2)
findSI(50000,24,2)

# define function 3 parameters sum and product ?
def doSumProduct(x,y,z):
    Sum = x + y + z
    product = x * y * z
    print("The sum is",Sum)
    print("The product is",product)
doSumProduct(10,5,7)

def m(a,b):
    return a + b
print(m(10,30))
# print(x)
