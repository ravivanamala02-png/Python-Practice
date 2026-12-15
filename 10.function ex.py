def m():
    a = 10
    b = 20
    s = a + b

    print(s)
m()

def m(a,b,c):
    sum = a + b + c
    mul = a * b * c
    print(sum)
    print(mul)
m(10,3,4)
m(2,5,10)

def findSI(p,t,r):
    SI = p * t * r // 100
    print("the small intrest is",SI)
findSI(10000,12,2)
findSI(50000,12,2)
findSI(100000,12,2)
findSI(10000,24,2)

def findSum(a,b):
    return a + b
r = findSum(10,30)
print(r)

# positional parameter

def m(a,b,c):
    print(a)
    print(b)
    print(c)
m(10,2,3)

# key word parameter

def m(a,b,c):
    print(a)
    print(b)
    print(c)
m(a=10,b=55,c=30)
m(c=30,a=80,b=70)











