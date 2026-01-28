student={}
n=int(input("enter how many items you want to enter:"))
for i in range(n):
    key=input("enter the key:")
    value=input("enyer the value:")
    student[key]=value
print(student)