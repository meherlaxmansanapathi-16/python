a=list(map(int,input("elements in array:").split()))
def array_num(a):
    n=len(a)
    for i in range(n):
        for j in range(0,n-1-i):
            if a[j]>a[j+1]:
                 temp=a[j]
                 a[j]=a[j+1]
                 a[j+1]=temp
    return a
sorted_arr=array_num(a)
print(sorted_arr)




