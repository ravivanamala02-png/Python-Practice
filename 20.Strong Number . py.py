number = int(input("Enter a number:"))
n = 145
m = n
s = 0
r = n % 10
f = 1
while r >= 1:
    f = f * r
    r = r - 1
s = f + s
n = n // 10
r = n % 10
f = 1
while r >= 1:
    f = f * r
    r = r - 1
s = f + s
n = n // 10
r = n % 10
f = 1
while r >= 1:
    f = f * r
    r = r - 1
s = f + s
if s == m:
    print("Strong Number")
else:
    print("Not Strong Number")

# strong number  = 145
# f = multiplication
# r = take line , take value
# n % 10 take last digits
# n = n // 10 last digit reduce  removing last digits
# 5*4*3*2*1 = 120
# 4*3*2*1 = 24
# 1*1 = 1
# 120 + 24 + 1 = 145 this is  A strong number same to same that will give that is strong number

# 2.second type strong number?
n = int(input("Enter a number:"))
temp = n
sum = 0
while n > 0:
    digit = n % 10
    sum = sum + digit ** 3
    n = n // 10
if sum == temp:
    print("Strong Number")
else:
    print("Not Strong Number")

