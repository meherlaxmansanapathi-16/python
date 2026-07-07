t=tuple(input("enter the data:").split())
n=len(t)
repeated=[]
for i in range(n):
    for j in range(i+1,n):
        if t[i]==t[j] and t[i] not in repeated:
            repeated.append(t[i])
print(repeated)
