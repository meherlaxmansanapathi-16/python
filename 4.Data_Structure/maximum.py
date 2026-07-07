n=int(input("Enter the lenght of the list:"))
list=[]
for i in range(n):
    num=int(input("Enter the number:"))
    list.append(num)
print(list)
for i in range(n):
    for j in range(i+1,n):
        if list[i]<list[j]:
            temp=list[i]
            list[i]=list[j]
            list[j]=temp
print(list)
print("maximum value in the list is:",list[0])

