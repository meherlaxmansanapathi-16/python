keys=[]
values=[]
n=int(input("enter the number of elemets:"))
print("enter the keys:")
for i in range(n):
    k=input()
    keys.append(k)
print("enter the values:")
for i in range(n):
    v=input()
    values.append(v)
dict={}
for i in range(n):
    dict[keys[i]]=values[i]
for i in range(n):
    for j in range(0,n-1-i):
        if values[j]>values[j+1]:
            temp=values[j]
            values[j]=values[j+1]
            values[j+1]=temp
            temp1=keys[j]
            keys[j]=keys[j+1]
            keys[j+1]=temp1
sorted_dict={}
for i in range(n):
    sorted_dict[keys[i]]=values[i]
print(sorted_dict)