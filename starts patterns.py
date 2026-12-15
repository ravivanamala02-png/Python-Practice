n = 5
for i in range(n):
    for j in range(i + 1):
        print("👁️",end=" ")
    print()

x = 10
for i in range(x):
    for j in range(i,x - 1):
        print("👁️",end=" ")
    print()

n = 5
for i in range(n):
    for j in range(i,n - 1):
        print("⭐",end="")
    print()


n = 20
def pattern(n):
    for i in range(n):
        for j in range(n - i):
            print("🤡",end=" ")
        print()
pattern(n)