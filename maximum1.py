n=int(input("Enter the lenght of the list:"))
list=[]
for i in range(n):
    num=int(input("Enter the number:"))
    list.append(num)
print(list)
max=0
for i in range(n):
    if list[i]>max:
        max=list[i]
        
print("maximum value in the list is:",max)
