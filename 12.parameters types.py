# 1.positional parameter
def m(a,b):
    print(a)
    print(b)
m(2,3)
m(12,6)
m(5,6)

# 2. key word parameter

def m(a,b,c,d):
    print(a)
    print(b)
    print(c)
    print(d)
m(a=10,b=50,c=34,d=37)
m(c=20,a=49,b=70,d=20)

# default parameter

def m(a,b,c=10):
    print(a)
    print(b)
    print(c)
m(23,56)

def m(c,b=40,a=30):
    print(a)
    print(b)
    print(c)
m(80)

# 4 arbitrary parameter

def m(a):
    print(a)
m(500)
def m(*a):
    print(a)
m(10,20,30,40,50)


#  keyword arbitrary parameter ?
# a keyword arbitrary parameter :- allow a function to accept any number of keyword arguments "definition".

def display(**a):
    print(a)
display(a=10,b=20,c=30,d=40,e=50)

def student(**kwargs):
    print(kwargs)
student(name="ravindra",age=24,city="bangalore",course="python full stack")

# ** :- accepts multiple keyword arguments.
# kwargs :- store them as a dictionary.
# you can pass any number of key - value arguments.

def display(a,*b,c,d=100,**e):
    print(a,b,c,d,e)
display(10,20,30,40,c=50,d=200,x=60,y=70,z=80)
# 10 positional
#20,30,40 arbitrary
# c=50 keyword
# d=200 default
# x=60 , y=70,z=80 "keyword arbitrary parameter




# this symbol *a is used to accept multiple (arbitrary) positional arguments.

# a = positional parameter
# *b = arbitrary parameter
# c=20 = keyword parameter
# d=10 = default parameter

# correct way parameters
# positional parameter following keyword parameter.
# keyword parameter not following positional parameter. this is not work index error
# correct way
# positional parameter. 10   ✓
# arbitrary parameter.  *a   ✓
# keyword parameter.    b=10 ✓
# default parameter.    c=20  ✓


# "parameters questions"




# 1.creat a function which contains 3 parameters x,y,z and print their sum and call thi function by passing 3 arguments ?
def contains(x,y,z):
    sum = x + y + z
    print(sum)
contains(10,20,30)
contains(20,30,40)


# 2. creat a function which contains 3 parameters  a,b,c and b is a keyword parameter a and c is positional parameter
# print their sum and call the function by passing 3 argument ?

def contains(a,c,b):
    print(a)
    print(b)
    print(c)
contains(10,23,b=40)

# 3. creat a function name as school which contains 3 parameter "name","age","place" is keyword parameter and call the function ?

def school(name,age,place='hyderabad'):
    print(name)
    print(age)
    print(place)
school('ravi',24,place='bangalore')


# 4.creat a function for person contains name,age,place person will give otherwise u can give bangalore ?

def person(name,age,place='hyderabad'):
    print(name)
    print(age)
    print(place)
person('ravi',24,place='bangalore' )


# 5. creat a function  for student contains name,class,marks contains any number of subject class is default parameter ?

def student(name,*marks,clss='b.tech'):
    print(name)
    print(*marks)
    print(clss)
student('ravi',70,80,90,clss='m.tech')


# 6. creat a function  named employee with name,salary,department="IT" print all details and call the function with and
# without the department  ?

def employee(name,salary,department="IT"):
    print(name)
    print(salary)
    print(department)
employee("ravi",25000)


# 7.creat a function name calculator which accept 2 numbers and prints addition,subtraction,multiplication and division?

def calculator(a,b):

    add = a + b
    sub =  a - b
    mult = a * b
    div = a / b
    print(add)
    print(sub)
    print(mult)
    print(div)
calculator(10,5)


# 8. creat a function name details which accept name,age,city="hyderabad" and print points print all the values ?


def details(name,age,city="hyderabad"):
    print(name)
    print(age)
    print(city)
details("vanamala ravindra",24)

# 9.creat a function which accepts *agrs and print all the values ?

def args(*a):
    print(a)
args(1,20,30,40,50,60,70,80,90)


# 10. creat a function which accepts **kwargs and print all the key-value pairs

def details(**kwargs):
   for key,value in kwargs.items():
        print(key,value)
details(name="ravindra",age=24,city="bangalore")


# 11. creat a function which contains batch_name,student_name,
# student_hobbies_student - student contains multiple hobbies
# student_marks-pass multiple subjets with marks
# call these function by using below data
       # batch_name = allies
       # student_name = suresh
       # student_hobbies = tennies , cricket
       # student_marks = java:24,python:25,computer:20
# call these function by using below data
      # batch_name = tom and jerry
      # student_name = vignesh
      # student_hobbies = volley ball , bascket ball
      # student_marks =  python : 24, java : 25 , computer : 20

def student(batch_name,student_name,*student_hobbies,**student_marks):
    print(batch_name)
    print(student_name)
    print(student_hobbies)
    print(student_marks)
student("allies","suresh","tennies,cricket",java=24,python=25,computers=23)
student("tom and jerry","vignesh","volley ball,bascket ball",python=24,java=25,computers=20)

# *a This symbol accept multiple arguments.
# **a This symbol accept mutltiple key - values.



# 12.reat a function for college whitch contains proff_name,
# proffesor_dept-some will enter dept some people will not dept
# subject_knowledge-we have to pass subject name and percentage
#  call these function by using below data
      # proff_name = govind
      # proffesor_dept = computer
      # subject_knowledge = data structure : 70% ,mathematies : 30%
    # call these function by using below data
      # proff_name = hari
      # subject_knowledge = data structure : 30% mathematics : 70%
def college(proff_name,proffesor_name,**subject_knowledge):
    print(proff_name)
    print(proffesor_name)
    print(subject_knowledge)
college("govind","comupter",datastructure=70,mathematics=30)
college("hari","computer",datastructure=30,mathematics=30)
 # 70% and 30% are not valid values in python
 # this take correct way datastructure=70,mathematics=30
