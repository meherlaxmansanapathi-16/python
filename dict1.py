keys=[]
values=[]
n=int(input("enter the number of elemens:"))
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
print(dict)