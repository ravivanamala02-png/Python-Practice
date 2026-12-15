
# Factorial Program Product multiple ?
n = int(input("Enter a number:"))
f = 1
n = 5
while n > 0:
    f = f * n
    n = n  - 1
print(f)
# F         N      F
# 1    *    5  =   5
# 5    *    4  =  20
# 20   *    3  =  60
# 60   *    2  =  120
# 120  *    1  =  120
# 120  *    0  =  0

x =int(input("Enter a number:"))
f = 1
x = 4
while x > 0:
    f = f * x
    x = x - 1
print(f)

#   F          x          F
#   1    *     4     =    4
#   4    *     3     =    12
#   12   *     2     =    24
#   24   *     1     =    24
#   24   *     0     =     0

y =int(input("Enter a number:"))
f = 1
y = 6
while y > 0:
    f = f * y
    y = y - 1
print(f)
# F         y         y
# 1    *    6    =    6
# 6    *    5    =    30
# 30   *    4    =    120
# 120  *    3    =    360
# 360  *    2    =    720
# 720  *    1    =    720
# 720  *    0    =    0


# 2.Fibonarcci Series ?

n =int(input("Enter a number:"))
a = 0
b = 1
i = 1
while i <= n:
    print(a, end=" ")
c = a + b
a = b
b = c
i = i + 1

#  a = 0
#  b = 1

# 0 + 1 = 1
# 1 + 1 = 2
# 1 + 2 = 3
# 2 + 3 = 5


# 3. Sum Of First N Natural Number

# 1 2 3 4
# 1 + 2 + 3 + 4 + 5 = 15
n = int(input("Enter a number:"))
sum = 0
i = 1
while i <= n:
    sum = sum + i
    i = i + 1
    print(sum)

# sum = 0
# 0 + 1 = 1
# 1 + 2 = 3
# 3 + 3 = 6
# 6 + 4 = 10
# 10 + 5 = 15

# 4. fibonacci Series
x = 0
y = 1
while x < 500:
    print(x)
    s = x + y
    x = y
    y = s




