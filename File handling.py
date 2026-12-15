f = open("Student.text","w")
f.write("Name: Vanamala Ravidra\n")
f.write("Age:24\n")
f.write("course: Python full stack\n")
f.write("city: Kurukunda\n")
f.write("State: Andhra Pradesh\n")
f.write("Marks: 90\n")
f.close()

f = open("Student.text","r+")
print(f.read())
f.write("OG: Movie Hero Pawan kalyan\n")
f.close()

f = open("Student.text","a")
f.write("Santhsh\n")
f.write("Pradeep\n")
f.write("Vamsi\n")
f.write("Ravi")
f.close()

f = open("Student.text","r")
print(f.read())
f.close()

f = open("Bank.text","w")
f.write("Account_Holder: Ravindra\n")
f.write("Account_Number:9347483939293")
f.close()

f = open("Student.text","r")
for i in f:
    print(i)


f = open("Bank.text","r")
print(f.read())
f.close()

