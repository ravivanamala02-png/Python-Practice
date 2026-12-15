# tuple defination tuple:- sequence datatypes used to store multible values.
# tuple is allows duplicate values homogenous hetrogenous.
# tuple also element are value immutables.
# we can,t cange elemets.
# we can,t change values.
#tuple using also paranthesis bracket.
# whener we try to new elements existing error.

t = (10,20,2.8,30,40,50,60,'none')
print(len(t))
print(t[2:4])
t = t + (70,80)
print(t)

# tuple elements change list function
t = (10,20,30,4.8,'false',6+8j,'none',20)
print(t)
l = list(t)
print(l)
l[2] = 'ravi'
print(l)
t = tuple(l)
print(t)


t = (30,40,'ravi',2.8,20,60,70)
print(t)
print(len(t))
t = t + (50,80,90,100)
print(t)
print(t[0:len(t)//2])
l = list(t)
l[4] = 'vinod kumar'
print(l)
t = tuple(l)
print(t)

# tuple use concatenation tuple in possible concatenation

t = (10,20,30,40,50,60)

print(t.index(50))
print(t.count(20))
print(len(t))
l = list(t)
l[2] = 100
print(l)
t =tuple(l)
print(t)
print(t[0:len(t)//2])
print(t[2:])